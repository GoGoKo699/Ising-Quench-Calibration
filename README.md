# Calibration limits for Ising quenches

**How precisely must an Ising quench be calibrated?** A controller has time T to cross a quantum critical point. The transverse field has an unknown fixed offset in an interval of width w. Even allowing reversals and arbitrarily strong pulses, the smallest worst-case final quasiparticle density has order **max{1/T, √(w/T)}**. If wT grows without bound, the sharp multiplier of √(w/T) is approximately **0.11254**. A single monotone sweep attains it.

[Physical setting and result](science/model.md) · [Derivation](science/result.md) · [Related work](references/README.md)

## [A noisy sweep with an uncertain crossing](science/noisy-sweep.md)

With local replacement noise of rate p and a fixed unknown offset in [−1/8, 1/8], the minimax excitation density scales as p^(1/3). A linear ramp lasting p^(−2/3) attains the order. The [joint analysis](science/noisy-sweep.md) connects this model with [Noisy-Ising-Defect-Floor](https://github.com/GoGoKo699/Noisy-Ising-Defect-Floor).

## How to study the result

Start with a single pair. Its off-diagonal coupling is twice the sine of momentum. A small momentum means a slow flip, and a field offset moves the crossing without changing that coupling. The main step is to bound how much one pulse can suppress survival across an entire interval of offsets. The final observable uses the actual endpoint eigenstates.

Follow the [source guide](learning/BRIDGE.md) and the [thirty milestones](learning/MILESTONES.md). The [retrieval guide](llms.txt) identifies the authoritative pages.

## Check a finite case

Run `python3 verification/verify.py` from the repository root with NumPy installed. The check integrates the logarithmic survival of a finite pulse sequence, tests the exact schedule duration for several calibration widths and evolves the scaled two-level crossing directly. See the [verification notes](verification/README.md) for the scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
