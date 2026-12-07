# Von Neumann entropy flow of a laser beam

How much quantum entropy does an ideal laser emit each second? Even at perfectly constant intensity, a wandering phase makes the state of the outgoing light mixed. For a coherent beam with Wiener phase diffusion, its photon flux and linewidth fix its leading von Neumann entropy flow.

Let $`F`$ be the photon flux and $`\ell`$ the angular-frequency linewidth, normalized so that the phase variance accumulated in time $`t`$ is $`\ell t`$. Write $`s_1`$ for the von Neumann entropy of a long temporal segment divided by its duration, using natural logarithms. Then

```math
\lim_{F/\ell\to\infty}\frac{s_1(F,\ell)}{\sqrt{F\ell}}=\frac{\pi}{2}.
```

The long-duration limit is taken first. Both rates below refer to the same optical field. Multiplication by Boltzmann’s constant converts nats per second to physical entropy per second.

| Entropy per unit time | Leading high-coherence value | How it is obtained |
| --- | --- | --- |
| Rényi-2 | $`\sqrt{F\ell}`$ | Wiseman’s two-copy purity calculation |
| Von Neumann | $`(\pi/2)\sqrt{F\ell}`$ | Matching upper and lower bounds on the full field entropy |

For example, at a flux of one trillion photons per second and an angular-frequency linewidth of 10,000 per second (about 1.59 kHz in ordinary frequency), the leading value is 157 million nats per second, or 0.000157 nats per emitted photon. Counting photons alone gives the same Poisson statistics at any linewidth.

## Where the coefficient comes from

In a coherent beam, the photon arrival times in the number basis have a Poisson distribution. Two possible arrival records acquire different phases along a given laser trajectory. Averaging their relative phase gives a kernel that can also be realized by overlaps between auxiliary coherent states. The auxiliary mixture has exactly the same nonzero eigenvalues as the optical field. Its mode variances give an upper bound on entropy. For the reverse bound, a Poisson central limit theorem shows that the modes contributing the leading entropy actually approach their Gaussian limits. The [model and spectral identity](science/beam-state.md), [upper bound](science/entropy-upper-bound.md), and [matching lower bound](science/entropy-lower-bound.md) give the argument in order.

The result concerns the entropy of the emitted field before a measurement. It assumes constant amplitude and pure Wiener phase diffusion. The leading coefficient describes high coherence, where many photons arrive within a coherence time. The [comparison with Wiseman and related work](references/RELATED_WORK.md) explains how this observable differs from the entropy of a detection record.

## Learn and reproduce the result

The [Gaussian quantum information bridge](learning/GAUSSIAN_BRIDGE.md) connects coherent-state overlaps, covariance and thermal entropy to this optical field. The [30 milestones](learning/MILESTONES.md) follow the argument from the physical source to the entropy rate. Use the [verification guide](verification/README.md) to reproduce finite checks, the [bibliography](references/references.bib) for citations, and the [reading guide](llms.txt) to locate individual claims.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
