"""Finite checks of the hidden excursions and charged trine experiment."""
from itertools import product
from math import exp, factorial, isclose, pi, sqrt

import numpy as np
from scipy.special import roots_hermitenorm
from scipy.stats import poisson


def check_density():
    # Integrate the shifted and unshifted Gaussian densities for the
    # sufficient statistic along the ramp vector, in standard normal units.
    z, w = roots_hermitenorm(100)
    w /= sqrt(2*pi)
    for m, kappa in ((2, 1.), (3, 2.), (8, 1.5)):
        h = np.r_[np.ones(m), -np.ones(m)] * pi/m
        shift = np.linalg.norm(h) / sqrt(kappa)
        ratio = np.exp((z*z - (z-shift)**2)/2)
        assert isclose(w @ ratio, 1, rel_tol=1e-12)
        assert isclose(w @ ratio**2, exp(2*pi*pi/(kappa*m)), rel_tol=1e-12)

    # Sum the insertion probabilities over possible edges. Truncate only
    # the test grid, using normalization and second moments to check tails.
    for m, kappa in ((2, .5), (3, 1.5)):
        lam = kappa/4
        p = poisson.pmf(np.arange(18), lam)
        mass = second = 0.
        for counts in product(range(len(p)), repeat=m):
            base = np.prod(p[list(counts)])
            inserted = 0.
            for j, n in enumerate(counts):
                if n:
                    shifted = list(counts)
                    shifted[j] -= 1
                    inserted += np.prod(p[shifted])/m
            assert isclose(inserted/base, sum(counts)/(m*lam), rel_tol=1e-12)
            mass += inserted
            second += inserted**2/base
        assert isclose(mass, 1., rel_tol=1e-12)
        assert isclose(second**2, (1+4/(kappa*m))**2, rel_tol=1e-12)
    print("Gaussian ramps and Poisson insertions agree with both likelihood costs.")


def check_pulses():
    omega = np.exp(2j*pi/3)
    u = np.array([[omega**j, omega**(-j)] for j in range(3)])/sqrt(2)
    assert np.allclose(u.mean(axis=0), 0)
    assert np.allclose(u.conj().T @ u/3, np.eye(2)/2)
    for mu in (.001, .18, .85):
        effects = np.column_stack([np.full(3, sqrt(mu/2)), sqrt(2)*u])/sqrt(3)
        assert np.linalg.eigvalsh(effects.conj().T @ effects).max() <= 1+1e-14
        # Only these Fock coordinates contribute to the pilot and data clicks.
        for theta, pol in product((0, .43, 2.1, pi), u):
            a, b = sqrt(mu)*np.exp(1j*theta)*pol
            state = np.array([exp(-mu/2)*a**r*b**s/sqrt(factorial(r)*factorial(s))
                              for r,s in ((0,0),(1,0),(0,1),(0,2),(2,0))])
            plus, minus = (np.linalg.norm(state[1:3]+sign*state[3:])**2/2
                           for sign in (1,-1))
            assert np.isclose(plus-minus, exp(-mu)*mu**1.5*np.cos(theta), atol=1e-14)
            assert np.isclose(plus+minus, exp(-mu)*(mu+mu**2/4), atol=1e-14)
            probs = abs(effects.conj() @ state[:3])**2
            assert np.isclose(sum(probs), 1.5*mu*exp(-mu), atol=1e-14)
            loss = probs @ (1-abs(u.conj() @ pol)**2)/sum(probs)
            assert np.isclose(loss, (1-np.cos(theta))/3, atol=1e-14)
    print("Trine averaging, two pilot moments and conditional data loss agree.")


if __name__ == "__main__":
    check_density()
    check_pulses()
