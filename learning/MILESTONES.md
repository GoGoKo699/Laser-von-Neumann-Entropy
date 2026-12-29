# Thirty milestones for understanding laser entropy flow

The first 12 milestones build the physical model from one oscillator to a stationary beam with phase memory. The remaining 18 connect photon histories to the Gaussian entropy bound and its sharpness, then contrast the mixed Gaussian crossover with discrete phase jumps. Both methods start from the same coherent-state and entropy foundations. The Gaussian review supplies oscillator physics. The project supplies the continuum representation, limit argument and laser result. A [worked example and notation guide](GAUSSIAN_BRIDGE.md) accompany the map.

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

Starting from M02 and M04, convert independent Gaussian phase increments of variance $`\ell\Delta t`$ into a first-order coherence factor $`\exp(-\ell\Delta t/2)`$. This fixes the diffusion convention and the temporal correlations of the source. [Beam model](../science/beam-state.md) For the colored source, distinguish the long-time phase variance rate $`\ell=D/\kappa^2`$ from the optical FWHM, and compare its quadratic short-time phase variance with the Wiener law. In contrast, a Poisson pi-flip process can match the entire Wiener first-order coherence at linewidth four times its flip rate. [Colored source](../science/colored-frequency.md#model-and-theorem)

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

Use M09–M10 and M17–M18 to bound the entropy of each auxiliary marginal with the Gaussian state at its covariance. The actual optical entropy equals the auxiliary entropy, and subadditivity then bounds it even when the auxiliary modes are correlated. [Gaussian upper bound](../science/entropy-upper-bound.md)

### M20 · How does a finite-mode sum become an entropy rate?

Use M07, M18 and M19 to explain why the infinite high-frequency tail is summable on a finite interval, why entropy bounds can survive mode truncation, and why the mode spacing produces a frequency integral per unit time. Evaluate the scaled integral to obtain the Wiener upper coefficient $`\pi/2`$. [Upper-bound integral](../science/entropy-upper-bound.md) · [Finite checks](../verification/README.md)

### M21 · What does conditioning on the block endpoints accomplish?

Use M11, M16 and M20 to condition on boundary phases mathematically, not as a physical measurement. The conditional bridges factor across blocks, their known mean phases are removable, and concavity supplies an entropy lower bound. Dirichlet sine rather than half-integer frequencies now describe the Brownian bridge; their long-block density is the same. [Independent bridges](../science/entropy-lower-bound.md)

### M22 · Which block scales and modes make the Gaussian comparison sharp?

Combine M07, M20 and M21: set $`L=K/(2\sqrt{F\ell})`$ for fixed $`K`$, and note that the photon count $`FL`$ diverges in the high-coherence limit. For finitely many rescaled sine modes analyze centered Poisson projections; the quadratic term of their characteristic function survives and the higher-order remainder vanishes. These finitely many projections tend to independent Gaussian variables without assuming the full field is Gaussian. [Poisson limit](../science/entropy-lower-bound.md)

### M23 · How does finite-mode convergence close a full entropy bound?

Join M08, M15 and M22. Continuity of coherent projectors gives trace-norm convergence of finite-mode mixtures. Their limiting entropy is a sum of Gaussian mode entropies, and entropy lower semicontinuity gives the lower bound. For a pure product coherent ensemble, Holevo information cannot increase under discarding modes. Take high coherence at fixed block and mode cutoffs, then remove the cutoffs to match M20's integral. [Matching lower bound](../science/entropy-lower-bound.md)

### M24 · How does a Gaussian filter change the bridge precision?

Use M18, M21 and M23 to identify the frequency state as a second memory variable of an OU source; condition its endpoint states with the phase. The clamped fourth-order precision changes the high-frequency eigenvalues. In a finite Gaussian cascade, its whole derivative state must be conditioned. Compare the resulting inverse forms to a common sine covariance and show why each finite endpoint constraint costs at most one rank in the correction. [OU bridge](../science/colored-frequency.md) · [Summed covariance comparison](../science/mixed-gaussian.md#common-covariance-comparison)

### M25 · Which noise component fixes the Gaussian entropy exponent?

Combine M20, M22–M24. Independent phase covariances add, and the common comparison spectrum has a frequency $`b`$ where $`4F A(b)=1`$. Explain why a finite-rank shift does not affect the bulk integral and why a uniform eigenfunction bound makes the Poisson limit work even when filter parameters vary. The least smooth high-frequency tail $`A(\omega)\propto\omega^{-2m}`$ fixes exponent $`1/(2m)`$ at fixed source parameters. An added white floor on the OU source competes at strength of order $`\sqrt{D/F}`$. [Mixed Gaussian theorem](../science/mixed-gaussian.md)

### M26 · Can identical optical spectra hide different phase histories?

Use M03–M07 to compare Wiener diffusion with a rate-$`\lambda`$ Poisson stream of pi phase flips. The parity generating function gives the first-order coherence $`F e^{-2\lambda|t-s|}`$; a Wiener variance growth rate $`\ell=4\lambda`$ yields the same result. The photon-count distribution is unchanged by either phase noise. Higher-order phase coherence and the density operator itself need not agree. Use the [phase grid](../science/matched-correlations.md#how-to-make-the-pair) to explain how matching the first $`r`$ Fourier harmonics protects all balanced moments through order $`r`$. [Matched-spectrum model](../science/telegraph-phase.md#two-sources-with-the-same-spectrum)

### M27 · How do two flip paths give an entropy lower bound?

Use M02, M06, M08 and M21 to condition the telegraph blocks on their Poisson flip counts. Two independent paths with $`n`$ flips each disagree on alternating gaps among the sorted union of $`2n`$ flip times. Their squared coherent overlap is $`e^{-4F d}`$ for the disagreement duration $`d`$. The normalized sum of those gaps has a beta distribution, giving a purity bound that scales as $`(FL)^{-n}`$ at fixed $`n`$. Average the resulting entropy lower bound over blocks with mean one flip. [Conditional path pair](../science/telegraph-phase.md#lower-bound-from-independent-pairs-of-flip-histories)

### M28 · Why does each resolved phase jump cost logarithmic entropy?

Connect the initialization and entropy bounds of M16, M19 and M27. Use bins with one mean photon; the entropy of their rare counts is of order $`(\lambda/F)\log(F/\lambda)`$ per bin. Within a bin, a waveform with $`n`$ sign flips has Fourier coefficients bounded by a constant times $`(n+1)/|j|`$. The resulting oscillator entropy sum bounds the leftover within-bin uncertainty, which contributes only $`O(\lambda)`$ per unit time. This matches M27's lower bound. For a [variable jump size](../science/matched-correlations.md#upper-bound-from-the-unresolved-parts-of-the-jumps), use the squared chord to choose the timing resolution. Explain why only the uncertain cells matter after a known displacement. [Count-binned upper bound](../science/telegraph-phase.md#upper-bound-by-the-entropy-of-coarse-flip-counts)

### M29 · Why do purity and von Neumann entropy separate parametrically?

Using M06 and M27, let the relative sign of two independent flip paths evolve as a two-state process with rate $`2\lambda`$ and a killing term $`4F`$ for disagreement. The largest eigenvalue of this two-state matrix gives the exact Rényi-2 rate, tending to $`2\lambda`$ while M27–M28 give a logarithmically growing von Neumann rate per jump. A uniform global phase changes neither rate. This contrasts with the fixed ratio $`\pi/2`$ for the Wiener source. [Exact purity](../science/telegraph-phase.md#exact-rényi-2-rate)

### M30 · What does this tell us about the entropy of light?

Synthesize M23–M29. Gaussian phase increments have a covariance-controlled entropy-producing frequency band: the Wiener and colored quarter-power laws are different endpoints and a white floor may reverse the colored asymptotic. Discrete phase flips instead carry timing information at a finite event rate. At exactly matched Lorentzian spectra and photon-count statistics their logarithmic entropy can be parametrically smaller than the Wiener value. Combine the odd-index version of M27 with the cells from M28. Explain how the matched order can grow as $`o(F^{1/4})`$ while the two rates separate. Distinguish this pair-specific range from a universal diagnostic threshold. Identify where ideal instantaneous switching matters. [Higher correlations](../science/matched-correlations.md) [Overview](../README.md) · [Mixed Gaussian law](../science/mixed-gaussian.md) · [Telegraph law](../science/telegraph-phase.md)

Finally use M01 and M27 to compare a [Gaussian ramp with two inserted flips](../science/phase-excursions.md). Derive both likelihood costs. Explain why hiding a [trine label](GAUSSIAN_BRIDGE.md#hiding-a-phase-change) changes the optical comparison and why equal weak-light yield classes can coexist with different entropy laws.
