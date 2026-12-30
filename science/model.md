# Calibration limits for Ising quenches

## Physical experiment

In the homogeneous transverse-field Ising chain take nearest-neighbor coupling and Planck's reduced constant equal to one. The commanded field is $`g(t)`$, and the field in the Hamiltonian is $`g(t)+\delta`$. The offset is fixed during a run, unknown to the controller and common to all sites. Only its range $`[-w/2,w/2]`$ is given, with $`0\le w\le1/2`$.

We use the standard thermodynamic pair sectors. For each positive momentum $`0\lt k\lt\pi`$ the even pair evolves under

```math
H_k(t)=2\left[(g(t)+\delta-\cos k)Z+\sin k\,X\right].
```

Here X and Z are Pauli matrices. The source supplies the ground state at commanded field 2, including the actual offset. Charge duration T for the sweep to commanded field 0. Let $`p_k(g,\delta)`$ be the probability of the excited eigenstate at that actual endpoint. The score is the density

```math
n(g,\delta)=\frac{1}{\pi}\int_0^\pi p_k(g,\delta)\,dk .
```

Each excited pair contributes two quasiparticles, which fixes the normalization. At zero offset the final density also counts Ising domain walls. At a nonzero final field this project scores quasiparticles in the actual final basis.

One open-loop command controls all modes. It may be any real integrable function on the interval with the specified endpoint values, including jumps, reversals or excursions outside the endpoint range. There are no intermediate measurements, extra Hamiltonian controls, separate calibration runs or additional probes of the field. Isolated endpoint values specify the preparation and test even for discontinuous commands. The thermodynamic limit precedes the long-time limit.

## Optimal error

Define $`n_*(T,w)=\inf_g\sup_{|\delta|\le w/2}n(g,\delta)`$. Uniformly in the stated widths for sufficiently large T,

```math
n_*(T,w)=\Theta\!\left(\max\{T^{-1},\sqrt{w/T}\}\right).
```

For every sequence with $`T\to\infty`$ and $`wT\to\infty`$,

```math
\frac{n_*(T,w)}{\sqrt{w/T}}\longrightarrow
\frac{1}{2\pi\sqrt2}.
```

The same conclusions hold if an independent random seed selects the command and the worst offset scores its expected density. The proof uses lower bounds averaged over offsets and a deterministic upper bound.

For example, a width of order $`T^{-1/2}`$ permits density of order $`T^{-3/4}`$. Achieving order $`T^{-1}`$ requires calibration to width $`O(T^{-1})`$ and no better scaling of precision is needed. The theorem leaves the exact multiplier at bounded $`wT`$ open.

[Proof and interpretation](result.md) · [Sources](../references/README.md)
