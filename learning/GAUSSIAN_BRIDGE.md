# From a displaced oscillator to laser entropy flow

A photon counter sees Poisson counts from a coherent laser pulse. It sees the same counts if the optical phase of the pulse is chosen at random. Yet the first preparation can be pure and the second mixed. To tell how much entropy a continuous laser emits, we need to know which *histories* of photon emission remain coherent when the phase wanders.

## Read three parts of one review

The educational anchor is Christian Weedbrook, Stefano Pirandola, Raúl García-Patrón, Nicolas J. Cerf, Timothy C. Ralph, Jeffrey H. Shapiro and Seth Lloyd, *Gaussian Quantum Information*, **Reviews of Modern Physics 84**, 621–669 (2012). The section and equation numbers below follow the authors' arXiv manuscript, version 1 (14 October 2011). [Published review](https://doi.org/10.1103/RevModPhys.84.621) · [Author manuscript](https://arxiv.org/pdf/1110.3234v1)

| Sections | What to take from them | Where it enters |
|---|---|---|
| I.D and II.A–II.A.1 | A mode has two quadratures. A covariance matrix describes their fluctuations. | Translate the review's vacuum variance of 1 to the convention of 1/2 below. |
| II.B.1–2, Eqs. (26), (29)–(30) | A coherent amplitude fixes a Poisson number distribution and the overlap of two coherent states. | The Poisson law supplies integration weights. The overlap supplies an exact second representation of the beam's density operator. |
| II.C.1, Eqs. (44)–(47) | Symplectic eigenvalues give the entropies of the thermal modes equivalent to a Gaussian state. | Evaluate a Gaussian upper bound mode by mode, then recognize the same states in the lower-bound limit. |

## One mode with two possible displacements

Take a fair coin and use it to prepare a single oscillator with real coherent amplitude $`+a`$ or $`-a`$. The two preparations overlap by $`s=\exp(-2a^2)`$, using the amplitude overlap, the square root of Eq. (30) of the review. The mixture has just two potentially nonzero eigenvalues, $`(1+s)/2`$ and $`(1-s)/2`$. For $`a=1/2`$ these are approximately 0.8033 and 0.1967, giving 0.496 nats of entropy. The coin alone has $`\ln 2`$ nats. The oscillator carries less information about the coin because the two states overlap.

The calculation uses a shortcut that will also work for a beam. Attach orthogonal coin labels to the two preparations and form their joint pure state. The coin's reduced density matrix has diagonal entries $`1/2`$ and off-diagonal entries $`s/2`$. Both reductions of a pure state have the same positive eigenvalues. Diagonalizing the two-by-two coin matrix therefore gives the oscillator's entropy exactly.

## Translate the covariance convention

Write $`q=(b+b^\dagger)/\sqrt{2}`$ and $`p=(b-b^\dagger)/(i\sqrt{2})`$, so $`[q,p]=i`$. The review's quadratures are $`\sqrt{2}`$ times these. The complex coherent amplitude is the same in both conventions. For a centered *real* random amplitude with variance $`\lambda`$, displacement adds $`2\lambda`$ to the variance of $`q`$ alone. The covariance matrix is diagonal, with entries $`1/2+2\lambda`$ and $`1/2`$. In the review's units its symplectic eigenvalue is $`\sqrt{1+4\lambda}`$.

The Gaussian state at this covariance has the entropy of a thermal oscillator of mean occupation

```math
n_{\mathrm{eff}}=\frac{\sqrt{1+4\lambda}-1}{2},\qquad
g(n)=(n+1)\ln(n+1)-n\ln n.
```

Here $`g(0)=0`$ by continuity. For the coin example $`\lambda=1/4`$, giving $`n_{\mathrm{eff}}=(\sqrt 2-1)/2`$ and a Gaussian entropy of about 0.553 nats. This exceeds the exact 0.496. Replacing the fair coin by a centered real Gaussian of the same variance realizes the upper value. This difference is exactly what a proof using only a covariance matrix would leave unresolved.

## Replace the coin labels by photon histories

In a beam of duration $`T`$, a history $`x`$ specifies the arrival times in one term of the coherent-state expansion. Its squared amplitude has the rate-$`F`$ Poisson law. No photodetection is performed. For two histories that contain one photon each at times $`t`$ and $`s`$, the relative phase of the amplitudes is $`\phi(t)-\phi(s)`$. Its variance is $`\ell\lvert t-s\rvert`$, so averaging multiplies their coherence by $`\exp[-\ell\lvert t-s\rvert/2]`$.

For these histories the numbers of photons still to come differ by one precisely between $`s`$ and $`t`$. Assign each history an auxiliary real coherent amplitude function proportional to its remaining count. The squared distance between the two functions is $`\ell\lvert t-s\rvert`$. Their amplitude overlap reproduces the attenuation factor above. For arbitrary histories the difference can be any integer, and its square must be integrated over the whole interval. The full construction and the equality of the two spectra are given in the [beam-state account](../science/beam-state.md).

## Pass from one mode to a rate

After reversing time, the auxiliary displacements are centered Poisson *running* counts. Counts at times $`s`$ and $`t`$ share the increments up to $`\min(s,t)`$. Their displacement covariance is thus $`F\ell\min(s,t)`$. Its eigenfunctions give orthogonal temporal modes with variances $`\lambda_j`$. Applying the one-mode Gaussian bound to each mode and summing bounds the exact beam entropy. Additivity for independent Gaussian modes is an equality for the comparison state. For the actual beam the upper bound also uses subadditivity. The [upper-bound proof](../science/entropy-upper-bound.md) evaluates the resulting spectral sum.

Why is this bound sharp? Examine an interval of duration proportional to $`1/\sqrt{F\ell}`$. It contains a mean number of photons proportional to $`\sqrt{F/\ell}`$, which diverges at high coherence. On any fixed set of smooth temporal modes, the centered, rescaled Poisson counts approach a joint Gaussian distribution. That supplies the missing direction of the entropy comparison. Conditioning at block boundaries accounts for the phase memory between adjacent intervals. The [lower-bound proof](../science/entropy-lower-bound.md) takes the bright-source limit at fixed scaled block length and finite mode count, then removes the cutoffs.

For fixed positive $`F`$ and $`\ell`$, first take the long-duration entropy per time. In the subsequent high-coherence limit $`F/\ell\to\infty`$, this flow divided by $`\sqrt{F\ell}`$ tends to $`\pi/2`$ in nats. The corresponding leading Rényi-2 coefficient for this beam is 1. A purity measurement gives access to the latter entropy. The von Neumann coefficient uses information from the full eigenvalue distribution. [Wiseman's laser model and Rényi-2 calculation](https://arxiv.org/abs/2512.01230v3) · [30-milestone map](MILESTONES.md)


## What changes when frequency noise has memory?

The oscillator formula from the same Gaussian review stays unchanged. The difference is physical: for Wiener phase noise the instantaneous frequency is white, while a stationary OU frequency is correlated over a time $`1/\kappa`$. Its variance is $`D/(2\kappa)`$. Over a duration $`t`$ the accumulated phase variance is

```math
\ell\left(t-\frac{1-e^{-\kappa t}}{\kappa}\right),\qquad
\ell=D/\kappa^2.
```

At long times the variance grows at rate $`\ell`$; at short times its leading term is $`D t^2/(2\kappa)`$. This differentiability changes the covariance spectrum: the high-frequency precision is proportional to the fourth power of frequency instead of the second power. It is a change in the noisy source, not in the Gaussian entropy formula. No measurement of phase or frequency is needed.

The auxiliary covariance eigenvalues at bulk angular frequency $`\omega`$ are represented by the comparison spectrum $`FD/[\omega^2(\omega^2+\kappa^2)]`$. The proof uses sine modes to bound the actual precision spectra, not an assumption that the pinned or clamped modes are exactly sines. The function $`h`$ derived from the review thus samples a new band: the frequency $`b`$ at which four times the comparison variance equals one satisfies

```math
b^2(b^2+\kappa^2)=4FD.
```

When $`b/\kappa`$ is small, this recovers the Wiener scale $`2\sqrt{F\ell}`$. When $`b/\kappa`$ is large, it behaves as $`(4FD)^{1/4}`$. For example, increasing $`F`$ sixteenfold at fixed $`\kappa,D`$ multiplies the asymptotic colored flow by two rather than four, despite retaining the same long-time diffusion rate.

For the lower bound, conditioning only on the phase at a boundary no longer separates blocks: the frequency is a second memory variable. Conditioning both phase and frequency gives a clamped bridge. Comparing its precision to the simpler sine spectrum costs just two modes, whose per-time effect disappears; the Gaussian limit still follows from the many photons in a scaled block. Read the [uniform crossover proof](../science/colored-frequency.md) for these new covariance and block arguments, and the [30 milestones](MILESTONES.md) for how they connect to the oscillator foundations. The selected Gaussian review supplies the mode entropy, not the colored spectrum or the entropy-rate result.

## What happens when several Gaussian sources are present?

A field driven by independent real Gaussian phases has the sum of their covariance operators. The eigenvalues of these operators cannot simply be added in unrelated bases. Instead the [mixed Gaussian proof](../science/mixed-gaussian.md) compares each pinned and endpoint-conditioned covariance to a common sine basis. The endpoint correction has finite rank, and this remains true after adding the components. No additional Gaussian assumption on the optical state is made.

For a finite independent collection of integrated filter cascades, the normalization $`A(b)=1/(4F)`$ describes the frequency scale that contributes to the entropy integral. The mode on this scale has an order-one Gaussian comparison entropy. At fixed parameters, the least smooth phase component (the slowest-decaying high-frequency covariance) fixes the scale. For a white floor on a single colored frequency source, comparing the white spectral term to the colored term near $`b\sim (4FD)^{1/4}`$ shows why the floor matters at order $`\ell_{\mathrm w}\sim \sqrt{D/F}`$. The exact uniform crossover follows from the mode comparison and Poisson lower bound, not from replacing the beam with a Gaussian state.

## An alternative use of coherent overlaps: random phase flips

Now replace Gaussian phase diffusion by a Poisson stream of pi phase flips at rate $`\lambda`$. Initial phase is again uniform; in a pinned realization the amplitude alternates between $`\sqrt F`$ and $`-\sqrt F`$. Two paths that disagree over duration $`d`$ give optical states with squared overlap $`e^{-4Fd}`$. This follows from the same coherent-state overlap in the anchor (II.B.1–2): the squared difference of the amplitudes is $`4F`$ on the disagreement set. For example, two otherwise identical paths with a single flip occurring at times separated by $`1/F`$ have squared overlap $`e^{-4}`$.

A pair of independent conditional $`n`$-flip paths has the sum of alternating chronological gaps as its disagreement duration. The lower entropy bound counts how many jump timings can be resolved. The upper bound quantizes time into bins with one mean photon; resolving each bin count costs the Shannon entropy of a rare Poisson variable. The additional within-bin optical entropy is bounded using the decay of Fourier coefficients of a piecewise constant sign. The review's single-oscillator thermal entropy $`g`$ supplies the latter bound. The two bounds give $`s_1=\lambda\log(F/\lambda)+O(\lambda)`$.

The flip-phase factor has the same first-order autocorrelation as a Wiener phase with variance growth $`\ell=4\lambda`$. Direct photon counts are Poisson for both. Nonetheless the Wiener entropy is $`s_1\sim\pi\sqrt{F\lambda}`$. Comparing also the Rényi-2 rates demonstrates why the purity alone cannot determine von Neumann entropy: the telegraph rate approaches $`2\lambda`$ while the von Neumann rate grows logarithmically per jump. See the [telegraph proof](../science/telegraph-phase.md), including the initial-phase average and the exact two-state purity calculation. This comparison assumes ideal instantaneous flips and does not assert matching higher-order phase-sensitive correlations.

## What changes at the second order?

Take $`r=2`$ in the [matched-correlation construction](../science/matched-correlations.md). Each stream samples at rate one. A adds a half turn with probability $`1/4`$ per mark, otherwise zero, on top of unit Brownian diffusion. B jumps by either quarter turn with equal probabilities. In both models the first two harmonic decay rates are 1 and 2. For the third harmonic they are 5 for A and 1 for B. This is a concrete way to see why two balanced correlations can miss a difference revealed by the third.

For a jump by angle $`\theta`$ shifted by $`\Delta t`$, Eq. (30) of the review gives a squared overlap of $`\exp[-F |1-e^{i\theta}|^2|\Delta t|]`$. At the same flux, the interval that reduces overlap to $`e^{-1}`$ is twice as long for a quarter turn as for a half turn. This calculation motivates the adaptive cell sizes. Thermal entropy in §II.C.1 then bounds the unresolved field after the cell estimates are subtracted.

## Hiding a phase change

Use Eqs. (29)–(30) of the review again. For two known coherent amplitudes with opposite signs, each of mean photon number $`\mu`$, the squared overlap is $`e^{-4\mu}`$. Applying that pure-state comparison directly to a train with hidden trine labels would reveal extra information. In the [pulse experiment](../science/phase-excursions.md), attach a label register and compensate the changed phase in its two nonzero Fourier components. Vacuum and single-photon terms now match exactly. The first possible discrepancy involves two photons, whose probability is of order $`\mu^2`$. The compensation also rotates what counts as a correct reported label. Neither this register nor the inserted phase change is observed by the device.
