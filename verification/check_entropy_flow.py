"""Deterministic finite examples and normalization checks for Wiener laser entropy."""

from itertools import product
from math import exp, factorial, fsum, pi, sqrt

import numpy as np


NODES, WEIGHTS = np.polynomial.legendre.leggauss(64)


def integrate(function, left, right):
    half_width = (right - left) / 2.0
    points = half_width * NODES + (right + left) / 2.0
    return half_width * np.dot(WEIGHTS, function(points))


def close(actual, expected, tolerance):
    np.testing.assert_allclose(actual, expected, atol=tolerance, rtol=0)


def entropy(probabilities):
    probabilities = np.asarray(probabilities)
    assert probabilities.min() >= -2e-13
    positive = probabilities[probabilities > 0]
    return -np.dot(positive, np.log(positive))


def thermal_entropy(displacement):
    """g((sqrt(1+z^2)-1)/2), evaluated without small-z cancellation."""
    z = np.asarray(displacement)
    occupation = z * z / (2.0 * (1.0 + np.hypot(1.0, z)))
    return np.log1p(occupation) + occupation * np.log1p(1.0 / occupation)


def check_configuration_kernel():
    """Repeated, shared and distinct photon times in two fixed configurations."""
    times_left = [0.08, 0.35, 0.35, 0.87]
    times_right = [0.19, 0.35, 0.72]
    times = np.asarray(times_left + times_right)
    signs = np.asarray([1] * len(times_left) + [-1] * len(times_right))
    linewidth = 0.61
    duration = 1.14
    variance = linewidth * signs @ np.minimum.outer(times, times) @ signs

    grid = sorted({0.0, duration, *times})
    square_distance = 0.0
    for left, right in zip(grid, grid[1:]):
        mid = (left + right) / 2.0
        difference = sum(t >= mid for t in times_left) - sum(t >= mid for t in times_right)
        square_distance += linewidth * (right - left) * difference**2
    close(variance, square_distance, 2e-15)
    close(variance, linewidth * (0.08 + 0.16 + 0.15), 2e-15)
    return exp(-variance / 2)


def pinned_bin_state(bins, local_cap=2):
    """Pinned Brownian phase at t=0 followed by bins sampled at t=1,...,bins."""
    mean_photons = 0.62
    linewidth = 0.31
    probabilities = np.array([mean_photons**n / factorial(n) for n in range(local_cap + 1)])
    probabilities /= probabilities.sum()
    occupations = np.array(list(product(range(local_cap + 1), repeat=bins)))
    amplitudes = np.sqrt(np.prod(probabilities[occupations], axis=1))
    times = np.arange(1, bins + 1)
    covariance = linewidth * np.minimum.outer(times, times)
    differences = occupations[:, None, :] - occupations[None, :, :]
    variances = np.einsum("...i,ij,...j->...", differences, covariance, differences)
    density = np.outer(amplitudes, amplitudes) * np.exp(-variances / 2)
    return density, occupations, amplitudes, linewidth


def check_pinning_and_environment():
    short, occupations, weights, linewidth = pinned_bin_state(2)
    # Expand environmental coherent states in an explicitly truncated two-mode Fock basis.
    tail_counts = np.cumsum(occupations[:, ::-1], axis=1)[:, ::-1]
    displacement = sqrt(linewidth) * (tail_counts - np.average(tail_counts, axis=0, weights=weights**2))
    levels = np.arange(28)
    denominators = np.sqrt([float(factorial(k)) for k in levels])
    coefficients = np.exp(-displacement[:, :, None] ** 2 / 2) * displacement[:, :, None] ** levels
    coefficients /= denominators
    joint = np.einsum("i,ik,ij->ikj", weights, coefficients[:, 0], coefficients[:, 1])
    joint = joint.reshape(len(weights), -1)
    close(joint @ joint.T, short, 3e-15)

    long, occupations, _, linewidth = pinned_bin_state(4)
    totals = occupations.sum(axis=1)
    twirled = np.where(totals[:, None] == totals, long, 0.0)
    charge_probabilities = np.bincount(totals, weights=np.diag(long))
    short_entropy = entropy(np.linalg.eigvalsh(short))
    long_entropy = entropy(np.linalg.eigvalsh(long))
    twirled_entropy = entropy(np.linalg.eigvalsh(twirled))
    # Reveal the phases at t=2 and 4. The independent bridge interiors
    # at t=1 and 3 each have variance linewidth/2. The deterministic
    # conditional mean acts by a unitary and leaves the entropy unchanged.
    _, short_occupations, short_amplitudes, _ = pinned_bin_state(2)
    delta = np.subtract.outer(short_occupations[:, 0], short_occupations[:, 0])
    bridge = np.outer(short_amplitudes, short_amplitudes) * np.exp(-linewidth * delta**2 / 4)
    conditional = np.kron(bridge, bridge)
    differences = occupations[:, None, :] - occupations[None, :, :]
    # Conditional means at sites 1,2,3,4 from the two independent
    # endpoint increments, each of variance 2*linewidth.
    interpolation = np.array([[0.5, 0.0], [1, 0], [1, 0.5], [1, 1]])
    conditional_means = differences @ interpolation
    reconstructed = conditional * np.exp(-linewidth * np.sum(conditional_means**2, axis=-1))
    close(reconstructed, long, 3e-15)
    assert 2 * entropy(np.linalg.eigvalsh(bridge)) < long_entropy
    assert long_entropy > 2 * short_entropy
    assert 0.0 < twirled_entropy - long_entropy < entropy(charge_probabilities)
    return short_entropy, long_entropy, twirled_entropy


def check_poisson_characteristic():
    # Conditional on the count, the times are independent uniforms. Use this
    # exact expansion to test the compensated Poisson characteristic functional.
    def profile(points):
        return np.sqrt(2.0) * (0.91 * np.sin(pi * points) - 0.48 * np.sin(2 * pi * points))

    photon_count = 3.7
    one_photon = integrate(lambda t: np.exp(1j * profile(t) / sqrt(photon_count)), 0.0, 1.0)
    mean_profile = integrate(profile, 0.0, 1.0)
    count_weight = exp(-photon_count)
    count_series = 0j
    for n in range(64):
        count_series += count_weight * one_photon**n
        count_weight *= photon_count / (n + 1)
    count_series *= np.exp(-1j * sqrt(photon_count) * mean_profile)

    def log_characteristic(count):
        def exponent(points):
            argument = profile(points) / sqrt(count)
            return np.expm1(1j * argument) - 1j * argument

        return count * integrate(exponent, 0.0, 1.0)

    finite = np.exp(log_characteristic(photon_count))
    close(count_series, finite, 2e-14)
    assert abs(finite.imag) > 0.01  # Finite-flux statistics retain a third cumulant.
    variance = integrate(lambda t: profile(t) ** 2, 0.0, 1.0)
    close(variance, 0.91**2 + 0.48**2, 2e-14)
    # Split at the sole interior sign change of the bridge-mode profile.
    root = np.arccos(0.91 / 0.96) / pi
    third_moment = sum(integrate(lambda t: abs(profile(t)) ** 3, a, b)
                       for a, b in ((0.0, root), (root, 1.0)))
    errors = []
    for count in (4.0, 64.0, 1024.0):
        error = abs(log_characteristic(count) + variance / 2)
        assert error <= third_moment / (6 * sqrt(count)) + 2e-14
        errors.append(error)
    assert errors[0] > errors[1] > errors[2]
    return finite, errors


def check_covariance_modes():
    duration, flux, linewidth = 1.7, 2.3, 0.4
    # The tail-count covariance is Fℓ[T-max(s,t)], so its eigenfunctions
    # are cosines with a reflecting left end and a pinned right end.
    for j in range(1, 6):
        omega = (j - 0.5) * pi / duration
        def mode(t):
            return sqrt(2 / duration) * np.cos(omega * t)

        for s in (0.0, 0.13, 0.49, 1.1, duration):
            action = (duration - s) * integrate(mode, 0.0, s)
            action += integrate(lambda t: (duration - t) * mode(t), s, duration)
            close(flux * linewidth * action, flux * linewidth * mode(s) / omega**2, 2e-14)

    # Dirichlet bridge covariance after fixing both phase endpoints.
    for j in (1, 3, 6):
        omega = j * pi / duration
        def mode(t):
            return sqrt(2 / duration) * np.sin(omega * t)

        for s in (0.17, 0.81, 1.21):
            action = (1 - s / duration) * integrate(lambda t: t * mode(t), 0.0, s)
            action += s * integrate(lambda t: (1 - t / duration) * mode(t), s, duration)
            close(action, mode(s) / omega**2, 2e-14)


def check_entropy_integral():
    def transformed(log_x):
        return np.exp(log_x) * thermal_entropy(np.exp(-log_x))

    integral = fsum(integrate(transformed, boundary, boundary + 4)
                    for boundary in range(-48, 48, 4))
    close(integral, pi**2 / 4, 1e-12)
    # Finite-mode right-endpoint sums for conditioned bridges are lower
    # approximants. The finite T Gaussian sum uses midpoint frequencies.
    lower = []
    midpoint_sums = []
    for length in (32.0, 256.0, 2048.0):
        modes = np.arange(1, int(64 * length) + 1, dtype=float)
        lower.append(float(2 / length * thermal_entropy(length / (pi * modes)).sum()))
        midpoint_sums.append(float(2 / length * thermal_entropy(length / (pi * (modes - 0.5))).sum()))
    assert lower[0] < lower[1] < lower[2] < pi / 2
    assert all(bridge < midpoint for bridge, midpoint in zip(lower, midpoint_sums))
    assert abs(lower[-1] - pi / 2) < 0.02
    return integral, lower, midpoint_sums


def main():
    print(f"Configuration coherence                     {check_configuration_kernel():.9f}")
    short, long, twirled = check_pinning_and_environment()
    print(f"Pinned 2-bin / 4-bin / twirled 4-bin (nats) {short:.6f}  {long:.6f}  {twirled:.6f}")
    characteristic, errors = check_poisson_characteristic()
    print(f"Two-mode Poisson characteristic             {characteristic:.9f}")
    print("Log-characteristic errors at FL=4,64,1024  ", "  ".join(f"{x:.6f}" for x in errors))
    check_covariance_modes()
    print("Pinned and bridge covariance modes           passed")
    integral, lower, midpoint = check_entropy_integral()
    print(f"Entropy integral / normalized rate           {integral:.12f}  {2 * integral / pi:.12f}")
    print("Truncated bridge sums at K=32,256,2048     ", "  ".join(f"{x:.6f}" for x in lower))
    print("Truncated midpoint sums at same K           ", "  ".join(f"{x:.6f}" for x in midpoint))


if __name__ == "__main__":
    main()
