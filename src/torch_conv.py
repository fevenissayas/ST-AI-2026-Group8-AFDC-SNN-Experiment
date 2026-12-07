"""Convolutional LIF checkpoint.

Four convolution, batch-norm, soft-reset LIF, max-pool blocks, then two fully
connected LIF layers. This is the same neuron as ``lif.py``: one shared
threshold and one shared membrane retention per layer, soft reset by
subtracting the threshold, and the same surrogate gradient. Weight training
updates the synapses, the batch-norm scale, and the retentions. Thresholds
stay at 1 until the frozen-weight search.

Batch-norm is part of this checkpoint because a plain convolution on binary
frames drives the membrane far past a unit threshold. The fully connected
experiment does not use this module.
"""

from __future__ import annotations

import math

import torch
from torch import nn

SURROGATE_GAMMA = 4.0
BETA_FLOOR = 0.05
BETA_SPAN = 0.94
_INIT_BETA = 0.8
_INIT_RAW = math.log(((_INIT_BETA - BETA_FLOOR) / BETA_SPAN) / (1.0 - (_INIT_BETA - BETA_FLOOR) / BETA_SPAN))


class HardSpike(torch.autograd.Function):
    """Hard threshold in the forward pass, paper surrogate in the backward pass."""

    @staticmethod
    def forward(ctx, membrane, theta):
        ctx.save_for_backward(membrane, theta)
        return (membrane >= theta).to(dtype=membrane.dtype)

    @staticmethod
    def backward(ctx, grad_output):
        membrane, theta = ctx.saved_tensors
        phi = 1.0 / (1.0 + SURROGATE_GAMMA * (membrane - theta).abs()) ** 2
        grad_membrane = grad_output * phi
        grad_theta = -(grad_output * phi).sum().reshape(theta.shape)
        return grad_membrane, grad_theta


def lif_sequence(current, beta, theta):
    """current is (batch, steps, ...). Returns spikes with the same shape."""
    membrane = current.new_zeros(current.shape[0], *current.shape[2:])
    spikes = []
    for step in range(current.shape[1]):
        potential = beta * membrane + current[:, step]
        fired = HardSpike.apply(potential, theta)
        membrane = potential - fired * theta
        spikes.append(fired)
    return torch.stack(spikes, dim=1)


class ConvLIFNet(nn.Module):
    def __init__(self, cin, classes, height, width, channels=64, hidden=256, max_blocks=4):
        super().__init__()
        self.cin = cin
        self.classes = classes
        self.height = height
        self.width = width
        self.channels = channels
        self.hidden = hidden
        convs = []
        bns = []
        beta_raw = []
        theta = []
        spatial = []
        in_ch = cin
        h, w = height, width
        while h >= 4 and w >= 4 and len(convs) < max_blocks:
            spatial.append((h, w))
            convs.append(nn.Conv2d(in_ch, channels, kernel_size=3, padding=1, bias=False))
            bns.append(nn.BatchNorm2d(channels))
            beta_raw.append(nn.Parameter(torch.tensor(_INIT_RAW, dtype=torch.float32)))
            theta.append(nn.Parameter(torch.tensor(1.0, dtype=torch.float32), requires_grad=False))
            in_ch = channels
            h //= 2
            w //= 2
        self.convs = nn.ModuleList(convs)
        self.bns = nn.ModuleList(bns)
        self.spatial = spatial
        self.flat = channels * h * w
        self.fc1 = nn.Linear(self.flat, hidden)
        self.fc2 = nn.Linear(hidden, classes)
        beta_raw.append(nn.Parameter(torch.tensor(_INIT_RAW, dtype=torch.float32)))
        beta_raw.append(nn.Parameter(torch.tensor(_INIT_RAW, dtype=torch.float32)))
        theta.append(nn.Parameter(torch.tensor(1.0, dtype=torch.float32), requires_grad=False))
        theta.append(nn.Parameter(torch.tensor(1.0, dtype=torch.float32), requires_grad=False))
        self.beta_raw = nn.ParameterList(beta_raw)
        self.theta = nn.ParameterList(theta)
        self.drop = nn.Dropout(0.5)
        self.pool = nn.MaxPool2d(kernel_size=2, stride=2)

    def retention(self, layer):
        return BETA_FLOOR + BETA_SPAN * torch.sigmoid(self.beta_raw[layer])

    def retentions(self):
        return torch.stack([self.retention(i) for i in range(len(self.beta_raw))])

    def neuron_counts(self):
        counts = [self.channels * h * w for h, w in self.spatial]
        counts.extend((self.hidden, self.classes))
        return counts

    def forward(self, frames):
        """frames is (batch, steps, channels, height, width)."""
        batch, steps = frames.shape[:2]
        activity = frames.reshape(batch * steps, *frames.shape[2:])
        spikes_per_sample = frames.new_zeros(batch)
        for layer, (conv, norm) in enumerate(zip(self.convs, self.bns)):
            projected = norm(conv(activity))
            current = projected.view(batch, steps, *projected.shape[1:])
            fired = lif_sequence(current, self.retention(layer), self.theta[layer])
            spikes_per_sample = spikes_per_sample + fired.reshape(batch, -1).sum(dim=1)
            activity = self.pool(fired.reshape(batch * steps, *fired.shape[2:]))
        flat = self.drop(activity.view(batch, steps, -1))
        hidden_current = self.fc1(flat)
        hidden_spikes = lif_sequence(hidden_current, self.retention(len(self.convs)), self.theta[len(self.convs)])
        spikes_per_sample = spikes_per_sample + hidden_spikes.reshape(batch, -1).sum(dim=1)
        class_current = self.fc2(hidden_spikes)
        class_spikes = lif_sequence(
            class_current, self.retention(len(self.convs) + 1), self.theta[len(self.convs) + 1]
        )
        spikes_per_sample = spikes_per_sample + class_spikes.reshape(batch, -1).sum(dim=1)
        return class_spikes.sum(dim=1), spikes_per_sample
