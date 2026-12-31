# A cube-root floor for an uncalibrated noisy Ising sweep

Consider the thermodynamic transverse-field Ising chain in coupling and time units equal to one. The commanded field goes from 2 to 0 with a fixed unknown additive offset $`|\delta|\le1/8`$. Supply the ground state at the actual initial field. Independently replace each spin by the maximally mixed state at Poisson rate $`p`$. Allow any real integrable spatially uniform open-loop field and duration $`T`$, with no auxiliary controls. Score the final quasiparticle density in the **actual** endpoint basis.

**The optimal worst-offset density is of order $`p^{1/3}`$ as $`p\downarrow0`$.** A linear ramp of duration $`p^{-2/3}`$ suffices. The converse also allows a random choice of command and duration independent of the offset.

## A closed evolution for the score

Use the circle of momenta $`k`$ with normalized integral denoted by brackets. In a fixed pair basis set

```math
h=(\sin k,0,g(t)+\delta-\cos k),\quad r=|h|,\quad a=-h/r.
```

The ground-state Bloch direction is $`a`$ for pair Hamiltonian $`2h\cdot\sigma`$. Let $`v`$ denote the corresponding covariance vector. Its initial value is $`a(0)`$ and the score is $`(1-\langle a(T)\cdot v(T)\rangle)/2`$. The equations are

```math
\partial_t v=4h\times v-p(1+|D_k|)v,\qquad
|D_k| e^{ilk}=|l|e^{ilk}.
```

Here is why these formulas still work after mixing the state. In Jordan–Wigner variables use the expectation of the pair Pauli operators, extended by zero on the odd pair sector. In particular the longitudinal component uses total pair occupation minus one, and the other two are the real and imaginary pair creation and annihilation combinations with axes chosen for the displayed Hamiltonian. The odd sector has one excitation in any pair basis. Thus the expected excitation count per pair is $`1-a\cdot v`$ even on odd states. The Hamiltonian commutator rotates this vector independently of higher moments.

Every Fourier coefficient at nonzero separation $`l`$ is a combination of fermion bilinears whose spin strings have two nonidentity endpoints and $`|l|-1`$ intervening parity factors. At zero separation the centered occupation is a single-site Pauli and the on-site pairing vanishes. Each nonidentity factor contributes rate $`p`$. This gives the multiplier above without a Gaussian state assumption. One may take the bulk limit on each finite string first. The initial and endpoint symbols have nonzero uniform gaps, so Fourier truncations approximate those observables. The closed equation is unique by the contraction semigroup of the multiplier and the integrable bounded rotation term at each fixed duration.

A noise step of length $`s`$ is multiplication by $`e^{-ps}`$ followed by convolution with a wrapped centered Cauchy variable of scale $`ps`$, by its Fourier coefficients. Alternating exact noise and rotation steps converges to the equation. For example, first use a piecewise constant field and the product formula, then approximate an integrable field in time by such fields. The accumulated rotation error is bounded by four times the field error in $`L^1`$. Consequently $`|v(T)|\le e^{-pT}`$ and the density is at least $`(1-e^{-pT})/2`$ at every offset. At zero offset this is the domain-wall bound also obtained by iterating the product depolarization entropy inequality on infinitesimal layers. The covariance proof supplies it directly.

## Short sweeps cannot cover the uncertainty

Fix a small constant $`b\gt0`$, and put $`u=b/\sqrt{1+T}`$. If $`pT\ge u/10`$, the preceding lower bound already gives order at least $`u`$. Otherwise use the split products above. For final $`0\le k\le u`$ each product, apart from the scalar attenuation, averages pure Bloch trajectories with successive momenta obtained by adding independent Cauchy increments backwards from $`k`$. With probability at least one half all partial sums have absolute value at most $`u`$ before wrapping. Indeed symmetry bounds the probability of exceeding $`u`$ by twice the final tail probability, by conditioning at the first exit and requiring the remaining sum to have the same sign. The final sum has Cauchy scale $`pT`$.

On every such path all momenta have magnitude at most $`2u`$. The initial ground vector and final excited vector are within $`O(u)`$ in norm of the negative Z pole up to phase, uniformly in offset. Let $`P(\delta)`$ be the survival probability of that pole through the trajectory. For its prescribed momentum path,

```math
\int_{\mathbb R}-\ln P(\delta)\,d\delta
\le 2\pi\int_0^T \sin^2 k(t)\,dt\le 8\pi b^2.
```

To see the first inequality, subdivide equal product cells further into steps of size $`s`$. Split each step into a transverse pulse and diagonal phase, removing the negative-pole scalar phase. The survival amplitude is a polynomial in $`z=e^{-4is\delta}`$, bounded by one on the circle, with constant coefficient $`\prod_j\cos(2s\sin k_j)`$. The other diagonal phases are independent of offset. Jensen's formula and the period $`\pi/(2s)`$ bound the integral over one centered period by $`-(\pi/s)\sum_j\ln|\cos(2s\sin k_j)|`$. Refining gives the integral bound by Fatou's lemma. The splitting converges for integrable fields by the same approximation as above.

Average over the **same** uniform offset interval of width $`1/4`$ for every trajectory and momentum. The conditional average excitation is at least $`e^{-32\pi b^2}-O(u)`$ by the arithmetic-geometric mean inequality, positive uniformly for sufficiently small $`b`$. Scalar attenuation mixes this score with $`1/2`$. Other paths contribute nonnegatively. Passing to the product limit gives an offset-averaged lower bound of order $`u`$. Together with the attenuation bound, splitting at $`T=p^{-2/3}`$ gives the claimed floor. This argument precedes averaging over any randomized controls.

## A ramp with a length-sensitive noise estimate

Take $`g=2-2t/T`$ and $`w=T^{-1/2}`$ for large $`T`$. Test the evolved symbol against

```math
A=\chi(r/w)(a+B),\qquad B=-\frac{h\times\partial_t a}{4r^2}.
```

The smooth cutoff $`\chi`$ is zero up to argument one and one from argument two onwards, with bounded derivative. It removes the only possible degeneracy. Since $`4h\times B=\partial_t a`$,

```math
\frac{d}{dt}\langle A\cdot v\rangle
=\langle[\chi\partial_t B+(\partial_t\chi)(a+B)]\cdot v\rangle
-p\langle [(1+|D_k|)A]\cdot v\rangle .
```

At both endpoints $`\|A-a\|_1=O(1/T)`$ by the fixed gaps. Differentiation gives $`|B|\le C/(Tr^2)`$ and $`|\partial_t B|\le C/(T^2r^3)`$. Near zero momentum $`r^2`$ is comparable to $`k^2+x^2`$ with $`x=g+\delta-1`$, by $`r^2=\sin^2 k+(x+1-\cos k)^2`$. Elsewhere it is uniformly bounded below. On the cutoff transition $`|a+B|=O(1)`$ and $`|\partial_t\chi|=O(1/(Tw))`$. Its support has area $`O(Tw^2)`$ in time and momentum, costing $`O(w)`$. Integrating in polar coordinates in the $`(x,k)`$ plane gives

```math
\int_0^T\|\chi\partial_t B\|_1\,dt
\le \frac{C}{T}\left(1+\int_{c w}^1 y^{-2}\,dy\right)=O(w).
```

For the noise term, $`A`$ is uniformly bounded. On the retained region $`|\partial_k a|\le C/r`$ and $`|\partial_k B|\le C/(Tr^3)\le C'/r`$. The transition derivative costs $`O(1/w)`$ there, also $`O(1/r)`$ on its support. Therefore by Parseval and Cauchy–Schwarz,

```math
\||D_k|A\|_1\le\|\partial_k A\|_2
\le C(1+(|x|+w)^{-1/2}).
```

Indeed on the support $`r^2\ge c(k^2+x^2+w^2)`$ near zero, and the inverse of this quadratic integrates in momentum to order $`1/(|x|+w)`$. The displayed bound integrates in time to $`O(T)`$ uniformly in offset. With $`|v|\le1`$ the total density is thus $`O(T^{-1/2}+pT)`$, proving the upper bound. Testing the moving covariance avoids charging a worst-case string length for the whole ramp.

For related restricted control families see [Wu, Nanduri and Rabitz](https://arxiv.org/abs/1409.1622) and [Kou et al.](https://arxiv.org/abs/2601.21435). Here the noise acts on physical spins throughout a spatially uniform experiment. No assumption that the noise independently depolarizes momentum pairs is used.

## Reproducing the example

Run `python3 verification/check_noisy_sweep.py` from the repository root. The [check](../verification/check_noisy_sweep.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Ising-Quench-Calibration/tree/da60af5ea2ecfa8f423a8589cf46eb3a69b738f9/science) and the [second model](https://github.com/GoGoKo699/Noisy-Ising-Defect-Floor/tree/7b4178ef8e807427c1ba9fda4ac0f36cfb512c93/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
