# The beam state and its entropy flow

A photon counter looking at this beam records an ordinary Poisson process. Its rate $`F`$ stays constant while the optical phase diffuses. How much von Neumann entropy does the outgoing *field* carry each second? The answer depends on coherence between photon configurations, including configurations that have exactly the same photon count.

## Result

Let $`F>0`$ be the photon flux and $`\ell>0`$ the phase-increment variance per unit time. At fixed parameters let $`s_1`$ be the long-time von Neumann entropy per unit time. For a single polarization and spatial mode, coherent conditional on the phase trajectory, the result is

```math
\lim_{F/\ell\to\infty}\frac{s_1}{\sqrt{F\ell}}=\frac{\pi}{2}.
```

Natural logarithms give nats per unit time. Multiply by Boltzmann's constant for thermodynamic entropy units. The duration limit defining $`s_1`$ comes first. This choice allows a beam of arbitrarily small positive linewidth to lose memory of its initial phase. Wiseman obtained the coefficient one for the Rényi-2 entropy rate in this same high-coherence limit. The ratio of the two rates therefore tends to $`\pi/2`$. [Wiseman, *Entropy Flow of a Laser Beam*, Eqs. (1)–(5)](https://arxiv.org/pdf/2512.01230)

This page and the following two bounds use the Wiener model. A different phase covariance from stationary low-pass frequency noise leads to the [colored-frequency crossover](colored-frequency.md); the Gram construction remains exact but the temporal precision operator changes order. [Mixed Gaussian phase noise](mixed-gaussian.md) treats a finite sum of such filter cascades and the singular white-frequency floor. [Telegraph phase noise](telegraph-phase.md) has the same Lorentzian spectrum as a matched Wiener source but requires a different entropy argument.

## A field on a finite time interval

The temporal modes on $`[0,T]`$ form the one-particle space $`L^2[0,T]`$. In the associated bosonic Fock space let $`|\beta_\phi\rangle`$ denote the normalized coherent state with amplitude function

```math
\beta_\phi(t)=\sqrt{F}\,e^{i\phi(t)},\qquad
\phi(t)=\theta+\sqrt{\ell}\,W(t).
```

Here $`W`$ is standard real Brownian motion. A known carrier frequency has been removed by a mode rotation. The phase increments have variance $`\ell|t-s|`$ and the normalized first-order field correlation is $`e^{-\ell|t-s|/2}`$. These conventions fix the linewidth factor in the result. Averaging the coherent projector over $`W`$ at $`\theta=0`$ gives the **pinned state** $`\rho_T^0`$. A further average over an independent uniform $`\theta`$ gives the **stationary state** $`\rho_T`$. The quantity of interest is

```math
s_1=\lim_{T\to\infty}\frac{S(\rho_T)}{T},
\qquad S(\rho)=-\mathrm{Tr}(\rho\log\rho).
```

## Where the photon-count fluctuations enter

A configuration $`x`$ is a finite unordered set of photon times in the interval. Denote the law of a rate-$`F`$ Poisson configuration by $`P_F`$. In the ordered sector $`0\lt t_1\lt\cdots\lt t_n\lt T`$ its density is $`e^{-FT}F^n`$ with respect to Lebesgue measure. The sector $`n=0`$ is included. The squared configuration amplitudes of the zero-phase coherent field give exactly this law. Dividing every Fock wavefunction by that positive coherent amplitude implements a unitary change to $`L^2(P_F)`$. In this representation the zero-phase vector is the constant function one, and the conditional field has wavefunction

```math
\psi_\phi(x)=\exp\!\left(i\sum_{t\in x}\phi(t)\right).
```

Write $`N_x(s)`$ for the number of times in $`x`$ at or after $`s`$. In a matrix element between configurations $`x,y`$, the random phase difference equals a single Wiener integral. Indeed $`W(t)=\int_0^t dW(s)`$, so each photon time contributes its interval indicator to the integrand. Taking the Gaussian characteristic function gives the exact integral kernel of the pinned density operator relative to $`P_F`$,

```math
K_T(x,y)=\exp\!\left[
-\frac{\ell}{2}\int_0^T (N_x(s)-N_y(s))^2\,ds\right].
```

## A second state with the same spectrum

For each $`x`$ introduce a real amplitude in an auxiliary copy of $`L^2[0,T]`$,

```math
a_x(s)=\sqrt{\ell}\,[N_x(s)-F(T-s)].
```

The subtracted function centers the amplitude. The overlap of real-amplitude coherent states is $`\langle a_y|a_x\rangle=\exp(-\|a_x-a_y\|^2/2)`$, exactly $`K_T(x,y)`$. The vector-valued function $`x\mapsto |a_x\rangle`$ has unit norm in the joint Hilbert space of $`L^2(P_F)`$ and the auxiliary bosonic field. Its first reduced state has kernel $`K_T`$. Its second reduced state is

```math
\sigma_T=\int |a_x\rangle\langle a_x|\,dP_F(x).
```

The two reductions of a pure state have the same nonzero eigenvalues, hence $`S(\rho_T^0)=S(\sigma_T)`$. All these identities hold at finite $`T`$. The auxiliary state is a mixture over *Poisson* count trajectories. Its covariance can be computed exactly, and later a central limit argument will explain which of its modes become Gaussian.

## Initial phase and stationarity

Uniform phase averaging dephases the total photon number $`M`$. Its outcome law is Poisson with mean $`FT`$ for both initializations. Dephasing is a mixture of unitaries and increases entropy by at most the Shannon entropy of the number outcome. For the upper estimate, coherently record $`M`$ in an auxiliary register, then use the entropy triangle inequality on field and register. Thus

```math
0\le S(\rho_T)-S(\rho_T^0)\le H(M).
```

At fixed mean $`FT`$ the geometric distribution maximizes the entropy of a nonnegative integer, giving $`H(M)\le (1+FT)\log(1+FT)-FT\log(FT)`$. The overhead grows only logarithmically with duration. Stationarity under time translations makes $`S(\rho_T)`$ subadditive in $`T`$. The finite-time upper bound on the next page is locally bounded in $`T`$. The continuous-parameter subadditivity lemma then gives existence of the rate, and the pinning inequality gives the same rate from $`\rho_T^0`$.

The upper bound uses the covariance spectrum of the auxiliary field. The matching lower bound uses short intervals whose phase endpoints have been specified. [Gaussian entropy upper bound](entropy-upper-bound.md) · [Matching lower bound](entropy-lower-bound.md)
