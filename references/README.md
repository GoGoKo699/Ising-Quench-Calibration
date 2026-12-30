# Sources and scope

## Starting point

[Jacek Dziarmaga, *Dynamics of a Quantum Phase Transition and Relaxation to a Steady State*, v4](https://arxiv.org/abs/0912.4034v4), sections 2.9, 2.11 and 2.13.1, develops the Landau–Zener crossing, the decomposition into momentum pairs and the Ising excitation count.

## Related results

- [Wu, Nanduri and Rabitz, *Optimal suppression of defect generation during a passage across a quantum critical point*](https://arxiv.org/abs/1409.1622v3), including Appendix B, studies finite-size control, power-law ramps and robustness tests. Here the same unknown additive offset applies throughout a run and the converse allows all integrable commands.
- [Kou et al., *Optimized adiabatic-impulse protocol preserving Kibble-Zurek scaling with attenuated anti-Kibble-Zurek behavior*](https://arxiv.org/abs/2601.21435v2), equations (19)–(23) and Appendix C, combines a linear central ramp with faster outer evolution. Its excitation normalization and the linear-ramp coefficient are inherited. The minimax question here sets the width of the slow interval through calibration uncertainty.
- [C. L. Epstein, *Minimum energy pulse synthesis via the inverse scattering transform*](https://doi.org/10.1016/j.jmr.2003.12.014), relates selective-pulse energy to the magnetization profile through inverse scattering. The logarithmic offset bound used here is a pulse-energy constraint of that kind. The split-step proof derives it directly in the present conventions.
- [Noisy Ising Defect Floor](https://github.com/GoGoKo699/Noisy-Ising-Defect-Floor/blob/7b4178ef8e807427c1ba9fda4ac0f36cfb512c93/README.md) treats layerwise depolarization and a symmetric local circuit. [Ising Annealing Control Threshold](https://github.com/GoGoKo699/Ising-Annealing-Control-Threshold/blob/6915f1b0f2d07ffcf11cafb3963bc146d3e15eda/README.md) studies site-dependent control contrast and a pinned chain. The uniform, closed chain here has a common calibration error and no independent site controls.

The [derivation](../science/result.md) identifies the assumptions needed to apply these results. This comparison is selective.
