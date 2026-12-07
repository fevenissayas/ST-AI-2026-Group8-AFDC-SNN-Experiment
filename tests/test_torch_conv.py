"""Checks for the convolutional LIF checkpoint neuron."""

import sys
import unittest
from pathlib import Path

try:
    import torch
except ImportError:  # the fully connected experiment does not install torch
    torch = None

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

if torch is not None:
    from torch_conv import SURROGATE_GAMMA, ConvLIFNet, HardSpike  # noqa: E402


@unittest.skipUnless(torch is not None, "torch is not installed")
class TorchConvTest(unittest.TestCase):
    def test_surrogate_matches_the_paper_phi(self):
        membrane = torch.tensor([[-0.2, 0.4], [1.5, 0.0]], requires_grad=True)
        theta = torch.tensor(1.0)
        fired = HardSpike.apply(membrane, theta)
        fired.sum().backward()
        phi = 1.0 / (1.0 + SURROGATE_GAMMA * (membrane.detach() - theta).abs()) ** 2
        self.assertTrue(torch.allclose(membrane.grad, phi))

    def test_forward_shape_and_backward(self):
        torch.manual_seed(0)
        model = ConvLIFNet(2, 11, 16, 16, channels=8, hidden=16, max_blocks=2)
        frames = torch.rand(2, 4, 2, 16, 16)
        counts, spikes = model(frames)
        self.assertEqual(tuple(counts.shape), (2, 11))
        self.assertEqual(tuple(spikes.shape), (2,))
        counts.sum().backward()
        self.assertTrue(torch.isfinite(model.fc2.weight.grad).all())
        self.assertGreater(model.neuron_counts()[0], 0)


if __name__ == "__main__":
    unittest.main()
