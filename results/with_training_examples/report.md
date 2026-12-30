
# N-MNIST

## N-MNIST: Network 1

Frozen network 1 (training seed 1200): 96.0 % correct on the calibration clips, 94.8 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 10.9 ± 0.4 | 1.2 ± 0.0 | 0.25 ± 0.10 | 0/10 | 10.4 ± 0.3 | 68 | 0/10 |
| DE | 9.5 ± 0.4 | 1.0 ± 0.0 | 0.17 ± 0.08 | 0/10 | 8.1 ± 0.7 | 1240 | 6/10 |
| PSO | 10.8 ± 0.5 | 1.2 ± 0.1 | 0.29 ± 0.10 | 0/10 | 9.3 ± 0.4 | 229 | 0/10 |
| BO | 10.2 ± 0.3 | 1.1 ± 0.0 | 0.17 ± 0.12 | 0/10 | 9.3 ± 0.5 | 336 | 3/10 |
| SG threshold | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |
| Thresholds only | 10.0 ± 0.1 | 1.1 ± 0.0 | 0.16 ± 0.11 | 0/10 | 9.8 ± 0.1 | 84 | 4/10 |
| Threshold and leak not paired | 11.0 ± 0.4 | 1.2 ± 0.0 | 0.24 ± 0.06 | 0/10 | 10.5 ± 0.3 | 63 | 0/10 |
| Penalty instead of Deb's rules | 10.6 ± 0.3 | 1.2 ± 0.0 | 0.26 ± 0.10 | 0/10 | 10.4 ± 0.3 | 72 | 0/10 |
| No foresight | 10.8 ± 0.6 | 1.2 ± 0.1 | 0.23 ± 0.10 | 0/10 | 9.8 ± 0.5 | 228 | 1/10 |
| Gaussian mutation | 11.2 ± 0.3 | 1.2 ± 0.0 | 0.29 ± 0.11 | 0/10 | 10.6 ± 0.2 | 60 | 0/10 |
| PSO + our foresight | 10.6 ± 0.4 | 1.1 ± 0.0 | 0.24 ± 0.08 | 0/10 | 10.3 ± 0.3 | 70 | 0/10 |
| CMA-ES | 10.5 ± 0.5 | 1.1 ± 0.1 | 0.18 ± 0.08 | 0/10 | 9.3 ± 0.5 | 310 | 1/10 |
| NSGA-II | 7.8 ± 0.8 | 0.8 ± 0.1 | 0.07 ± 0.12 | 0/10 | 6.5 ± 1.3 | 1240 | 10/10 |
| One factor for all thresholds | 7.7 ± 0.0 | 0.8 ± 0.0 | 0.07 ± 0.00 | 0/10 | 7.8 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 10.1 / 10.7 / 11.0 | 10/10 | 0/10 | 0.45 | 78 |
| DE | 6.5 / 8.6 / 9.6 | 10/10 | 0/10 | 0.36 | 31 |
| PSO | 8.0 / 9.4 / 10.9 | 10/10 | 0/10 | 0.42 | 30 |
| BO | 8.6 / 9.6 / 10.4 | 10/10 | 0/10 | 0.33 | 38 |
| SG threshold | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 174 |
| Thresholds only | 9.9 / 10.1 / 10.2 | 10/10 | 0/10 | 0.35 | 78 |
| Threshold and leak not paired | 10.4 / 10.7 / 11.2 | 10/10 | 0/10 | 0.30 | 75 |
| Penalty instead of Deb's rules | 10.4 / 10.7 / 10.8 | 10/10 | 0/10 | 0.45 | 93 |
| No foresight | 8.9 / 9.7 / 10.9 | 10/10 | 0/10 | 0.38 | 28 |
| Gaussian mutation | 10.4 / 10.9 / 11.3 | 10/10 | 0/10 | 0.50 | 93 |
| PSO + our foresight | 10.3 / 10.5 / 10.8 | 10/10 | 0/10 | 0.32 | 62 |
| CMA-ES | 8.2 / 9.4 / 10.6 | 10/10 | 0/10 | 0.32 | 30 |
| NSGA-II | 5.8 / 6.5 / 7.9 | 10/10 | 0/10 | 0.26 | 31 |
| One factor for all thresholds | 7.8 / 7.8 / 7.8 | 10/10 | 0/10 | 0.07 | 2 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 1 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 88.97 | 0.36 | 88.35 | 0.99 | reference | reference |
| DE | 90.40 | 0.38 | 89.84 | 2.61 | +1.60 | 0.0237 |
| PSO | 89.09 | 0.53 | 88.43 | 1.12 | +0.13 | 0.6835 |
| BO | 89.63 | 0.33 | 89.24 | 1.74 | +0.74 | 0.0237 |
| SG threshold | 100.00 | 0.00 | 100.00 | 13.51 | +12.39 | 0.0237 |
| Thresholds only | 89.83 | 0.10 | 89.62 | 1.97 | +0.97 | 0.0296 |
| Threshold and leak not paired | 88.78 | 0.41 | 88.29 | 0.78 | -0.21 | 0.5244 |
| Penalty instead of Deb's rules | 89.17 | 0.31 | 88.92 | 1.22 | +0.22 | 0.3088 |
| No foresight | 89.07 | 0.66 | 88.41 | 1.10 | +0.10 | 0.9188 |
| Gaussian mutation | 88.69 | 0.29 | 88.10 | 0.67 | -0.32 | 0.1660 |
| PSO + our foresight | 89.22 | 0.35 | 88.83 | 1.27 | +0.27 | 0.0665 |
| CMA-ES | 89.37 | 0.51 | 88.64 | 1.44 | +0.44 | 0.0831 |
| NSGA-II | 92.08 | 0.87 | 90.57 | 4.52 | +3.49 | 0.0237 |
| One factor for all thresholds | 92.22 | 0.00 | 92.22 | 4.68 | +3.65 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 13.51 | +12.39 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 1/1/8, p=0.099, r=0.82 |
| PSO | 10/0/0, p=0.024, r=1.00 | 5/0/5, p=0.683, r=0.16 | 5/0/5, p=0.760, r=0.13 | 6/0/4, p=0.307, r=0.44 |
| BO | 9/0/1, p=0.024, r=0.96 | 9/0/1, p=0.024, r=0.93 | 9/0/1, p=0.029, r=0.89 | 3/0/7, p=0.307, r=0.53 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 8/0/2, p=0.166, r=0.75 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 3/0/7, p=1.000, r=0.45 |
| Threshold and leak not paired | 6/0/4, p=1.000, r=0.05 | 3/0/7, p=0.524, r=0.42 | 3/0/7, p=0.524, r=0.42 | 6/0/4, p=1.000, r=0.02 |
| Penalty instead of Deb's rules | 3/5/2, p=1.000, r=0.33 | 7/0/3, p=0.309, r=0.60 | 8/0/2, p=0.249, r=0.64 | 6/0/4, p=1.000, r=0.11 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 5/0/5, p=0.919, r=0.05 | 5/0/5, p=0.919, r=0.05 | 4/0/6, p=1.000, r=0.33 |
| Gaussian mutation | 5/0/5, p=1.000, r=0.24 | 2/0/8, p=0.166, r=0.75 | 2/0/8, p=0.166, r=0.75 | 7/0/3, p=1.000, r=0.40 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 6/0/4, p=0.959, r=0.04 | 7/0/3, p=0.067, r=0.67 | 7/0/3, p=0.053, r=0.71 | 5/1/4, p=1.000, r=0.02 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 7/0/3, p=0.083, r=0.64 | 7/0/3, p=0.083, r=0.64 | 2/0/8, p=0.083, r=0.64 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.050, r=0.82 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## N-MNIST: Network 2

Frozen network 2 (training seed 1201): 96.6 % correct on the calibration clips, 95.3 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 24.5 ± 0.3 | 2.5 ± 0.0 | 0.53 ± 0.09 | 0/10 | 23.4 ± 0.2 | 103 | 0/10 |
| DE | 23.0 ± 1.6 | 2.3 ± 0.2 | 0.54 ± 0.19 | 0/10 | 20.1 ± 1.2 | 1240 | 6/10 |
| PSO | 24.3 ± 0.4 | 2.5 ± 0.0 | 0.52 ± 0.10 | 0/10 | 22.2 ± 0.4 | 312 | 0/10 |
| BO | 23.8 ± 0.3 | 2.4 ± 0.0 | 0.52 ± 0.21 | 0/10 | 22.3 ± 0.5 | 291 | 0/10 |
| SG threshold | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.01 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |
| Thresholds only | 23.3 ± 0.1 | 2.4 ± 0.0 | 0.55 ± 0.07 | 0/10 | 22.6 ± 0.2 | 824 | 5/10 |
| Threshold and leak not paired | 24.4 ± 0.4 | 2.5 ± 0.0 | 0.45 ± 0.08 | 0/10 | 23.3 ± 0.2 | 93 | 0/10 |
| Penalty instead of Deb's rules | 23.7 ± 0.5 | 2.4 ± 0.0 | 0.38 ± 0.09 | 0/10 | 23.0 ± 0.4 | 130 | 2/10 |
| No foresight | 23.7 ± 0.5 | 2.4 ± 0.0 | 0.44 ± 0.14 | 0/10 | 21.5 ± 0.6 | 396 | 2/10 |
| Gaussian mutation | 24.6 ± 0.2 | 2.5 ± 0.0 | 0.48 ± 0.09 | 0/10 | 23.5 ± 0.2 | 98 | 0/10 |
| PSO + our foresight | 24.0 ± 0.4 | 2.4 ± 0.0 | 0.49 ± 0.11 | 0/10 | 23.0 ± 0.3 | 154 | 1/10 |
| CMA-ES | 23.8 ± 0.8 | 2.4 ± 0.1 | 0.59 ± 0.19 | 1/10 | 21.9 ± 0.8 | 354 | 3/10 |
| NSGA-II | 19.9 ± 1.8 | 2.0 ± 0.2 | 0.39 ± 0.22 | 0/10 | 16.7 ± 3.7 | 1240 | 10/10 |
| One factor for all thresholds | 20.0 ± 0.0 | 2.0 ± 0.0 | 0.52 ± 0.00 | 0/10 | 20.0 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 23.2 / 23.9 / 24.7 | 10/10 | 3/10 | 0.69 | 74 |
| DE | 17.3 / 20.4 / 23.2 | 10/10 | 2/10 | 0.79 | 30 |
| PSO | 21.0 / 22.6 / 24.4 | 10/10 | 2/10 | 0.68 | 30 |
| BO | 21.7 / 22.9 / 23.9 | 10/10 | 0/10 | 0.88 | 37 |
| SG threshold | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.02 | 173 |
| Thresholds only | 23.0 / 23.3 / 23.5 | 10/10 | 0/10 | 0.60 | 73 |
| Threshold and leak not paired | 23.4 / 23.8 / 24.6 | 10/10 | 4/10 | 0.59 | 71 |
| Penalty instead of Deb's rules | 23.3 / 23.6 / 23.8 | 10/10 | 0/10 | 0.46 | 101 |
| No foresight | 19.7 / 21.5 / 23.8 | 10/10 | 0/10 | 0.66 | 28 |
| Gaussian mutation | 23.4 / 24.0 / 24.7 | 10/10 | 3/10 | 0.62 | 94 |
| PSO + our foresight | 22.8 / 23.7 / 24.1 | 10/10 | 0/10 | 0.67 | 71 |
| CMA-ES | 19.6 / 21.8 / 24.0 | 10/10 | 1/10 | 1.10 | 29 |
| NSGA-II | 14.2 / 16.6 / 20.1 | 10/10 | 0/10 | 0.89 | 29 |
| One factor for all thresholds | 20.2 / 20.2 / 20.2 | 10/10 | 0/10 | 0.52 | 1 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 1 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 75.31 | 0.30 | 74.91 | 0.70 | reference | reference |
| DE | 76.82 | 1.66 | 74.93 | 2.72 | +2.01 | 0.0830 |
| PSO | 75.55 | 0.36 | 74.96 | 1.03 | +0.33 | 0.0831 |
| BO | 76.09 | 0.31 | 75.53 | 1.75 | +1.04 | 0.0237 |
| SG threshold | 99.99 | 0.02 | 99.93 | 33.71 | +32.78 | 0.0237 |
| Thresholds only | 76.55 | 0.08 | 76.40 | 2.36 | +1.64 | 0.0296 |
| Threshold and leak not paired | 75.43 | 0.40 | 74.97 | 0.86 | +0.16 | 1.0000 |
| Penalty instead of Deb's rules | 76.16 | 0.47 | 75.17 | 1.84 | +1.12 | 0.0433 |
| No foresight | 76.20 | 0.48 | 75.48 | 1.89 | +1.18 | 0.0296 |
| Gaussian mutation | 75.26 | 0.20 | 74.88 | 0.64 | -0.07 | 1.0000 |
| PSO + our foresight | 75.85 | 0.40 | 75.40 | 1.43 | +0.72 | 0.0108 |
| CMA-ES | 76.02 | 0.83 | 74.78 | 1.65 | +0.94 | 0.0249 |
| NSGA-II | 79.93 | 1.85 | 77.55 | 6.89 | +6.14 | 0.0237 |
| One factor for all thresholds | 79.85 | 0.00 | 79.85 | 6.77 | +6.03 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 33.72 | +32.79 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 8/0/2, p=0.083, r=0.75 | 8/0/2, p=0.083, r=0.75 | 5/0/5, p=1.000, r=0.09 |
| PSO | 9/0/1, p=0.024, r=0.96 | 7/0/3, p=0.083, r=0.64 | 7/0/3, p=0.083, r=0.64 | 5/0/5, p=1.000, r=0.05 |
| BO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 4/0/6, p=1.000, r=0.09 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 6/1/3, p=0.885, r=0.16 |
| Threshold and leak not paired | 5/0/5, p=0.919, r=0.05 | 6/0/4, p=1.000, r=0.13 | 6/0/4, p=1.000, r=0.16 | 4/0/6, p=0.885, r=0.45 |
| Penalty instead of Deb's rules | 7/0/3, p=0.309, r=0.60 | 8/0/2, p=0.043, r=0.89 | 8/0/2, p=0.043, r=0.89 | 0/0/10, p=0.030, r=1.00 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 9/0/1, p=0.032, r=0.96 | 4/1/5, p=0.885, r=0.47 |
| Gaussian mutation | 4/0/6, p=0.718, r=0.35 | 5/0/5, p=1.000, r=0.16 | 4/0/6, p=1.000, r=0.20 | 4/0/6, p=0.885, r=0.35 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 9/0/1, p=0.041, r=0.75 | 9/0/1, p=0.011, r=0.93 | 9/0/1, p=0.008, r=0.96 | 3/0/7, p=0.386, r=0.33 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 8/0/2, p=0.025, r=0.82 | 8/0/2, p=0.032, r=0.78 | 7/1/2, p=0.472, r=0.47 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.379, r=0.56 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 6/1/3, p=0.906, r=0.07 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## N-MNIST: Network 3

Frozen network 3 (training seed 2202): 96.4 % correct on the calibration clips, 94.9 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 21.7 ± 0.8 | 2.2 ± 0.1 | 0.26 ± 0.08 | 0/10 | 21.0 ± 0.7 | 90 | 0/10 |
| DE | 18.5 ± 1.3 | 1.8 ± 0.1 | 0.19 ± 0.23 | 0/10 | 16.4 ± 1.0 | 1240 | 8/10 |
| PSO | 21.2 ± 1.4 | 2.1 ± 0.1 | 0.32 ± 0.08 | 0/10 | 19.1 ± 1.4 | 342 | 0/10 |
| BO | 21.0 ± 0.5 | 2.1 ± 0.1 | 0.20 ± 0.09 | 0/10 | 19.2 ± 0.9 | 356 | 3/10 |
| SG threshold | 2.4 ± 0.1 | 0.2 ± 0.0 | -0.31 ± 0.03 | 0/10 | 2.1 ± 0.1 | 1240 | 10/10 |
| Thresholds only | 20.3 ± 0.4 | 2.0 ± 0.0 | 0.27 ± 0.09 | 0/10 | 19.7 ± 0.4 | 916 | 5/10 |
| Threshold and leak not paired | 21.9 ± 0.6 | 2.2 ± 0.1 | 0.24 ± 0.09 | 0/10 | 20.9 ± 0.7 | 120 | 0/10 |
| Penalty instead of Deb's rules | 20.9 ± 0.8 | 2.1 ± 0.1 | 0.27 ± 0.11 | 0/10 | 20.3 ± 0.7 | 168 | 4/10 |
| No foresight | 21.3 ± 0.9 | 2.1 ± 0.1 | 0.27 ± 0.06 | 0/10 | 19.3 ± 0.9 | 348 | 3/10 |
| Gaussian mutation | 22.2 ± 0.4 | 2.2 ± 0.0 | 0.28 ± 0.07 | 0/10 | 21.2 ± 0.4 | 110 | 0/10 |
| PSO + our foresight | 20.9 ± 0.9 | 2.1 ± 0.1 | 0.25 ± 0.10 | 0/10 | 20.2 ± 0.7 | 150 | 3/10 |
| CMA-ES | 21.6 ± 1.5 | 2.2 ± 0.2 | 0.28 ± 0.15 | 0/10 | 19.4 ± 0.8 | 303 | 3/10 |
| NSGA-II | 16.8 ± 1.4 | 1.7 ± 0.1 | 0.16 ± 0.24 | 0/10 | 13.2 ± 2.8 | 1240 | 9/10 |
| One factor for all thresholds | 15.4 ± 0.0 | 1.5 ± 0.0 | 0.24 ± 0.00 | 0/10 | 15.4 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 20.9 / 21.6 / 22.0 | 10/10 | 0/10 | 0.39 | 78 |
| DE | 15.2 / 17.1 / 18.8 | 10/10 | 0/10 | 0.77 | 30 |
| PSO | 17.5 / 19.8 / 21.5 | 10/10 | 0/10 | 0.41 | 29 |
| BO | 17.9 / 19.0 / 21.3 | 10/10 | 0/10 | 0.39 | 37 |
| SG threshold | 1.7 / 2.4 / 2.5 | 10/10 | 0/10 | -0.27 | 172 |
| Thresholds only | 19.7 / 20.2 / 20.6 | 10/10 | 0/10 | 0.37 | 76 |
| Threshold and leak not paired | 20.6 / 21.3 / 22.2 | 10/10 | 0/10 | 0.35 | 74 |
| Penalty instead of Deb's rules | 20.4 / 20.9 / 21.2 | 10/10 | 0/10 | 0.45 | 103 |
| No foresight | 17.8 / 19.2 / 21.6 | 10/10 | 0/10 | 0.34 | 27 |
| Gaussian mutation | 20.9 / 21.6 / 22.5 | 10/10 | 0/10 | 0.38 | 94 |
| PSO + our foresight | 19.6 / 20.9 / 21.2 | 10/10 | 0/10 | 0.37 | 68 |
| CMA-ES | 17.2 / 19.7 / 21.8 | 10/10 | 0/10 | 0.52 | 30 |
| NSGA-II | 8.7 / 12.9 / 17.0 | 10/10 | 0/10 | 0.59 | 30 |
| One factor for all thresholds | 15.6 / 15.6 / 15.6 | 10/10 | 0/10 | 0.24 | 2 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 1 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 77.95 | 0.77 | 77.13 | 2.01 | reference | reference |
| DE | 81.20 | 1.28 | 78.57 | 6.26 | +4.17 | 0.0237 |
| PSO | 78.49 | 1.44 | 76.86 | 2.72 | +0.69 | 0.1536 |
| BO | 78.73 | 0.56 | 77.88 | 3.03 | +1.00 | 0.0237 |
| SG threshold | 97.54 | 0.07 | 97.41 | 27.65 | +25.13 | 0.0237 |
| Thresholds only | 79.43 | 0.44 | 78.95 | 3.94 | +1.89 | 0.0296 |
| Threshold and leak not paired | 77.83 | 0.57 | 77.17 | 1.85 | -0.16 | 0.7866 |
| Penalty instead of Deb's rules | 78.77 | 0.82 | 77.51 | 3.08 | +1.04 | 0.2111 |
| No foresight | 78.44 | 0.92 | 77.16 | 2.65 | +0.63 | 0.7866 |
| Gaussian mutation | 77.51 | 0.37 | 77.01 | 1.44 | -0.57 | 0.7866 |
| PSO + our foresight | 78.78 | 0.94 | 77.85 | 3.09 | +1.06 | 0.1263 |
| CMA-ES | 78.16 | 1.54 | 76.41 | 2.28 | +0.26 | 1.0000 |
| NSGA-II | 82.99 | 1.39 | 81.59 | 8.60 | +6.46 | 0.0237 |
| One factor for all thresholds | 84.44 | 0.00 | 84.44 | 10.51 | +8.33 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 30.87 | +28.28 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.461, r=0.53 |
| PSO | 10/0/0, p=0.024, r=1.00 | 6/0/4, p=0.154, r=0.53 | 6/0/4, p=0.126, r=0.56 | 6/0/4, p=0.461, r=0.49 |
| BO | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.93 | 8/0/2, p=0.029, r=0.89 | 3/1/6, p=0.461, r=0.49 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 9/1/0, p=0.037, r=1.00 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 5/0/5, p=1.000, r=0.15 |
| Threshold and leak not paired | 7/0/3, p=0.370, r=0.36 | 5/0/5, p=0.787, r=0.20 | 4/0/6, p=0.787, r=0.20 | 4/1/5, p=1.000, r=0.04 |
| Penalty instead of Deb's rules | 6/1/3, p=0.174, r=0.73 | 7/0/3, p=0.211, r=0.71 | 7/0/3, p=0.211, r=0.71 | 5/0/5, p=1.000, r=0.02 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 7/0/3, p=0.787, r=0.42 | 7/0/3, p=0.787, r=0.38 | 7/0/3, p=1.000, r=0.15 |
| Gaussian mutation | 6/0/4, p=0.370, r=0.49 | 5/0/5, p=0.787, r=0.42 | 5/0/5, p=0.787, r=0.42 | 5/1/4, p=1.000, r=0.29 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 9/0/1, p=0.014, r=0.89 | 7/0/3, p=0.126, r=0.56 | 7/0/3, p=0.126, r=0.56 | 6/1/3, p=0.906, r=0.07 |
| *Standard methods added later* | | | | |
| CMA-ES | 9/0/1, p=0.024, r=0.96 | 3/0/7, p=1.000, r=0.02 | 3/0/7, p=1.000, r=0.02 | 5/0/5, p=0.838, r=0.09 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 3/0/7, p=0.663, r=0.45 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 5/0/5, p=0.829, r=0.31 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## All networks: energy saved % / points of accuracy lost / median tries to goal

| Method | Network 1 | Network 2 | Network 3 | All searches |
|---|---:|---:|---:|---:|
| AFDC | 10.9 / 0.25 / 68 | 24.5 / 0.53 / 103 | 21.7 / 0.26 / 90 | 19.0 / 0.35 / 91 |
| DE | 9.5 / 0.17 / 1240 | 23.0 / 0.54 / 1240 | 18.5 / 0.19 / 1240 | 17.0 / 0.30 / 1240 |
| PSO | 10.8 / 0.29 / 229 | 24.3 / 0.52 / 312 | 21.2 / 0.32 / 342 | 18.7 / 0.38 / 306 |
| BO | 10.2 / 0.17 / 336 | 23.8 / 0.52 / 291 | 21.0 / 0.20 / 356 | 18.3 / 0.30 / 320 |
| SG threshold | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 | 2.4 / -0.31 / 1240 | 0.8 / -0.10 / 1240 |
| Thresholds only | 10.0 / 0.16 / 84 | 23.3 / 0.55 / 824 | 20.3 / 0.27 / 916 | 17.9 / 0.32 / 500 |
| Threshold and leak not paired | 11.0 / 0.24 / 63 | 24.4 / 0.45 / 93 | 21.9 / 0.24 / 120 | 19.1 / 0.31 / 90 |
| Penalty instead of Deb's rules | 10.6 / 0.26 / 72 | 23.7 / 0.38 / 130 | 20.9 / 0.27 / 168 | 18.4 / 0.31 / 105 |
| No foresight | 10.8 / 0.23 / 228 | 23.7 / 0.44 / 396 | 21.3 / 0.27 / 348 | 18.6 / 0.31 / 340 |
| Gaussian mutation | 11.2 / 0.29 / 60 | 24.6 / 0.48 / 98 | 22.2 / 0.28 / 110 | 19.3 / 0.35 / 88 |
| PSO + our foresight | 10.6 / 0.24 / 70 | 24.0 / 0.49 / 154 | 20.9 / 0.25 / 150 | 18.5 / 0.33 / 128 |
| CMA-ES | 10.5 / 0.18 / 310 | 23.8 / 0.59 / 354 | 21.6 / 0.28 / 303 | 18.6 / 0.35 / 312 |
| NSGA-II | 7.8 / 0.07 / 1240 | 19.9 / 0.39 / 1240 | 16.8 / 0.16 / 1240 | 14.8 / 0.21 / 1240 |
| One factor for all thresholds | 7.7 / 0.07 / 1240 | 20.0 / 0.52 / 1240 | 15.4 / 0.24 / 1240 | 14.4 / 0.28 / 1240 |
| Threshold balancing | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 |

## N-MNIST: other limits (network 1, searches 0 to 9)

| Limits | Method | Energy saved % | Accuracy lost (points) | Runs over the accuracy limit | Saving on calibration clips % | Tries to goal (median) | Energy budget met |
|---|---|---:|---:|---:|---:|---:|---:|
| Usual limits | AFDC | 10.9 ± 0.4 | 0.25 ± 0.10 | 0/10 | 11.0 ± 0.4 | 68 | 0/10 |
| Usual limits | DE | 9.5 ± 0.4 | 0.17 ± 0.08 | 0/10 | 9.6 ± 0.4 | 1240 | 0/10 |
| Usual limits | PSO | 10.8 ± 0.5 | 0.29 ± 0.10 | 0/10 | 10.9 ± 0.5 | 229 | 0/10 |
| Usual limits | BO | 10.2 ± 0.3 | 0.17 ± 0.12 | 0/10 | 10.4 ± 0.3 | 336 | 0/10 |
| Accuracy limit 0.5 points | AFDC | 7.8 ± 0.4 | -0.09 ± 0.11 | 0/10 | 7.9 ± 0.4 | 92 | 0/10 |
| Accuracy limit 0.5 points | DE | 5.6 ± 1.1 | -0.01 ± 0.11 | 0/10 | 5.7 ± 1.1 | 1240 | 0/10 |
| Accuracy limit 0.5 points | PSO | 7.8 ± 0.9 | -0.06 ± 0.04 | 0/10 | 7.9 ± 0.9 | 334 | 0/10 |
| Accuracy limit 0.5 points | BO | 6.6 ± 1.2 | 0.05 ± 0.11 | 0/10 | 6.7 ± 1.3 | 921 | 0/10 |
| Accuracy limit 2 points | AFDC | 15.1 ± 0.2 | 0.74 ± 0.08 | 0/10 | 15.2 ± 0.2 | 28 | 0/10 |
| Accuracy limit 2 points | DE | 14.6 ± 0.2 | 0.72 ± 0.13 | 0/10 | 14.8 ± 0.2 | 266 | 0/10 |
| Accuracy limit 2 points | PSO | 14.6 ± 0.2 | 0.73 ± 0.12 | 0/10 | 14.8 ± 0.2 | 244 | 0/10 |
| Accuracy limit 2 points | BO | 14.5 ± 0.5 | 0.80 ± 0.10 | 0/10 | 14.6 ± 0.5 | 147 | 0/10 |
| Energy budget 0.6 | AFDC | 10.9 ± 0.4 | 0.25 ± 0.10 | 0/10 | 11.0 ± 0.4 | 68 | 0/10 |
| Energy budget 0.6 | DE | 8.8 ± 2.0 | 0.21 ± 0.11 | 0/10 | 8.9 ± 2.0 | 1240 | 0/10 |
| Energy budget 0.6 | PSO | 10.8 ± 0.5 | 0.25 ± 0.13 | 0/10 | 10.9 ± 0.5 | 222 | 0/10 |
| Energy budget 0.6 | BO | 10.0 ± 0.4 | 0.23 ± 0.11 | 0/10 | 10.1 ± 0.4 | 257 | 0/10 |
| Energy budget 0.9 | AFDC | 10.9 ± 0.4 | 0.25 ± 0.10 | 0/10 | 11.0 ± 0.4 | 36 | 10/10 |
| Energy budget 0.9 | DE | 10.5 ± 0.2 | 0.18 ± 0.11 | 0/10 | 10.6 ± 0.2 | 228 | 10/10 |
| Energy budget 0.9 | PSO | 10.3 ± 0.4 | 0.28 ± 0.11 | 0/10 | 10.5 ± 0.4 | 187 | 9/10 |
| Energy budget 0.9 | BO | 9.9 ± 1.0 | 0.30 ± 0.17 | 0/10 | 10.1 ± 1.0 | 170 | 7/10 |
| No firing-rate check | AFDC | 11.1 ± 0.4 | 0.27 ± 0.10 | 0/10 | 11.3 ± 0.4 | 75 | 0/10 |

Usual limits: accuracy limit 1 point, energy budget 0.75 of the start. The goal is set by PSO, under the same limits where it ran.
AFDC does not use the energy budget, so its rows for other budgets are its searches under the usual limits.
Without the firing-rate check, 0 of 10 returned answers have a layer outside 2-35 %.

# SHD

## SHD: Network 1

Frozen network 1 (training seed 1200): 76.2 % correct on the calibration clips, 77.4 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 20.0 ± 0.2 | 11.6 ± 0.1 | 1.79 ± 0.82 | 8/10 | 19.3 ± 0.2 | 41 | 0/10 |
| DE | 18.4 ± 0.8 | 10.7 ± 0.4 | 0.68 ± 1.16 | 5/10 | 13.8 ± 1.4 | 496 | 2/10 |
| PSO | 18.8 ± 0.8 | 10.9 ± 0.5 | 0.42 ± 0.72 | 3/10 | 15.7 ± 1.0 | 344 | 0/10 |
| BO | 17.8 ± 0.4 | 10.3 ± 0.2 | 0.05 ± 0.67 | 1/10 | 16.3 ± 0.3 | 854 | 5/10 |
| SG threshold | 9.7 ± 0.0 | 5.7 ± 0.0 | -1.01 ± 0.13 | 0/10 | 7.0 ± 0.0 | 1240 | 10/10 |
| Thresholds only | 19.0 ± 0.2 | 11.1 ± 0.1 | 1.83 ± 0.44 | 9/10 | 18.5 ± 0.1 | 50 | 1/10 |
| Threshold and leak not paired | 20.0 ± 0.2 | 11.7 ± 0.1 | 1.30 ± 0.43 | 8/10 | 19.3 ± 0.2 | 46 | 0/10 |
| Penalty instead of Deb's rules | 20.1 ± 0.2 | 11.7 ± 0.1 | 1.71 ± 0.46 | 10/10 | 19.4 ± 0.2 | 41 | 0/10 |
| No foresight | 18.7 ± 0.6 | 10.9 ± 0.4 | 1.06 ± 1.12 | 6/10 | 16.3 ± 0.7 | 341 | 2/10 |
| Gaussian mutation | 19.5 ± 0.1 | 11.4 ± 0.1 | 1.32 ± 0.59 | 7/10 | 18.9 ± 0.2 | 42 | 0/10 |
| PSO + our foresight | 20.0 ± 0.2 | 11.7 ± 0.1 | 1.51 ± 0.42 | 9/10 | 19.0 ± 0.3 | 80 | 0/10 |
| CMA-ES | 18.8 ± 0.9 | 11.0 ± 0.5 | 1.22 ± 0.82 | 6/10 | 14.5 ± 1.1 | 367 | 1/10 |
| NSGA-II | 13.6 ± 2.5 | 7.9 ± 1.5 | -0.97 ± 1.85 | 2/10 | 9.1 ± 3.0 | 1240 | 9/10 |
| One factor for all thresholds | 12.5 ± 0.0 | 7.3 ± 0.0 | -2.17 ± 0.00 | 0/10 | 12.5 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 9.1 ± 0.0 | 5.3 ± 0.0 | -2.28 ± 0.00 | 0/10 | 9.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 19.6 / 19.9 / 20.2 | 10/10 | 9/10 | 3.10 | 111 |
| DE | 7.8 / 13.2 / 18.5 | 10/10 | 0/10 | 2.01 | 87 |
| PSO | 13.6 / 16.7 / 18.8 | 10/10 | 1/10 | 1.36 | 77 |
| BO | 15.5 / 16.5 / 17.8 | 10/10 | 0/10 | 1.41 | 95 |
| SG threshold | 3.8 / 6.3 / 9.8 | 10/10 | 0/10 | -0.82 | 149 |
| Thresholds only | 18.5 / 18.8 / 19.1 | 10/10 | 0/10 | 2.66 | 116 |
| Threshold and leak not paired | 19.4 / 19.9 / 20.2 | 10/10 | 10/10 | 1.90 | 115 |
| Penalty instead of Deb's rules | 19.7 / 20.1 / 20.3 | 10/10 | 10/10 | 2.61 | 118 |
| No foresight | 13.9 / 16.0 / 18.8 | 10/10 | 0/10 | 2.88 | 81 |
| Gaussian mutation | 19.3 / 19.4 / 19.7 | 10/10 | 1/10 | 2.50 | 125 |
| PSO + our foresight | 18.4 / 19.7 / 20.2 | 10/10 | 10/10 | 2.28 | 111 |
| CMA-ES | 8.7 / 14.4 / 18.9 | 10/10 | 1/10 | 2.12 | 83 |
| NSGA-II | 4.7 / 8.5 / 13.6 | 10/10 | 0/10 | 2.17 | 83 |
| One factor for all thresholds | 12.7 / 12.7 / 12.7 | 10/10 | 0/10 | -2.17 | 4 |
| Threshold balancing | 9.3 / 9.3 / 9.3 | 10/10 | 0/10 | -2.28 | 5 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 79.83 | 0.19 | 79.57 | 0.53 | reference | reference |
| DE | 81.50 | 0.75 | 80.37 | 2.64 | +2.10 | 0.0237 |
| PSO | 81.16 | 0.83 | 79.93 | 2.20 | +1.67 | 0.0237 |
| BO | 82.22 | 0.44 | 81.74 | 3.54 | +3.00 | 0.0237 |
| SG threshold | 90.16 | 0.04 | 90.09 | 13.54 | +12.94 | 0.0237 |
| Thresholds only | 80.87 | 0.16 | 80.70 | 1.84 | +1.30 | 0.0296 |
| Threshold and leak not paired | 79.77 | 0.14 | 79.47 | 0.45 | -0.07 | 0.8385 |
| Penalty instead of Deb's rules | 79.70 | 0.17 | 79.41 | 0.36 | -0.16 | 0.2526 |
| No foresight | 81.19 | 0.55 | 80.22 | 2.25 | +1.71 | 0.0296 |
| Gaussian mutation | 80.32 | 0.10 | 80.09 | 1.15 | +0.62 | 0.0296 |
| PSO + our foresight | 79.80 | 0.21 | 79.52 | 0.49 | -0.04 | 1.0000 |
| CMA-ES | 81.15 | 0.93 | 80.09 | 2.19 | +1.65 | 0.0237 |
| NSGA-II | 86.37 | 2.53 | 81.54 | 8.77 | +8.19 | 0.0237 |
| One factor for all thresholds | 87.34 | 0.00 | 87.34 | 9.99 | +9.41 | 0.0237 |
| Threshold balancing | 90.75 | 0.00 | 90.75 | 14.28 | +13.68 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/1/7, p=0.044, r=0.78 |
| PSO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 1/0/9, p=0.032, r=0.93 |
| BO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.032, r=0.89 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 8/0/2, p=0.211, r=0.71 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 5/0/5, p=1.000, r=0.09 |
| Threshold and leak not paired | 5/1/4, p=1.000, r=0.29 | 6/0/4, p=0.838, r=0.09 | 6/0/4, p=0.919, r=0.05 | 3/0/7, p=0.767, r=0.53 |
| Penalty instead of Deb's rules | 3/5/2, p=1.000, r=0.13 | 2/0/8, p=0.253, r=0.56 | 3/0/7, p=0.307, r=0.53 | 4/0/6, p=1.000, r=0.13 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 4/0/6, p=0.767, r=0.53 |
| Gaussian mutation | 6/0/4, p=1.000, r=0.09 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 3/0/7, p=0.767, r=0.49 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 9/0/1, p=0.008, r=0.96 | 5/0/5, p=1.000, r=0.02 | 5/0/5, p=0.919, r=0.05 | 3/0/7, p=0.308, r=0.38 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 5/0/5, p=0.308, r=0.38 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.033, r=0.87 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |

## SHD: Network 2

Frozen network 2 (training seed 1201): 78.1 % correct on the calibration clips, 79.1 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 15.3 ± 0.4 | 9.0 ± 0.2 | -0.11 ± 0.86 | 1/10 | 14.4 ± 0.5 | 74 | 0/10 |
| DE | 12.6 ± 3.7 | 7.4 ± 2.1 | -0.40 ± 1.02 | 1/10 | 8.8 ± 2.7 | 516 | 3/10 |
| PSO | 14.5 ± 0.7 | 8.5 ± 0.4 | -0.10 ± 0.87 | 1/10 | 11.3 ± 0.5 | 285 | 0/10 |
| BO | 13.9 ± 0.5 | 8.1 ± 0.3 | -0.96 ± 1.00 | 0/10 | 12.1 ± 0.5 | 836 | 5/10 |
| SG threshold | 9.1 ± 0.1 | 5.3 ± 0.0 | 0.90 ± 0.19 | 2/10 | 6.9 ± 0.0 | 1240 | 10/10 |
| Thresholds only | 13.7 ± 0.2 | 8.0 ± 0.1 | 0.13 ± 0.60 | 0/10 | 13.2 ± 0.2 | 290 | 4/10 |
| Threshold and leak not paired | 15.5 ± 0.5 | 9.1 ± 0.3 | 0.15 ± 0.40 | 0/10 | 14.6 ± 0.5 | 52 | 0/10 |
| Penalty instead of Deb's rules | 15.1 ± 0.8 | 8.8 ± 0.5 | 0.01 ± 1.06 | 2/10 | 14.2 ± 0.9 | 61 | 2/10 |
| No foresight | 14.4 ± 1.0 | 8.4 ± 0.6 | -0.48 ± 1.33 | 1/10 | 12.0 ± 1.0 | 340 | 1/10 |
| Gaussian mutation | 15.0 ± 0.5 | 8.8 ± 0.3 | -0.40 ± 0.76 | 0/10 | 14.0 ± 0.4 | 67 | 0/10 |
| PSO + our foresight | 15.5 ± 0.4 | 9.1 ± 0.3 | -0.11 ± 0.55 | 0/10 | 14.2 ± 0.4 | 125 | 0/10 |
| CMA-ES | 13.8 ± 1.3 | 8.1 ± 0.8 | -0.36 ± 1.16 | 0/10 | 10.2 ± 1.2 | 548 | 3/10 |
| NSGA-II | 9.0 ± 2.6 | 5.2 ± 1.5 | 0.39 ± 1.77 | 3/10 | 6.3 ± 2.1 | 1240 | 10/10 |
| One factor for all thresholds | 9.7 ± 0.0 | 5.7 ± 0.0 | -2.61 ± 0.00 | 0/10 | 9.7 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 5.9 ± 0.0 | 3.5 ± 0.0 | -1.41 ± 0.00 | 0/10 | 5.8 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 14.3 / 14.9 / 15.3 | 10/10 | 0/10 | 1.30 | 111 |
| DE | 2.7 / 8.3 / 12.5 | 10/10 | 0/10 | 1.47 | 86 |
| PSO | 7.5 / 11.3 / 14.5 | 10/10 | 0/10 | 1.30 | 77 |
| BO | 11.4 / 12.8 / 13.7 | 10/10 | 0/10 | 0.65 | 95 |
| SG threshold | 3.9 / 6.5 / 9.2 | 10/10 | 0/10 | 1.14 | 149 |
| Thresholds only | 13.3 / 13.6 / 13.8 | 10/10 | 0/10 | 0.92 | 117 |
| Threshold and leak not paired | 14.8 / 15.2 / 15.5 | 10/10 | 0/10 | 0.71 | 115 |
| Penalty instead of Deb's rules | 14.3 / 14.8 / 15.1 | 10/10 | 0/10 | 2.01 | 120 |
| No foresight | 9.4 / 11.6 / 14.4 | 10/10 | 0/10 | 1.58 | 81 |
| Gaussian mutation | 13.8 / 14.5 / 14.9 | 10/10 | 0/10 | 0.27 | 124 |
| PSO + our foresight | 13.3 / 14.9 / 15.5 | 10/10 | 0/10 | 0.49 | 115 |
| CMA-ES | 6.2 / 9.8 / 13.8 | 10/10 | 0/10 | 0.87 | 83 |
| NSGA-II | 3.3 / 5.7 / 9.0 | 10/10 | 0/10 | 3.15 | 83 |
| One factor for all thresholds | 9.8 / 9.8 / 9.8 | 10/10 | 0/10 | -2.61 | 4 |
| Threshold balancing | 6.0 / 6.0 / 6.0 | 10/10 | 0/10 | -1.41 | 5 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 84.66 | 0.36 | 84.20 | 0.85 | reference | reference |
| DE | 87.46 | 3.73 | 84.92 | 4.18 | +3.30 | 0.0237 |
| PSO | 85.52 | 0.66 | 84.94 | 1.87 | +1.01 | 0.0237 |
| BO | 86.25 | 0.45 | 85.54 | 2.75 | +1.88 | 0.0237 |
| SG threshold | 90.81 | 0.05 | 90.72 | 8.17 | +7.26 | 0.0237 |
| Thresholds only | 86.17 | 0.17 | 85.92 | 2.65 | +1.79 | 0.0296 |
| Threshold and leak not paired | 84.50 | 0.44 | 84.06 | 0.66 | -0.19 | 0.3072 |
| Penalty instead of Deb's rules | 84.92 | 0.77 | 84.19 | 1.15 | +0.30 | 0.4755 |
| No foresight | 85.63 | 0.95 | 84.77 | 2.01 | +1.14 | 0.0322 |
| Gaussian mutation | 85.06 | 0.50 | 84.11 | 1.33 | +0.47 | 0.1245 |
| PSO + our foresight | 84.52 | 0.40 | 83.95 | 0.68 | -0.17 | 0.3081 |
| CMA-ES | 86.20 | 1.22 | 85.16 | 2.68 | +1.82 | 0.0237 |
| NSGA-II | 90.97 | 2.64 | 87.60 | 8.37 | +7.45 | 0.0237 |
| One factor for all thresholds | 90.25 | 0.00 | 90.25 | 7.51 | +6.60 | 0.0237 |
| Threshold balancing | 93.99 | 0.00 | 93.99 | 11.96 | +11.01 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.96 | 9/0/1, p=0.024, r=0.93 | 3/0/7, p=1.000, r=0.20 |
| PSO | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.85 | 9/0/1, p=0.025, r=0.82 | 4/0/6, p=1.000, r=0.07 |
| BO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.249, r=0.64 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.043, r=0.93 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 7/0/3, p=0.266, r=0.67 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 6/0/4, p=1.000, r=0.25 |
| Threshold and leak not paired | 5/0/5, p=0.663, r=0.45 | 2/0/8, p=0.307, r=0.53 | 2/0/8, p=0.206, r=0.60 | 7/0/3, p=1.000, r=0.40 |
| Penalty instead of Deb's rules | 3/3/4, p=0.933, r=0.07 | 5/0/5, p=0.476, r=0.27 | 5/0/5, p=0.541, r=0.24 | 5/0/5, p=1.000, r=0.13 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 9/0/1, p=0.032, r=0.96 | 9/0/1, p=0.032, r=0.96 | 4/1/5, p=1.000, r=0.22 |
| Gaussian mutation | 4/0/6, p=0.772, r=0.33 | 9/0/1, p=0.124, r=0.75 | 8/0/2, p=0.158, r=0.71 | 4/0/6, p=1.000, r=0.38 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 7/0/3, p=0.415, r=0.31 | 4/0/6, p=0.308, r=0.38 | 4/0/6, p=0.262, r=0.42 | 5/1/4, p=1.000, r=0.00 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 4/0/6, p=1.000, r=0.13 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 7/0/3, p=1.000, r=0.24 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 1/0/9, p=0.024, r=0.96 |

## SHD: Network 3

Frozen network 3 (training seed 1202): 76.4 % correct on the calibration clips, 80.9 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 17.8 ± 0.4 | 10.4 ± 0.2 | 0.07 ± 1.20 | 1/10 | 17.2 ± 0.4 | 46 | 0/10 |
| DE | 17.2 ± 0.4 | 10.0 ± 0.3 | -0.30 ± 1.00 | 2/10 | 13.1 ± 0.8 | 380 | 2/10 |
| PSO | 17.5 ± 0.5 | 10.2 ± 0.3 | -0.07 ± 0.99 | 1/10 | 14.3 ± 0.7 | 302 | 0/10 |
| BO | 16.7 ± 0.5 | 9.8 ± 0.3 | -0.20 ± 0.96 | 0/10 | 15.3 ± 0.7 | 867 | 5/10 |
| SG threshold | 10.4 ± 0.0 | 6.1 ± 0.0 | -0.05 ± 0.18 | 0/10 | 7.7 ± 0.0 | 1240 | 10/10 |
| Thresholds only | 17.3 ± 0.1 | 10.1 ± 0.1 | 0.76 ± 0.73 | 5/10 | 16.9 ± 0.1 | 62 | 0/10 |
| Threshold and leak not paired | 17.8 ± 0.4 | 10.4 ± 0.2 | 0.28 ± 0.87 | 2/10 | 17.2 ± 0.3 | 50 | 0/10 |
| Penalty instead of Deb's rules | 18.0 ± 0.3 | 10.5 ± 0.2 | -0.08 ± 0.53 | 0/10 | 17.3 ± 0.3 | 47 | 0/10 |
| No foresight | 17.3 ± 0.5 | 10.1 ± 0.3 | 0.37 ± 0.80 | 2/10 | 15.2 ± 0.8 | 322 | 1/10 |
| Gaussian mutation | 17.8 ± 0.2 | 10.4 ± 0.1 | 0.54 ± 0.98 | 3/10 | 17.1 ± 0.3 | 50 | 0/10 |
| PSO + our foresight | 17.8 ± 0.3 | 10.4 ± 0.2 | 0.04 ± 0.57 | 0/10 | 17.0 ± 0.3 | 80 | 0/10 |
| CMA-ES | 16.8 ± 1.1 | 9.8 ± 0.7 | 0.75 ± 1.17 | 3/10 | 13.5 ± 1.7 | 474 | 4/10 |
| NSGA-II | 14.6 ± 1.3 | 8.5 ± 0.8 | 0.22 ± 1.85 | 3/10 | 10.5 ± 1.5 | 1240 | 9/10 |
| One factor for all thresholds | 14.2 ± 0.0 | 8.3 ± 0.0 | -1.25 ± 0.00 | 0/10 | 14.3 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 11.4 ± 0.0 | 6.7 ± 0.0 | -2.34 ± 0.00 | 0/10 | 11.3 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 17.5 / 17.7 / 17.9 | 10/10 | 0/10 | 2.77 | 112 |
| DE | 8.3 / 13.2 / 17.3 | 10/10 | 0/10 | 1.30 | 86 |
| PSO | 10.5 / 15.2 / 17.6 | 10/10 | 0/10 | 1.68 | 77 |
| BO | 14.1 / 15.5 / 16.8 | 10/10 | 0/10 | 0.98 | 95 |
| SG threshold | 4.0 / 6.9 / 10.6 | 10/10 | 0/10 | 0.22 | 148 |
| Thresholds only | 16.9 / 17.3 / 17.5 | 10/10 | 0/10 | 1.68 | 117 |
| Threshold and leak not paired | 17.4 / 17.7 / 17.9 | 10/10 | 0/10 | 1.68 | 116 |
| Penalty instead of Deb's rules | 17.5 / 17.8 / 18.1 | 10/10 | 0/10 | 0.76 | 120 |
| No foresight | 12.8 / 15.3 / 17.5 | 10/10 | 0/10 | 1.90 | 81 |
| Gaussian mutation | 17.2 / 17.5 / 17.8 | 10/10 | 0/10 | 2.50 | 124 |
| PSO + our foresight | 16.7 / 17.4 / 17.9 | 10/10 | 0/10 | 0.92 | 111 |
| CMA-ES | 8.0 / 13.9 / 16.9 | 10/10 | 0/10 | 2.61 | 82 |
| NSGA-II | 4.2 / 9.0 / 14.8 | 10/10 | 0/10 | 3.97 | 83 |
| One factor for all thresholds | 14.4 / 14.4 / 14.4 | 10/10 | 0/10 | -1.25 | 4 |
| Threshold balancing | 11.6 / 11.6 / 11.6 | 10/10 | 0/10 | -2.34 | 4 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 82.08 | 0.36 | 81.74 | 0.65 | reference | reference |
| DE | 82.74 | 0.43 | 82.34 | 1.46 | +0.81 | 0.0237 |
| PSO | 82.43 | 0.48 | 81.74 | 1.08 | +0.43 | 0.0528 |
| BO | 83.22 | 0.46 | 82.60 | 2.05 | +1.39 | 0.0237 |
| SG threshold | 89.44 | 0.02 | 89.41 | 9.67 | +8.97 | 0.0237 |
| Thresholds only | 82.53 | 0.11 | 82.34 | 1.20 | +0.55 | 0.0541 |
| Threshold and leak not paired | 82.05 | 0.37 | 81.57 | 0.62 | -0.03 | 0.9188 |
| Penalty instead of Deb's rules | 81.92 | 0.31 | 81.55 | 0.45 | -0.19 | 0.3325 |
| No foresight | 82.55 | 0.49 | 81.75 | 1.23 | +0.57 | 0.3325 |
| Gaussian mutation | 82.20 | 0.21 | 81.91 | 0.79 | +0.14 | 0.3703 |
| PSO + our foresight | 82.12 | 0.30 | 81.67 | 0.70 | +0.05 | 0.3590 |
| CMA-ES | 83.14 | 1.09 | 81.89 | 1.96 | +1.30 | 0.0249 |
| NSGA-II | 85.23 | 1.35 | 83.41 | 4.51 | +3.84 | 0.0237 |
| One factor for all thresholds | 85.63 | 0.00 | 85.63 | 5.01 | +4.33 | 0.0237 |
| Threshold balancing | 88.43 | 0.00 | 88.43 | 8.43 | +7.73 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.96 | 9/0/1, p=0.024, r=0.96 | 4/0/6, p=1.000, r=0.25 |
| PSO | 10/0/0, p=0.024, r=1.00 | 8/0/2, p=0.053, r=0.71 | 8/0/2, p=0.126, r=0.56 | 5/0/5, p=1.000, r=0.09 |
| BO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.96 | 5/1/4, p=1.000, r=0.04 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 5/1/4, p=1.000, r=0.02 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 7/0/3, p=0.505, r=0.56 | 9/0/1, p=0.054, r=0.93 | 9/0/1, p=0.054, r=0.93 | 7/0/3, p=0.768, r=0.53 |
| Threshold and leak not paired | 5/1/4, p=0.923, r=0.31 | 5/0/5, p=0.919, r=0.05 | 5/0/5, p=1.000, r=0.13 | 5/0/5, p=1.000, r=0.13 |
| Penalty instead of Deb's rules | 5/2/3, p=1.000, r=0.03 | 3/0/7, p=0.333, r=0.64 | 3/0/7, p=0.412, r=0.60 | 5/0/5, p=1.000, r=0.07 |
| No foresight | 10/0/0, p=0.029, r=1.00 | 7/0/3, p=0.333, r=0.64 | 6/0/4, p=0.412, r=0.56 | 6/0/4, p=0.768, r=0.49 |
| Gaussian mutation | 7/0/3, p=0.923, r=0.38 | 6/0/4, p=0.370, r=0.49 | 6/0/4, p=1.000, r=0.24 | 6/0/4, p=1.000, r=0.35 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 7/0/3, p=0.041, r=0.75 | 7/0/3, p=0.359, r=0.35 | 5/0/5, p=1.000, r=0.02 | 6/0/4, p=0.759, r=0.13 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.025, r=0.82 | 8/0/2, p=0.032, r=0.78 | 7/0/3, p=0.568, r=0.40 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 7/0/3, p=0.683, r=0.16 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 1/0/9, p=0.024, r=0.96 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## All networks: energy saved % / points of accuracy lost / median tries to goal

| Method | Network 1 | Network 2 | Network 3 | All searches |
|---|---:|---:|---:|---:|
| AFDC | 20.0 / 1.79 / 41 | 15.3 / -0.11 / 74 | 17.8 / 0.07 / 46 | 17.7 / 0.58 / 46 |
| DE | 18.4 / 0.68 / 496 | 12.6 / -0.40 / 516 | 17.2 / -0.30 / 380 | 16.1 / -0.00 / 478 |
| PSO | 18.8 / 0.42 / 344 | 14.5 / -0.10 / 285 | 17.5 / -0.07 / 302 | 16.9 / 0.09 / 304 |
| BO | 17.8 / 0.05 / 854 | 13.9 / -0.96 / 836 | 16.7 / -0.20 / 867 | 16.1 / -0.37 / 867 |
| SG threshold | 9.7 / -1.01 / 1240 | 9.1 / 0.90 / 1240 | 10.4 / -0.05 / 1240 | 9.8 / -0.06 / 1240 |
| Thresholds only | 19.0 / 1.83 / 50 | 13.7 / 0.13 / 290 | 17.3 / 0.76 / 62 | 16.7 / 0.91 / 56 |
| Threshold and leak not paired | 20.0 / 1.30 / 46 | 15.5 / 0.15 / 52 | 17.8 / 0.28 / 50 | 17.8 / 0.58 / 46 |
| Penalty instead of Deb's rules | 20.1 / 1.71 / 41 | 15.1 / 0.01 / 61 | 18.0 / -0.08 / 47 | 17.7 / 0.54 / 48 |
| No foresight | 18.7 / 1.06 / 341 | 14.4 / -0.48 / 340 | 17.3 / 0.37 / 322 | 16.8 / 0.32 / 331 |
| Gaussian mutation | 19.5 / 1.32 / 42 | 15.0 / -0.40 / 67 | 17.8 / 0.54 / 50 | 17.4 / 0.49 / 48 |
| PSO + our foresight | 20.0 / 1.51 / 80 | 15.5 / -0.11 / 125 | 17.8 / 0.04 / 80 | 17.8 / 0.48 / 80 |
| CMA-ES | 18.8 / 1.22 / 367 | 13.8 / -0.36 / 548 | 16.8 / 0.75 / 474 | 16.5 / 0.54 / 488 |
| NSGA-II | 13.6 / -0.97 / 1240 | 9.0 / 0.39 / 1240 | 14.6 / 0.22 / 1240 | 12.4 / -0.12 / 1240 |
| One factor for all thresholds | 12.5 / -2.17 / 1240 | 9.7 / -2.61 / 1240 | 14.2 / -1.25 / 1240 | 12.1 / -2.01 / 1240 |
| Threshold balancing | 9.1 / -2.28 / 1240 | 5.9 / -1.41 / 1240 | 11.4 / -2.34 / 1240 | 8.8 / -2.01 / 1240 |

## SHD: other limits (network 1, searches 0 to 9)

| Limits | Method | Energy saved % | Accuracy lost (points) | Runs over the accuracy limit | Saving on calibration clips % | Tries to goal (median) | Energy budget met |
|---|---|---:|---:|---:|---:|---:|---:|
| Usual limits | AFDC | 20.0 ± 0.2 | 1.79 ± 0.82 | 8/10 | 20.2 ± 0.2 | 41 | 8/10 |
| Usual limits | DE | 18.4 ± 0.8 | 0.68 ± 1.16 | 5/10 | 18.5 ± 0.8 | 496 | 0/10 |
| Usual limits | PSO | 18.8 ± 0.8 | 0.42 ± 0.72 | 3/10 | 18.8 ± 0.8 | 344 | 1/10 |
| Usual limits | BO | 17.8 ± 0.4 | 0.05 ± 0.67 | 1/10 | 17.8 ± 0.4 | 854 | 0/10 |
| No firing-rate check | AFDC | 20.0 ± 0.2 | 1.79 ± 0.82 | 8/10 | 20.2 ± 0.2 | 41 | 8/10 |

Usual limits: accuracy limit 1 point, energy budget 0.8 of the start. The goal is set by PSO, under the same limits where it ran.
Without the firing-rate check, 0 of 10 returned answers have a layer outside 2-35 %.

# DVS128 Gesture

## DVS128 Gesture: Network 1

Frozen network 1 (training seed 1200): 87.7 % correct on the calibration clips, 79.5 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 34.6 ± 3.4 | 31.0 ± 3.1 | 2.40 ± 2.36 | 7/10 | 33.2 ± 3.0 | 78 | 0/10 |
| DE | 27.4 ± 2.7 | 24.6 ± 2.4 | 2.33 ± 1.39 | 8/10 | 21.5 ± 3.7 | 416 | 3/10 |
| PSO | 26.6 ± 4.2 | 23.8 ± 3.7 | 1.28 ± 1.24 | 6/10 | 22.3 ± 3.9 | 520 | 0/10 |
| BO | 31.2 ± 7.4 | 27.9 ± 6.6 | 3.61 ± 2.20 | 9/10 | 24.0 ± 4.6 | 426 | 3/10 |
| SG threshold | 4.0 ± 0.1 | 3.6 ± 0.1 | -0.83 ± 0.52 | 0/10 | 3.6 ± 0.1 | 1240 | 10/10 |
| Thresholds only | 21.0 ± 0.5 | 18.8 ± 0.4 | 1.28 ± 0.75 | 7/10 | 20.4 ± 0.3 | 1240 | 9/10 |
| Threshold and leak not paired | 36.0 ± 2.7 | 32.2 ± 2.5 | 2.26 ± 1.21 | 8/10 | 34.3 ± 3.2 | 102 | 0/10 |
| Penalty instead of Deb's rules | 35.6 ± 2.3 | 31.9 ± 2.1 | 1.94 ± 1.02 | 8/10 | 34.2 ± 2.9 | 92 | 0/10 |
| No foresight | 24.8 ± 2.9 | 22.2 ± 2.6 | 2.12 ± 1.15 | 9/10 | 22.1 ± 2.3 | 510 | 4/10 |
| Gaussian mutation | 36.4 ± 2.2 | 32.6 ± 2.0 | 2.29 ± 1.43 | 9/10 | 35.1 ± 2.6 | 72 | 0/10 |
| PSO + our foresight | 28.7 ± 4.2 | 25.7 ± 3.8 | 1.01 ± 0.87 | 6/10 | 27.7 ± 4.1 | 334 | 2/10 |
| CMA-ES | 24.3 ± 3.9 | 21.8 ± 3.5 | 1.77 ± 1.16 | 8/10 | 19.3 ± 2.2 | 827 | 5/10 |
| NSGA-II | 17.5 ± 5.6 | 15.7 ± 5.0 | -0.03 ± 0.87 | 2/10 | 12.4 ± 3.1 | 1240 | 9/10 |
| One factor for all thresholds | 13.0 ± 0.0 | 11.6 ± 0.0 | 0.00 ± 0.00 | 0/10 | 13.3 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 29.2 / 33.8 / 38.2 | 10/10 | 10/10 | 7.99 | 475 |
| DE | 10.9 / 19.1 / 30.5 | 10/10 | 10/10 | 4.51 | 481 |
| PSO | 17.5 / 21.3 / 28.7 | 10/10 | 10/10 | 3.82 | 469 |
| BO | 15.4 / 19.8 / 34.3 | 10/10 | 9/10 | 6.25 | 495 |
| SG threshold | 3.2 / 3.7 / 4.1 | 10/10 | 0/10 | 0.00 | 1169 |
| Thresholds only | 19.9 / 20.8 / 21.7 | 10/10 | 10/10 | 2.78 | 486 |
| Threshold and leak not paired | 29.1 / 35.7 / 39.6 | 10/10 | 10/10 | 3.82 | 487 |
| Penalty instead of Deb's rules | 29.2 / 35.5 / 39.2 | 10/10 | 10/10 | 3.47 | 489 |
| No foresight | 17.2 / 20.2 / 27.1 | 10/10 | 10/10 | 4.17 | 484 |
| Gaussian mutation | 32.0 / 35.0 / 40.1 | 10/10 | 10/10 | 5.56 | 491 |
| PSO + our foresight | 24.7 / 28.5 / 31.1 | 10/10 | 10/10 | 2.43 | 491 |
| CMA-ES | 12.3 / 15.7 / 26.8 | 10/10 | 9/10 | 3.82 | 479 |
| NSGA-II | 4.8 / 9.5 / 18.6 | 10/10 | 1/10 | 1.39 | 459 |
| One factor for all thresholds | 13.5 / 13.5 / 13.5 | 10/10 | 0/10 | 0.00 | 21 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 22 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 61.79 | 3.59 | 57.99 | 7.82 | reference | reference |
| DE | 69.48 | 3.08 | 65.01 | 21.24 | +12.44 | 0.0237 |
| PSO | 71.25 | 4.85 | 62.37 | 24.33 | +15.31 | 0.0237 |
| BO | 65.67 | 8.25 | 58.26 | 14.59 | +6.27 | 0.1029 |
| SG threshold | 95.88 | 0.08 | 95.78 | 67.31 | +55.17 | 0.0237 |
| Thresholds only | 78.28 | 0.48 | 77.43 | 36.59 | +26.68 | 0.0296 |
| Threshold and leak not paired | 60.45 | 2.93 | 57.31 | 5.48 | -2.17 | 1.0000 |
| Penalty instead of Deb's rules | 60.76 | 2.43 | 57.98 | 6.03 | -1.66 | 1.0000 |
| No foresight | 72.92 | 3.38 | 67.26 | 27.24 | +18.01 | 0.0296 |
| Gaussian mutation | 59.93 | 2.26 | 58.16 | 4.57 | -3.01 | 1.0000 |
| PSO + our foresight | 68.91 | 5.13 | 61.80 | 20.25 | +11.53 | 0.0059 |
| CMA-ES | 73.19 | 4.50 | 65.93 | 27.71 | +18.44 | 0.0237 |
| NSGA-II | 81.39 | 6.35 | 63.78 | 42.02 | +31.72 | 0.0237 |
| One factor for all thresholds | 86.54 | 0.00 | 86.54 | 51.01 | +40.05 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 74.50 | +61.83 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.93 | 9/0/1, p=0.024, r=0.93 | 6/0/4, p=0.919, r=0.05 |
| PSO | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 3/1/6, p=0.687, r=0.38 |
| BO | 10/0/0, p=0.024, r=1.00 | 8/0/2, p=0.103, r=0.60 | 8/0/2, p=0.103, r=0.60 | 6/0/4, p=0.555, r=0.49 |
| SG threshold | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 4/1/5, p=0.767, r=0.56 |
| Threshold and leak not paired | 6/0/4, p=0.482, r=0.44 | 4/0/6, p=1.000, r=0.31 | 4/0/6, p=1.000, r=0.35 | 5/2/3, p=1.000, r=0.11 |
| Penalty instead of Deb's rules | 7/1/2, p=0.464, r=0.56 | 4/0/6, p=1.000, r=0.20 | 4/0/6, p=1.000, r=0.24 | 5/0/5, p=1.000, r=0.00 |
| No foresight | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 10/0/0, p=0.030, r=1.00 | 6/1/3, p=1.000, r=0.16 |
| Gaussian mutation | 5/0/5, p=0.919, r=0.05 | 6/0/4, p=1.000, r=0.20 | 6/0/4, p=1.000, r=0.20 | 6/0/4, p=1.000, r=0.02 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 10/0/0, p=0.006, r=1.00 | 10/0/0, p=0.006, r=1.00 | 9/0/1, p=0.008, r=0.96 | 3/0/7, p=0.059, r=0.69 |
| *Standard methods added later* | | | | |
| CMA-ES | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 4/1/5, p=0.722, r=0.16 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 9/0/1, p=0.024, r=0.96 | 9/0/1, p=0.024, r=0.96 | 1/2/7, p=0.042, r=0.94 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## DVS128 Gesture: Network 2

Frozen network 2 (training seed 1211): 95.1 % correct on the calibration clips, 93.4 % on unseen clips. 10 searches per method, 620 tries each.

Not finished yet, so not shown: SG threshold, Thresholds only, Threshold and leak not paired, Penalty instead of Deb's rules, No foresight, Gaussian mutation, PSO + our foresight.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 26.3 ± 1.4 | 24.3 ± 1.3 | 3.40 ± 1.12 | 10/10 | 23.0 ± 1.2 | 134 | 0/10 |
| DE | 23.0 ± 0.8 | 21.3 ± 0.8 | 2.15 ± 0.75 | 10/10 | 16.1 ± 1.3 | 902 | 5/10 |
| PSO | 23.6 ± 1.6 | 21.8 ± 1.4 | 2.47 ± 0.74 | 10/10 | 18.3 ± 2.0 | 444 | 0/10 |
| BO | 23.3 ± 1.6 | 21.6 ± 1.5 | 2.19 ± 1.06 | 8/10 | 19.1 ± 1.7 | 510 | 3/10 |
| CMA-ES | 23.3 ± 1.5 | 21.5 ± 1.4 | 2.15 ± 1.13 | 9/10 | 17.7 ± 1.8 | 594 | 4/10 |
| NSGA-II | 16.8 ± 1.9 | 15.5 ± 1.8 | 0.69 ± 0.88 | 4/10 | 11.9 ± 2.1 | 1240 | 10/10 |
| One factor for all thresholds | 11.3 ± 0.0 | 10.4 ± 0.0 | -0.35 ± 0.00 | 0/10 | 11.2 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 6.5 ± 0.0 | 6.0 ± 0.0 | -1.04 ± 0.00 | 0/10 | 5.8 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 20.7 / 23.2 / 25.9 | 10/10 | 10/10 | 5.21 | 595 |
| DE | 6.7 / 14.9 / 22.8 | 10/10 | 10/10 | 3.12 | 611 |
| PSO | 12.9 / 18.3 / 23.2 | 10/10 | 10/10 | 3.82 | 592 |
| BO | 17.2 / 18.9 / 22.8 | 10/10 | 9/10 | 3.12 | 622 |
| CMA-ES | 12.3 / 17.6 / 22.8 | 10/10 | 10/10 | 4.17 | 610 |
| NSGA-II | 6.4 / 10.4 / 16.6 | 10/10 | 0/10 | 2.08 | 573 |
| One factor for all thresholds | 11.3 / 11.3 / 11.3 | 10/10 | 0/10 | -0.35 | 25 |
| Threshold balancing | 6.0 / 6.0 / 6.0 | 10/10 | 0/10 | -1.04 | 43 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 74.12 | 1.41 | 72.37 | 2.42 | reference | reference |
| DE | 77.23 | 0.98 | 75.40 | 6.71 | +4.18 | 0.0241 |
| PSO | 76.83 | 1.50 | 74.48 | 6.16 | +3.65 | 0.0241 |
| BO | 77.17 | 1.83 | 75.06 | 6.64 | +4.12 | 0.0241 |
| CMA-ES | 77.17 | 1.65 | 74.41 | 6.63 | +4.11 | 0.0237 |
| NSGA-II | 83.44 | 1.87 | 80.30 | 15.29 | +12.57 | 0.0237 |
| One factor for all thresholds | 88.68 | 0.00 | 88.68 | 22.54 | +19.64 | 0.0237 |
| Threshold balancing | 93.95 | 0.00 | 93.95 | 29.82 | +26.75 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 10/0/0, p=0.018, r=1.00 | 9/0/1, p=0.024, r=0.96 | 10/0/0, p=0.018, r=1.00 | 1/2/7, p=0.090, r=0.89 |
| PSO | 10/0/0, p=0.018, r=1.00 | 9/0/1, p=0.024, r=0.93 | 9/0/1, p=0.018, r=0.93 | 1/2/7, p=0.090, r=0.78 |
| BO | 8/0/2, p=0.018, r=0.89 | 8/0/2, p=0.024, r=0.89 | 9/0/1, p=0.018, r=0.96 | 1/1/8, p=0.090, r=0.78 |
| *Standard methods added later* | | | | |
| CMA-ES | 9/0/1, p=0.024, r=0.96 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 4/1/5, p=0.154, r=0.56 |
| NSGA-II | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/1/9, p=0.023, r=1.00 |
| One factor for all thresholds | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| Threshold balancing | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |

## DVS128 Gesture: Network 3

Frozen network 3 (training seed 1212): 94.0 % correct on the calibration clips, 94.4 % on unseen clips. 10 searches per method, 620 tries each.

Not finished yet, so not shown: SG threshold, Thresholds only, Threshold and leak not paired, Penalty instead of Deb's rules, No foresight, Gaussian mutation, PSO + our foresight.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 31.3 ± 2.9 | 29.3 ± 2.7 | 4.31 ± 1.18 | 10/10 | 29.3 ± 3.4 | 96 | 1/10 |
| DE | 23.3 ± 6.4 | 21.7 ± 6.0 | 2.15 ± 1.10 | 9/10 | 18.2 ± 4.3 | 596 | 4/10 |
| PSO | 26.0 ± 4.4 | 24.3 ± 4.1 | 4.27 ± 0.98 | 10/10 | 20.5 ± 3.6 | 490 | 0/10 |
| BO | 28.0 ± 3.3 | 26.2 ± 3.1 | 2.95 ± 1.21 | 10/10 | 23.9 ± 4.4 | 306 | 3/10 |
| CMA-ES | 27.0 ± 3.0 | 25.3 ± 2.8 | 3.40 ± 0.97 | 10/10 | 21.8 ± 3.1 | 468 | 4/10 |
| NSGA-II | 18.5 ± 2.9 | 17.3 ± 2.7 | 2.36 ± 1.01 | 9/10 | 15.8 ± 2.1 | 1240 | 9/10 |
| One factor for all thresholds | 13.8 ± 0.0 | 12.9 ± 0.0 | 0.35 ± 0.00 | 0/10 | 14.7 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 10.9 ± 0.0 | 10.2 ± 0.0 | 0.69 ± 0.00 | 0/10 | 11.2 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 26.0 / 30.5 / 32.7 | 10/10 | 10/10 | 6.94 | 595 |
| DE | 12.3 / 17.9 / 24.8 | 10/10 | 7/10 | 4.17 | 607 |
| PSO | 11.0 / 19.3 / 27.6 | 10/10 | 9/10 | 6.25 | 591 |
| BO | 19.9 / 22.3 / 29.1 | 10/10 | 10/10 | 4.51 | 614 |
| CMA-ES | 15.9 / 21.9 / 28.4 | 10/10 | 10/10 | 5.21 | 598 |
| NSGA-II | 10.1 / 16.5 / 20.1 | 10/10 | 4/10 | 4.17 | 569 |
| One factor for all thresholds | 14.9 / 14.9 / 14.9 | 10/10 | 0/10 | 0.35 | 25 |
| Threshold balancing | 11.6 / 11.6 / 11.6 | 10/10 | 0/10 | 0.69 | 40 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 67.26 | 2.80 | 63.93 | 5.20 | reference | reference |
| DE | 75.15 | 6.34 | 66.70 | 17.55 | +11.73 | 0.0572 |
| PSO | 72.36 | 4.32 | 65.99 | 13.18 | +7.58 | 0.0572 |
| BO | 70.88 | 3.33 | 67.66 | 10.87 | +5.38 | 0.0572 |
| CMA-ES | 71.55 | 2.97 | 66.20 | 11.92 | +6.38 | 0.0249 |
| NSGA-II | 79.91 | 2.98 | 75.43 | 24.98 | +18.80 | 0.0237 |
| One factor for all thresholds | 85.14 | 0.00 | 85.14 | 33.17 | +26.58 | 0.0237 |
| Threshold balancing | 88.45 | 0.00 | 88.45 | 38.34 | +31.50 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 9/0/1, p=0.064, r=0.78 | 8/0/2, p=0.057, r=0.85 | 8/0/2, p=0.057, r=0.85 | 1/1/8, p=0.038, r=0.96 |
| PSO | 9/0/1, p=0.083, r=0.64 | 8/0/2, p=0.057, r=0.82 | 8/0/2, p=0.057, r=0.82 | 5/0/5, p=0.878, r=0.07 |
| BO | 9/1/0, p=0.027, r=1.00 | 9/0/1, p=0.057, r=0.85 | 8/0/2, p=0.057, r=0.82 | 2/0/8, p=0.166, r=0.64 |
| *Standard methods added later* | | | | |
| CMA-ES | 9/1/0, p=0.036, r=1.00 | 8/0/2, p=0.025, r=0.82 | 8/0/2, p=0.025, r=0.82 | 2/0/8, p=0.102, r=0.60 |
| NSGA-II | 9/1/0, p=0.036, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 1/0/9, p=0.043, r=0.84 |
| One factor for all thresholds | 9/1/0, p=0.036, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| Threshold balancing | 9/1/0, p=0.036, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |

## All networks: energy saved % / points of accuracy lost / median tries to goal

| Method | Network 1 | Network 2 | Network 3 | All searches |
|---|---:|---:|---:|---:|
| AFDC | 34.6 / 2.40 / 78 | 26.3 / 3.40 / 134 | 31.3 / 4.31 / 96 | 30.8 / 3.37 / 103 |
| DE | 27.4 / 2.33 / 416 | 23.0 / 2.15 / 902 | 23.3 / 2.15 / 596 | 24.6 / 2.21 / 567 |
| PSO | 26.6 / 1.28 / 520 | 23.6 / 2.47 / 444 | 26.0 / 4.27 / 490 | 25.4 / 2.67 / 476 |
| BO | 31.2 / 3.61 / 426 | 23.3 / 2.19 / 510 | 28.0 / 2.95 / 306 | 27.5 / 2.92 / 426 |
| CMA-ES | 24.3 / 1.77 / 827 | 23.3 / 2.15 / 594 | 27.0 / 3.40 / 468 | 24.9 / 2.44 / 547 |
| NSGA-II | 17.5 / -0.03 / 1240 | 16.8 / 0.69 / 1240 | 18.5 / 2.36 / 1240 | 17.6 / 1.01 / 1240 |
| One factor for all thresholds | 13.0 / 0.00 / 1240 | 11.3 / -0.35 / 1240 | 13.8 / 0.35 / 1240 | 12.7 / 0.00 / 1240 |
| Threshold balancing | 0.0 / 0.00 / 1240 | 6.5 / -1.04 / 1240 | 10.9 / 0.69 / 1240 | 5.8 / -0.12 / 1240 |

## DVS128 Gesture: other limits (network 1, searches 0 to 9)

| Limits | Method | Energy saved % | Accuracy lost (points) | Runs over the accuracy limit | Saving on calibration clips % | Tries to goal (median) | Energy budget met |
|---|---|---:|---:|---:|---:|---:|---:|
| Usual limits | AFDC | 34.6 ± 3.4 | 2.40 ± 2.36 | 7/10 | 38.2 ± 3.6 | 78 | 10/10 |
| Usual limits | DE | 27.4 ± 2.7 | 2.33 ± 1.39 | 8/10 | 30.5 ± 3.1 | 416 | 10/10 |
| Usual limits | PSO | 26.6 ± 4.2 | 1.28 ± 1.24 | 6/10 | 28.7 ± 4.8 | 520 | 10/10 |
| Usual limits | BO | 31.2 ± 7.4 | 3.61 ± 2.20 | 9/10 | 34.3 ± 8.2 | 426 | 9/10 |
| No firing-rate check | AFDC | 35.0 ± 3.3 | 2.53 ± 2.30 | 7/10 | 38.5 ± 3.4 | 89 | 10/10 |

Usual limits: accuracy limit 1 point, energy budget 0.8 of the start. The goal is set by PSO, under the same limits where it ran.
Without the firing-rate check, 0 of 10 returned answers have a layer outside 2-35 %.

# Fashion-MNIST

## Fashion-MNIST: Network 1

Frozen network 1 (training seed 2200): 90.0 % correct on the calibration clips, 89.1 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 22.2 ± 2.3 | 18.0 ± 1.9 | 1.78 ± 0.20 | 10/10 | 19.9 ± 1.8 | 326 | 4/10 |
| DE | 18.8 ± 5.9 | 15.2 ± 4.8 | 1.39 ± 0.40 | 8/10 | 12.8 ± 3.0 | 1240 | 6/10 |
| PSO | 22.1 ± 2.0 | 18.0 ± 1.6 | 1.83 ± 0.39 | 9/10 | 16.5 ± 1.9 | 461 | 0/10 |
| BO | 19.3 ± 2.0 | 15.7 ± 1.7 | 1.24 ± 0.46 | 6/10 | 16.2 ± 1.0 | 1240 | 7/10 |
| SG threshold | 8.1 ± 0.1 | 6.6 ± 0.1 | 0.29 ± 0.09 | 0/10 | 5.1 ± 0.1 | 1240 | 10/10 |
| Thresholds only | 22.0 ± 0.8 | 17.9 ± 0.6 | 1.85 ± 0.17 | 10/10 | 20.6 ± 0.7 | 324 | 2/10 |
| Threshold and leak not paired | 21.9 ± 1.8 | 17.8 ± 1.5 | 1.81 ± 0.32 | 10/10 | 20.0 ± 0.9 | 756 | 5/10 |
| Penalty instead of Deb's rules | 21.0 ± 1.0 | 17.1 ± 0.8 | 1.94 ± 0.16 | 10/10 | 19.5 ± 1.0 | 1240 | 7/10 |
| No foresight | 20.9 ± 1.5 | 17.0 ± 1.2 | 1.70 ± 0.24 | 10/10 | 17.4 ± 1.1 | 1240 | 7/10 |
| Gaussian mutation | 22.5 ± 2.6 | 18.3 ± 2.1 | 1.80 ± 0.35 | 10/10 | 20.7 ± 2.0 | 220 | 3/10 |
| PSO + our foresight | 21.6 ± 1.0 | 17.5 ± 0.8 | 1.86 ± 0.22 | 10/10 | 19.8 ± 0.5 | 906 | 5/10 |
| CMA-ES | 22.7 ± 2.6 | 18.5 ± 2.1 | 1.58 ± 0.24 | 10/10 | 16.0 ± 3.3 | 374 | 2/10 |
| NSGA-II | 14.6 ± 3.2 | 11.9 ± 2.6 | 1.21 ± 0.59 | 7/10 | 10.0 ± 2.8 | 1240 | 10/10 |
| One factor for all thresholds | 10.1 ± 0.0 | 8.2 ± 0.0 | 1.33 ± 0.00 | 10/10 | 10.1 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.
Input layer: its multiplications are counted as SOPs of the same energy (45 nm estimate, 4.6 against 0.9 pJ).

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 18.5 / 19.8 / 22.3 | 10/10 | 2/10 | 2.10 | 169 |
| DE | 8.6 / 12.5 / 18.9 | 10/10 | 0/10 | 2.06 | 168 |
| PSO | 9.5 / 16.2 / 22.3 | 10/10 | 0/10 | 2.27 | 159 |
| BO | 13.3 / 15.9 / 19.4 | 10/10 | 0/10 | 2.01 | 179 |
| SG threshold | 2.2 / 4.0 / 8.2 | 10/10 | 0/10 | 0.42 | 279 |
| Thresholds only | 20.1 / 20.8 / 22.1 | 10/10 | 0/10 | 2.24 | 179 |
| Threshold and leak not paired | 19.1 / 19.9 / 22.0 | 10/10 | 1/10 | 2.17 | 176 |
| Penalty instead of Deb's rules | 18.8 / 20.2 / 21.2 | 10/10 | 0/10 | 2.17 | 177 |
| No foresight | 14.3 / 16.2 / 21.0 | 10/10 | 0/10 | 2.00 | 161 |
| Gaussian mutation | 19.1 / 21.0 / 22.6 | 10/10 | 4/10 | 2.17 | 170 |
| PSO + our foresight | 18.4 / 20.2 / 21.7 | 10/10 | 0/10 | 2.25 | 167 |
| CMA-ES | 6.4 / 15.3 / 22.8 | 10/10 | 2/10 | 1.98 | 159 |
| NSGA-II | 3.9 / 9.3 / 14.7 | 10/10 | 0/10 | 2.17 | 154 |
| One factor for all thresholds | 10.2 / 10.2 / 10.2 | 10/10 | 0/10 | 1.33 | 8 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 6 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 77.65 | 2.31 | 73.70 | 5.37 | reference | reference |
| DE | 81.13 | 5.88 | 75.65 | 10.08 | +4.48 | 0.5244 |
| PSO | 77.74 | 2.04 | 75.62 | 5.49 | +0.11 | 0.7598 |
| BO | 80.56 | 2.06 | 77.24 | 9.31 | +3.74 | 0.0433 |
| SG threshold | 91.81 | 0.11 | 91.64 | 24.58 | +18.23 | 0.0237 |
| Thresholds only | 77.88 | 0.78 | 76.83 | 5.67 | +0.29 | 1.0000 |
| Threshold and leak not paired | 77.98 | 1.77 | 74.69 | 5.80 | +0.42 | 1.0000 |
| Penalty instead of Deb's rules | 78.83 | 1.00 | 77.46 | 6.96 | +1.52 | 1.0000 |
| No foresight | 78.97 | 1.52 | 76.86 | 7.15 | +1.69 | 1.0000 |
| Gaussian mutation | 77.40 | 2.58 | 74.53 | 5.02 | -0.33 | 1.0000 |
| PSO + our foresight | 78.31 | 1.02 | 76.42 | 6.25 | +0.84 | 0.7598 |
| CMA-ES | 77.16 | 2.55 | 74.12 | 4.69 | -0.64 | 0.5408 |
| NSGA-II | 85.28 | 3.22 | 81.91 | 15.72 | +9.82 | 0.0237 |
| One factor for all thresholds | 89.83 | 0.00 | 89.83 | 21.89 | +15.68 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 35.69 | +28.78 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 6/2/2, p=0.283, r=0.61 | 6/0/4, p=0.524, r=0.42 | 6/0/4, p=0.616, r=0.38 | 1/0/9, p=0.057, r=0.82 |
| PSO | 6/0/4, p=0.541, r=0.24 | 6/0/4, p=0.760, r=0.13 | 6/0/4, p=0.760, r=0.13 | 7/0/3, p=0.415, r=0.31 |
| BO | 6/4/0, p=0.144, r=1.00 | 9/0/1, p=0.043, r=0.89 | 9/0/1, p=0.043, r=0.89 | 1/0/9, p=0.057, r=0.85 |
| SG threshold | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 4/1/5, p=0.954, r=0.29 | 4/0/6, p=1.000, r=0.02 | 4/0/6, p=1.000, r=0.02 | 8/0/2, p=0.808, r=0.47 |
| Threshold and leak not paired | 6/4/0, p=0.180, r=1.00 | 4/0/6, p=1.000, r=0.13 | 4/0/6, p=1.000, r=0.13 | 5/0/5, p=1.000, r=0.09 |
| Penalty instead of Deb's rules | 6/4/0, p=0.180, r=1.00 | 5/0/5, p=1.000, r=0.09 | 5/0/5, p=1.000, r=0.09 | 9/0/1, p=0.054, r=0.93 |
| No foresight | 6/4/0, p=0.180, r=1.00 | 7/0/3, p=1.000, r=0.42 | 7/0/3, p=1.000, r=0.42 | 3/1/6, p=1.000, r=0.20 |
| Gaussian mutation | 5/1/4, p=0.954, r=0.11 | 5/0/5, p=1.000, r=0.05 | 5/0/5, p=1.000, r=0.05 | 4/0/6, p=1.000, r=0.16 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 4/4/2, p=0.529, r=0.33 | 5/0/5, p=0.760, r=0.13 | 5/0/5, p=0.760, r=0.13 | 5/1/4, p=0.554, r=0.24 |
| *Standard methods added later* | | | | |
| CMA-ES | 5/0/5, p=1.000, r=0.02 | 4/0/6, p=0.541, r=0.24 | 4/0/6, p=0.541, r=0.24 | 4/0/6, p=0.126, r=0.56 |
| NSGA-II | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 2/0/8, p=0.065, r=0.78 |
| One factor for all thresholds | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| Threshold balancing | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## Fashion-MNIST: Network 2

Frozen network 2 (training seed 1201): 92.2 % correct on the calibration clips, 91.0 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 18.8 ± 1.8 | 14.4 ± 1.4 | 1.72 ± 0.15 | 10/10 | 17.3 ± 1.2 | 119 | 3/10 |
| DE | 11.6 ± 4.0 | 8.9 ± 3.0 | 1.04 ± 0.37 | 4/10 | 9.2 ± 3.2 | 1240 | 10/10 |
| PSO | 17.8 ± 2.8 | 13.6 ± 2.2 | 1.57 ± 0.32 | 10/10 | 12.8 ± 3.9 | 321 | 0/10 |
| BO | 15.3 ± 2.9 | 11.7 ± 2.2 | 1.36 ± 0.29 | 8/10 | 13.8 ± 2.4 | 810 | 5/10 |
| SG threshold | 0.0 ± 0.1 | 0.0 ± 0.0 | 0.04 ± 0.09 | 0/10 | 0.0 ± 0.1 | 1240 | 10/10 |
| Thresholds only | 18.6 ± 0.8 | 14.2 ± 0.6 | 1.78 ± 0.16 | 10/10 | 17.6 ± 0.6 | 52 | 1/10 |
| Threshold and leak not paired | 20.1 ± 1.0 | 15.3 ± 0.8 | 1.78 ± 0.18 | 10/10 | 18.3 ± 0.8 | 84 | 1/10 |
| Penalty instead of Deb's rules | 18.1 ± 0.8 | 13.8 ± 0.6 | 1.70 ± 0.16 | 10/10 | 16.9 ± 0.7 | 110 | 2/10 |
| No foresight | 18.9 ± 1.6 | 14.4 ± 1.2 | 1.71 ± 0.28 | 10/10 | 15.9 ± 1.7 | 224 | 1/10 |
| Gaussian mutation | 20.1 ± 0.8 | 15.3 ± 0.6 | 1.76 ± 0.20 | 10/10 | 18.2 ± 0.4 | 95 | 1/10 |
| PSO + our foresight | 18.7 ± 1.3 | 14.3 ± 1.0 | 1.74 ± 0.11 | 10/10 | 17.3 ± 1.1 | 94 | 2/10 |
| CMA-ES | 15.8 ± 6.2 | 12.1 ± 4.8 | 1.42 ± 0.56 | 9/10 | 11.9 ± 4.8 | 425 | 4/10 |
| NSGA-II | 14.2 ± 2.4 | 10.9 ± 1.8 | 1.21 ± 0.41 | 6/10 | 10.4 ± 2.3 | 1240 | 8/10 |
| One factor for all thresholds | 9.5 ± 0.0 | 7.2 ± 0.0 | 0.54 ± 0.00 | 0/10 | 9.4 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.
Input layer: its multiplications are counted as SOPs of the same energy (45 nm estimate, 4.6 against 0.9 pJ).

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 16.4 / 17.3 / 18.9 | 10/10 | 0/10 | 2.01 | 170 |
| DE | 5.3 / 9.9 / 11.7 | 10/10 | 0/10 | 1.72 | 169 |
| PSO | 10.1 / 12.6 / 17.9 | 10/10 | 0/10 | 2.02 | 159 |
| BO | 12.8 / 14.0 / 15.4 | 10/10 | 0/10 | 1.77 | 179 |
| SG threshold | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.25 | 278 |
| Thresholds only | 17.4 / 17.9 / 18.7 | 10/10 | 0/10 | 2.09 | 179 |
| Threshold and leak not paired | 17.4 / 18.8 / 20.2 | 10/10 | 0/10 | 2.02 | 176 |
| Penalty instead of Deb's rules | 16.7 / 17.4 / 18.2 | 10/10 | 0/10 | 2.03 | 177 |
| No foresight | 13.0 / 15.6 / 18.9 | 10/10 | 0/10 | 2.19 | 161 |
| Gaussian mutation | 16.4 / 18.3 / 20.1 | 10/10 | 0/10 | 2.10 | 171 |
| PSO + our foresight | 16.6 / 17.8 / 18.8 | 10/10 | 0/10 | 1.93 | 167 |
| CMA-ES | 6.0 / 12.4 / 15.8 | 10/10 | 0/10 | 2.04 | 159 |
| NSGA-II | 4.0 / 10.5 / 14.3 | 10/10 | 0/10 | 2.00 | 155 |
| One factor for all thresholds | 9.5 / 9.5 / 9.5 | 10/10 | 0/10 | 0.54 | 8 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 6 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 81.10 | 1.77 | 78.21 | 7.02 | reference | reference |
| DE | 88.34 | 4.00 | 84.50 | 16.57 | +8.93 | 0.0237 |
| PSO | 82.09 | 2.84 | 75.78 | 8.32 | +1.22 | 0.5408 |
| BO | 84.60 | 2.89 | 80.18 | 11.64 | +4.32 | 0.0237 |
| SG threshold | 99.96 | 0.06 | 99.82 | 31.90 | +23.25 | 0.0237 |
| Thresholds only | 81.31 | 0.76 | 80.31 | 7.30 | +0.26 | 1.0000 |
| Threshold and leak not paired | 79.85 | 0.99 | 78.15 | 5.36 | -1.55 | 0.2639 |
| Penalty instead of Deb's rules | 81.85 | 0.75 | 80.82 | 8.00 | +0.92 | 0.6638 |
| No foresight | 81.06 | 1.61 | 78.22 | 6.97 | -0.05 | 1.0000 |
| Gaussian mutation | 79.87 | 0.74 | 78.88 | 5.39 | -1.52 | 0.2639 |
| PSO + our foresight | 81.19 | 1.33 | 79.13 | 7.13 | +0.10 | 1.0000 |
| CMA-ES | 84.17 | 6.26 | 78.92 | 11.07 | +3.78 | 0.1851 |
| NSGA-II | 85.72 | 2.37 | 81.07 | 13.11 | +5.69 | 0.0289 |
| One factor for all thresholds | 90.49 | 0.00 | 90.49 | 19.41 | +11.58 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 31.95 | +23.30 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 7/3/0, p=0.090, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| PSO | 7/0/3, p=1.000, r=0.02 | 7/0/3, p=0.541, r=0.24 | 7/0/3, p=0.541, r=0.24 | 4/0/6, p=0.153, r=0.53 |
| BO | 6/3/1, p=0.090, r=0.93 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/1/9, p=0.023, r=1.00 |
| SG threshold | 7/3/0, p=0.090, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 0/1/9, p=0.046, r=1.00 | 6/0/4, p=1.000, r=0.02 | 6/0/4, p=1.000, r=0.02 | 6/1/3, p=1.000, r=0.36 |
| Threshold and leak not paired | 1/1/8, p=0.098, r=0.87 | 2/0/8, p=0.264, r=0.71 | 2/0/8, p=0.264, r=0.71 | 5/0/5, p=1.000, r=0.16 |
| Penalty instead of Deb's rules | 1/3/6, p=0.302, r=0.64 | 7/0/3, p=0.664, r=0.45 | 7/0/3, p=0.664, r=0.45 | 5/0/5, p=1.000, r=0.09 |
| No foresight | 6/1/3, p=0.722, r=0.16 | 5/0/5, p=1.000, r=0.02 | 5/0/5, p=1.000, r=0.02 | 5/0/5, p=1.000, r=0.02 |
| Gaussian mutation | 3/1/6, p=0.291, r=0.64 | 2/0/8, p=0.264, r=0.71 | 2/0/8, p=0.264, r=0.71 | 6/0/4, p=1.000, r=0.13 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 4/2/4, p=0.624, r=0.22 | 5/0/5, p=1.000, r=0.02 | 5/0/5, p=1.000, r=0.02 | 6/0/4, p=0.720, r=0.15 |
| *Standard methods added later* | | | | |
| CMA-ES | 7/3/0, p=0.090, r=1.00 | 6/0/4, p=0.185, r=0.49 | 6/0/4, p=0.185, r=0.49 | 2/0/8, p=0.153, r=0.53 |
| NSGA-II | 7/3/0, p=0.090, r=1.00 | 8/0/2, p=0.029, r=0.89 | 8/0/2, p=0.029, r=0.89 | 1/0/9, p=0.065, r=0.78 |
| One factor for all thresholds | 7/3/0, p=0.090, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |
| Threshold balancing | 7/3/0, p=0.090, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.023, r=1.00 |

## Fashion-MNIST: Network 3

Frozen network 3 (training seed 1202): 92.2 % correct on the calibration clips, 91.3 % on unseen clips. 10 searches per method, 620 tries each.

| Method | Energy saved % | Energy saved with input layer % | Accuracy lost (points) | Runs losing over 1 point | Average saving during search % | Tries to goal (median) | Never reached |
|---|---:|---:|---:|---:|---:|---:|---:|
| AFDC | 20.1 ± 1.6 | 14.7 ± 1.2 | 2.05 ± 0.15 | 10/10 | 18.3 ± 1.2 | 175 | 4/10 |
| DE | 17.0 ± 3.1 | 12.5 ± 2.3 | 1.77 ± 0.46 | 10/10 | 11.3 ± 2.4 | 1240 | 9/10 |
| PSO | 19.6 ± 2.4 | 14.3 ± 1.8 | 1.74 ± 0.33 | 10/10 | 15.1 ± 1.6 | 310 | 0/10 |
| BO | 17.3 ± 3.5 | 12.7 ± 2.6 | 1.49 ± 0.48 | 9/10 | 14.1 ± 2.0 | 1240 | 8/10 |
| SG threshold | 0.3 ± 0.2 | 0.2 ± 0.1 | 0.08 ± 0.10 | 0/10 | 0.3 ± 0.2 | 1240 | 10/10 |
| Thresholds only | 18.0 ± 0.5 | 13.2 ± 0.4 | 1.67 ± 0.10 | 10/10 | 16.8 ± 0.7 | 1240 | 8/10 |
| Threshold and leak not paired | 20.5 ± 1.4 | 15.0 ± 1.0 | 2.09 ± 0.19 | 10/10 | 18.7 ± 1.0 | 172 | 3/10 |
| Penalty instead of Deb's rules | 19.6 ± 1.2 | 14.3 ± 0.8 | 1.94 ± 0.23 | 10/10 | 17.9 ± 1.0 | 364 | 4/10 |
| No foresight | 19.5 ± 2.0 | 14.3 ± 1.4 | 1.80 ± 0.32 | 10/10 | 15.6 ± 1.6 | 488 | 4/10 |
| Gaussian mutation | 21.2 ± 0.9 | 15.5 ± 0.6 | 1.92 ± 0.16 | 10/10 | 19.3 ± 0.8 | 135 | 1/10 |
| PSO + our foresight | 19.7 ± 1.7 | 14.4 ± 1.2 | 1.94 ± 0.24 | 10/10 | 18.1 ± 1.3 | 1240 | 6/10 |
| CMA-ES | 19.9 ± 2.3 | 14.6 ± 1.7 | 1.82 ± 0.34 | 10/10 | 13.1 ± 3.2 | 405 | 3/10 |
| NSGA-II | 13.8 ± 1.9 | 10.1 ± 1.4 | 1.41 ± 0.32 | 9/10 | 9.0 ± 2.1 | 1240 | 9/10 |
| One factor for all thresholds | 9.7 ± 0.0 | 7.1 ± 0.0 | 1.16 ± 0.00 | 10/10 | 9.6 ± 0.0 | 1240 | 10/10 |
| Threshold balancing | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.00 ± 0.00 | 0/10 | 0.0 ± 0.0 | 1240 | 10/10 |

Mean ± sample SD on unseen clips. Goal: within one point of standard PSO's final saving on the calibration clips with the same seed; a run that never gets there is charged 1240 tries.
One factor for all thresholds and Threshold balancing make no random choice: one search stands for every seed.
Input layer: its multiplications are counted as SOPs of the same energy (45 nm estimate, 4.6 against 0.9 pJ).

| Method | Saving on calibration clips after 100 / 200 / 620 tries % | Floor held | All limits held | Worst accuracy loss | Seconds per search |
|---|---:|---:|---:|---:|---:|
| AFDC | 17.4 / 18.9 / 20.2 | 10/10 | 0/10 | 2.27 | 169 |
| DE | 5.4 / 11.7 / 17.1 | 10/10 | 0/10 | 2.72 | 168 |
| PSO | 11.7 / 14.3 / 19.6 | 10/10 | 0/10 | 2.39 | 159 |
| BO | 11.6 / 14.5 / 17.4 | 10/10 | 0/10 | 2.39 | 179 |
| SG threshold | 0.3 / 0.3 / 0.3 | 10/10 | 0/10 | 0.29 | 276 |
| Thresholds only | 16.5 / 17.3 / 18.1 | 10/10 | 0/10 | 1.85 | 179 |
| Threshold and leak not paired | 17.4 / 19.3 / 20.6 | 10/10 | 0/10 | 2.51 | 176 |
| Penalty instead of Deb's rules | 17.0 / 18.5 / 19.6 | 10/10 | 0/10 | 2.26 | 178 |
| No foresight | 11.1 / 15.7 / 19.5 | 10/10 | 0/10 | 2.23 | 161 |
| Gaussian mutation | 17.6 / 19.8 / 21.2 | 10/10 | 0/10 | 2.12 | 170 |
| PSO + our foresight | 16.9 / 19.1 / 19.7 | 10/10 | 0/10 | 2.52 | 168 |
| CMA-ES | 4.3 / 10.0 / 20.0 | 10/10 | 0/10 | 2.30 | 159 |
| NSGA-II | 4.3 / 7.1 / 13.9 | 10/10 | 0/10 | 1.97 | 154 |
| One factor for all thresholds | 9.7 / 9.7 / 9.7 | 10/10 | 0/10 | 1.16 | 8 |
| Threshold balancing | 0.0 / 0.0 / 0.0 | 10/10 | 0/10 | 0.00 | 6 |

| Method | Mean fitness | Standard deviation | Best fitness | Gap to best known % | Against AFDC % | Wilcoxon p |
|---|---:|---:|---:|---:|---:|---:|
| AFDC | 79.81 | 1.63 | 77.39 | 5.62 | reference | reference |
| DE | 82.89 | 3.12 | 75.92 | 9.69 | +3.85 | 0.0748 |
| PSO | 80.39 | 2.44 | 75.57 | 6.38 | +0.72 | 0.7598 |
| BO | 82.63 | 3.55 | 76.41 | 9.35 | +3.53 | 0.0748 |
| SG threshold | 99.73 | 0.18 | 99.48 | 31.98 | +24.96 | 0.0237 |
| Thresholds only | 81.94 | 0.52 | 80.76 | 8.44 | +2.67 | 0.0541 |
| Threshold and leak not paired | 79.40 | 1.44 | 78.17 | 5.08 | -0.51 | 0.9511 |
| Penalty instead of Deb's rules | 80.37 | 1.16 | 78.86 | 6.36 | +0.70 | 0.7866 |
| No foresight | 80.45 | 1.97 | 77.20 | 6.47 | +0.80 | 0.9511 |
| Gaussian mutation | 78.76 | 0.87 | 76.89 | 4.23 | -1.32 | 0.2662 |
| PSO + our foresight | 80.26 | 1.67 | 77.91 | 6.21 | +0.56 | 0.3081 |
| CMA-ES | 80.03 | 2.29 | 77.22 | 5.91 | +0.27 | 0.9188 |
| NSGA-II | 86.12 | 1.95 | 83.21 | 13.97 | +7.91 | 0.0237 |
| One factor for all thresholds | 90.32 | 0.00 | 90.32 | 19.52 | +13.16 | 0.0237 |
| Threshold balancing | 100.00 | 0.00 | 100.00 | 32.34 | +25.29 | 0.0237 |

Fitness: energy left on the calibration clips in % of the start, counting only tries that keep the accuracy floor and the firing band; lower is better. Best known: the best answer of any run. + is worse than AFDC. p: paired two-sided test over search seeds, Holm-corrected.
Seconds per search are for orientation only: several searches ran at once.

AFDC against each method: wins/ties/losses, Holm-corrected p, effect size (rank-biserial, 0 to 1). The tests cover the luck of the search on this one network. They say nothing about other networks.

| Method | Tries to goal | Saving on calibration clips | Saving on unseen clips | Accuracy lost on unseen clips |
|---|---:|---:|---:|---:|
| *Standard methods* | | | | |
| DE | 6/4/0, p=0.144, r=1.00 | 9/0/1, p=0.075, r=0.82 | 9/0/1, p=0.075, r=0.82 | 2/1/7, p=0.086, r=0.67 |
| PSO | 6/0/4, p=0.541, r=0.24 | 5/0/5, p=0.760, r=0.13 | 5/0/5, p=0.760, r=0.13 | 3/0/7, p=0.073, r=0.76 |
| BO | 6/3/1, p=0.144, r=0.86 | 8/0/2, p=0.075, r=0.78 | 8/0/2, p=0.075, r=0.78 | 1/0/9, p=0.032, r=0.93 |
| SG threshold | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| *AFDC with one part taken out* | | | | |
| Thresholds only | 6/4/0, p=0.180, r=1.00 | 9/0/1, p=0.054, r=0.93 | 9/0/1, p=0.054, r=0.93 | 0/0/10, p=0.029, r=1.00 |
| Threshold and leak not paired | 5/2/3, p=1.000, r=0.11 | 5/0/5, p=0.951, r=0.20 | 5/0/5, p=0.951, r=0.24 | 5/0/5, p=0.683, r=0.16 |
| Penalty instead of Deb's rules | 3/4/3, p=1.000, r=0.24 | 6/0/4, p=0.787, r=0.42 | 6/0/4, p=0.787, r=0.42 | 3/0/7, p=0.665, r=0.36 |
| No foresight | 6/2/2, p=1.000, r=0.39 | 6/0/4, p=0.951, r=0.27 | 6/0/4, p=0.951, r=0.27 | 2/0/8, p=0.370, r=0.60 |
| Gaussian mutation | 2/2/6, p=0.566, r=0.61 | 2/0/8, p=0.266, r=0.67 | 2/0/8, p=0.266, r=0.67 | 2/0/8, p=0.370, r=0.62 |
| *A standard method with our foresight* | | | | |
| PSO + our foresight | 4/4/2, p=0.208, r=0.62 | 6/0/4, p=0.308, r=0.38 | 6/0/4, p=0.308, r=0.38 | 2/0/8, p=0.126, r=0.56 |
| *Standard methods added later* | | | | |
| CMA-ES | 6/1/3, p=0.636, r=0.20 | 5/0/5, p=0.919, r=0.05 | 5/0/5, p=0.919, r=0.05 | 2/0/8, p=0.126, r=0.56 |
| NSGA-II | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| One factor for all thresholds | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |
| Threshold balancing | 6/4/0, p=0.144, r=1.00 | 10/0/0, p=0.024, r=1.00 | 10/0/0, p=0.024, r=1.00 | 0/0/10, p=0.024, r=1.00 |

## All networks: energy saved % / points of accuracy lost / median tries to goal

| Method | Network 1 | Network 2 | Network 3 | All searches |
|---|---:|---:|---:|---:|
| AFDC | 22.2 / 1.78 / 326 | 18.8 / 1.72 / 119 | 20.1 / 2.05 / 175 | 20.4 / 1.85 / 184 |
| DE | 18.8 / 1.39 / 1240 | 11.6 / 1.04 / 1240 | 17.0 / 1.77 / 1240 | 15.8 / 1.40 / 1240 |
| PSO | 22.1 / 1.83 / 461 | 17.8 / 1.57 / 321 | 19.6 / 1.74 / 310 | 19.8 / 1.71 / 330 |
| BO | 19.3 / 1.24 / 1240 | 15.3 / 1.36 / 810 | 17.3 / 1.49 / 1240 | 17.3 / 1.36 / 1240 |
| SG threshold | 8.1 / 0.29 / 1240 | 0.0 / 0.04 / 1240 | 0.3 / 0.08 / 1240 | 2.8 / 0.14 / 1240 |
| Thresholds only | 22.0 / 1.85 / 324 | 18.6 / 1.78 / 52 | 18.0 / 1.67 / 1240 | 19.5 / 1.77 / 324 |
| Threshold and leak not paired | 21.9 / 1.81 / 756 | 20.1 / 1.78 / 84 | 20.5 / 2.09 / 172 | 20.8 / 1.89 / 208 |
| Penalty instead of Deb's rules | 21.0 / 1.94 / 1240 | 18.1 / 1.70 / 110 | 19.6 / 1.94 / 364 | 19.6 / 1.86 / 354 |
| No foresight | 20.9 / 1.70 / 1240 | 18.9 / 1.71 / 224 | 19.5 / 1.80 / 488 | 19.8 / 1.74 / 413 |
| Gaussian mutation | 22.5 / 1.80 / 220 | 20.1 / 1.76 / 95 | 21.2 / 1.92 / 135 | 21.2 / 1.83 / 139 |
| PSO + our foresight | 21.6 / 1.86 / 906 | 18.7 / 1.74 / 94 | 19.7 / 1.94 / 1240 | 20.0 / 1.84 / 302 |
| CMA-ES | 22.7 / 1.58 / 374 | 15.8 / 1.42 / 425 | 19.9 / 1.82 / 405 | 19.5 / 1.60 / 425 |
| NSGA-II | 14.6 / 1.21 / 1240 | 14.2 / 1.21 / 1240 | 13.8 / 1.41 / 1240 | 14.2 / 1.28 / 1240 |
| One factor for all thresholds | 10.1 / 1.33 / 1240 | 9.5 / 0.54 / 1240 | 9.7 / 1.16 / 1240 | 9.7 / 1.01 / 1240 |
| Threshold balancing | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 | 0.0 / 0.00 / 1240 |

## Fashion-MNIST: other limits (network 1, searches 0 to 9)

| Limits | Method | Energy saved % | Accuracy lost (points) | Runs over the accuracy limit | Saving on calibration clips % | Tries to goal (median) | Energy budget met |
|---|---|---:|---:|---:|---:|---:|---:|
| Usual limits | AFDC | 22.2 ± 2.3 | 1.78 ± 0.20 | 10/10 | 22.3 ± 2.3 | 326 | 2/10 |
| Usual limits | DE | 18.8 ± 5.9 | 1.39 ± 0.40 | 8/10 | 18.9 ± 5.9 | 1240 | 0/10 |
| Usual limits | PSO | 22.1 ± 2.0 | 1.83 ± 0.39 | 9/10 | 22.3 ± 2.0 | 461 | 0/10 |
| Usual limits | BO | 19.3 ± 2.0 | 1.24 ± 0.46 | 6/10 | 19.4 ± 2.1 | 1240 | 0/10 |
| Accuracy limit 0.5 points | AFDC | 17.4 ± 2.2 | 1.64 ± 0.31 | 10/10 | 17.5 ± 2.2 | 46 | 0/10 |
| Accuracy limit 0.5 points | DE | 6.7 ± 3.8 | 0.51 ± 0.44 | 5/10 | 6.7 ± 3.9 | 1240 | 0/10 |
| Accuracy limit 0.5 points | PSO | 12.1 ± 4.6 | 0.78 ± 0.41 | 7/10 | 12.2 ± 4.7 | 159 | 0/10 |
| Accuracy limit 0.5 points | BO | 13.9 ± 3.8 | 0.83 ± 0.34 | 9/10 | 14.0 ± 3.8 | 466 | 0/10 |
| Accuracy limit 2 points | AFDC | 29.7 ± 1.6 | 2.53 ± 0.31 | 10/10 | 29.9 ± 1.6 | 108 | 10/10 |
| Accuracy limit 2 points | DE | 25.9 ± 2.0 | 2.30 ± 0.25 | 9/10 | 26.1 ± 2.0 | 871 | 8/10 |
| Accuracy limit 2 points | PSO | 26.9 ± 2.7 | 2.63 ± 0.30 | 10/10 | 27.1 ± 2.7 | 330 | 8/10 |
| Accuracy limit 2 points | BO | 25.9 ± 2.9 | 2.06 ± 0.36 | 7/10 | 26.0 ± 2.9 | 436 | 6/10 |
| Energy budget 0.6 | AFDC | 22.2 ± 2.3 | 1.78 ± 0.20 | 10/10 | 22.3 ± 2.3 | 32 | 0/10 |
| Energy budget 0.6 | DE | 12.0 ± 2.7 | 0.84 ± 0.30 | 3/10 | 12.1 ± 2.7 | 1240 | 0/10 |
| Energy budget 0.6 | PSO | 15.0 ± 5.6 | 1.23 ± 0.53 | 6/10 | 15.1 ± 5.6 | 175 | 0/10 |
| Energy budget 0.6 | BO | 18.2 ± 3.2 | 1.20 ± 0.37 | 7/10 | 18.3 ± 3.2 | 146 | 0/10 |
| Energy budget 0.9 | AFDC | 22.2 ± 2.3 | 1.78 ± 0.20 | 10/10 | 22.3 ± 2.3 | 100 | 10/10 |
| Energy budget 0.9 | DE | 18.3 ± 1.2 | 1.26 ± 0.34 | 8/10 | 18.4 ± 1.2 | 1240 | 10/10 |
| Energy budget 0.9 | PSO | 19.7 ± 1.5 | 1.74 ± 0.28 | 10/10 | 19.8 ± 1.5 | 372 | 10/10 |
| Energy budget 0.9 | BO | 22.0 ± 1.6 | 1.58 ± 0.32 | 10/10 | 22.1 ± 1.6 | 255 | 10/10 |
| No firing-rate check | AFDC | 21.5 ± 1.8 | 1.89 ± 0.22 | 10/10 | 21.6 ± 1.8 | 858 | 1/10 |

Usual limits: accuracy limit 1 point, energy budget 0.75 of the start. The goal is set by PSO, under the same limits where it ran.
AFDC does not use the energy budget, so its rows for other budgets are its searches under the usual limits.
Without the firing-rate check, 0 of 10 returned answers have a layer outside 2-35 %.
