# Von Neumann entropy flow of a laser beam

**How much can two laser beams agree on while emitting different amounts of quantum entropy?** Fix any finite optical correlation order. Two beams can agree through that order at every choice of times, have identical direct photon-counting statistics, and still have entropy rates growing logarithmically and as the square root of flux.

The field is a mixture of coherent states conditioned on an unknown phase trajectory. Photon flux $`F`$ is fixed. We take duration to infinity first, then the stated high-flux or high-coherence limit. The entropy rates $`s_1`$ (von Neumann) and $`s_2`$ (Rényi-2) use natural logarithms.

## Matching higher correlations

In [the construction](science/matched-correlations.md), beam A has Brownian phase motion and jumps by even multiples of $`\pi/r`$. Beam B has only odd-multiple jumps. Fourier weights on a grid of $`2r`$ phases make the two sources agree on every normally ordered moment with up to $`r`$ creations and $`r`$ annihilations. The first distinguishing balanced order is $`r+1`$.

In units where A's Brownian variance rate is one, let $`X=F/r^4`$. For $`X\to\infty`$ the von Neumann rates satisfy

```math
s_{\rm A}\sim\frac{\pi}{2}\sqrt F,\qquad
s_{\rm B}=\frac{r^2}{4}\,[\log X+O(1)].
```

The separation persists for a growing order $`r=o(F^{1/4})`$. Each choice of order specifies a pair of sources. A jump by a small angle is harder to time than a half turn. Resolving jumps on a time grid adapted to their individual angles is what allows the estimate to hold uniformly.

## Identical Lorentzian spectra

Compare a Wiener phase of variance $`\ell t`$ with a Poisson stream of instantaneous $`\pi`$ phase flips at rate $`\lambda`$. Setting $`\ell=4\lambda`$ makes their first-order coherence functions identical:

```math
G^{(1)}(t,s)=F e^{-2\lambda|t-s|}.
```

They have the same angular-frequency linewidth and the same rate-$`F`$ Poisson photon counts. Yet at $`F/\lambda\to\infty`$:

| Source | Von Neumann entropy flow | Rényi-2 entropy flow |
| --- | --- | --- |
| Wiener | $`\pi\sqrt{F\lambda}\,[1+o(1)]`$ | $`2\sqrt{F\lambda}\,[1+o(1)]`$ |
| Telegraph phase flips | $`\lambda\log(F/\lambda)+O(\lambda)`$ | $`2\lambda+o(\lambda)`$ |

The [telegraph theorem](science/telegraph-phase.md) proves the logarithmic law with additive error $`O(\lambda)`$ and the following exact purity rate at every positive flux and flip rate:

```math
s_{2,\pi}=2\lambda+2F-2\sqrt{\lambda^2+F^2}.
```

The von Neumann-to-Rényi-2 rate ratio for Wiener noise tends to $`\pi/2`$. For the telegraph source it instead grows without bound. Its entropy is primarily set by the increasing temporal resolution of a finite rate of phase jumps.

## A test with weak polarized pulses

The [trine memory benchmark](https://github.com/GoGoKo699/Trine-Pulse-Memory-Benchmark) asks how often a collective measurement can return the correct polarization using only classical storage. Sample the two matched carrier phases once per slot, then encode independent trine labels in fresh pulses. At $`\ell=4\lambda=c\mu^2`$ in slot units, with fixed $`c\gt0`$ and brightness $`\mu\to0`$, both laws allow every yield $`o(\mu)`$ at vanishing mean infidelity among returns. Neither allows a positive linear yield, even with postselection.

The [hidden half turn](science/phase-excursions.md) explains why. Gaussian ramps and two randomly placed extra flips have different likelihood costs, but both can hide the change on the scale needed for the memory test. All pilots count. The result concerns a discrete preparation experiment and leaves the continuum entropy comparison intact.

## Gaussian phase noise and its crossovers

For Wiener phase diffusion alone,

```math
s_1\sim\frac{\pi}{2}\sqrt{F\ell}.
```

This establishes the von Neumann coefficient on the same beam for which [Wiseman](https://arxiv.org/abs/2512.01230v3) derived the Rényi-2 coefficient one. For example, one trillion photons per second and an angular-frequency linewidth of 10,000 per second give the leading von Neumann rate 157 million nats per second, or 0.000157 nats per photon.

Stationary Ornstein–Uhlenbeck frequency noise, $`d\nu=-\kappa\nu\,dt+\sqrt D\,dW`$, with $`d\phi=\nu\,dt`$, instead has the fixed-parameter high-flux rate

```math
s_1\sim 1.198140234736\,(FD)^{1/4}.
```

Here the long-time phase-increment variance rate $`D/\kappa^2`$ need not equal the optical linewidth. The [single-OU result](science/colored-frequency.md) gives the uniform crossover to the Wiener limit.

The [mixed Gaussian theorem](science/mixed-gaussian.md) extends both laws to a fixed finite collection of independent integrated Gaussian filter cascades with real positive damping rates. Define the comparison spectrum $`A(\omega)`$ as the stationary frequency spectrum divided by $`\omega^2`$ and $`b>0`$ by $`4F A(b)=1`$. For the stated class the sharp entropy-rate law is

```math
\begin{aligned}
s_1&=\frac{1}{\pi}\int_0^\infty
h(2\sqrt{F A(\omega)})\,d\omega+o(b),\\
F/b&\longrightarrow\infty,
\qquad h(z)=g\left(\frac{\sqrt{1+z^2}-1}{2}\right),\\
g(n)&=(n+1)\log(n+1)-n\log n.
\end{aligned}
```

At fixed parameters the least smooth component with spectrum proportional to $`\omega^{-2m}`$ determines the entropy growth exponent $`1/(2m)`$. The proof gives its explicit leading constant.

For a white-frequency floor on the OU source,

```math
A(\omega)=\frac{\ell_{\mathrm w}}{\omega^2}
+\frac{D}{\omega^2(\omega^2+\kappa^2)} .
```

Any fixed positive white component ultimately restores the square-root entropy law. At fixed positive $`D,\kappa`$, the singular crossover occurs at $`\ell_{\mathrm w}`$ of order $`\sqrt{D/F}`$. The mixed theorem supplies its coefficient as a spectral integral as well as the endpoint laws.

## Where the results come from

The Gaussian phase ensemble is not a Gaussian optical state. An exact photon-configuration Gram construction transforms its entropy problem into one of auxiliary coherent-state mixtures driven by Poisson photon histories. Gaussian maximum entropy bounds each auxiliary mode. Conditioning phase and filter states at block endpoints accounts for inter-block correlations, and a finite-mode Poisson central limit proves sharpness. For telegraph noise the proof instead conditions on flip counts, uses the geometry of two independent random jump paths for a lower bound, and bounds the remaining within-bin entropy via Fourier modes. The exact Rényi-2 rate follows from the two-state relative sign.

| Question | Scientific account |
| --- | --- |
| What is the field and its observable entropy? | [Beam state and spectral identity](science/beam-state.md) |
| Why is the Wiener coefficient sharp? | [Upper bound](science/entropy-upper-bound.md) and [matching lower bound](science/entropy-lower-bound.md) |
| How does a low-pass frequency source change the exponent? | [OU model and crossover](science/colored-frequency.md) |
| What happens for mixtures of Gaussian filters? | [Mixed spectra, smoothness and white-floor crossover](science/mixed-gaussian.md) |
| Why do equal optical spectra fail to fix entropy? | [Telegraph von Neumann law and exact purity](science/telegraph-phase.md) |
| Can higher optical moments fix the entropy? | [Matched correlations and entropy for growing orders](science/matched-correlations.md) |
| Which ingredients are inherited? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |

## Scope

All states have constant intensity and pure conditional coherent amplitude, with no physical phase record supplied. The Gaussian results concern the specified finite cascades; neither arbitrary spectra nor amplitude noise is covered. All phase jumps are instantaneous. Finite-rise-time hardware requires separate analysis. Matching first-order coherence and direct counting does not imply equality of higher-order phase-sensitive correlations. These are entropy laws for the unmeasured field, not detector-estimation rates. Multiply by Boltzmann's constant to convert nats per second to physical entropy per second.

## Learn and reproduce

The [Gaussian quantum information bridge](learning/GAUSSIAN_BRIDGE.md) connects coherent-state overlaps, covariance, thermal entropy and the count-conditioned telegraph proof to the field. The [30 milestones](learning/MILESTONES.md) develop the common model and both methods. Use the [verification guide](verification/README.md) to reproduce finite checks and the [reading guide](llms.txt) to locate individual claims.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
