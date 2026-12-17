# Thirty milestones for understanding laser entropy flow

The first 12 milestones build the physical model from one oscillator to a stationary beam with phase memory. The remaining 18 connect photon histories, Wiener entropy bounds and the colored-frequency extension, because the latter changes the source covariance but inherits the oscillator and Poisson arguments. The Gaussian review supplies oscillator physics. The project supplies the continuum representation, limit argument and laser result. A [worked example and notation guide](GAUSSIAN_BRIDGE.md) accompany the map.

## Background and preliminaries

### M01 · What specifies a coherent preparation?

Connect the complex amplitude of one normalized optical mode to its mean field, vacuum fluctuations and Poisson photon number. The number distribution fixes the mean occupation while its insensitivity to phase leaves part of the state unspecified. Start with Weedbrook et al., §II.B.1–2. [Educational bridge](GAUSSIAN_BRIDGE.md)

### M02 · How do time intervals become distinct modes?

Build on M01 by factoring a coherent field across disjoint intervals. A short interval of duration $`dt`$ carries mean photon number $`F\,dt`$. This relates a dimensionless mode occupation to the physical photon flux $`F`$. [Beam model](../science/beam-state.md)

### M03 · What does a photon history label?

Use M01–M02 to read a list of arrival times as a term in a coherent superposition. Squared amplitudes define the Poisson measure used in integrations. An actual count record would additionally specify a measurement. [Beam model](../science/beam-state.md)

### M04 · What changes when phase information is discarded?

Use M01 and M03 to distinguish a beam conditioned on one phase history from its ensemble average. Histories can lose mutual coherence although all individual number probabilities stay fixed. [One-mode example](GAUSSIAN_BRIDGE.md#one-mode-with-two-possible-displacements)

### M05 · How is the linewidth encoded in phase memory?

Starting from M02 and M04, convert independent Gaussian phase increments of variance $`\ell\Delta t`$ into a first-order coherence factor $`\exp(-\ell\Delta t/2)`$. This fixes the diffusion convention and the temporal correlations of the source. [Beam model](../science/beam-state.md) For the colored source, distinguish the long-time phase variance rate $`\ell=D/\kappa^2`$ from the optical FWHM, and compare its quadratic short-time phase variance with the Wiener law. [Colored source](../science/colored-frequency.md#model-and-theorem)

### M06 · Why can a purity calculation leave an entropy question open?

Use the eigenvalues of the M04 mixture to compare $`-\ln\mathrm{Tr}\rho^2`$ with $`-\mathrm{Tr}(\rho\ln\rho)`$. The first uses one power sum of the spectrum. The second weights every eigenvalue by its logarithm. This identifies the observable each coefficient describes. [Beam model](../science/beam-state.md) · [Worked example](GAUSSIAN_BRIDGE.md)

### M07 · What can the units of an entropy flow tell us?

Using M02, M05 and M06, distinguish $`F/\ell`$, a dimensionless measure of coherence, from $`\sqrt{F\ell}`$, a rate. Expressing the entropy in nats or multiplying by Boltzmann's constant changes its units. Dimensional analysis alone leaves the dependence on $`F/\ell`$ undetermined. [Beam model](../science/beam-state.md) In the colored source, identify the extra frequency scale $`\kappa`$ and explain why matching $`\ell`$ cannot fix the entropy rate. [Colored source](../science/colored-frequency.md#model-and-theorem)

### M08 · How can a different quantum system have the same entropy?

Build a joint pure state from two preparations and orthogonal labels, using M01 and M04. The positive spectra of its reductions agree. Compute the two eigenvalues from the overlap of the preparations to see how an auxiliary system can simplify a spectral calculation. [Two-displacement calculation](GAUSSIAN_BRIDGE.md#one-mode-with-two-possible-displacements)

### M09 · How does real displacement noise enter an oscillator covariance?

Using M01 and M08, add real classical displacement noise to the vacuum. Track the physical amplitude through the two quadrature normalizations and explain why just one quadrature acquires extra variance. Weedbrook et al., §§I.D, II.A.1 and II.B.2. [Convention dictionary](GAUSSIAN_BRIDGE.md#translate-the-covariance-convention)

### M10 · How is an oscillator covariance converted into an entropy bound?

From M06 and M09, find the symplectic eigenvalue of a one-mode covariance and its equivalent thermal occupation. A Gaussian state with these moments attains the maximum entropy. The coin example shows why a general mixture can fall strictly below that bound. Weedbrook et al., §II.C.1. [Convention dictionary](GAUSSIAN_BRIDGE.md#translate-the-covariance-convention)

### M11 · What information passes between successive time blocks?

Use M02 and M05 to separate the random phase at a boundary from the fluctuations inside each interval. Conditioning on both endpoint phases gives a Brownian bridge. The bridge fluctuations on disjoint blocks are then independent, although the unconditioned optical blocks can be correlated. [Conditional blocks](../science/entropy-lower-bound.md) For OU frequency noise, the frequency itself is a second Markov memory variable: phase **and** frequency at the boundaries are needed for conditional independence. [Colored bridges](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M12 · What precise limit describes the outgoing beam?

Combine M03–M07 and M11. Specify a constant-flux beam, its unobserved Wiener phase, the reduced state on a finite duration and its stationary entropy per time. First send duration to infinity at fixed flux and linewidth, then increase their ratio. This defines the quantity to which both proof routes must converge. [Beam model](../science/beam-state.md) Specify the analogous stationary colored beam, taking duration to infinity first at fixed positive parameters; the later high-photon condition is $`F/b\to\infty`$. [Colored theorem](../science/colored-frequency.md#model-and-theorem)

## Narrative and innovation

### M13 · Which part of an optical coherence survives the phase average?

Use M03 and M05 to compare two configurations, each containing one photon. Their coherence depends on the time between the two arrivals. For general configurations, sum the phases with opposite signs for the two histories. This starts the calculation at a single density-matrix element. [Beam-state construction](../science/beam-state.md)

### M14 · Why does the number of photons still to come appear?

Following M13, consider the contribution of a phase increment at time $`u`$. It affects every photon arriving later. The count difference between two histories after $`u`$ is therefore its coefficient. Integrating the squared difference gives the variance that damps this coherence. [Beam-state construction](../science/beam-state.md)

### M15 · How can the optical kernel become an oscillator overlap?

Match the variance in M14 to the squared distance between two auxiliary real amplitude functions. Apply M08 to the whole family indexed by photon configurations. The resulting mixture of coherent auxiliary states has the same positive spectrum as the pinned optical state. [Exact representation](../science/beam-state.md) Extend the same overlap argument to any finite-interval Gaussian phase covariance, using its eigenfunctions as auxiliary amplitude coordinates. [Colored Gram representation](../science/colored-frequency.md#exact-covariance-to-entropy-reduction)

### M16 · What does an unknown initial phase cost?

Use M03, M05 and M12 to recognize the uniform initial-phase average as dephasing between total-photon-number sectors. Its entropy increase is bounded by the Shannon entropy of a Poisson variable of mean $`FT`$. The cost per time vanishes, connecting the pinned calculation in M15 to the stationary rate. [Beam model](../science/beam-state.md)

### M17 · Why does the covariance contain a minimum of two times?

In the M15 ensemble, subtract the deterministic mean trajectory and reverse time. The resulting running counts at two times share precisely the Poisson increments up to the earlier time. Their covariance gives a kernel proportional to $`\min(s,t)`$. [Mode covariance](../science/entropy-upper-bound.md)

### M18 · Which temporal modes resolve that covariance?

Turn the integral eigenproblem of M17 into a second-order boundary-value problem. A pinned end and a free end give half-integer frequencies. The inverse-square mode variances tell us which fluctuations carry appreciable entropy. [Upper-bound spectrum](../science/entropy-upper-bound.md) For the colored analogue, use the OU control equation to derive a fourth-order covariance precision form, and use finite-codimension interlacing with simply supported sine modes rather than claiming the actual eigenfunctions are sines. [Colored precision](../science/colored-frequency.md#fourth-order-covariance-precision-and-eigenvalue-bounds)

### M19 · How do modewise bounds control the exact field?

Combine M09–M10 with M18. Replace each mode by the entropy-maximizing state with its covariance and use subadditivity to sum the bounds. Uncorrelated mode amplitudes can still be dependent, which is why the argument produces an inequality. [Gaussian upper bound](../science/entropy-upper-bound.md)

### M20 · Why is the infinitely long mode list harmless on a finite interval?

Use M18–M19 to estimate the tail: the mode variances decrease quadratically in the index and the small-occupation entropy carries a logarithmic factor. The resulting series converges, allowing finite-mode comparisons to control the full state. [Infinite-mode estimate](../science/entropy-upper-bound.md)

### M21 · Where does the upper coefficient come from?

Using M07, M19 and M20, turn the long-interval sum into an integral over temporal frequencies. Rescale the frequencies, evaluate the dimensionless integral and track the mode density. This yields an upper rate of $`(\pi/2)\sqrt{F\ell}`$ in nats per time. [Integral calculation](../science/entropy-upper-bound.md) · [Numerical checks](../verification/README.md) For the colored precision spectrum, identify the bandwidth $`b^2(b^2+\kappa^2)=4FD`$, rescale by $`b`$, and relate the upper comparison to $`J(\tau)`$. [Colored upper bound](../science/colored-frequency.md#fourth-order-covariance-precision-and-eigenvalue-bounds)

### M22 · How can correlated blocks give a lower bound?

Use M11, M12 and M16 to condition on unwrapped boundary phases. Concavity bounds the entropy of their mixture from below by the average conditional entropy. The conditional interior states factor across blocks, and their known mean phases give removable rotations. [Bridge conditioning](../science/entropy-lower-bound.md) Apply M11 to the colored model to understand the clamped bridge and why revealing both endpoints is only a mathematical conditional-entropy argument. [Phase-and-frequency bridges](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M23 · Why do lower-bound frequencies differ from upper-bound frequencies?

Use M18 and M22 to translate the two pinned endpoints of a bridge into Dirichlet boundary conditions. Integer sine frequencies replace the half-integer list. Both lists acquire the same density as the scaled block length grows. [Bridge modes](../science/entropy-lower-bound.md) For the clamped colored bridge, compare the fourth-order spectrum to the sine spectrum by imposing two extra derivative constraints; interlacing loses only two modes in the lower comparison. [Colored bridge spectrum](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M24 · Which block length tests sharpness?

Combine M07, M21 and M22 by setting $`L=K/(2\sqrt{F\ell})`$. At fixed $`K`$ the mean count $`FL=(K/2)\sqrt{F/\ell}`$ diverges with coherence. This places many photons in a block whose rescaled frequencies stay fixed. [Block scaling](../science/entropy-lower-bound.md) For the colored source set $`L=K/b`$, so $`FL=KF/b`$ grows in the theorem's regime even if $`\tau`$ varies. [Colored block scaling](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M25 · Why do finitely many projected counts become Gaussian?

Apply M03 and M24 to the centered Poisson integral for a fixed combination of the M23 modes. Individual count contributions become small. The quadratic term of the log characteristic function survives, and orthogonality diagonalizes the limiting covariance. This yields joint Gaussian convergence for the chosen modes. [Poisson limit](../science/entropy-lower-bound.md) In the colored model the mode shapes may depend on noise parameters. Explain why an $`H^1`$ bound uniform in the crossover parameter controls the Poisson characteristic-function remainder. [Colored Poisson convergence](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M26 · What transfers classical convergence to optical entropy?

Connect M08, M15 and M25. Nearby coherent amplitudes give nearby rank-one projectors in trace norm. Mixtures on a fixed set of modes therefore approach a product of Gaussian-displaced oscillator states. Lower semicontinuity gives the needed direction of the entropy inequality. [Finite-mode lower bound](../science/entropy-lower-bound.md)

### M27 · Why can retained modes certify a lower bound for the full block?

From M15 and M26, recognize that each environment trajectory factors into pure coherent states across the chosen modes. Discarding modes cannot increase the Holevo information about the trajectory. For this ensemble that information equals the entropy of the average state on either side of the discard. [Mode reduction](../science/entropy-lower-bound.md)

### M28 · In what order can the cutoffs be removed?

Join M20–M27. At fixed scaled block length and mode count, take the high-coherence limit. Increase the retained mode count, then let the scaled block length grow. Relate the resulting sum to the same integral as in M21. This closes the gap left by Gaussian extremality. [Lower-bound limit](../science/entropy-lower-bound.md) For the colored crossover, apply the same order using the two-mode shifted sine sum and continuity of $`J(\tau)`$ even when parameters vary. [Colored limit](../science/colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges)

### M29 · Why do two matched-diffusion beams have different entropy flows?

Using M06, M07, M21 and M28, distinguish Wiseman's Wiener-beam Rényi-2 rate $`\sqrt{F\ell}`$ from the von Neumann rate $`(\pi/2)\sqrt{F\ell}`$. Then compare the latter with $`C_4(FD)^{1/4}`$ for a fixed-bandwidth OU frequency source, matching $`\ell=D/\kappa^2`$. These beams share Poisson photon-count statistics and long-time phase-variance rate but need not share optical line shapes. Their von Neumann entropy-rate ratio tends to zero for the colored beam at high flux. [Wiener comparison](https://arxiv.org/abs/2512.01230v3) · [Colored constants](../science/colored-frequency.md#constants-and-physical-consequence)

### M30 · How does source covariance determine the crossover without Gaussianizing the whole field?

Synthesize M12, M15, M21 and M28–M29. The exact Poisson Gram representation underlies both laws; Gaussian maximum entropy gives their upper bounds and finite-mode Poisson limits close the lower bounds. Identify the additional colored-noise steps: fourth-order precision, finite-codimension interlacing, independent clamped bridges and uniform finite-mode convergence. Locate the two asymptotic regimes of $`s_1/b=J(\tau)+o(1)`$ and the conditions under which adding a white floor or amplitude noise would invalidate the specified model. [Wiener proof](../science/entropy-lower-bound.md) · [Colored theorem](../science/colored-frequency.md)
