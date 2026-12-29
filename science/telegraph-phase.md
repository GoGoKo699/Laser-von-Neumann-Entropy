# Identical optical spectra, different entropy flows

## Two sources with the same spectrum

Keep the constant-flux coherent field and the temporal-mode convention of the [beam model](beam-state.md). In addition to Wiener phase diffusion, let the source undergo instantaneous phase flips of angle $`\pi`$. Let $`N(t)`$ be a rate-$`\lambda`$ Poisson process, $`\lambda>0`$, and let $`\theta`$ be an independent uniform initial phase. Conditional on the phase history, the coherent amplitude in the rotating frame is

```math
\beta_N(t)=\sqrt F\,e^{i\theta}(-1)^{N(t)}.
```

The Poisson variable in this equation counts phase flips, not emitted photons. The photon-counting process of this source is an independent rate-$`F`$ Poisson law in the sense that its conditional distribution is the same for every phase path. A Wiener source with phase variance $`\ell t`$ has first-order field coherence $`F e^{-\ell |t-s|/2}`$. Here the independent increment of $`N`$ gives

```math
\mathbb E[\beta_N(t)^*\beta_N(s)]
=F\mathbb E[(-1)^{N(|t-s|)}]
=F e^{-2\lambda |t-s|}.
```

Thus $`\ell=4\lambda`$ matches the entire first-order coherence function and the optical power spectrum, not just its width. Both spectra are Lorentzian with angular-frequency FWHM $`4\lambda`$. All direct photon-counting statistics also agree. Random-telegraph laser phase modulation with a $`\pi`$ jump and its Lorentzian spectrum have established experimental precedents in [Sinclair et al. (1995), Eqs. (3)–(4) and Sec. III](https://doi.org/10.1103/PhysRevA.51.4809); this is not a new noise model.

Let $`\rho_T`$ be the ensemble mixture of coherent fields over $`[0,T]`$, with no phase or flip record supplied to an observer. Use nats, and write $`s_1`$ and $`s_2`$ for the long-duration von Neumann and Rényi-2 entropies divided by $`T`$.

**Theorem.** The telegraph source satisfies

```math
\begin{aligned}
s_1(F,\lambda)&=\lambda\log(F/\lambda)+O(\lambda),
&&F/\lambda\longrightarrow\infty,\\
s_2(F,\lambda)&=2\lambda+2F-2\sqrt{\lambda^2+F^2},
&&F,\lambda>0.
\end{aligned}
```

The first remainder is bounded in absolute value by a universal constant times $`\lambda`$ when $`F/\lambda\ge1`$. The duration limit is taken before the large-flux ratio limit. For the matched Wiener beam the corresponding leading rates are $`s_1\sim\pi\sqrt{F\lambda}`$ and $`s_2\sim2\sqrt{F\lambda}`$, from the [Wiener proof](entropy-lower-bound.md) and [Wiseman's purity law](https://arxiv.org/abs/2512.01230v3).

Hence the spectral equivalence does not extend to the von Neumann entropy flow:

```math
\frac{s_{1,\pi}}{s_{1,\mathrm{Wiener}}}
\sim\frac{\log(F/\lambda)}{\pi\sqrt{F/\lambda}}
\longrightarrow0.
```

The distinction is stronger still within the telegraph source: $`s_2`$ tends to $`2\lambda`$ while $`s_1/\lambda`$ grows without bound as $`F/\lambda`$ grows. Purity measures coincidence of two trajectories and may give disproportionate weight to unusually simple flip histories.

## Von Neumann entropy: removing endpoint information

First pin $`\theta=0`$ and denote the field state by $`\rho_T^0`$. Averaging over $`\theta`$ dephases total photon number. Exactly as in the [beam-state account](beam-state.md), its entropy increase is bounded by $`H(\mathrm{Poisson}(FT))=O(\log(1+FT))`$. It does not change the entropy rate for fixed $`F,\lambda`$.

Condition mathematically on the flip counts in consecutive blocks of duration $`L`$, and on the initial phase. Given a block count, the starting sign is determined by the preceding counts, and the flip times are uniform order statistics within the block. Conditional blocks are independent. Changing a known starting sign is a phase modulation, hence a unitary, and does not alter the block entropy. Let $`\sigma_{n,L}`$ be the pure-coherent-state mixture within a block with exactly $`n`$ flips, with initial sign fixed positive. With $`P_L=\mathrm{Poisson}(\lambda L)`$, concavity and the entropy bound for a countable classical mixture give

```math
\frac{\mathbb E_{n\sim P_L} S(\sigma_{n,L})}{L}
\le s_1
\le
\frac{H(P_L)+\mathbb E_{n\sim P_L} S(\sigma_{n,L})}{L}.
```

For the finite-time inequalities take an integer number of blocks, condition on all counts, and use exact tensor-product factorization of the conditional states. The unconditional field with uniform $`\theta`$ is stationary: shifting time adds an independent uniform phase conditional on the new flip history. Subadditivity and the locally bounded entropy shown below ensure the duration limit exists, with the same rate as the pinned field. No observed flip information is supplied to the physical receiver; the conditioning is a tool for both inequalities.

## Lower bound from independent pairs of flip histories

Given $`n\ge1`$, let $`x,y`$ be two independent ordered lists of $`n`$ uniform flip times in $`[0,L]`$. Their initial signs are equal. Their coherent states have squared overlap $`\exp(-4F d(x,y))`$, where $`d(x,y)`$ is the total duration on which the two signs disagree. With probability one the sorted union consists of $`2n`$ distinct times. Each union event toggles the relative sign. Hence $`d/L`$ is the sum of the $`n`$ gaps between event pairs $`(1,2),(3,4),\ldots,(2n-1,2n)`$, divided by $`L`$.

The $`2n+1`$ gaps of $`2n`$ independent uniform times, including the two endpoint gaps, are jointly uniform on the simplex of nonnegative spacings summing to one. Summing the designated $`n`$ coordinates yields a $`\mathrm{Beta}(n,n+1)`$ variable $`U`$. Write $`x_0=4FL`$. The exact conditional purity, and its bound after dropping a factor bounded by one, are

```math
\begin{aligned}
\mathrm{Tr}(\sigma_{n,L}^2)
&=\mathbb E[e^{-x_0 U}]\\
&=\frac{(2n)!}{(n-1)!n!}\int_0^1
e^{-x_0 u}u^{n-1}(1-u)^n\,du\\
&\le \frac{(2n)!}{n!}\,x_0^{-n}.
\end{aligned}
```

The last integral was extended to the positive half-line; it equals $`(n-1)!x_0^{-n}`$ after dropping $`(1-u)^n`$. Hence the von Neumann entropy dominates the Rényi-2 lower bound

```math
S(\sigma_{n,L})\ge n\log(4FL)-\log((2n)!/n!).
```

For $`n=0`$ the deterministic sign gives a pure state and the bound also holds with right-hand side zero. Taking $`L=1/\lambda`$, the count has the unit-mean Poisson law. The expectation of $`\log((2N)!/N!)`$ is finite because it grows as $`O((N+1)\log(N+1))`$. The block lower bound now gives

```math
s_1\ge \lambda\log(F/\lambda)
+\lambda\left[\log 4-\mathbb E_{N\sim\mathrm{Poisson}(1)}
\log((2N)!/N!)\right].
```

This argument includes any number of flips in a block; it does not assume rare, isolated flips for the leading coefficient.

## Upper bound by the entropy of coarse flip counts

Choose new blocks of duration $`L=1/F`$, so each contains one mean photon. On a block with $`n\ge1`$ flips let $`f(t)\in\{-1,+1\}`$ be its sign. Expand the optical coherent amplitude $`\sqrt F f(t)`$ in the orthonormal Fourier modes $`L^{-1/2}e^{2\pi i jt/L}`$, $`j\in\mathbb Z`$. The zero-mode amplitude has squared norm at most $`FL=1`$. Integration by parts on the constant-sign segments, including the endpoint term, bounds the nonzero coefficients by

```math
|\alpha_j|\le\sqrt{FL}\,\frac{2n+2}{2\pi |j|},
\qquad j\ne0.
```

Each flip contributes a jump of magnitude two and the endpoint term has magnitude at most two. Thus, for the conditional mixture, each Fourier mode has mean occupation $`\mu_j\le (n+1)^2/(\pi^2 j^2)`$ for $`j\ne0`$, and $`\mu_0\le1`$. For any state of one oscillator with mean occupation $`\mu`$, the thermal state gives the maximum entropy $`g(\mu)=(1+\mu)\log(1+\mu)-\mu\log\mu`$. This is the same oscillator entropy function used in the [Gaussian comparison](entropy-upper-bound.md), here with only the photon-number constraint.

For $`x\ge0`$, $`g(x)\le C x^{3/4}`$ for a universal finite constant $`C`$: use its $`O(x(1+|\log x|))`$ behavior near zero and logarithmic growth at large $`x`$. Summation over Fourier modes gives

```math
S(\sigma_{n,L})\le
g(1)+2 C\frac{(n+1)^{3/2}}{\pi^{3/2}}
\sum_{j=1}^{\infty}j^{-3/2}
=O((n+1)^{3/2}).
```

For the infinite mode sum, truncate the orthogonal Fourier modes and replace the discarded modes with vacuum. The total expected photon number in the discarded tail is bounded by a constant times $`(n+1)^2`$ divided by the cutoff, which tends to zero at fixed $`n`$. The truncated mixtures converge in trace norm, by the coherent-state overlap and averaging. Finite-mode subadditivity followed by entropy lower semicontinuity yields the infinite-mode bound. It would be insufficient merely to bound the total continuum-mode photon number. For $`n=0`$, the conditional state is pure, so the entropy is exactly zero.

For $`\varepsilon=\lambda/F\le1`$ and $`N\sim\mathrm{Poisson}(\varepsilon)`$,

```math
\mathbb E[(N+1)^{3/2}\mathbf1_{\{N\ge1\}}]
\le\mathbb E[4N^2]=4(\varepsilon+\varepsilon^2)
=O(\varepsilon).
```

The Shannon entropy of this rare-count variable is

```math
H(\mathrm{Poisson}(\varepsilon))
=\varepsilon(1-\log\varepsilon)
+\mathbb E[\log(N!)]
=\varepsilon\log(1/\varepsilon)+O(\varepsilon).
```

Here $`\log(N!)\le N^2`$ gives the needed bounded remainder. Dividing the block upper bound by $`1/F`$ proves $`s_1\le\lambda\log(F/\lambda)+O(\lambda)`$ and closes the rate comparison. The same per-block Fourier estimate with arbitrary finite $`FL`$ also proves finite entropy on bounded time intervals, as needed for stationarity and existence of the rate.

## Exact Rényi-2 rate

For two independent phase-flip paths with their initial phases pinned equal, the relative sign $`(-1)^{N_1(t)+N_2(t)}`$ flips at rate $`2\lambda`$. Let $`X_t`$ be zero for agreement and one for disagreement, so the purity of the pinned field is

```math
P_T^0=\mathbb E_{X_0=0}
\exp\left(-4F\int_0^T X_t\,dt\right).
```

The expectation is the solution of the two-state evolution with a killing rate $`4F`$ in state one. In row convention,

```math
P_T^0=(1,0)e^{T M}\mathbf1,\qquad
M=\begin{pmatrix}
-2\lambda&2\lambda\\
2\lambda&-2\lambda-4F
\end{pmatrix}.
```

The largest eigenvalue is $`-2(\lambda+F)+2\sqrt{\lambda^2+F^2}`$. Its eigenvector can be chosen strictly positive, so its contribution to the positive initial and final vectors is nonzero; it controls the decay rate. This gives the stated Rényi-2 entropy rate for the pinned source.

For the uniform initial phase, average over the relative initial phase $`\vartheta`$ of the two paths. If $`d=\int_0^T X_t\,dt`$, the squared optical overlap is $`\exp(-2FT+2F(T-2d)\cos\vartheta)`$. Its ratio to the pinned squared overlap $`\exp(-4Fd)`$ is at least $`\exp[-FT\vartheta^2]`$ for $`|\vartheta|\le1`$, since $`|T-2d|\le T`$ and $`1-\cos\vartheta\le\vartheta^2/2`$. Restricting the phase integral to $`|\vartheta|\le(1+FT)^{-1/2}`$ shows

```math
\frac{e^{-1}}{\pi\sqrt{1+FT}}\,P_T^0
\le P_T\le P_T^0.
```

The upper bound is Hilbert–Schmidt norm contraction of phase averaging: it is an average of unitary conjugations. The lower bound shows that the phase average contributes at most logarithmic Rényi-2 entropy in time; the rate is unchanged.

## Physical interpretation and scope

The Wiener noise perturbs the phase on every small time scale. At fixed nonzero $`\lambda`$, the telegraph process changes the phase discontinuously at a finite rate. Within the telegraph model, a growing field intensity can resolve the jump time more finely, giving a logarithmic entropy per jump, rather than creating a new independent phase increment at each short time. The two independent paths appearing in purity can stay aligned for an unusually long time. Their agreement probability instead fixes a finite limiting Rényi-2 rate.

These are ensemble entropies of the unmeasured field. The Lorentzian match is exact for instantaneous flips, not for arbitrary smoothed phase-switch trajectories or a laser with additional amplitude noise. The 1995 experimental modulator has finite rise time, and its higher-order absorption spectra distinguish the two noise types; no equivalence of every phase-sensitive optical correlation is claimed. For example, the telegraph factor squared is constant and the Wiener factor squared is not. The proof does not price phase-modulator hardware or establish an entropy rate for it outside the ideal model.

For independent phase sources there is also a useful general bound. If their individual entropy rates at the same flux are $`s_A,s_B`$ and their sum acts on the phase, then

```math
\max(s_A,s_B)\le s_{A+B}\le s_A+s_B.
```

Concavity and invariance under deterministic phase modulation give the lower bound on each finite interval. For the upper bound, the two independent classical histories label a pure-state ensemble. Its Holevo information is the field entropy and separates by the chain rule into the information about $`A`$ and the information about $`B`$ given $`A`$. The first is at most the entropy of the beam modulated only by $`A`$, by data processing under independent noise $`B`$; the second is the entropy of the beam modulated only by $`B`$, since a known modulation by $`A`$ is unitary. Divide by duration. In particular, a fixed positive independent Wiener contribution eventually dominates the logarithmic telegraph law as $`F`$ increases. This bound does not give an exact intermediate crossover coefficient for a sum of Wiener and jump noise.

[Higher-order matched correlations](matched-correlations.md) · [Mixed Gaussian phase noise](mixed-gaussian.md) · [Prior work](../references/RELATED_WORK.md) · [Reproduction](../verification/README.md)
