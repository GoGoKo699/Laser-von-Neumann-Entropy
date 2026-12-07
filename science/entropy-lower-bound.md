# Recovering the coefficient from below

Modes with frequencies of order $`b=2\sqrt{F\ell}`$ account for a finite fraction of the upper-bound integral. On a time interval of order $`1/b`$, the average photon count grows as $`\sqrt{F/\ell}`$. This suggests the Gaussian statistics needed to attain the bound. The proof conditions on a pair of endpoint phases and proves convergence for finitely many modes before passing to the entropy rate. [Covariance spectrum and upper bound](entropy-upper-bound.md)

## Independent phase bridges

Fix a block duration $`L`$ and consider $`n`$ successive blocks. Reveal the initial uniform phase and the **unwrapped** Brownian phase at every block boundary in the mathematical ensemble. Conditioning on these real values makes the interior paths independent Brownian bridges. Within each block their means interpolate linearly between the endpoints. Removing a given mean multiplies the optical amplitude by a deterministic phase function, which acts unitarily on the field. Every conditional block therefore has the same entropy $`S_{\rm br}(L)`$. Conditional on the endpoints the optical state is a tensor product across blocks, since coherent states factor over disjoint temporal intervals. Concavity of entropy gives

```math
S(\rho_{nL})\ge n S_{\rm br}(L),\qquad
s_1\ge \frac{S_{\rm br}(L)}{L}.
```

Only the entropy inequality uses the revealed endpoints. The beam in the definition of $`s_1`$ still has an unobserved phase.

## Environmental modes for a bridge

With its endpoints pinned to zero, the bridge phase covariance at $`s,t\in[0,L]`$ is $`\ell[\min(s,t)-st/L]`$. The bracket is the Green function of $`-d^2/dt^2`$ with the function zero at both endpoints. Its normalized real modes and frequencies are

```math
u_j(t)=\sqrt{2/L}\sin(\omega_jt),\qquad
\omega_j=\pi j/L,\qquad j\ge1.
```

For any signed difference of two photon configurations, the variance of its integrated phase is a quadratic form in this covariance kernel. Expanding the kernel in its sine modes gives a sum of squares. The series converges absolutely and uniformly for the kernel on this fixed interval because the eigenvalues decrease as $`j^{-2}`$ and the eigenfunctions are uniformly bounded. The same coherent-state overlap construction as for the pinned field therefore gives the exact bridge spectral partner. Conditional on a rate-$`F`$ Poisson counting measure $`\Pi`$, its coherent amplitudes are

```math
A_j=\frac{\sqrt{\ell}}{\omega_j}
   \int_0^L u_j(t)\,[d\Pi(t)-F\,dt].
```

Centering leaves all overlap differences unchanged. These coordinates define a square-summable amplitude almost surely, as $`\sum_j\mathbb E |A_j|^2=\sum_j F\ell/\omega_j^2\lt\infty`$. Each configuration labels a pure product coherent state in this mode basis. Its first $`m`$ modes have entropy zero conditional on the configuration. Thus the Holevo information of that ensemble on the first $`m`$ modes is their mixture entropy. Monotonicity of Holevo information under partial trace gives $`S_{\rm br}(L)\ge S(\sigma_{{\rm br},m})`$ for this marginal. Equivalently, the discarded modes have nonnegative conditional entropy for this separable mixture. The bridge entropy is finite by the Gaussian upper-bound argument with the integer frequencies above. [Finite-time Gram representation](beam-state.md)

## The many-photon limit at fixed scaled duration

Fix a dimensionless $`K>0`$ and an integer $`m`$. Set $`L=K/b`$, so the expected number of photons per block is $`FL=(K/2)\sqrt{F/\ell}`$. Consider the standardized integrals

```math
Z_j=\frac{1}{\sqrt F}\int_0^L
             u_j(t)\,[d\Pi(t)-F\,dt],\qquad j\le m.
```

The Poisson covariance identity and mode orthonormality give the identity covariance for this vector. To see that its limit is Gaussian, take any fixed real coefficients $`c_j`$ and put $`f(t)=\sum_{j\le m}c_j u_j(t)`$. The logarithm of the characteristic function of $`\sum_j c_jZ_j`$, evaluated at argument one, is

```math
F\int_0^L
  \big(e^{if(t)/\sqrt F}-1-if(t)/\sqrt F\big)\,dt.
```

Its quadratic term is $`-\sum_j c_j^2/2`$. The absolute remainder is at most $`\|f\|_\infty\|f\|_2^2/(6\sqrt F)`$, which vanishes as $`FL\to\infty`$ since $`m`$ and the coefficients are fixed and each sine has magnitude at most $`\sqrt{2/L}`$. This identifies the joint limit of the $`Z_j`$ as independent standard normals along every path with $`F/\ell\to\infty`$. Since $`A_j=KZ_j/(2\pi j)`$, the limiting real displacements have standard deviations $`K/(2\pi j)`$.

For fixed $`m`$ this distributional convergence gives trace-norm convergence of the coherent-state mixtures. For example, couple the finite-dimensional amplitude vectors to converge almost surely, use continuity of each coherent projector in trace norm, and integrate the bound by two. The limit is a product of one-mode Gaussian-displaced vacua. Its entropy is the sum of their Gaussian entropies. Lower semicontinuity suffices for the required direction of inequality, yielding

```math
\liminf_{F/\ell\to\infty}\frac{s_1}{b}
\ge\frac{1}{K}\sum_{j=1}^m h\!\left(\frac{K}{\pi j}\right).
```

## Removing the two cutoffs

First send $`m\to\infty`$ at fixed $`K`$. The terms are nonnegative. Next send $`K\to\infty`$. The resulting right-endpoint sums converge to $`\pi^{-1}\int_0^\infty h(1/u)\,du`$, since the integrand is decreasing and integrable at both endpoints. Its integral equals $`\pi^2/4`$. The liminf of $`s_1/b`$ is thus at least $`\pi/4`$, matching the upper bound. Restoring dimensions gives

```math
s_1=\frac{\pi}{2}\sqrt{F\ell}\,[1+o(1)]
\qquad(F/\ell\to\infty).
```

The long-duration limit entered before any choice of $`K`$ and $`m`$. Gaussian convergence was used only after fixing both cutoffs. This order allows individual photon configurations to retain their discrete Poisson statistics at every finite coherence.

### Why the prefactor matters

Purity weights the largest density-operator eigenvalues more heavily than von Neumann entropy does. Both entropies have the same natural rate scale for this beam, yet accounting for the full spectrum increases the high-coherence coefficient from one to $`\pi/2`$. At finite coherence the result above supplies a rate upper bound and the bridge supplies lower bounds. A finite-coherence equality would require further information on the Poisson mixture. [Wiseman's Rényi-2 calculation](https://arxiv.org/pdf/2512.01230) · [Model and units](beam-state.md)
