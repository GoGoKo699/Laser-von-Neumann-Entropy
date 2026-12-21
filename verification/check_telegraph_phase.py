"""Deterministic finite checks for the telegraph-phase entropy arguments."""
from math import factorial, pi

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import hyp1f1
from scipy.stats import poisson, qmc


def main():
    # Match the Wiener first-order coherence using Poisson parity.
    for mean in (0.01, 0.4, 2.5, 10.0):
        parity = np.dot((-1.0)**np.arange(100), poisson.pmf(np.arange(100), mean))
        assert abs(parity - np.exp(-2*mean)) < 1e-14
    print("Poisson parity and Wiener coherence agree at four lag values.")

    # Independent ordered pairs of jump paths; Sobol quadrature over both
    # sets of uniform times tests the alternating-gap characterization.
    max_err = 0.
    for n in (1, 2, 3, 5):
        points = qmc.Sobol(2*n, scramble=True, seed=81271+n).random_base2(17)
        union = np.sort(points, axis=1)
        disagreement = (union[:, 1::2] - union[:, ::2]).sum(axis=1)
        assert abs(disagreement.mean()-n/(2*n+1)) < 0.0004
        for z in (0.4, 4., 16.):
            measured_purity = np.exp(-z*disagreement).mean()
            integral = quad(lambda x: np.exp(-z*x)*x**(n-1)*(1-x)**n, 0, 1)[0]
            integral *= factorial(2*n)/(factorial(n-1)*factorial(n))
            exact = hyp1f1(n, 2*n+1, -z)
            assert abs(integral-exact) < 1e-12
            assert exact <= (factorial(2*n)/factorial(n))*z**(-n) + 1e-12
            err = abs(measured_purity-exact)
            max_err = max(max_err, err)
            assert err < 0.0004
    print(f"Conditional purity: independent union-gap quadrature max error {max_err:.4g}")

    # Independent summation over the total flips of the two combined paths.
    # A total of k flips makes ceil(k/2) alternating spacings contribute.
    for F, lam, T in ((0.1, 0.4, 1.7), (1., 0.7, 3.), (10., 1., 2.0),
                       (3., 3., 5.0), (50., 0.1, 3.)):
        mean = 2*lam*T
        k = np.arange(int(poisson.ppf(1-1e-14, mean))+1)
        summed = np.dot(poisson.pmf(k, mean), hyp1f1((k+1)//2, k+1, -4*F*T))
        matrix = np.array([[-2*lam, 2*lam], [2*lam, -2*lam-4*F]])
        direct = (expm(T*matrix) @ np.ones(2))[0]
        assert abs(summed-direct) < 2e-13
        rate = 2*lam+2*F-2*np.hypot(lam,F)
        assert abs(np.linalg.eigvalsh(matrix)[-1] + rate) < 1e-12
    print("Two-state purity checked against independent total-flip-count summation.")

    # The Fourier-mode energy bound from exact integration of several
    # prescribed piecewise-constant sign paths. One mean photon per block.
    for n in (0,1,2,4,9):
        times = np.r_[0., np.sort(np.random.default_rng(326+n).uniform(size=n)), 1.]
        signs = (-1)**np.arange(n+1)
        k = np.arange(1, 2001)
        coeff = np.sum(signs[:,None]*(np.exp(-2j*pi*times[1:,None]*k) -
                       np.exp(-2j*pi*times[:-1,None]*k))/(-2j*pi*k), axis=0)
        assert np.max(np.abs(coeff)*k) <= (n+1)/pi + 1e-10
        zero = np.dot(signs, np.diff(times))
        energy = zero**2+2*np.sum(np.abs(coeff)**2)
        assert energy <= 1+1e-12 and energy >= 0.995
    print("Fourier coefficient decay and partial Parseval energy checked.")

    # Direct average over the unknown relative initial phase for prescribed
    # disagreement fractions.  Stable ratio to the pinned overlap.
    for FT in (0.01, 0.5, 5., 100.):
        for frac in (0., 0.1, 0.5, 0.9, 1.):
            ratio = quad(lambda ang: np.exp(2*FT*(1-2*frac)*(np.cos(ang)-1)),
                         -pi, pi, epsrel=1e-9)[0]/(2*pi)
            assert ratio >= np.exp(-1)/(pi*np.sqrt(1+FT))
    print("Uniform-phase purity lower bound checked for varied disagreement spans.")
    print("Telegraph checks passed; the continuum entropy bounds are analytical.")


if __name__ == "__main__":
    main()
