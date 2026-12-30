# A bound across offsets and a sweep that attains it

[Experimental conventions](model.md)

Two different limits control the low momenta. The transverse matrix element limits how rapidly a single mode can flip. A logarithmic integral limits how well one field waveform can flip that mode at many possible offsets. The latter is related to energy bounds for selective pulses. We derive the precise version needed here because its normalization fixes the final coefficient.

## Surviving in the wrong basis state

Put $`s=\sin k`$, $`b=g+\delta-\cos k`$ and $`r=\sqrt{b^2+s^2}`$. The eigenvalue gap is $`4r`$. Let $`|-\rangle`$ be the negative Z eigenvector. For small k the initial ground vector is within $`O(k)`$ of this vector, up to phase. The final **excited** vector is also within $`O(k)`$ of it. Indeed at the two endpoints the longitudinal components have opposite signs with absolute values bounded away from zero uniformly over offsets. The tilt away from either pole is bounded by a constant times s.

Write $`U_\delta`$ for the mode propagator and $`P(\delta)=|\langle -|U_\delta|-\rangle|^2`$. Unitarity and the two vector bounds imply

```math
|p_k(g,\delta)-P(\delta)|\le C k .
```

In the interaction picture of the longitudinal field the generator has norm $`2s`$. The amplitude to reach the opposite pole from the negative pole is at most $`2Ts`$. Thus for $`0\lt k\le c/T`$, with c small, excitation probability is bounded below by a positive constant. Integration gives the $`1/T`$ floor, also for zero width.

## An integral that no pulse can exceed

Extend the offset variable in P to all real values. For every command,

```math
\int_{\mathbb R}-\log P(\delta)\,d\delta
\ \le\ 2\pi T s^2 .
```

Here and throughout, the logarithm is natural. Divide time into M equal intervals of length $`h=T/M`$. For each interval use the split propagator

```math
\exp\!\left(-2iZ\int_{\rm cell} b(t)\,dt\right)
 \exp(-2ihsX).
```

These products converge for each fixed offset even for an integrable command. In a cell interaction picture the rotated X differs from X by norm at most four times the integral of $`|b|`$ in that cell. Duhamel's estimate and telescoping give total error at most $`8sh\int_0^T|b(t)|\,dt`$.

Remove the diagonal phase of the negative pole in each step. In the ordered basis negative, positive the remaining diagonal is $`(1,c_j z)`$, with $`|c_j|=1`$ independent of offset and $`z=e^{-4i\delta h}`$. The negative-to-negative matrix entry is now a polynomial $`A_M(z)`$. On the unit circle it has modulus at most one. Its constant term is $`\cos(2hs)^M`$ because at $`z=0`$ the positive component is removed after every step.

For M large this constant is nonzero. The circular mean of $`\log |A_M|`$ is at least the logarithm of the modulus of its constant term, by Jensen's formula. Equivalently, factor the polynomial and use the circular mean $`\log\max(1,|u|)`$ for $`\log|z-u|`$. Zeros on the circle have integrable logarithms. Since one period in offset has length $`\pi/(2h)`$,

```math
\int_{-\pi/(4h)}^{\pi/(4h)}
-\log |A_M(e^{-4i\delta h})|^2\,d\delta
\le -\frac{\pi M}{h}\log\cos(2hs)
\longrightarrow 2\pi T s^2 .
```

Both the square of the amplitude and the conversion from phase to offset matter. The integrand is nonnegative. Apply Fatou's lemma first on each fixed compact interval, then increase the interval to the real line. This proves the integral bound without assuming a monotone sweep.

## From a logarithmic constraint to density

For positive width let the bar denote a uniform average over the allowed offsets. The arithmetic mean dominates the geometric mean. Using the integral constraint and only then the endpoint comparison gives, for small k,

```math
\overline{p_k}\ \ge\ \exp(-2\pi T\sin^2 k/w)-Ck .
```

The worst offset is at least the average after integrating over k. No offset is selected separately for each mode. For $`wT\ge1`$ put $`a=\sqrt{w/T}`$. Integration over $`0\lt k\le c a`$ already gives a constant times a. For the sharp lower bound set $`k=ax`$ and first integrate over $`0\lt x\le L`$ for arbitrary fixed L. After dividing the density by a the endpoint error is $`O(aL^2)`$. Taking the lower limit and then increasing L gives

```math
\liminf \frac{n_*(T,w)}a
\ge \frac1\pi\int_0^\infty e^{-2\pi x^2}\,dx
=\frac{1}{2\pi\sqrt2}.
```

This bound is uniform over the waveform. The same offset average applies to a mixture of waveforms by linearity.

## Spending time near every possible crossing

Now take $`a=\max(1/T,\sqrt{w/T})`$ and $`A=\max(1,(wT)^{1/4})`$ for all widths. Put

```math
J=[1-w/2-aA,\ 1+w/2+aA],\qquad
v(g)=C_T a^2\left(1+\frac{\mathrm{dist}(g,J)}a\right)^{5/4}.
```

Start at 2 and use $`\dot g=-v(g)`$ down to zero. The extra width $`aA`$ tends uniformly to zero so J lies inside the sweep for large T. Choose

```math
C_T=\frac{1}{Ta^2}\int_0^2
\left(1+\frac{\mathrm{dist}(g,J)}a\right)^{-5/4} dg .
```

This sets the duration exactly. The numerator integral lies between $`w+2aA`$ and $`w+2aA+8a`$ by integrating the tails on half-lines. If $`wT\le1`$ then $`Ta^2=a`$. Otherwise $`Ta^2=w`$ and $`aA/w=(wT)^{-1/4}`$. Hence $`C_T`$ is bounded above and below by positive numerical constants and tends to one if $`wT\to\infty`$. The exponent 5/4 permits short tails in time while keeping transition probabilities integrable in scaled momentum.

## Controlling the modes away from zero

Let $`\theta`$ be the polar angle of the vector $`(s,0,b)`$. It increases monotonically through less than $`\pi`$. In the instantaneous eigenbasis, after removing dynamical phases, the ground and excited amplitudes obey the two coupled equations with off-diagonal modulus $`\dot\theta/2=vs/(2r^2)`$ and oscillatory factors $`e^{\pm i\Phi}`$, $`\dot\Phi=4r`$. This follows by differentiating the basis rotation about Y through angle $`\theta`$. The integral for a transition from an initial eigenstate can be integrated by parts using $`\partial_t e^{i\Phi}=4ir e^{i\Phi}`$. On any subinterval its modulus is bounded by

```math
h_{\rm start}+h_{\rm end}+\mathrm{Var}(h)+
 \tfrac{\pi}{2}\sup h,\qquad
 h=\frac{vs}{8r^3}.
```

The derivative falling on the other amplitude costs at most $`\int\dot\theta/2\le\pi/2`$. Variation is along the sweep. It is at most a constant times the supremum. Inside J there is at most one extremum. On either outer piece the equation for an extremum after logarithmic differentiation is
$`5\,\mathrm{dist}'(g,J)\,r^2=12 b(a+\mathrm{dist}(g,J))`$, a quadratic with at most two roots. The joins are continuous. The same estimates apply to subintervals by restriction.

For small positive k, $`r\ge s\ge c k`$ and

```math
\mathrm{dist}(g,J)\le |g+\delta-1|
 \le |b|+1-\cos k\le C r.
```

For $`k\ge a`$ in this small-momentum range it follows that $`v\le C a^{3/4}r^{5/4}`$ and $`h\le C(a/k)^{3/4}`$. On any remaining range bounded away from zero, r has a strictly positive uniform minimum. Indeed a zero would require $`k=\pi`$ and actual field −1, which the constructed sweep never reaches. There $`h=O(a^{3/4})`$. Squaring the amplitude bound and including the trivial estimate yields

```math
p_k(g,\delta)\le C\min\{1,(a/k)^{3/2}\}
\quad (0\lt k\lt\pi).
```

Integrating proves the uniform upper order. The bound also controls all large scaled momenta in the limit below.

## The constant at large calibration width in units of inverse time

Suppose $`wT\to\infty`$, and fix $`x\gt0`$ with $`k=ax`$. The mode crosses at commanded field $`g_*=\cos k-\delta`$. Its distance to either end of J is at least $`aA-(1-\cos k)`$, which divided by a diverges uniformly in the offset. On the linear segment center time at this crossing and rescale by $`u=a(t-t_*)`$. The Schrödinger equation becomes

```math
i\,\partial_u\psi=2\left[-C_T u Z+
                 \frac{\sin(ax)}{a} X\right]\psi .
```

On every fixed interval $`[-L,L]`$ it converges uniformly to the equation with coefficients 1 and x. Duhamel's estimate gives convergence of its propagators and the endpoint eigenvectors converge for fixed positive x. To control the rest of the sweep, at the two scaled times $`\pm L`$ the longitudinal field has magnitude $`C_T a L`$. On the incoming and outgoing outer intervals the total change of polar angle is thus at most $`2\arctan(\sin(ax)/(C_T a L))`$. The change in either eigenstate amplitude in the dynamical phase frame is bounded by half this angle change. Therefore truncating to $`[-L,L]`$ with instantaneous initial and final tests costs $`O(x/L)`$ in probability, uniformly in offset. The same argument controls the tails of the limiting equation. Large dynamical phases in those tails cannot change this estimate.

The full-line Landau–Zener formula for $`\beta u Z+\Delta X`$ gives excitation probability $`e^{-\pi\Delta^2/|\beta|}`$ starting in the ground state. Here $`|\beta|=2`$ and $`\Delta=2x`$, giving $`e^{-2\pi x^2}`$. This is the only infinite-time crossing formula used in the construction. Extend the scaled integrand by zero beyond $`\pi/a`$. The preceding integrable bound applies to the supremum over offsets, so dominated convergence gives the matching density coefficient even for the worst offset.

The calibrated case and the broad-uncertainty case require different allocations of time. With a precisely known crossing the sweep need only slow within order $`1/T`$ of it. When $`wT`$ diverges, the sweep spends almost the entire duration on a linear ramp across the uncertainty interval. The integral constraint shows why adding excursions or interference pulses cannot improve its leading worst-case density.

[Assumptions and claim](model.md) · [Finite tests](../verification/README.md) · [Sources](../references/README.md)
