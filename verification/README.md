# Reproduce the entropy-flow checks

From the repository root, run the following command with Python 3 and NumPy installed. It prints the checked values and exits with an assertion failure if a comparison exceeds its tolerance. The calculation is deterministic.

```bash
python verification/check_entropy_flow.py
```

| Calculation | Independent comparison | What it checks |
|---|---|---|
| Coherence between two photon configurations | Evaluate the covariance of a signed sum of Brownian phases, then integrate the squared difference of the remaining photon counts. | Shared times cancel. The half factor in the coherent overlap gives 0.887852192. |
| Two-bin Gram partner | Build the optical density matrix from charge probabilities and phase covariances. Independently expand the two auxiliary coherent modes through occupation 27. | The Gram matrix of the expanded purification agrees with the optical matrix within 3 × 10⁻¹⁵ in each entry. |
| Boundaries in four bins | Condition on the phase at the second and fourth bins, form the product of the two bridge states, then integrate over the removed endpoint increments. Separately dephase total photon number. | The endpoint average recovers the original matrix. Pinning, bridge entropy concavity and the total-number entropy overhead have the claimed directions in this example. |
| Poisson characteristic function | For a linear combination of two bridge sine modes at mean count 3.7, sum over Poisson counts and iid uniform arrival times, then compare with the compensated characteristic functional. | The finite-flux result is approximately 0.599013071 − 0.076324038i. The imaginary part persists at finite flux. At mean counts 4, 64 and 1024, the log-characteristic error relative to the Gaussian expression obeys the third-moment Taylor bound. |
| Covariance operators | Integrate the remaining-count and conditioned-phase kernels against their proposed eigenmodes at several times. | The half-integer frequencies occur for the pinned count kernel and the integer frequencies for the Brownian bridge. |
| Entropy coefficient | Integrate the one-mode entropy directly on a logarithmic frequency grid, then evaluate truncated bridge and midpoint sums. | The integral is 2.467401100272, giving the normalized flow coefficient 1.570796326795. |

The optical bin examples use normalized Poisson amplitudes restricted to zero, one or two photons in each bin. They test the matrix identities in a finite system. In the characteristic-function test the arrival times are continuous and the Poisson count sum includes terms through 63. The spectral sums retain the first 64K modes at each dimensionless interval length K. They illustrate the two frequency grids and retain a finite frequency cutoff. The long-time and high-coherence limits follow from the proofs. [Beam state](../science/beam-state.md) · [Upper bound](../science/entropy-upper-bound.md) · [Lower bound](../science/entropy-lower-bound.md)
