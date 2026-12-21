# Gaussian phase spectra and smoothness crossovers

The [Wiener](entropy-lower-bound.md) and [single-OU frequency](colored-frequency.md) theorems represent two possible source precisions. An arbitrarily weak independent white-frequency component changes the large-flux asymptotics of a purely colored source. More generally, a finite collection of Gaussian filter cascades has an entropy-flow exponent set by its least smooth nonzero component.

## Source model and result

Let the total unwrapped phase be the sum of independent real Gaussian phases with a single independent uniform initial angle. Each component $`y_i`$ solves the integrated linear-filter equation

```math
\frac{d}{dt}\prod_{a=1}^{m_i-1}
\left(\frac{d}{dt}+\kappa_{ia}\right)y_i(t)
=\sqrt{D_i}\,\dot W_i(t),
\qquad y_i(0)=0.
```

Here the number of components and their positive integer orders $`m_i`$ are fixed; $`\kappa_{ia}>0`$ and $`D_i>0`$. The $`W_i`$ are independent Wiener processes. For $`m_i>1`$, the derivative process is initialized in its stationary law, independently of future innovations. For $`m_i=1`$ the empty product is one, so this component is Wiener phase diffusion of strength $`D_i`$. A zero component can be omitted. The coefficient vector of the differential equation has a stable derivative subsystem, since all its poles are negative real. The emitted field is the conditional coherent state of amplitude $`\sqrt F\exp(i\theta+i\sum_i y_i(t))`$ in the rotating frame.

The unwrapped phase increments are stationary, but the unwrapped phase is not stationary. Use the following formal comparison spectrum for nonzero angular frequency $`\omega`$, equivalently the stationary frequency spectrum divided by $`\omega^2`$:

```math
P_i(\omega)=\omega^2\prod_{a=1}^{m_i-1}
(\omega^2+\kappa_{ia}^2),\qquad
A(\omega)=\sum_i \frac{D_i}{P_i(\omega)}.
```

In this notation the spectral measure in the positive-frequency integrals below is $`d\omega/\pi`$. Let $`b>0`$ be the unique solution of $`4F A(b)=1`$ and define the dimensionless shape $`K_b(u)=A(bu)/A(b)`$. Let

```math
h(z)=g\left(\frac{\sqrt{1+z^2}-1}{2}\right),
\qquad
g(n)=(1+n)\log(1+n)-n\log n.
```

**Theorem.** With duration tending to infinity first, the von Neumann entropy rate $`s=s_1`$ satisfies the upper bound

```math
s\le \frac{1}{\pi}\int_0^\infty
h(2\sqrt{F A(\omega)})\,d\omega
=\frac{b}{\pi}\int_0^\infty h(\sqrt{K_b(u)})\,du .
```

Along every sequence of positive parameter collections with fixed component orders and $`F/b\to\infty`$, the upper bound is asymptotically attained in the following uniform sense:

```math
\frac{s}{b}-\frac1\pi\int_0^\infty
h(\sqrt{K_b(u)})\,du\longrightarrow0.
```

The number of components and orders must remain fixed; the strengths and pole rates may vary. This is a theorem for the specified independent Gaussian cascades, not arbitrary rational spectra or arbitrary classical phase noise. The [telegraph source](telegraph-phase.md) has a different mechanism.

## Common covariance comparison

On an interval $`[0,T]`$, consider one component of order $`m=m_i`$. Its actual pinned phase covariance $`C_{P,i}`$ is obtained by integrating its stationary derivative with initial phase zero. Condition on the initial derivatives of order $`1,\ldots,m-1`$ and the terminal phase and derivatives of order $`1,\ldots,m-1`$. The conditional covariance $`C_{C,i}`$ is independent of the values of those variables. The difference $`C_{P,i}-C_{C,i}`$ is positive and of rank at most $`2m-1`$, by Gaussian conditioning on at most $`2m-1`$ linear variables. This includes Brownian motion, where only the terminal phase is conditioned.

The inverse covariance of the centered conditional phase is the clamped quadratic form

```math
Q_{C,i}(f)=\frac1{D_i}\int_0^T
\left|\frac{d}{dt}
\prod_{a=1}^{m_i-1}
\left(\frac{d}{dt}+\kappa_{ia}\right) f(t)
\right|^2 dt
```

on functions $`f\in H^{m_i}[0,T]`$ with $`f^{(r)}(0)=f^{(r)}(T)=0`$ for $`0\le r\lt m_i`$. To see this, use the companion state of the stable derivative equation, consisting of the first through $`(m_i-1)`$st derivatives. Its stationary initial Gaussian covariance is positive definite: an unconstrained scalar innovation drives the last coordinate, and successive powers of the companion drift and its last-coordinate input span the state. The stationary covariance is the integral of the corresponding controllability Gram matrix. Represent the independent whitened initial state and white-noise innovation by an isonormal Gaussian process on $`\mathbb R^{m_i-1}\oplus L^2[0,T]`$. The deterministic control map with this latent norm assigns each initial derivative vector and forcing a unique anchored phase in $`H^{m_i}`$. Conditioning the listed endpoint variables projects the latent inputs onto the kernel of the corresponding endpoint functionals. This kernel maps precisely to the clamped form domain; the initial-state contribution vanishes and the remaining squared input norm is $`Q_{C,i}`$. This supplies the stated covariance by the same restricted-control argument as for the [single-OU bridge](colored-frequency.md#lower-bound-using-independent-phase-and-frequency-bridges). The endpoint functionals are bounded on the latent space; no white-noise path is assumed to be in $`L^2`$.

For comparison let $`e_j(t)=\sqrt{2/T}\sin(\pi j t/T)`$, $`\omega_j=\pi j/T`$, and let $`C_{S,i}`$ be the diagonal covariance whose eigenvalues on this common sine basis are $`D_i/P_i(\omega_j)`$. The energy norm of its inverse form is

```math
Q_{S,i}(f)=\frac1{D_i}\sum_{j\ge1}
P_i(\omega_j)|\langle e_j,f\rangle|^2.
```

Its domain is contained in $`H^{m_i}`$ because the weights grow as $`\omega_j^{2m_i}`$; differentiating the partial sine sums shows convergence in that Sobolev norm. For a clamped function, all boundary derivatives of orders below $`m_i`$ vanish. Integration by parts against the sine and cosine basis shows that the $`L^2`$ squared norm of each derivative of order $`r\le m_i`$ is $`\sum_j\omega_j^{2r}|\langle e_j,f\rangle|^2`$; for odd $`r`$ the constant cosine coefficient vanishes from the zero endpoint traces. Expanding the absolute square in $`Q_{C,i}`$ and integrating by parts, all boundary terms vanish and the derivative norm coefficients are those of the even polynomial $`P_i(\omega)`$. Consequently $`Q_{C,i}=Q_{S,i}`$ on the clamped domain. The clamped domain is precisely the intersection of the sine form domain with the endpoint constraints and has codimension at most $`2m_i`$.

To compare the inverse forms, view their covariances as $`I I^*`$ for the compact inclusion $`I`$ of the sine energy Hilbert space into $`L^2`$. Restricting to the closed clamped subspace replaces this product by $`I\Pi_C I^*`$, where $`\Pi_C`$ is the orthogonal projection in the energy inner product. Therefore

```math
0\le C_{C,i}\le C_{S,i},
\qquad
\mathrm{rank}(C_{S,i}-C_{C,i})\le 2m_i .
```

This uses only finite-codimension endpoint conditions, not an assertion that clamped eigenfunctions are sines.

Since the phase components are independent, the pinned covariance is $`C_P=\sum_i C_{P,i}`$. For the lower bound, condition on every component's endpoint state in each block; the independent bridges have summed covariance $`C_C=\sum_i C_{C,i}`$. Put $`C_S=\sum_i C_{S,i}`$, with common sine eigenvalues $`A(\omega_j)`$, and set $`R=\sum_i 2m_i`$. The estimates just proved imply

```math
C_C=C_S-R_C,\qquad
C_P=C_C+R_P\le C_S+R_P ,
```

where $`R_C,R_P`$ are positive operators of rank no greater than $`R`$. Write the eigenvalues in decreasing order. The variational principle, restricted to the kernel of the perturbation, gives

```math
A(\omega_{j+R})\le\zeta_j(C_C)\le A(\omega_j),
\qquad \zeta_{j+R}(C_P)\le A(\omega_j).
```

Here the $`A(\omega_j)`$ are decreasing because all poles are real negative and all strengths are positive. The finite number $`R`$ of omitted pinned eigenvalues is bounded by the covariance trace. For fixed parameters, the stationary derivatives have finite variances and integrated variance is at most quadratic in elapsed time (and linear for a Wiener component), giving $`\mathrm{Tr}\,C_P=O(T^2+T^3)`$. These bounds also ensure finite trace and locally bounded entropy on bounded intervals.

## Upper entropy bound

The [Gaussian phase Gram representation](colored-frequency.md#exact-covariance-to-entropy-reduction) applies to every continuous covariance kernel here: the auxiliary coherent modes have real amplitudes

```math
\sqrt{\zeta_j(C_P)}
\int_0^T u_j(t)[d\Pi(t)-Fdt],
```

where the $`u_j`$ are real orthonormal covariance eigenfunctions and $`\Pi`$ is a rate-$`F`$ photon configuration drawn according to its Poisson measure. The auxiliary mixture has the same nonzero eigenvalues as the pinned field. Each mode entropy is bounded above by $`h(2\sqrt{F\zeta_j(C_P)})`$, using Gaussian maximum entropy at fixed covariance. Integrability follows from the spectral bounds and $`h(z)=O(z^2(1+|\log z|))`$ as $`z\downarrow0`$.

Use the eigenvalue upper bound above and divide the entropy sum by $`T`$. Each of the first $`R`$ terms is at most logarithmic in $`T`$ at fixed parameters. The remaining sum is bounded by the sine Riemann sum, converging to the asserted frequency integral. Initial global phase averaging contributes only $`H(\mathrm{Poisson}(FT))=o(T)`$. The uniformly phased field is stationary because each component phase has stationary increments and the uniform angle remains uniform when shifted. Together with finite entropy on bounded time intervals and subadditivity this establishes existence and the upper bound on the rate.

## Uniform matching lower bound

Let $`M=\max_i m_i`$. Define the component weights

```math
w_i=\frac{D_i/P_i(b)}{A(b)},\qquad
r_{ia}=\kappa_{ia}/b.
```

The normalized spectrum has the explicit form

```math
K_b(u)=\sum_i \frac{w_i}{u^2}
\prod_{a=1}^{m_i-1}\frac{1+r_{ia}^2}{u^2+r_{ia}^2}.
```

The weights are nonnegative and sum to one. At each positive $`u`$,

```math
\min(u^{-2},u^{-2M})\le K_b(u)\le
\max(u^{-2},u^{-2M}).
```

This comparison gives an integrable entropy majorant: near zero, $`h(\sqrt{K_b(u)})`$ grows at most logarithmically, and at infinity it is at most $`O(u^{-2}(1+\log u))`$. Along any parameter sequence, the weights and the pole ratios in the compactification $`[0,\infty]`$ admit a convergent subsequence. The limiting shape $`K_*(u)`$ then exists at each positive $`u`$ (a factor with $`r_{ia}=\infty`$ is interpreted as one), and dominated convergence applies to the entropy integral.

Condition mathematically on every component's full endpoint state in blocks of duration $`L=K/b`$, with $`K>0`$ fixed. Each centered conditional phase is an independent bridge: future innovations are independent given the Markov state, and the endpoints of each block condition only that block once the states are given. Known conditional means are removable by deterministic phase modulation, which is unitary. By factorization of the conditional coherent product state and concavity, the rate is at least the entropy of one centered block divided by $`L`$.

In scaled time $`x=bt\in[0,K]`$, let the operator $`4F C_C`$ be represented by its unitarily rescaled covariance. Its decreasing eigenvalues $`\Lambda_j`$ obey

```math
d_{j+R}\le\Lambda_j\le d_j,\qquad
d_j=K_b(\pi j/K).
```

We need a uniform bound on the real normalized eigenfunctions $`v_j`$ in scaled time for the first finitely many $`j`$. Their sine coefficients need not have a known closed form. The operator comparison to the diagonal covariance of eigenvalues $`d_j`$ suffices. For an eigenfunction $`v`$ of eigenvalue $`\Lambda>0`$, the rescaled $`4F C_C`$ is at least $`\Lambda |v\rangle\langle v|`$ and at most its diagonal sine comparator. Let $`a_j`$ be the sine coefficients of $`v`$. Test this operator inequality with the finite sum having coefficients $`a_j/d_j`$ for $`j\le N`$. This yields

```math
\Lambda\left(\sum_{j\le N}\frac{|a_j|^2}{d_j}\right)^2
\le\sum_{j\le N}\frac{|a_j|^2}{d_j}.
```

Hence $`\sum_j |a_j|^2/d_j\le1/\Lambda`$. For fixed $`K`$, the preceding spectral majorant bounds $`(\pi j/K)^2 d_j`$ uniformly in all parameters and all $`j\ge1`$. Also $`\Lambda`$ is uniformly positive for each fixed mode index by the lower bound with $`d_{j+R}`$. It follows that the $`H^1`$ norms of these finitely many $`v`$ are bounded uniformly. The anchored sine form and the one-dimensional Sobolev estimate give a uniform supremum bound. This is the needed control even when the parameters vary with $`F`$.

The corresponding physical orthonormal modes are $`u_j(t)=\sqrt b\,v_j(bt)`$. The centered Poisson projections

```math
Z_j=F^{-1/2}\int_0^L u_j(t)[d\Pi(t)-Fdt]
```

have identity covariance. At each fixed finite collection of modes, their joint characteristic function has logarithm

```math
F\int_0^L
\left(e^{i f(t)/\sqrt F}-1-i f(t)/\sqrt F\right)dt
=-\frac{\|f\|_2^2}{2}
+O\left(\frac{\|f\|_\infty\|f\|_2^2}{\sqrt F}\right),
```

where $`f=\sum_j a_j u_j`$ for real fixed coefficients $`a_j`$. The error is $`O_{K,a}(\sqrt{b/F})`$, by the uniform supremum bound. The vector converges weakly to independent standard normals. In the auxiliary Gram state its amplitudes are $`\sqrt{\Lambda_j}Z_j/2`$. Along the subsequence on which the spectral shape converges, select a further subsequence on which the first finitely many bounded eigenvalues converge. Convergence in law of the amplitudes gives trace-norm convergence of their finite-mode coherent-state mixtures, by coupling and the continuity of coherent-state projectors.

For a mixture of pure product coherent states, the entropy of a retained subset of modes cannot exceed that of the full mixture (Holevo information cannot increase under partial trace). Entropy lower semicontinuity and the limiting Gaussian entropy formula, together with the eigenvalue lower bound, therefore give at fixed $`K`$ and any finite number of retained modes $`J`$,

```math
\liminf\frac{s}{b}\ge
\frac1K\sum_{j=1}^{J}
h\left(\sqrt{K_*(\pi(j+R)/K)}\right).
```

This lower bound is independent of the further eigenvalue subsequence and consequently valid along the shape subsequence. Taking $`J\to\infty`$ and then $`K\to\infty`$, the sum approaches the positive-frequency integral of the limiting shape divided by $`\pi`$. The first $`R`$ omitted terms contribute $`O(\log K/K)`$ because of the same entropy majorant. The upper bound converges to that integral by dominated convergence. Every parameter sequence has such subsequences, proving the uniform asymptotic statement. Neither limit relies on jointly Gaussianizing the full optical field or on exchanging the duration and high-flux limits.

## Smoothness exponent and universal constant

At fixed source parameters, let $`m=\min_i m_i`$ and $`D_*=\sum_{i:m_i=m}D_i`$. The least smooth source fixes the high-frequency tail $`A(\omega)\sim D_*\omega^{-2m}`$. Therefore $`b\sim (4FD_*)^{1/(2m)}`$, every fixed $`u>0`$ has $`K_b(u)\to u^{-2m}`$, and the theorem yields

```math
s\sim C_m (F D_*)^{1/(2m)},\qquad
C_m=\frac{4^{1/(2m)}}{\pi}
\int_0^\infty\frac{t\,dt}{\sinh^{\,2-1/m}(t)} .
```

The constant follows by integration by parts in $`\int_0^\infty h(u^{-m})du`$ and substituting $`u^{-m}=1/\sinh t`$. The endpoint terms vanish by the entropy bounds; $`h'(z)=[z/\sqrt{1+z^2}]\mathrm{asinh}(1/z)`$. At $`m=1`$ one obtains $`C_1=\pi/2`$ and at $`m=2`$ one obtains the [colored-frequency coefficient](colored-frequency.md#constants-and-physical-consequence) $`C_2=1.198140234736\ldots`$.

## White-frequency floor on an OU frequency source

For an independent Wiener phase with variance $`\ell_{\mathrm w}t`$ and one OU frequency with parameters $`D,\kappa`$, the comparison spectrum is

```math
A(\omega)=\frac{\ell_{\mathrm w}}{\omega^2}
+\frac{D}{\omega^2(\omega^2+\kappa^2)}.
```

The uniform theorem covers both limiting pure sources by omitting a zero-strength component. In this case it gives an explicit two-parameter crossover at all relative strengths and pole rates subject to $`F/b\to\infty`$. The normalization $`4F A(b)=1`$ makes its shape a convex weighted sum of the white shape $`u^{-2}`$ and the single-OU shape. Write

```math
w=\frac{4F\ell_{\mathrm w}}{b^2},\qquad
\tau=\frac{b^2}{b^2+\kappa^2}.
```

Then $`K_b(u)=w/u^2+(1-w)/[\tau u^4+(1-\tau)u^2]`$, and

```math
\frac{s}{b}=
\frac1\pi\int_0^\infty
h\left(\sqrt{\frac{w}{u^2}
+\frac{1-w}{\tau u^4+(1-\tau)u^2}}\right)\,du+o(1).
```

For fixed $`D,\kappa>0`$, any fixed positive white strength eventually restores the square-root exponent and coefficient $`\pi/2`$ of the Wiener source. The singular crossover for a vanishing floor occurs when $`\ell_{\mathrm w}`$ is of order $`\sqrt{D/F}`$. More explicitly, define $`b_0=\sqrt{2}(FD)^{1/4}`$ and suppose $`\ell_{\mathrm w}\sqrt{F/D}\to a\in[0,\infty)`$ as $`F\to\infty`$. In this regime $`b/b_0`$ tends to the unique positive finite solution of $`x^{-4}+2a x^{-2}=1`$, by the normalization at $`b`$. The uniform theorem and the substitution $`\omega=b_0 u`$ yield

```math
\frac{s}{b_0}\longrightarrow \frac1\pi
\int_0^\infty h(\sqrt{u^{-4}+2a u^{-2}})\,du .
```

The factor $`2a`$ follows from $`b_0^2=2\sqrt{FD}`$. At $`a=0`$, the pure quarter-power law is recovered. If $`\ell_{\mathrm w}\sqrt{F/D}\to\infty`$ with $`D,\kappa`$ fixed and $`F/\ell_{\mathrm w}\to\infty`$, the scale $`b\sim2\sqrt{F\ell_{\mathrm w}}`$ gives the Wiener coefficient. Thus the two mechanisms compete at the entropy-producing frequency, rather than at the integrated long-time phase diffusion rate $`\ell_{\mathrm w}+D/\kappa^2`$.

## Scope and attribution

Real positive filter poles ensure the nonnegative monotone comparison spectrum and the uniform shape majorant. More general resonances, zeros of the frequency transfer function, infinitely many components, nonstationary derivative initializations and amplitude noise are outside the present uniform theorem. Even with a finite cascade, its noise model need not match all frequencies of a particular real laser. This theorem concerns the quantum entropy of ideal unmeasured coherent-output mixtures, not an entropy assigned to a Gaussian optical approximation, or a noise-spectrum estimation problem.

The single-Wiener and OU proofs supply the exact Poisson Gram and bridge-limit method. The new steps are the finite-cascade energy domains, the finite-rank covariance comparison of their **sum**, the parameter-uniform control of its eigenfunctions, and the common smoothness and mixed-noise frontier. The bulk Gaussian integral is an upper bound for non-Gaussian coherent ensembles and must be matched by the lower bound; it cannot be inferred merely from known entropy-rate formulas for stationary Gaussian quantum states.

[Prior work](../references/RELATED_WORK.md) · [Telegraph comparison](telegraph-phase.md) · [Verification](../verification/README.md)
