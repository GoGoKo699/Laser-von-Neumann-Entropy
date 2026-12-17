# Von Neumann entropy flow of a laser beam

How much quantum entropy does an ideal laser emit each second? Even at perfectly constant intensity, a wandering phase makes the state of the outgoing light mixed. For a coherent beam with Wiener phase diffusion, its photon flux and linewidth fix its leading von Neumann entropy flow. A finite frequency-noise correlation time changes even the flux exponent.

## Wiener phase diffusion

Let $`F`$ be the photon flux and $`\ell`$ the angular-frequency linewidth, normalized so that the phase variance accumulated in time $`t`$ is $`\ell t`$. Write $`s_1`$ for the von Neumann entropy of a long temporal segment divided by its duration, using natural logarithms. Then

```math
\lim_{F/\ell\to\infty}\frac{s_1(F,\ell)}{\sqrt{F\ell}}=\frac{\pi}{2}.
```

The long-duration limit is taken first. Both Wiener rates below refer to the same optical field. Multiplication by Boltzmann’s constant converts nats per second to physical entropy per second.

| Entropy per unit time | Leading high-coherence value | How it is obtained |
| --- | --- | --- |
| Rényi-2 | $`\sqrt{F\ell}`$ | Wiseman’s two-copy purity calculation |
| Von Neumann | $`(\pi/2)\sqrt{F\ell}`$ | Matching upper and lower bounds on the full field entropy |

For example, at a flux of one trillion photons per second and an angular-frequency linewidth of 10,000 per second (about 1.59 kHz in ordinary frequency), the leading value is 157 million nats per second, or 0.000157 nats per emitted photon. Counting photons alone gives the same Poisson statistics at any linewidth.

## Colored frequency noise

For stationary Ornstein–Uhlenbeck frequency noise, the phase is the integral of the instantaneous frequency:

```math
d\nu=-\kappa\nu\,dt+\sqrt{D}\,dW,\qquad d\phi=\nu\,dt.
```

The correlation time is $`1/\kappa`$, and $`\ell=D/\kappa^2`$ is the long-time phase-increment variance per unit time (not necessarily the optical linewidth). At fixed positive $`\kappa,D`$ and increasing flux,

```math
s_1\sim 1.198140234736\,(FD)^{1/4}.
```

Consequently two constant-flux beams with the same long-time phase diffusion rate can have parametrically different entropy flow.

Define $`b^2(b^2+\kappa^2)=4FD`$, with $`b>0`$, and $`\tau=b^2/(b^2+\kappa^2)`$. The matching crossover is

```math
\begin{aligned}
s_1&=b[J(\tau)+o(1)],\quad F/b\to\infty,\\
J(\tau)&=\frac1\pi\int_0^\infty
 h\!\left(\frac{1}{\sqrt{\tau u^4+(1-\tau)u^2}}\right)du.
\end{aligned}
```

Here $`h(z)=g((\sqrt{1+z^2}-1)/2)`$ and $`g(n)=(n+1)\log(n+1)-n\log n`$. The duration limit is taken first. Together with the high-photon condition, the endpoint $`\tau\to0`$ recovers the Wiener law when frequency noise is effectively white on the entropy-producing bandwidth; $`\tau\to1`$ gives the quarter-power law. The [colored-frequency theorem and proof](science/colored-frequency.md) establish this uniform high-photon crossover by a fourth-order covariance precision and independent phase-and-frequency bridges.

## Where the coefficients come from

In a coherent beam, the photon arrival times in the number basis have a Poisson distribution. Two possible arrival records acquire different phases along a given laser trajectory. Averaging their relative phase gives a kernel that can also be realized by overlaps between auxiliary coherent states. The auxiliary mixture has exactly the same nonzero eigenvalues as the optical field. Its mode variances give an upper bound on entropy. For the reverse bound, a Poisson central limit theorem shows that the modes contributing the leading entropy actually approach their Gaussian limits. The [model and spectral identity](science/beam-state.md), [upper bound](science/entropy-upper-bound.md), and [matching lower bound](science/entropy-lower-bound.md) give the argument in order.

The results concern the entropy of the emitted field before a measurement. Both assume constant amplitude and pure phase noise, with either Wiener phase increments or stationary OU frequency noise. Neither requires a physical phase record. The colored theorem does not cover an additional white-noise floor, amplitude noise or arbitrary spectra. The [comparison with Wiseman and related work](references/RELATED_WORK.md) distinguishes these entropy laws from purity and detection statistics.

## Learn and reproduce the result

The [Gaussian quantum information bridge](learning/GAUSSIAN_BRIDGE.md) connects coherent-state overlaps, covariance and thermal entropy to this optical field. The [30 milestones](learning/MILESTONES.md) follow the argument from the physical source through the Wiener result and colored crossover. Use the [verification guide](verification/README.md) to reproduce finite checks, the [bibliography](references/references.bib) for citations, and the [reading guide](llms.txt) to locate individual claims.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
