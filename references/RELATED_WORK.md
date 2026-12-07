# Related work and attribution

## What purity already tells us

Wiseman considers the same beam. Its flux is constant, each realization of the phase trajectory gives a pure coherent field, and the phase increments have variance equal to the angular-frequency linewidth times the elapsed time. In Eqs. (3)–(5) he defines entropy flow by taking the duration to infinity, then evaluates the Rényi-2 rate at high coherence. Two independent phase paths suffice for the purity calculation. The leading rate in nats per unit time is the square root of photon flux times linewidth. [Wiseman (2026), Eqs. (1)–(11)](https://arxiv.org/pdf/2512.01230v3)

Purity bounds the von Neumann entropy from below. Extracting the von Neumann coefficient requires information about the rest of the spectrum. For this beam, the long-duration limit followed by the high-coherence limit gives an entropy flow larger than Wiseman’s by a factor tending to π/2. The constant belongs to the Wiener phase model. Even Wiseman’s unidirectional thermal comparison gives a different ratio, 4/3, for the same two definitions of entropy. [Wiseman (2026), Eqs. (13)–(15)](https://arxiv.org/pdf/2512.01230v3)

## Where the upper bound comes from

*Quantum-Phase-Drift-Capacity* represents Brownian dephasing of a binary carrier train through overlaps of coherent states whose displacements are cumulative charges. Its Sections 3.1–3.5 diagonalize their covariance, replace each mode by the maximum-entropy Gaussian with the same moments, and integrate the resulting bound. Equation (B6) gives a coefficient of π/(4 ln 2) in bits for the upper bound on the complementary entropy per uniformly populated qubit, normalized by the square root of the phase increment variance. This yields an achievable quantum communication rate. [Theorem B1 and Section 3](https://github.com/GoGoKo699/Quantum-Phase-Drift-Capacity/blob/3860b81d41bcd3fba95311e9a54c26d10156a725/science/brownian-capacity.md)

The continuum argument here inherits that covariance method. The displacement now comes from a compensated Poisson photon count in continuous time. The Gaussian comparison provides an upper bound at every coherence. For the matching lower bound, the photon count on an entropy-producing time scale must grow large enough for each fixed set of modes to converge to its Gaussian limit. Controlling the block boundaries and then increasing the number of modes recovers the coefficient for the full beam. The underlying formulas for Gaussian-state entropy and its maximum at fixed covariance are standard. [Holevo, Sohma and Hirota (1999)](https://doi.org/10.1103/PhysRevA.59.1820) · [Wolf, Giedke and Cirac (2006)](https://doi.org/10.1103/PhysRevLett.96.080502)

## What a detector measures

Berry and Wiseman track a Wiener phase with adaptive optical measurements. For a coherent beam they derive a phase-estimation variance from the detector record. The detector and the estimator enter that variance. Here the spectrum belongs to the optical field after averaging over the unknown phase, before any measurement. For example, ideal direct counting of this fixed-intensity beam has Poisson statistics even when the linewidth changes. [Berry and Wiseman (2002)](https://doi.org/10.1103/PhysRevA.65.043803)

Jarzyna, Banaszek and Demkowicz-Dobrzański also use phase diffusion with an unknown initial phase. They encode classical symbols in distinct optical modes and compare the entropy of the averaged message ensemble with the mean entropy conditioned on the message. Their analytic weak-signal calculation resolves the one-photon contribution to this Holevo quantity. The laser-flow question uses a fixed beam and increases the number of photons per coherence time. [Jarzyna, Banaszek and Demkowicz-Dobrzański (2014), Sections 2–5](https://arxiv.org/pdf/1307.6871)

[Bibliography](references.bib) · [Project overview](../README.md)
