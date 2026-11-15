# Froissart growth with exact elastic unitarity

Status on 2026-11-15: **unresolved; exploration active**. The full [entry](../ENTRY.md), [authoritative problem](../input/61-froissart-growth-elastic-unitarity.md), and [input provenance](../input/README.md) have been read. This first research batch developed classical construction, dispersive completion, obstruction, and compactness routes. It produced necessary conditions and conditional construction criteria, but neither an admissible amplitude nor a general no-go theorem. The derivations below have not received a separate independent review.

## Strongest established result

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
| [Classical construction](../work/classical-construction.md) | A weak-coupling exact-elastic family must have a real first-order seed in the elastic region. Raising the seed's cuts above 16 can meet this condition. The positive Mandelstam quadratic map amplifies logarithmic weights and leaves the established low-growth construction space. | Construct and control a replacement map that may change the seed's crossing trajectories and spectral measure. |
| [Dispersive completion](../work/dispersive-route.md) | Crossing-grouped subtraction cancels ultraviolet terms. A Froissart-sized distant tail contributes only $O(\log^2S/S)$ on a fixed low-energy compact set. The generated light-cut angular scale reproduces $t=16s/(s-4)$. | Preserve inelastic inequalities uniformly in both energy and spin after nonlinear completion. |
| [Obstruction](../work/obstruction-route.md) | Uniform finite spin support on an open elastic interval forces the amplitude to vanish. A single-variable crossing sum cannot be an exact solution. Forward moment and upper-growth bounds are derived. | No contradiction has been found for the full allowed class with infinitely many waves and sign-changing double spectral density. |
| [Compactness](../work/compactness-route.md) | A sufficient theorem passes approximate elasticity and finite-range lower-growth bounds to a genuine solution, with explicit energy-grid error estimates. The upper growth bound need not be separately imposed on approximants. | Supply one sequence with uniform polynomial and boundary-approach control, expanding energy and spin ranges, and a fixed positive lower coefficient. |

## Why a small correction is insufficient

Smallness on a physical compact set and all-spin unitarity are different requirements. A light real partial-wave tail of order $e^{-\beta(4;s)\ell}$ requires an absorptive contribution at the squared scale $e^{-2\beta(4;s)\ell}$. An arbitrarily small absolute correction can overwhelm a faster-decaying seed margin at sufficiently large spin. Thus delaying a growing seed to high thresholds remains a possible start, but it must be accompanied by the nonlinear light double-spectral contribution.

The other difficulty is at large crossed transfer inside the elastic strip. For nonnegative real data bounded below by $t^p(\log t)^q$, the product region of the Mandelstam kernel gives a quadratic contribution at least of order $t^p(\log t)^{2q+1}$. This is a conditional estimate on a specific sign-controlled input; it is not a no-go theorem for arbitrary amplitudes. It explains why an ordinary contraction in a fixed growing logarithmic weight cannot simply be borrowed from the decaying constructions.

[The kernel-scaling note](../work/elastic-kernel-scaling.md) sharpens the endpoint: $q=-1$ generates an additional $\log\log t$, while $q<-1$ preserves the weight on the analyzed integration region. It proves an explicit physical-support condition and a scalar convolution estimate. A solvable toy resummation shifts a Regge exponent; this is a mechanism to investigate, not a result for the full crossing amplitude.

## Requirement status

There is currently no proposed full amplitude whose membership in $\mathcal A_K$ can be checked. Holomorphy, reality, crossing, polynomial growth, and threshold regularity are preserved only conditionally in the compactness result. Exact elastic unitarity has not been solved with a Froissart tail. The high-energy inequalities have not been proved for an elastically completed growing seed. A uniform positive lower asymptotic coefficient has not been obtained. The research objective has therefore not been achieved.

No full multiparticle S-matrix, global positivity of double spectral density, sharp coefficient, or limiting constant has been added to the target. The finite-spin and Regge exclusions apply to restricted routes, not to all of $\mathcal A_K$.

## Continuation

The next analytical target is a subtracted elastic reconstruction that controls the Froissart forward region and the generated light-threshold spectral contribution separately. The logarithmic variable $L=\log t$ turns a large-transfer region of the quadratic kernel into a convolution. Its endpoint behavior and Laplace singularities can identify a better function space or a required change in Regge data. A useful estimate must ultimately include the signed full reconstruction and the high-spin inelastic margin; a scalar convolution model alone cannot prove existence.

For an approximation route, the next concrete target is a family satisfying the uniform hypotheses of the compactness criterion. Increasing a numerical cutoff without boundary control or a fixed lower coefficient would not establish the requested result. No numerical scan was run in this batch because those uniform estimates, rather than finite-grid accuracy, are the present obstacle.

## Record

The focused notes contain complete derivations of the stated elementary results, source labels, failed shortcuts, and unresolved hypotheses. [The source update](../work/source-update.md) records a newly accepted APS paper whose available abstract concerns finite-energy averaged bounds; it is not treated as a solution of the present existence question. The pinned input and entry were left unchanged.
