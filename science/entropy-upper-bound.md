# Bounding the entropy from the covariance

The auxiliary coherent field encodes all the finite-interval eigenvalues needed for the beam entropy. Its count amplitudes have an explicit covariance spectrum. Replacing each mode by the Gaussian state with the same quadrature covariance gives an upper bound for every photon flux and linewidth. [Beam model and exact spectral representation](beam-state.md)

## Modes of the cumulative count

Reverse time in the auxiliary amplitude $`a_x(s)`$. At time $`t`$ the resulting count has accumulated over an interval of length $`t`$. The covariance of two Poisson counts is their expected count in the common part of the intervals. Consequently the covariance operator of the centered *real amplitudes* has kernel

```math
C(t,s)=F\ell\min(t,s).
```

The kernel $`\min(t,s)`$ is the Green function of $`-d^2/dt^2`$ with the function zero at $`0`$ and its derivative zero at $`T`$. This follows by differentiating the integral kernel twice with respect to $`t`$ and inspecting its endpoints. Therefore its modes are sines with half-integer frequencies. For $`j=1,2,\ldots`$ the frequency and real-amplitude variance are

```math
\omega_j=\frac{(j-1/2)\pi}{T},\qquad
\lambda_j=\frac{F\ell}{\omega_j^2}.
```

## Maximum entropy for each mode

Use canonical quadratures with vacuum variances $`1/2`$. Real coherent amplitude $`a`$ shifts the mean position by $`\sqrt{2}\,a`$. The $`j`$th marginal thus has position variance $`1/2+2\lambda_j`$, momentum variance $`1/2`$, and zero cross covariance. Define

```math
\begin{aligned}
g(n)&=(n+1)\log(n+1)-n\log n,\\
h(z)&=g\!\left(\frac{\sqrt{1+z^2}-1}{2}\right).
\end{aligned}
```

Set $`g(0)=0`$ by continuity. A Gaussian with this covariance has symplectic eigenvalue $`\sqrt{1+4\lambda_j}/2`$ and entropy $`h(2\sqrt{\lambda_j})`$. A Gaussian maximizes von Neumann entropy at fixed mean and covariance. One proof compares the state to the matching Gaussian by relative entropy. The logarithm of that Gaussian is quadratic in the quadratures, so both states give it the same expectation. [Weedbrook et al., *Gaussian Quantum Information*](https://doi.org/10.1103/RevModPhys.84.621)

Subadditivity gives the sum of these bounds for the first $`m`$ modes. To pass to all modes, project each amplitude onto the first $`m`$ and put the remaining modes in vacuum. Each square-integrable amplitude converges in norm, hence the resulting coherent projectors converge in trace norm. Integration preserves convergence since their trace distances are bounded by two. Entropy is lower semicontinuous in this limit. It follows that the pinned entropy obeys the finite-time inequality

```math
S(\rho_T^0)\le\sum_{j=1}^{\infty}h(b/\omega_j),
\qquad b=2\sqrt{F\ell}.
```

The small-argument behavior $`h(z)=O(z^2[1+|\log z|])`$ makes the series finite and uniformly bounded on every bounded interval of durations. No independence assumption about different finite-time mode amplitudes enters this inequality.

## Evaluating the continuum envelope

The frequencies have spacing $`\pi/T`$. After dividing by duration, their sum tends to a frequency integral. The change $`\omega=bu`$ gives

```math
s_1\le \frac{b}{\pi}\int_0^\infty h(1/u)\,du .
```

The initial-phase overhead vanishes per unit time. For convergence of the midpoint sums, the positive decreasing integrand is $`O(1+|\log u|)`$ near zero and $`O((1+\log u)/u^2)`$ at infinity. The first midpoint cell is controlled by twice its lower-half integral, and the far tail by the integral test.

To compute the constant, write $`n(u)=(\sqrt{1+u^{-2}}-1)/2`$. Integration by parts replaces $`g(n(u))`$ by $`-u n'(u)\log[(n(u)+1)/n(u)]`$ under the integral. The endpoint terms vanish by the preceding estimates. Under $`u=\sinh t`$ the logarithm becomes $`2t`$, which gives

```math
\begin{aligned}
\int_0^\infty h(1/u)\,du
&=\int_0^\infty\frac{t}{\sinh t}\,dt \\
&=2\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2}
=\frac{\pi^2}{4}.
\end{aligned}
```

The series follows by expanding $`1/\sinh t`$ into positive exponentials and integrating term by term. Thus $`s_1\le(\pi/2)\sqrt{F\ell}`$ at every positive $`F,\ell`$. Equality to leading order requires a lower bound on the entropy of the correlated Poisson mixture itself. [Matching lower bound](entropy-lower-bound.md)
