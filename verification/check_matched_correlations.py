"""Deterministic checks for matched optical moments and an unresolved jump cell."""
from itertools import combinations, product
from math import factorial, pi

import numpy as np
from scipy.integrate import quad
from scipy.special import beta


def signed_measure(r):
    """Closed-form off-diagonal coefficients, with mass conservation at j=0."""
    j = np.arange(1, 2 * r)
    a = np.pi * j / r
    other = (-1.) ** (j + 1) / (2 * np.sin(a / 2) ** 2)
    return np.r_[0., a], np.r_[-other.sum(), other]


def harmonics():
    for r in (1, 2, 3, 8, 31, 128):
        theta, sigma = signed_measure(r)
        q = np.arange(0, r + 2)
        # An independent inverse DFT of the prescribed multipliers.
        p = np.arange(2 * r)
        target = np.minimum(p, 2 * r - p).astype(float)
        assert np.max(abs(np.fft.fft(-target**2) / (2*r) - sigma)) < 2e-9
        a, b = np.maximum(0., -sigma), np.maximum(0., sigma)
        assert np.isclose(a.sum(), r*r/2) and np.isclose(b.sum(), r*r/2)
        generator = np.exp(1j * np.outer(q, theta)) - 1
        ga = (generator @ a - q*q)/2
        gb = generator @ b / 2
        error = np.max(abs(ga[:-1] - gb[:-1]))
        assert error < 2e-9 and abs((ga[-1] - gb[-1]) + 2*r) < 2e-9
        print(f"r={r}: maximum matched generator error {error:.3g}, "
              f"first mismatch {(ga[-1] - gb[-1]).real:g}")


def odd_gaps():
    """Enumerate all two-list interleavings, independent of the spacing integral."""
    cases = 0
    for r in (1, 2, 3):
        for m in range(1, 5):
            for marks in product(range(1, 2*r, 2), repeat=m):
                for indices in combinations(range(2*m), m):
                    x = np.zeros(2*m, dtype=bool)
                    x[list(indices)] = True
                    changes = np.zeros(2*m)
                    changes[x], changes[~x] = marks, -np.array(marks)
                    diff = changes.cumsum()[::2]
                    chords = abs(np.exp(1j*np.pi*diff/r) - 1)**2
                    assert chords.min() >= 4/r**2 - 1e-12
                    cases += 1
            for flux_ratio in (1., 10., 100.):
                z = 4 * flux_ratio
                integral = quad(lambda u: u**(m-1)*(1-u)**m*np.exp(-z*u),
                                0, 1, epsabs=1e-16)[0] / beta(m, m+1)
                assert 0 < integral <= factorial(2*m)/factorial(m)/z**m
    print("odd-gap interleavings", cases)


def cell_test():
    """Integrate a displaced path exactly on each constant piece of a segment."""
    r = 12
    F, L = 9*r**4, 1/r**2
    marks = np.array([11, 1, 5, 3, 7, 1])
    times = L * np.array([.5101, .5102, .5103, .5104, .71, .85])
    factors = np.exp(1j*pi*marks/r)
    cells = np.ceil(F*L*abs(1-factors)**2)
    left = L * np.floor(cells*times/L)/cells
    right = left + L/cells
    assert (np.diff(left) < 0).any()
    cuts = np.unique(np.r_[0., left, right, L])
    m = len(times)
    peak = 0.
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        h = hi-lo
        edges = np.r_[lo, times[(lo < times) & (times < hi)], hi]
        pieces = []
        for a, b in zip(edges[:-1], edges[1:]):
            mid = (a+b)/2
            actual = np.prod(factors[times <= mid])
            coarse = np.prod(factors[left <= mid])
            pieces.append(((a-lo)/h, (b-lo)/h, np.sqrt(F*h)*(actual-coarse)))
        for k in range(-16, 17):
            amp = sum(x*(b-a)*np.sinc(k*(b-a))*np.exp(-1j*pi*k*(a+b))
                      for a, b, x in pieces)
            bound = m if k == 0 else 3*m/(2*pi*abs(k))
            peak = max(peak, abs(amp)/bound)
    assert 0 < peak <= 1 + 1e-12
    print(f"coarse order changed, peak amplitude/bound {peak:.6f}")


if __name__ == "__main__":
    harmonics()
    odd_gaps()
    cell_test()
