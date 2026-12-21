# Colored frequency noise changes the entropy-flow exponent

## Model and theorem

Retain the constant-flux conditional coherent beam of the [Wiener model](beam-state.md), but take the instantaneous frequency $`\nu`$ to be a stationary Ornstein–Uhlenbeck (OU) process:

```math
\begin{aligned}
d\nu&=-\kappa\nu\,dt+\sqrt{D}\,dW,\\
\phi(t)&=\theta+\int_0^t\nu(s)\,ds,\\
\beta_\phi(t)&=\sqrt F e^{i\phi(t)}.
\end{aligned}
```

All three parameters $`F,\kappa,D`$ are positive. The initial frequency has variance $`D/(2\kappa)`$, the initial phase is independent and uniform modulo $`2\pi`$, and nats are used. This is the low-pass Gaussian frequency-noise model of Kippenberg, Schliesser and Gorodetsky (New J. Phys. 15, 015019 (2013), Eq. (4)), with parameters matched by $`\kappa=\gamma_c`$ and $`D=2\Gamma_L\gamma_c^2`$ in their phase-variance convention. It is not a model of arbitrary real laser spectra or amplitude noise.

Let $`s(F,\kappa,D)`$ (the colored model's $`s_1`$) be the long-time von Neumann entropy per unit time, taking the time limit first for each fixed parameter triple. Define the positive bandwidth $`b`$ and the dimensionless parameter $`\tau`$ by

```math
b^2(b^2+\kappa^2)=4FD,\quad \tau=\frac{b^2}{b^2+\kappa^2}.
```

Using $`h(z)=g((\sqrt{1+z^2}-1)/2)`$, $`g(n)=(n+1)\log(n+1)-n\log n`$ from the existing Gaussian entropy account, put

```math
J(\tau)=\frac1\pi\int_0^\infty
 h\!\left(\frac{1}{\sqrt{\tau u^4+(1-\tau)u^2}}\right)du.
```

**Theorem.** For every positive triple, $`s\le bJ(\tau)`$. Along every sequence of triples with $`F/b\to\infty`$,

```math
\frac{s}{b}-J(\tau)\longrightarrow0.
```

No independence of the full Poisson-mode amplitude vector is assumed. In particular, fixing positive $`\kappa,D`$ and increasing $`F`$ gives

```math
\begin{aligned}
s&\sim C_4(FD)^{1/4},\\
C_4&=\frac{\sqrt{2}}\pi\int_0^\infty \frac{t}{\sinh^{3/2}t}dt\\
&=1.198140234735592\ldots.
\end{aligned}
```

The white-frequency-noise limit recovers the Wiener entropy coefficient. More concretely define the long-time phase diffusion rate $`\ell=D/\kappa^2`$ (not necessarily the optical FWHM). For $`\kappa/\sqrt{F\ell}\to\infty`$ and $`F/\ell\to\infty`$, $`b\sim2\sqrt{F\ell}`$, $`\tau\to0`$, and $`s\sim(\pi/2)\sqrt{F\ell}`$. At fixed positive $`\kappa,\ell`$ and growing flux the colored beam instead has $`s\sim C_4(F\ell\kappa^2)^{1/4}`$. Thus the entropy-rate ratio to a Wiener beam with the same long-duration phase variance rate and photon flux tends to zero. Both have Poisson photon counting. They are not asserted to have identical line shapes or linewidths: in the colored case the unwrapped phase increment variance is

```math
\mathrm{Var}(\phi(t)-\phi(0))=\frac{D}{\kappa^2}
\left(t-\frac{1-e^{-\kappa t}}{\kappa}\right).
```

The distinction stems from the high-frequency tail of the phase covariance, not a different low-frequency phase diffusion coefficient.

## Exact covariance-to-entropy reduction

Pin the initial phase to zero first, leaving the initial frequency stationary. The resulting real phase process on a finite interval has a continuous Gaussian covariance kernel $`C_\phi`$. In the original Poisson configuration representation, Gaussian averaging replaces the two-configuration phase difference by

```math
K(x,y)=\exp\left[-\tfrac12\sum_{p\in x-y}\sum_{q\in x-y}c_p c_q C_\phi(p,q)\right],
```

where the sums are over the signed difference of configurations, with signs $`c_p`$. If $`u_j`$ and $`\zeta_j`$ are orthonormal eigenfunctions and eigenvalues of the covariance operator (equivalently use a real Gaussian-kernel feature representation), the auxiliary coherent amplitudes are

```math
A_j(x)=\sqrt{\zeta_j}\int_0^T u_j(t)[d\Pi_x(t)-Fdt].
```

The continuous positive covariance admits its Mercer expansion on the compact interval; its trace is finite. Hence the kernel is the exact coherent Gram, the auxiliary mixture has the same nonzero spectrum as the pinned field, and the centered amplitude variances are $`F\zeta_j`$. This is the existing beam state's spectral identity, applied to the new covariance. For each mode, Gaussian maximum entropy at fixed covariance gives the bound $`h(2\sqrt{F\zeta_j})`$. Trace-class projection, subadditivity and entropy lower semicontinuity give the full series upper bound, as in the existing Wiener account.

The initial uniform phase dephases total photon number with a Poisson outcome. Its extra entropy lies in $`[0,H(\mathrm{Poisson}(FT))]`$, which is sublinear in $`T`$. Stationarity of the unconditional field follows because a uniform independent phase remains uniform conditional on the whole frequency path after any time shift, and the frequency process is stationary. Therefore subadditivity and the locally bounded finite-interval entropy upper bound proved below establish existence of `s`; it equals the pinned rate. All asymptotics below refer to that rate, not a finite-time Gaussian approximation.

## Fourth-order covariance precision and eigenvalue bounds

Let the real Sobolev quadratic form

```math
Q_0(f)=\int_0^T (|f''|^2+\kappa^2|f'|^2)dt
```

act on appropriate subspaces of $`H^2[0,T]`$. The pinned phase has covariance inverse with form $`D^{-1}Q_P`$ on $`V_P=\{f\in H^2:f(0)=0\}`$, where

```math
\begin{aligned}
Q_P(f)&=2\kappa |f'(0)|^2+\int_0^T|f''+\kappa f'|^2dt\\
&=Q_0(f)+\kappa(|f'(0)|^2+|f'(T)|^2).
\end{aligned}
```

Indeed the Gaussian driving inputs are the independent standardized initial frequency and white noise. Their deterministic control map takes $`(a,g)\in\mathbb R\oplus L^2`$ to the unique trajectory with $`f(0)=0`$, $`f'(0)=\sqrt{D/(2\kappa)}a`$, and $`f''+\kappa f'=\sqrt Dg`$. The covariance is the control map composed with its adjoint, and its inverse form is the squared input norm. Integration by parts gives the displayed equality.

Let $`V_S=\{f\in H^2:f(0)=f(T)=0\}`$ be the simply supported form domain, and let $`V_C=\{f\in H^2:f(0)=f(T)=f'(0)=f'(T)=0\}`$ be the clamped domain. Both use the form $`Q_0`$. Denote the positive precision eigenvalues *before division by D* by $`p_j`$ for the pinned form, $`d_j`$ for the simply supported form, and $`c_j^C`$ for the clamped form. (The earlier covariance eigenvalues are the reciprocal precision values times $`D`$.) The sine modes diagonalize the simply supported form:

```math
d_j=(\pi j/T)^4+\kappa^2(\pi j/T)^2,\qquad j\ge1.
```

By the variational characterization of eigenvalues, restriction of a form domain by codimension $`r`$ interlaces its eigenvalues: $`\lambda_j\le\lambda_j^{\mathrm{restricted}}\le\lambda_{j+r}`$. The clamped domain has codimension two in $`V_S`$ and codimension three in $`V_P`$; the latter pinned form equals $`Q_0`$ identically on $`V_C`$. Consequently

```math
d_j\le c_j^C\le d_{j+2},\qquad
p_j\le c_j^C\le p_{j+3}.
```

In particular, $`p_j\ge d_{j-3}`$ for $`j\ge4`$. The remaining three satisfy $`p_j\ge\kappa^2/T^2`$: use $`Q_P\ge\kappa^2\|f'\|^2`$ and the elementary anchored Poincaré bound $`\|f\|\le T\|f'\|`$. This establishes a summable entropy series at any fixed time; the three extra terms are bounded on bounded time intervals and at worst logarithmic as $`T\to\infty`$.

For the pinned state,

```math
S(\rho_T^0)\le 3h(2\sqrt{FD}T/\kappa)
 +\sum_{j\ge1}h\!\left(\frac{2\sqrt{FD}}{\sqrt{d_j}}\right).
```

The first term divided by time vanishes with fixed parameters. The sum per unit time tends to the integral with frequency measure $`d\omega/\pi`$ by monotone integrable Riemann sums. The change $`\omega=bu`$ gives precisely $`bJ(\tau)`$. The integral is finite uniformly in $`0\le\tau\le1`$: its argument is bounded above by $`\max(u^{-1},u^{-2})`$, and $`h(z)=O(1+\log z)`$ at large $`z`$, $`O(z^2(1+\lvert\log z\rvert))`$ at small $`z`$. Dominated convergence also gives continuity of $`J`$ on the whole closed interval.

## Lower bound using independent phase-and-frequency bridges

Reveal mathematically the unwrapped phase and frequency at every block endpoint, including the initial uniform phase. Conditional on the initial phase, the Gaussian Markov process $`(\phi,\nu)`$ then has conditionally independent interior bridges. Conditional means depend on endpoints but are deterministic; removing the mean phase is a unitary modulation of each optical block. The covariance of the centered conditional bridge is the inverse of $`D^{-1}Q_0`$ on $`V_C`$. This follows by restricting the Gaussian control map to endpoint-zero variations: the initial derivative vanishes and the two terminal endpoint conditions are imposed; the action equals `Q_0/D` on these variations. For an explicit conditional-covariance justification, denote the control map from the prior section by $`\mathcal T`$ and let B map its latent inputs to the three linear endpoint data (initial derivative, terminal value and terminal derivative). These functionals are bounded on the latent Hilbert space. They are independent, since smooth trajectories anchored only at the initial value can prescribe all three endpoint data. Gaussian conditioning replaces the identity covariance of the latent isonormal process by the orthogonal projection onto ker B, namely I−B* (BB*)⁻¹ B. The conditional phase covariance is $`\mathcal T P_{\ker B}\mathcal T^*`$. The range of the control map restricted to ker B is exactly V_C, with the same latent squared norm Q₀/D. This proves the clamped inverse-form characterization without treating white noise as a square-integrable sample path.

Entropy concavity and conditional factorization therefore give $`s\ge S_{\mathrm{bridge}}(L)/L`$ at every block duration $`L`$. This is only a mathematical conditioning argument; no physical phase/frequency information is supplied to an observer.

Choose $`L=K/b`$ for fixed positive dimensionless $`K`$. Rescale time by $`x=bt`$ and use the clamped form on $`[0,K]`$

```math
Q_\tau(v)=\tau\int_0^K|v''|^2dx+(1-\tau)\int_0^K|v'|^2dx.
```

Its eigenvalues $`\Lambda_j(\tau)=c_j^C/[b^2(b^2+\kappa^2)]`$ lie between

```math
D_j(\tau)=\tau(\pi j/K)^4+(1-\tau)(\pi j/K)^2
\quad\text{and}\quad D_{j+2}(\tau).
```

Write its first $`m`$ real normalized eigenfunctions as $`v_j`$; physical normalized modes are $`u_j(t)=\sqrt b\,v_j(bt)`$. For each fixed $`K,m`$, their $`H^1`$ and supremum norms are bounded uniformly over positive $`\tau\in(0,1)`$: if $`\tau\le1/2`$ use the derivative term directly; otherwise use the second-derivative term and $`\|v'\|^2=-\langle v,v''\rangle\le\|v''\|`$. The eigenvalue upper bound above is finite uniformly. The anchored estimate $`\lvert v(x)\rvert\le\sqrt K\|v'\|`$ completes the bound.

For Poisson count measure $`\Pi`$ at rate $`F`$ in the physical block, set

```math
Z_j=F^{-1/2}\int_0^L u_j(t)(d\Pi(t)-Fdt).
```

For any fixed vector $`a`$, the logarithmic characteristic function of $`a\cdot Z`$ is

```math
F\int_0^L (e^{if(t)/\sqrt F}-1-if(t)/\sqrt F)dt,
\qquad f=\sum_j a_j u_j.
```

Its quadratic term is $`-\|a\|^2/2`$; the remainder is bounded by

```math
\frac{\|f\|_\infty\|f\|_2^2}{6\sqrt F}=O_{K,m,a}(\sqrt{b/F}).
```

Consequently these vectors tend in distribution to independent unit normals whenever $`F/b\to\infty`$, even along sequences on which the eigenvectors vary.

The auxiliary coherent amplitudes in these modes are $`A_j=Z_j/(2\sqrt{\Lambda_j(\tau)})`$. Along any subsequence, further extract a subsequence on which $`\tau\to\tau_*`$ and the first $`m`$ eigenvalues converge (their upper/lower bounds are positive finite constants at fixed $`K,m`$); call their limits $`\Lambda_j^*`$. Their mixture converges in trace norm to a product of real Gaussian-displaced vacua. This uses a coupling for finite-dimensional weak convergence, continuity of the coherent projector, and dominated convergence. Since the full auxiliary state is a mixture of product coherent states, its entropy is at least the first $`m`$ marginal's by monotonicity of ensemble Holevo information. Lower semicontinuity now gives on this subsequence

```math
\begin{aligned}
\liminf\frac{s}{b}&\ge\frac1K\sum_{j=1}^m h(1/\sqrt{\Lambda_j^*})\\
&\ge\frac1K\sum_{j=1}^m h(1/\sqrt{D_{j+2}(\tau_*)}).
\end{aligned}
```

The last bound is independent of selected eigenvalue limits, and hence holds along any sequence with $`\tau\to\tau_*`$ by the subsequence criterion. Sending $`m\to\infty`$ at fixed $`K`$, then $`K\to\infty`$, recovers $`J(\tau_*)`$: the two omitted sine modes contribute only $`O(\log K/K)`$. Combined with the upper bound and continuity of $`J`$, this proves the theorem for every parameter sequence with $`F/b\to\infty`$, even with no limiting $`\tau`$ specified. No spectral approximation exchanges the long-duration and high-photon limits.

## Constants and physical consequence

At $`\tau=0`$, the original integral is $`J(0)=\pi/4`$. At $`\tau=1`$, integrate by parts and substitute $`u^2=\sinh t`$ to get

```math
\int_0^\infty h(1/u^2)du=\int_0^\infty t\sinh^{-3/2}t\,dt.
```

The boundary terms vanish due to the entropy bounds above. Multiplying by $`b\sim\sqrt2(FD)^{1/4}`$ gives the stated constant $`C_4`$.

The crossover is therefore controlled by where the entropy-producing Fourier modes sit relative to the low-pass noise bandwidth. A single long-time diffusion coefficient or Poisson detection record cannot determine the entropy flow of all such constant-intensity beams. The theorem relies on the specified low-pass frequency spectrum at all frequencies contributing the entropy. An additional white frequency-noise floor changes this one-component model; the [mixed Gaussian theorem](mixed-gaussian.md#white-frequency-floor-on-an-ou-frequency-source) resolves that case. General high-frequency resonances or amplitude noise remain outside these results. No claim is made about a detector-estimation rate, microscopic laser thermodynamics, or an arbitrary frequency-noise spectrum outside this OU family.

## Attribution and comparison

The existing Wiener beam proof supplies the Poisson Gram representation and the entropy-limit strategy, with inherited ingredients identified in the [related-work account](../references/RELATED_WORK.md). The present law adds the colored phase covariance, its fourth-order precision and clamped bridge, and the uniform crossover. The low-pass frequency-noise model itself is established prior work. The [verification guide](../verification/README.md) distinguishes the finite diagnostics from the theorem.
