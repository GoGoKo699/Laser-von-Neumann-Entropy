# Matching an arbitrary number of optical correlations

[Beam convention](beam-state.md) · [The two-state case](telegraph-phase.md) · [Sources](../references/RELATED_WORK.md)

Two beams can agree on every direct photon-counting experiment and on **all** optical correlations up to a chosen order, while emitting parametrically different von Neumann entropy. The order can even grow with brightness.

## Statement and units

Use the [same coherent field](beam-state.md), with conditional amplitude $`\sqrt F e^{i\phi(t)}`$, a uniform initial angle and no record of the modulation. Choose the time unit so the Brownian component used below has phase variance one per unit time. Thus $`F`$ is the expected photon number in this unit, and entropy rates are in nats per unit time. To restore a Brownian variance rate $`\ell`$, use $`F_{\rm physical}/\ell`$ for $`F`$ and multiply all rates by $`\ell`$.

**Theorem.** For each integer $`r\ge1`$ the two sources below have identical normally ordered correlations at arbitrary times with up to $`r`$ creation and $`r`$ annihilation operators. Their direct photon-counting processes are identical. A correlation with $`r+1`$ of each type separates them. First take the duration to infinity for each source. With $`X=F/r^4\to\infty`$, the rates satisfy

```math
\begin{aligned}
s_{\rm A}&=\frac{\pi}{2}\sqrt F\,[1+o(1)],\\
s_{\rm B}&=\frac{r^2}{4}\left[\log X+O(1)\right].
\end{aligned}
```

The error inside the brackets is bounded independently of $`r`$. Thus the ratio $`s_{\rm B}/s_{\rm A}`$ vanishes for any $`r=o(F^{1/4})`$. At fixed order, B carries logarithmic entropy per unit time while A carries square-root entropy. The comparison is between a different pair for each chosen order. It gives no universal threshold for determining a beam state.

## How to make the pair

Take a grid of $`2r`$ angles $`\theta_j=\pi j/r`$, indexed from zero. Use the signed second-derivative weights

```math
\sigma_j=\frac1{2r}\sum_{q=1-r}^r(-q^2)e^{-iq\theta_j}.
```

This construction comes from [Quantum Phase Drift Capacity, Eqs. G3–G9](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/befea60861540dff3ee5fecb29f1dab347e70d02/science/growing-diagnostics.md#2-matching-the-increment-harmonics). Here we omit the extra Brownian noise common to both processes in that work.

Write $`\widehat\sigma(q)=\sum_j \sigma_j e^{iq\theta_j}`$. Discrete Fourier inversion gives $`-q^2`$ through $`|q|\le r`$ since the two Nyquist values agree. At $`r+1`$ the multiplier is $`-(r-1)^2`$. The zero entry is negative. For nonzero indices, differentiating the geometric sum $`e^{-i\theta/2}\sin(r\theta)/\sin(\theta/2)`$ twice at a grid point gives

```math
\sigma_j=\frac{(-1)^{j+1}}{2\sin^2(\theta_j/2)}.
```

Let $`\sigma_\pm`$ be the nonnegative parts in $`\sigma=\sigma_+-\sigma_-`$. The multipliers at zero and $`r`$ imply that each part has mass $`M=r^2/2`$. Positive weights are on odd indices, negative weights on even indices including zero.

Both sources sample a Poisson stream of marks at rate $`r^2/4`$. Each mark adds the indicated angle instantaneously, modulo $`2\pi`$. Marks, event times, the initial phase and any Brownian increments are independent.

| Beam | Mark probability | Additional phase |
| --- | --- | --- |
| A | $`\sigma_-/M`$ | Brownian motion of variance rate one |
| B | $`\sigma_+/M`$ | None |

Zero marks do nothing. At $`r=1`$ all A marks are zero and B flips by $`\pi`$ at rate $`1/4`$, recovering the [matched-spectrum pair](telegraph-phase.md).

## Which measurements agree?

The characteristic functions of increments over a gap $`t`$ have logarithms

```math
\begin{aligned}
\log\chi_{\rm A}(q,t)&=\tfrac t2
 [\widehat{\sigma_-}(q)-M-q^2],\\
\log\chi_{\rm B}(q,t)&=\tfrac t2
 [\widehat{\sigma_+}(q)-M].
\end{aligned}
```

The weights are reflection symmetric, so these functions are real and positive. They agree for $`|q|\le r`$. At $`r+1`$ their ratio A/B is $`e^{-2rt}`$.

For a coherent path a normally ordered moment is the product of its amplitudes and conjugates. Give each annihilation time charge $`+1`$ and each creation time charge $`-1`$. The uniform initial phase kills every unbalanced product. With $`k`$ of each type, sort the times and write each phase as initial angle plus earlier increments. The moment divided by $`F^k`$ is the product over gaps of the corresponding $`\chi`$ evaluated at the sum of the charges to the right. Each such suffix has charge of magnitude at most $`k`$. This includes coincident times by zero gaps, and gives equality after integration against temporal modes. At order $`r+1`$ put all creations before all annihilations. Only the central gap reaches charge $`r+1`$, so any positive central gap exposes the difference.

Direct counting alone always has the conditional rate-$`F`$ Poisson law, independent of phase. Interfering separated times before counting can probe other observables.

## Lower bound from odd differences

For B pin the initial phase, and split the observation into blocks of duration $`L=r^{-2}`$. A block has $`m`$ marks with Poisson mean $`1/4`$. Condition on the counts **and ordered mark values** in every block. This fixes the entry phase of each block. The conditional times are independent lists of sorted uniform points in their blocks, so the conditional optical states factor. By entropy concavity the expected sum of their entropies lower bounds the whole entropy. Independence of the unconditioned blocks is unnecessary.

For one block with its list fixed, compute the conditional purity using two independent draws of its times. Between the first and second points of the merged lists, the third and fourth, and so on, the two cumulative phases differ by an odd number of grid steps. Every mark in B has odd index. Thus on these gaps the squared chord is at least $`4\sin^2(\pi/(2r))\ge4/r^2`$. Other gaps can only reduce the overlap.

For $`m\ge1`$ the total fractional length $`U`$ of the designated gaps has the $`\mathrm{Beta}(m,m+1)`$ law. Indeed the spacings including both ends of the $`2m`$ uniform points have the uniform simplex distribution, and we sum $`m`$ spacings. The [squared coherent overlap](../learning/GAUSSIAN_BRIDGE.md) gives

```math
\begin{aligned}
\mathrm{Tr}(\rho_{\rm block}^2)
&\le \mathbb E e^{-4XU}\\
&\le \frac{(2m)!}{m!}\,(4X)^{-m}.
\end{aligned}
```

The last line drops $`(1-u)^m`$ from the beta density and extends its remaining Laplace integral to infinity. Take minus the logarithm **before** averaging over the counts. Von Neumann entropy is at least minus log purity. For zero marks the state is pure. Since the Poisson mean is fixed, the expected logarithm of the factorial ratio is bounded. Dividing by $`L`$ gives

```math
s_{\rm B}\ge \tfrac{r^2}{4}\log X-O(r^2).
```

## Upper bound from the unresolved parts of the jumps

Consider either mark stream alone, with initial phase pinned. The argument prices the marks and the locations to which the field is sensitive. A common time bin fixed solely by photon flux would introduce an unwanted dependence on the grid size.

### A discrete description

For each block record its count and ordered marks. With $`d_j=\min(j,2r-j)`$ and $`j\ne0`$, the probability of a sampled mark is bounded by $`1/d_j^2`$ by the sine bound above. Each distance occurs at most twice. Comparing to a normalized distribution proportional to $`(1+d_j)^{-2}`$ bounds mark entropy by an absolute constant, as well as $`\mathbb E\log(1+d_j)`$. The entropy of the count and mark list is therefore bounded per block.

For a jump with chord $`c_j=|1-e^{i\theta_j}|`$, divide the block into

```math
K_j=\max(1,\lceil FLc_j^2\rceil)
```

equal cells and record its cell index. A zero mark costs no timing information. Because $`c_j\le\pi d_j/r`$, for $`X\ge1`$ the cost of a nonzero mark is at most

```math
\log K_j\le\log X+\log(1+\pi^2 d_j^2).
```

Thus the entropy of the discrete record is at most $`\tfrac14\log X+O(1)`$ per block. Dependence of the cell indices cannot increase this upper bound. For arbitrary $`X\gt0`$ replace $`\log X`$ here by $`\log\max(1,X)`$.

### A continuum bound after conditioning

For a fixed record move each jump to the left edge of its cell. Phase increments commute even if this reorders the jumps. Displace the coherent field by the negative of this known approximate waveform. The resulting amplitude is the difference of the exact and approximate waveforms. This unitary displacement preserves conditional entropy.

Split the block at both ends of each recorded cell, into at most $`2m+1`$ segments. Consider a segment of length $`h`$. A mark whose actual and approximate factors can differ there must have its cell covering the segment. In particular $`Fhc_j^2\le1`$. Denote this set of possibly active marks by $`D`$. Telescoping the products of unit complex numbers bounds the residual amplitude by $`\sqrt F\sum_{j\in D} c_j\le m/\sqrt h`$, counting repetitions. Inside the segment the approximate waveform is constant. Each actual jump there contributes at most $`\sqrt F c_j`$ to the variation, so the total interior variation is at most $`m/\sqrt h`$ as well.

In the segment's normalized Fourier basis the zero coefficient has modulus at most $`m`$. Integration by parts, including the two endpoint values, gives for mode $`k\ne0`$

```math
|\alpha_k|\le\frac{3m}{2\pi |k|}.
```

These bounds hold for every compatible trajectory, including overlapping cells. The conditional mean occupation of mode $`k`$ is at most $`C m^2/(1+k^2)`$. The thermal entropy bound $`g(x)\le C' x^{3/4}`$ from the [telegraph argument](telegraph-phase.md#upper-bound-by-the-entropy-of-coarse-flip-counts) gives a summable per-mode bound and at most $`O((2m+1)m^{3/2})`$ per block. One can first keep finitely many modes per segment and put the rest in vacuum. The discarded photon tail tends to zero, implying trace-norm convergence by coherent overlap. Entropy lower semicontinuity and finite-mode subadditivity give the stated bound. A total photon budget alone would not bound continuum entropy.

The expected residual cost is bounded independently of $`F,r`$. Adding the Shannon entropy of the record to the mean conditional entropy proves for either jump-only beam

```math
s_{\rm jump}\le\tfrac{r^2}{4}\log X+O(r^2)
\qquad(X\ge1).
```

This proves the upper bound for B. The record is a device for bounding the entropy of a mixture. No record is delivered to the observer.

## Initial angle, rate existence and the diffusion term

Averaging the initial angle dephases total photon number. This increases entropy by at most the Shannon entropy of a Poisson variable of mean $`FT`$, hence by at most $`g(FT)=O(\log(1+FT))`$ at long times. The jump bound also controls every shorter interval at fixed parameters, using its actual length in place of $`L`$ and the same upper bounds. Together with the [Wiener upper bound](entropy-upper-bound.md) this gives local boundedness for all sources. Stationarity and subadditivity then give the duration limit. Integer blocks suffice to compute it.

For clarity, the entropy of adding independent phase paths to one coherent field obeys

```math
\max(S_1,S_2)\le S_{1+2}\le S_1+S_2
```

on each finite interval for finite component entropies. The lower bound follows by conditioning on either path and using unitary phase modulation. For the upper bound regard one ensemble of pure jump-modulated states as input to the random Brownian phase channel. Its output Holevo information is $`S_{1+2}-S_{\rm Brownian}`$ since each fixed jump path gives a unitarily rotated Brownian mixture. Data processing bounds this by the input entropy $`S_{\rm jump}`$. Equivalently integrate monotonicity of relative entropy to the ensemble mean, which also applies to continuous labels. The same calculation works with arbitrary independent modulations. Use pinned states before the common initial average.

Consequently A differs from its Wiener contribution by at most $`O(r^2(1+\log X))`$ for $`X\ge1`$. This is $`o(\sqrt F)`$ as $`X\to\infty`$. The [sharp Wiener law](entropy-lower-bound.md) proves the stated coefficient.

At $`r\asymp F^{1/4}`$ the ratio $`X`$ stays in a compact positive interval. The event of just one B jump in a block has fixed positive probability. On this event the beta overlap bound is uniformly below one, so $`s_{\rm B}=\Omega(r^2)`$. The upper argument and the Wiener law put both rates at order $`\sqrt F`$ there. This describes the pair's crossover. It does not exclude other phase laws with different behavior.

[Related work](../references/RELATED_WORK.md) · [Checks](../verification/README.md) · [Overview](../README.md)
