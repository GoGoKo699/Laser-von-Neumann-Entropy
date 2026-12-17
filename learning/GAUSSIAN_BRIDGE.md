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
