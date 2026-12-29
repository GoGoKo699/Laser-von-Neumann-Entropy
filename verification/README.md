# Reproduce the entropy-flow checks

From the repository root, run the following commands with Python 3, NumPy and SciPy installed. It prints the checked values and exits with an assertion failure if a comparison exceeds its tolerance. The checks use deterministic evaluation and fixed-seed numerical quadrature.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_entropy_flow.py
python verification/check_colored_frequency.py
python verification/check_mixed_gaussian.py
python verification/check_telegraph_phase.py
python verification/check_matched_correlations.py
python verification/check_excursions.py
```

## Wiener proof checks

| Calculation | Independent comparison | What it checks |
|---|---|---|
| Coherence between two photon configurations | Evaluate the covariance of a signed sum of Brownian phases, then integrate the squared difference of the remaining photon counts. | Shared times cancel. The half factor in the coherent overlap gives 0.887852192. |
| Two-bin Gram partner | Build the optical density matrix from charge probabilities and phase covariances. Independently expand the two auxiliary coherent modes through occupation 27. | The Gram matrix of the expanded purification agrees with the optical matrix within 3 × 10⁻¹⁵ in each entry. |
| Boundaries in four bins | Condition on the phase at the second and fourth bins, form the product of the two bridge states, then integrate over the removed endpoint increments. Separately dephase total photon number. | The endpoint average recovers the original matrix. Pinning, bridge entropy concavity and the total-number entropy overhead have the claimed directions in this example. |
| Poisson characteristic function | For a linear combination of two bridge sine modes at mean count 3.7, sum over Poisson counts and iid uniform arrival times, then compare with the compensated characteristic functional. | The finite-flux result is approximately 0.599013071 − 0.076324038i. The imaginary part persists at finite flux. At mean counts 4, 64 and 1024, the log-characteristic error relative to the Gaussian expression obeys the third-moment Taylor bound. |
| Covariance operators | Integrate the remaining-count and conditioned-phase kernels against their proposed eigenmodes at several times. | The half-integer frequencies occur for the pinned count kernel and the integer frequencies for the Brownian bridge. |
| Entropy coefficient | Integrate the one-mode entropy directly on a logarithmic frequency grid, then evaluate truncated bridge and midpoint sums. | The integral is 2.467401100272, giving the normalized flow coefficient 1.570796326795. |

The optical bin examples use normalized Poisson amplitudes restricted to zero, one or two photons in each bin. They test the matrix identities in a finite system. In the characteristic-function test the arrival times are continuous and the Poisson count sum includes terms through 63. The spectral sums retain the first 64K modes at each dimensionless interval length K. They illustrate the two frequency grids and retain a finite frequency cutoff. The long-time and high-coherence limits follow from the proofs. [Beam state](../science/beam-state.md) · [Upper bound](../science/entropy-upper-bound.md) · [Lower bound](../science/entropy-lower-bound.md)


## Colored-frequency checks

The second script verifies the covariance-precision comparison independently of the continuum theorem.

| Calculation | Numerical diagnostic |
| --- | --- |
| Clamped precision | Restrict a 60-mode simply supported sine Galerkin matrix by both endpoint derivative constraints. Test its eigenvalue interlacing on three scaled durations and five crossover parameters. |
| Independent conditional covariance | Integrate the stationary OU-frequency covariance and condition on the initial/terminal frequencies and terminal phase. Compare with the simply supported sine expansion conditioned on both derivatives. At cutoff 2048 the three tested parameter triples have relative maximum entry errors below 0.0006, decreasing with cutoff. |
| Crossover constants | Direct entropy integrals give J(0) = 0.785398163397 and J(1) = 0.847213084794, agreeing with the Wiener constant and the independent transformed integral for the colored coefficient 1.198140234736. |
| Shifted spectral sums | At seven crossover parameters, finite sums omitting the first two sine modes approach the comparison integral from below; a finite frequency cutoff is retained. |

All these calculations are deterministic floating-point checks of finite matrices, covariance identities and integrals. They are not interval-certified numerical bounds on the actual beam entropy and do not establish the uniform high-photon limit on their own. The [colored-frequency proof](../science/colored-frequency.md) supplies the domain interlacing and mode-limit argument.

## Mixed Gaussian spectral checks

The mixed-spectrum script compares several finite-cascade models, including a third-order integrated phase and a fourth-order comparison.

| Calculation | Numerical diagnostic |
| --- | --- |
| Summed covariance interlacing | Truncate multiple sine covariances at 100 modes, restrict each by its odd derivative endpoint constraints and add them. Check the eigenvalue shifts against the sum on the unrestricted sine basis; test the eigenfunction energy inequality used in the uniform Poisson limit. |
| Independent order-three bridge | Initialize the two derivative variables in their stationary Gaussian state via the continuous Lyapunov equation. Integrate their linear state-space dynamics and condition the initial derivatives and final state. Compare against sine covariances with endpoint derivatives conditioned: relative maximal entry errors at 128, 512 and 2048 modes are approximately 3.82e-6, 5.98e-8 and 9.35e-10. |
| Smoothness constants | Evaluate the positive-frequency integral and the independently transformed integral for orders 1–4. The first two coefficients are 1.570796326795 and 1.198140234736, and agree with the earlier Wiener and OU calculations. |
| Mixed white floor | At four normalized floor strengths, solve the defining equation for the bandwidth, check the spectral shape bounds, and compare the finite positive-frequency integral with the limiting integral at increasing flux. At the largest tested flux the normalized discrepancy is below 0.001. |

The script checks finite covariance identities and spectral integrals. It does not numerically calculate the actual non-Gaussian field entropy. The uniform interlacing, eigenfunction estimates and Poisson convergence are proved in [the mixed Gaussian account](../science/mixed-gaussian.md).

## Telegraph-phase checks

| Calculation | Numerical diagnostic |
| --- | --- |
| Matched spectrum | Compare the Poisson parity generating function against the matched Wiener decay at four lag values. |
| Conditional purity | Construct the sorted union of two independent lists of uniform flip times by fixed-seed Sobol quadrature. Compare alternating-gap lengths and their conditional purities with the beta-distribution integral and confluent hypergeometric formula at four flip counts and three optical scales. The maximum quadrature discrepancy is below 0.0004. Check the factorial upper bound analytically used in the proof. |
| Exact two-state purity | Independently sum over the Poisson number of combined flips, using the beta laws for alternating gaps with both even and odd total counts; compare the resulting finite-time purities with the two-state matrix exponential and its eigenvalue. |
| Fourier bound | Integrate coefficients of prescribed piecewise constant signs in closed form, compare the stated decay bound, and test the partial Parseval energy. |
| Initial global phase | Integrate squared-overlap ratios over the relative phase for multiple disagreement spans and photon numbers; check the analytic lower bound used to preserve the Rényi-2 rate. |

The tests use finite matrices, scalar quadrature and representative piecewise sign functions. They do not replace the continuum proof of the additive-order von Neumann entropy bounds or determine higher-order coherence for a real phase modulator. See [the telegraph-phase theorem](../science/telegraph-phase.md).

## Growing correlation order

[The matched-correlation check](check_matched_correlations.py) reconstructs the signed weights by discrete Fourier transform and independently builds the two generators from the sine formula. At orders 1, 2, 3, 8, 31 and 128 the matched generators agree within 2 × 10⁻⁹. The next difference is minus twice the order. The script enumerates 7,676 mark sequences and interleavings through four jumps at grid half-sizes 1–3 and integrates the beta bound at three flux ratios. Finally it integrates a displaced waveform piece by piece on overlapping timing cells whose coarse ordering changes. Through Fourier index 16 the largest amplitude divided by its bound is about 0.156. These finite tests target the signs, spacings and within-cell estimate in the [proof](../science/matched-correlations.md).

## Hidden phase changes

`python verification/check_excursions.py` integrates the Gaussian likelihood and its square by Hermite quadrature. It enumerates Poisson count vectors on short flanks and inserts a flip at each possible edge to check the random insertion law. It also compares the label average, pilot moments and accepted infidelity with direct small-sector amplitudes. These finite diagnostics accompany the [change of measure](../science/phase-excursions.md). The vanishing-error theorem uses the full path argument.
