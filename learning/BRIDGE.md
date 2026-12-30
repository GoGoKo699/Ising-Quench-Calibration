# From the source to the experiment

[Jacek Dziarmaga, *Dynamics of a Quantum Phase Transition and Relaxation to a Steady State*, v4](https://arxiv.org/abs/0912.4034v4), sections 2.9, 2.11 and 2.13.1, develops the Landau–Zener crossing, the decomposition into momentum pairs and the Ising excitation count.

Start with a single pair. Its off-diagonal coupling is twice the sine of momentum. A small momentum means a slow flip, and a field offset moves the crossing without changing that coupling. The main step is to bound how much one pulse can suppress survival across an entire interval of offsets. The final observable uses the actual endpoint eigenstates.

## Work through the argument

Begin with the [model](../science/model.md) and the background part of the [map](MILESTONES.md). Relate the transverse matrix element to small positive momentum. In the [derivation](../science/result.md), recover the no-flip path by setting the offset phase variable to zero. Then reproduce the [small case](../verification/README.md).

**How precisely must an Ising quench be calibrated?** A controller has time T to cross a quantum critical point. The transverse field has an unknown fixed offset in an interval of width w. Even allowing reversals and arbitrarily strong pulses, the smallest worst-case final quasiparticle density has order **max{1/T, √(w/T)}**. If wT grows without bound, the sharp multiplier of √(w/T) is approximately **0.11254**. A single monotone sweep attains it.
