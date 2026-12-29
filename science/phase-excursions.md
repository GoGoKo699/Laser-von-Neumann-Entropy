# What a hidden half turn costs

[Matched laser spectra](telegraph-phase.md) · [Full trine memory proof](https://github.com/GoGoKo699/Trine-Pulse-Memory-Benchmark/blob/ac0691f7ec61c06dcb0eed6aed5fb91420481ec9/science/moving-phase.md) · [Finite checks](../verification/check_excursions.py)

Wiener and telegraph beams have different entropy laws. Can either phase law sustain a linear rate of accurate returns from a classical memory? For weak trine pulses, **both laws exclude a positive linear yield at vanishing accepted loss** when the common carrier linewidth scales as the square of brightness. Both allow any prescribed smaller order. The mechanism is a local phase change that can be hidden in the source statistics.

## From the laser to the pulse train

Sample the phase at unit intervals and prepare a fresh two-mode coherent state per slot. The initial phase is uniform. The increments are independent, either Gaussian with variance $`\kappa`$ or $`\pi`$ times a Poisson count of mean $`\kappa/4`$. Both give the carrier factor $`\mathbb E e^{i(\phi_{j+d}-\phi_j)}=e^{-\kappa|d|/2}`$.

Write $`\omega=e^{2\pi i/3}`$. The slot amplitude is $`\sqrt\mu\,e^{i\phi_j}u_x`$, with $`u_x=(\omega^x,\omega^{-x})/\sqrt2`$ and fresh independent uniform trine labels. For a fixed label sequence the optical coherence matrix between two slots has the common carrier factor times the corresponding polarization outer product and $`\mu`$. After averaging labels it vanishes between distinct slots because $`\mathbb E u_x=0`$. On a single slot the matrix is $`\mu I/2`$. Direct total counts are independent Poisson variables of mean $`\mu`$. The Lorentzian comparison in the [beam model](telegraph-phase.md) concerns the unmodulated carrier. The continuous field entropy formulas do not evaluate this new memory task.

## Two exact changes of path law

Fix a plateau of $`m\ge1`$ consecutive slots. Add a phase of $`\pi`$ throughout it, using the $`m`$ increment edges entering it and the $`m`$ edges leaving it for the transitions. Outside the plateau and its two transitions the phase is unchanged modulo $`2\pi`$. One may extend the stationary source beyond either train boundary and ignore the extra slots. Compute the likelihood ratio $`Z`$ of the modified law relative to the original on the underlying increments. Passing to the observed interval can only decrease its second moment by conditional Jensen.

**Wiener.** For the ramp vector, shift the increments by $`h_j=+\pi/m`$ on each entering edge and $`h_j=-\pi/m`$ on each leaving edge. For the resulting shift vector $`h`$ and the argument $`g`$ of unwrapped Gaussian increments, dividing the two densities and applying the Gaussian exponential moment gives

```math
Z=\exp\left(\frac{h\cdot g}{\kappa}-\frac{\|h\|^2}{2\kappa}\right),
\qquad C_{\rm W}=\mathbb E Z^2=\exp\left(\frac{2\pi^2}{\kappa m}\right).
```

**Telegraph.** Independently add one flip on a uniformly chosen edge of each transition. At a prescribed edge with resulting count $`k`$, the likelihood ratio is $`k/(\kappa/4)`$ by the Poisson recurrence, including zero for $`k=0`$. Averaging over the chosen edge gives the total count divided by its mean. The two totals $`N_-,N_+`$ are independent Poisson variables of mean $`a=m\kappa/4`$ under the original law. Hence

```math
Z=N_- N_+/a^2,\qquad
C_{\pi}=\mathbb E Z^2=(1+1/a)^2.
```

A fixed pair of edges would cost $`(1+4/\kappa)^2`$. The random locations keep the cost bounded at fixed positive $`m\kappa`$. Neither the phase nor the inserted changes are given to the receiver.

## Why selecting the returns still fails at linear yield

Allow a joint measurement of the train, classical storage and preparation of qubits on a chosen subset. Only an independent oscillator may serve as a phase standard. Let $`R,L`$ be expected returns and total marginal infidelity divided by train length. Guess the trine label with largest overlap with each returned state. A mistake costs at least $`1/4`$ infidelity, so the expected mistakes per input satisfy $`D\le4L`$.

The [trine proof](https://github.com/GoGoKo699/Trine-Pulse-Memory-Benchmark/blob/ac0691f7ec61c06dcb0eed6aed5fb91420481ec9/science/hidden-change.md) takes the likelihood cost above as input. Purify the labels in an inaccessible register. A Fock term with occupations $`r,s`$ carries Fourier index $`r-s\bmod 3`$. Compensating the phase change on nonzero indices cancels it exactly in vacuum and at one photon. The first possible mismatch costs order $`\mu^2`$ per slot. Yet the compensation on the plateau maps a correct label ray to one of absolute overlap $`1/3`$ with it. To count simultaneous returns the proof tests each accepted slot's nonzero index against the label error at its cyclic successor, treating single returns separately. Clipping the shifted error contribution at the photon budget before Cauchy–Schwarz gives, with the corresponding $`C`$,

```math
R\le 8D+\sqrt{27 C\mu D}+54m\mu^3+36\mu^2.
```

Set $`\kappa=c\mu^2`$, $`c\gt0`$, and $`m=\lfloor\delta/\mu^2\rfloor`$ for fixed $`\delta\gt0`$. On any subsequence with $`R\ge b\mu`$ for fixed $`b\gt0`$, divide by $`R`$ and take $`\mu\to0`$ with $`L/R\to0`$. This forces $`1\le54\delta/b`$, impossible for small $`\delta`$.

## What rare pilots can buy

Alternate $`M=\lfloor\mu^{-2}\rfloor`$ pilots with $`M`$ data pulses. Measure the symmetric and antisymmetric combinations in each pair $`(10,02)`$ and $`(01,20)`$ of Fock states, scoring $`X=+1,-1`$ respectively and zero elsewhere. The [coherent-state expansion](https://arxiv.org/pdf/1110.3234#page=7) of Weedbrook et al., §II.B.2, Eqs. (29)–(30), gives

```math
\mathbb E[X\mid\phi]=e^{-\mu}\mu^{3/2}\cos\phi,\qquad
\mathbb E[X^2\mid\phi]=e^{-\mu}(\mu+\mu^2/4).
```

On the time scale $`t=j\mu^2`$, use a single path with variance rate $`c`$ or flip rate $`c/4`$. Given that path, $`Y=\sqrt\mu\sum X`$ converges to a unit-variance normal with mean $`A=\frac12\int_0^2\cos\phi(t)\,dt`$. The mean is a Riemann sum, variances add to one in the limit and the centered summands vanish uniformly.

For weak pulses measure each data slot with three rank-one effects $`|v_j\rangle\langle v_j|`$, completing the measurement by abstention. In the vacuum and two one-photon coordinates use

```math
v_j=\frac{1}{\sqrt3}\left(\sqrt{\mu/2},\omega^j,\omega^{-j}\right),\quad j=0,1,2.
```

Prepare $`u_j`$ for click $`j`$ only if $`Y\gt H`$. Per data pulse the click probability is $`3\mu e^{-\mu}/2`$ with conditional loss $`(1-\cos\phi)/3`$. Thus for fixed $`H`$, counting pilots, $`R/\mu\to(3/4)\Pr(A+G\gt H)`$ and $`L/R\to\mathbb E[1-A\mid A+G\gt H]/3`$ for an independent standard normal $`G`$. Both paths can stay arbitrarily close to zero with positive probability. Gaussian tail ratios therefore concentrate accepted blocks at $`A=1`$ as $`H\to\infty`$. Increasing the threshold sufficiently slowly, then thinning clicks, realizes any positive prescribed $`o(\mu)`$ yield on sufficiently long trains as brightness vanishes. This conclusion does not compare the finite-error tradeoffs.
