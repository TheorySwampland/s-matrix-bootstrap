# Froissart growth with exact elastic unitarity

Status on 2026-11-15: **unresolved; exploration active**. The full [entry](../ENTRY.md), [authoritative problem](../input/61-froissart-growth-elastic-unitarity.md), and [input provenance](../input/README.md) have been read. Two research batches have produced an explicit delayed Froissart seed, a full elastic-kernel size bound, and a signed spectral filter with absorptive partial-wave positivity. These are components of a possible construction; they have not been assembled into an amplitude in $\mathcal A_K$. No general no-go theorem has been obtained. The derivations below await separate independent review.

## Current construction

[The delayed seed](../work/delayed-seed.md) is an explicit crossing-symmetric analytic function whose cuts start at any chosen $T>16$. It has the required polynomial bound and local Hölder boundary values, is real in the physical elastic interval, and has a strictly positive ordinary limit of $\sigma_B(s)/\log^2s$. After one common positive rescaling, every partial wave obeys the unitarity inequalities for every sufficiently large energy $s\ge S$. The proof includes a positive-measure sector bound and an explicit background that controls the remaining crossed term uniformly in spin.

Reality on $(4,16)$ makes this seed suitable as a first-order input, but does not make it exactly elastic: its nonzero real waves still need quadratic absorption. The interval below $S$ and the nonlinear completion remain unresolved.

[The full-kernel estimate](../work/full-kernel-norm.md) closes a separate gap. Exact rapidity coordinates turn the entire physical Mandelstam kernel into a convolution bounded above and below by universal factors. Its bilinear map preserves the size weight

$$
t^p[1+\log(t/4)]^{-\beta},\qquad \beta>1,
$$

uniformly down to the elastic threshold when $p>-1/2$. This includes $p>1$ and complex bank values. It is a size estimate; it does not yet bound the reconstruction operator or establish Hölder continuity in the elastic variable.

[The conformal spectral filter](../work/conformal-spectral-filter.md) gives an explicit signed heavy contribution supported on a finite interval above 16. It leaves a prescribed positive light-strip density unchanged, suppresses its Cauchy transform uniformly for every physical transfer $t\le0$, and preserves nonnegative absorptive Legendre coefficients at every spin. Increasing its degree as $O(\log s)$ costs a larger but finite polynomial spectral norm. This supplies an explicit escape from the [same-order cancellation obstruction](../work/spectral-cancellation.md); the real partial waves and full nonlinear feedback are still uncontrolled.

A concrete compatible size envelope uses a heavy interval $[20,28]$ and

$$
p(x)=0.9+0.8\left[\operatorname{arcosh}6-\operatorname{arcosh}\frac{24-x}{4}\right].
$$

It gives $p(4)\simeq1.04837$, $p(16)\simeq1.82874$, and physical forward exponent $p(0)=0.9$, with a heavy spectral power approximately $2.88231$. Thus a growing elastic-strip norm can coexist with a subleading physical correction and finite polynomial cost. Compatibility of these size envelopes is not a fixed-point theorem.

## Necessary bound

Within the specified analytic class, the finite upper-limsup part of the target follows from the polynomial bound and the partial-wave inequalities. For a polynomial exponent $n>1$, in the problem's normalization,

$$
\limsup_{s\to\infty}\frac{\sigma_A(s)}{(\log s)^2}
\le\frac{\pi}{2}(n-1)^2.
$$

For $n\le1$ the limsup is zero. This is an exponent-dependent bound, not a proposed sharp Froissart–Martin coefficient. The unresolved existence requirement is therefore a strictly positive lower liminf, together with exact elasticity and crossing. The proof uses positive-transfer Legendre growth and is given in [the obstruction note](../work/obstruction-route.md#positive-transfer-growth).

The same partial-wave argument gives an exact forward-slope constraint. With $F_s(t)=\operatorname{Im}A(s+i0,t)$ and $F_s(0)>0$,

$$
\frac{\partial_tF_s(0)}{F_s(0)}
\ge\frac{\sigma_A(s)}{16\pi}-\frac1{s-4}.
$$

Higher moments require the $k$th normalized forward derivative to grow at least as a positive multiple of $(\log s)^{2k}$ for a putative solution. These constraints exclude fixed analytic forward profiles and finite analytic-trajectory Regge descriptions under the explicitly stated remainder assumptions. They leave nonuniform transfer limits and accumulating singularities available.

## Route result

| Route | Result obtained | Missing step |
| --- | --- | --- |
| [Delayed seed](../work/delayed-seed.md) | Explicit analytic and crossing-symmetric seed, real below 16, with positive Froissart coefficient and eventual all-spin inequalities. | Nonlinear light-cut completion and the intervening finite-energy interval. |
| [Full elastic kernel](../work/full-kernel-norm.md) | Full bilinear size closure for growing power weights with integrable logarithms; uniform elastic-threshold control. | Reconstruction, variable-exponent Hölder estimates, and subtraction equations. |
| [Spectral filter](../work/conformal-spectral-filter.md) | Signed heavy-band compensation preserves the positive light density and all-spin absorptive positivity, while suppressing physical transfer growth. | Control real waves, nonlinear sign changes, and the compensator's finite-energy band. |
| [Dispersive completion](../work/dispersive-route.md) | Crossing-grouped subtraction cancels ultraviolet terms. A Froissart-sized distant tail contributes only $O(\log^2S/S)$ on a fixed low-energy compact set. The generated light-cut angular scale reproduces $t=16s/(s-4)$. | Preserve inelastic inequalities uniformly in both energy and spin after nonlinear completion. |
| [Obstruction](../work/obstruction-route.md) | Uniform finite spin support on an open elastic interval forces the amplitude to vanish. A single-variable crossing sum cannot be an exact solution. Forward moment and upper-growth bounds are derived. | No contradiction has been found for the full allowed class with infinitely many waves and sign-changing double spectral density. |
| [Compactness](../work/compactness-route.md) | A sufficient theorem passes approximate elasticity and finite-range lower-growth bounds to a genuine solution, with explicit energy-grid error estimates. The upper growth bound need not be separately imposed on approximants. | Supply one sequence with uniform polynomial and boundary-approach control, expanding energy and spin ranges, and a fixed positive lower coefficient. |

## Why a small correction is insufficient

Smallness on a physical compact set and all-spin unitarity are different requirements. A light real partial-wave tail of order $e^{-\beta(4;s)\ell}$ requires an absorptive contribution at the squared scale $e^{-2\beta(4;s)\ell}$. An arbitrarily small absolute correction can overwhelm a faster-decaying seed margin at sufficiently large spin. Thus delaying a growing seed to high thresholds remains a possible start, but it must be accompanied by the nonlinear light double-spectral contribution.

The other difficulty is at large crossed transfer inside the elastic strip. For nonnegative real data bounded below by $t^p(\log t)^q$, the product region of the Mandelstam kernel gives a quadratic contribution at least of order $t^p(\log t)^{2q+1}$. This is a conditional estimate on a specific sign-controlled input; it is not a no-go theorem for arbitrary amplitudes. It explains why an ordinary contraction in a fixed growing logarithmic weight cannot simply be borrowed from the decaying constructions.

[The kernel-scaling note](../work/elastic-kernel-scaling.md) identified the endpoint transition: $q=-1$ generates an additional $\log\log t$, while $q<-1$ preserves the weight on the analyzed integration region. The new full-kernel estimate extends this size conclusion to the entire kernel. A solvable toy resummation shifts a Regge exponent; this remains a diagnostic rather than a result for the full crossing amplitude.

## Requirement status

There is currently no proposed full amplitude whose membership in $\mathcal A_K$ can be checked. Holomorphy, reality, crossing, polynomial growth, threshold regularity, eventual inequalities, and a positive asymptotic coefficient are established for the explicit seed. Exact elastic unitarity has not been solved with that tail, and neither the inequalities nor the positive coefficient have been proved for an elastically completed amplitude. The spectral filter proves absorptive positivity only for its specified nonnegative row input. The research objective has therefore not been achieved.

No full multiparticle S-matrix, global positivity of double spectral density, sharp coefficient, or limiting constant has been added to the target. The finite-spin and Regge exclusions apply to restricted routes, not to all of $\mathcal A_K$.

## Continuation

The next analytical target is to compose the full kernel with the conformal filter and an explicit subtracted crossing reconstruction. The filter's exact remainder formula factors the energy-dependent transfer power from a Cauchy singular integral. This is a concrete starting point for variable-exponent Hölder estimates. One must also solve the low partial-wave subtraction equations, control the finite interval up to $S$, and prove a relative high-spin margin estimate for the completed amplitude. The filter may cease to preserve positivity if nonlinear elastic feedback produces signed light-strip data, so that sign issue must be handled explicitly.

For an approximation route, the next concrete target remains a family satisfying the uniform hypotheses of the compactness criterion. Increasing a numerical cutoff without boundary control or a fixed lower coefficient would not establish the requested result. No numerical scan was run; a direct scalar evaluation checked the displayed parameter window, while the substantive results are analytical estimates.

## Record

The focused notes contain complete derivations of the stated elementary results, source labels, failed shortcuts, and unresolved hypotheses. [The source update](../work/source-update.md) records a newly accepted APS paper whose available abstract concerns finite-energy averaged bounds; it is not treated as a solution of the present existence question. The pinned input and entry were left unchanged.
