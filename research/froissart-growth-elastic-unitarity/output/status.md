# Froissart growth with exact elastic unitarity

Status on 2026-11-15: **unresolved; exploration active**. The full [entry](../ENTRY.md), [authoritative problem](../input/61-froissart-growth-elastic-unitarity.md), and [input provenance](../input/README.md) have been read. Three research batches have developed an explicit delayed Froissart seed, a filtered crossing reconstruction, a local exact S-wave completion, and regularity and phase estimates for the elastic map. These components have not been proved to form an admissible coupled fixed point. The high-energy quadratic margin is conditionally controlled in growing low-spin and far-spin ranges; the intermediate window and finite-energy cone conditions remain unresolved. No general no-go theorem has been obtained. The derivations await separate independent review.

## Current construction

[The delayed seed](../work/delayed-seed.md) is an explicit crossing-symmetric analytic function whose cuts start at any chosen $T>16$. It has the required polynomial bound and local Hölder boundary values, is real in the physical elastic interval, and has a strictly positive ordinary limit of $\sigma_B(s)/\log^2s$. After one common positive rescaling, every partial wave obeys the unitarity inequalities for every sufficiently large energy $s\ge S$. The proof includes a positive-measure sector bound and an explicit background that controls the remaining crossed term uniformly in spin.

Reality on $(4,16)$ makes this seed suitable as a first-order input, but does not make it exactly elastic: its nonzero real waves still need quadratic absorption. The interval below $S$ and the nonlinear completion remain unresolved.

[The finite-energy extension](../work/seed-finite-energy.md) now proves nonnegative absorptive coefficients at every spin and every $s>T$, with an explicit positive lower tail from the background. It also permits $T=17$ and $S=144/7$. This strengthens the seed input; it still does not impose the quadratic inequalities near $T$.

[The full-kernel estimate](../work/full-kernel-norm.md) closes a separate gap. Exact rapidity coordinates turn the entire physical Mandelstam kernel into a convolution bounded above and below by universal factors. Its bilinear map preserves the size weight

$$
t^p[1+\log(t/4)]^{-\beta},\qquad \beta>1,
$$

uniformly down to the elastic threshold when $p>-1/2$. This includes $p>1$ and complex bank values. [The regularity extension](../work/weighted-regularity.md) treats a variable exponent and the moving Landau support. It proves separate Hölder control for $\mu<1/2$, and a mixed-increment bound for $\mu<1/4$, together with a uniform Cauchy estimate for the matched filter.

[The conformal spectral filter](../work/conformal-spectral-filter.md) gives an explicit signed heavy contribution supported on a finite interval above 16. It leaves a prescribed positive light-strip density unchanged, suppresses its Cauchy transform uniformly for every physical transfer $t\le0$, and preserves nonnegative absorptive Legendre coefficients at every spin. Increasing its degree as $O(\log s)$ costs a larger but finite polynomial spectral norm. This supplies an explicit escape from the [same-order cancellation obstruction](../work/spectral-cancellation.md); the real partial waves and full nonlinear feedback are still uncontrolled.

The earlier illustrative envelope was expensive in global spectral growth. A smaller choice now allows the [explicit twice-subtracted reconstruction](../work/filtered-reconstruction.md). Its six-term crossing sum is globally holomorphic under the stated regularity hypotheses, preserves the prescribed double discontinuity, and has high-energy absorptive row exactly $E_s(t)+E_s(u)$. Its correction obeys $\sup_\ell|a_\ell(s)|=O(s^{q-1})$, with $q<1$, and is subleading in the forward amplitude. Crossing makes the elastic subtraction terms angularly constant; only the S-wave identity remains outside the double-spectral equation.

[The S-wave construction](../work/elastic-low-wave.md) solves that identity locally for a prescribed small Hölder background, including its existing absorption. Its compact single-spectral crossing lift has zero double discontinuity and no high-energy absorption. It changes the real higher waves, so it must be coupled back into the Mandelstam map.

[A positive spectral buffer](../work/elastic-phase.md) above the elastic interval forces the filtered bank into a narrow phase sector without changing its prescribed elastic density. This makes the quadratic Mandelstam output nonnegative when the full reconstructed rows remain in that sector. The remaining sign hypothesis at finite physical energies is explicit in that note.

One current parameter window separates the intervals as

$$
L=18,\qquad [R_1,R_2]=[18.5,20],\qquad
Y=\frac{16L}{L-4}=\frac{144}{7}>R_2.
$$

With $c=19.25$, $d=0.75$, $q=0.98$, and $\kappa=0.1$, take $p(x)=q+\kappa[\operatorname{arcosh}(c/d)-\operatorname{arcosh}((c-x)/d)]$. Then $p(4)\simeq1.00332$ exceeds the seed's conservative $1.001$ strip exponent, $p(18)\simeq1.26393$, and the heavy spectral power is about $1.37380<2$. This permits two subtractions and leaves room for a subleading physical correction. Compatibility of these exponents is not a proof of the all-spin inequalities.

## High-energy margin

[The margin analysis](../work/high-energy-margin.md) shows why positive absorption and upper norms alone are inadequate: an explicit filtered reconstruction can have positive absorption too small to dominate its real S wave. That counterexample does not obey the proposed nonlinear seed-forced lower bound and does not disprove the full seed-plus-correction construction.

Under the phase and reconstruction hypotheses, the nonlinear seed forces a positive growing light-strip profile. This lower bound controls the correction's quadratic margin uniformly for

$$
\ell\le c_1\sqrt{s\log s}
\qquad\text{and}\qquad
\ell\ge K\sqrt s\log s,
$$

at sufficiently high energy, for suitable fixed constants. The first range uses a positive conformal-power coefficient; the far tail uses the separation between light and heavy spectral cuts and between the absorptive cut and the squared real tail. The intervening range is still open. Exact adjacent-degree and crossed-kernel coefficient estimates are available for attacking it. These are conditional estimates for components of the proposed amplitude, not a completed all-spin unitarity proof.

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
| [Delayed seed](../work/delayed-seed.md) and [finite-energy extension](../work/seed-finite-energy.md) | Positive Froissart coefficient, eventual quadratic inequalities, and absorptive positivity at all $s>17$. | Nonlinear light-cut completion and quadratic inequalities near the delayed threshold. |
| [Full elastic kernel](../work/full-kernel-norm.md) and [regularity](../work/weighted-regularity.md) | Bilinear size, Hölder, and mixed-increment bounds with uniform threshold control. | Assemble the complete coupled map and its invariant cone. |
| [Filtered reconstruction](../work/filtered-reconstruction.md) | Explicit globally convergent crossing amplitude, prescribed rows, and uniformly vanishing correction magnitudes. | Relative unitarity margins; absolute smallness is insufficient. |
| [Elastic S wave](../work/elastic-low-wave.md) | Explicit local contraction solves the exact scalar identity for a small prescribed background. | Couple its real higher-wave contribution to the double-spectral fixed point. |
| [Phase buffer](../work/elastic-phase.md) | Preserves the light density and forces a favorable elastic-bank phase sector. | Maintain finite-energy positivity and the sector under the full iteration. |
| [High-energy margin](../work/high-energy-margin.md) | Conditional quadratic control in growing low-spin and far-spin ranges; exact coefficient comparisons. | Bridge the intermediate spin window using the actual nonlinear lower profile. |
| [Dispersive completion](../work/dispersive-route.md) | Crossing-grouped subtraction cancels ultraviolet terms. A Froissart-sized distant tail contributes only $O(\log^2S/S)$ on a fixed low-energy compact set. The generated light-cut angular scale reproduces $t=16s/(s-4)$. | Preserve inelastic inequalities uniformly in both energy and spin after nonlinear completion. |
| [Obstruction](../work/obstruction-route.md) | Uniform finite spin support on an open elastic interval forces the amplitude to vanish. A single-variable crossing sum cannot be an exact solution. Forward moment and upper-growth bounds are derived. | No contradiction has been found for the full allowed class with infinitely many waves and sign-changing double spectral density. |
| [Compactness](../work/compactness-route.md) | A sufficient theorem passes approximate elasticity and finite-range lower-growth bounds to a genuine solution, with explicit energy-grid error estimates. The upper growth bound need not be separately imposed on approximants. | Supply one sequence with uniform polynomial and boundary-approach control, expanding energy and spin ranges, and a fixed positive lower coefficient. |

## Why a small correction is insufficient

Smallness on a physical compact set and all-spin unitarity are different requirements. A light real partial-wave tail of order $e^{-\beta(4;s)\ell}$ requires an absorptive contribution at the squared scale $e^{-2\beta(4;s)\ell}$. An arbitrarily small absolute correction can overwhelm a faster-decaying seed margin at sufficiently large spin. Thus delaying a growing seed to high thresholds remains a possible start, but it must be accompanied by the nonlinear light double-spectral contribution.

The other difficulty is at large crossed transfer inside the elastic strip. For nonnegative real data bounded below by $t^p(\log t)^q$, the product region of the Mandelstam kernel gives a quadratic contribution at least of order $t^p(\log t)^{2q+1}$. This is a conditional estimate on a specific sign-controlled input; it is not a no-go theorem for arbitrary amplitudes. It explains why an ordinary contraction in a fixed growing logarithmic weight cannot simply be borrowed from the decaying constructions.

[The kernel-scaling note](../work/elastic-kernel-scaling.md) identified the endpoint transition: $q=-1$ generates an additional $\log\log t$, while $q<-1$ preserves the weight on the analyzed integration region. The new full-kernel estimate extends this size conclusion to the entire kernel. A solvable toy resummation shifts a Regge exponent; this remains a diagnostic rather than a result for the full crossing amplitude.

## Requirement status

There is currently no full fixed-point amplitude whose membership in $\mathcal A_K$ can be checked. The explicit reconstruction and S-wave lift have the required analytic structure under their stated input hypotheses, and the correction estimates would preserve the seed's positive coefficient. Exact elasticity is solved only for the S wave of a prescribed background, not yet for the coupled all-spin system. The phase and absorptive positivity arguments have explicit cone hypotheses. The full inelastic inequalities remain unproved. The research objective has therefore not been achieved.

No full multiparticle S-matrix, global positivity of double spectral density, sharp coefficient, or limiting constant has been added to the target. The finite-spin and Regge exclusions apply to restricted routes, not to all of $\mathcal A_K$.

## Continuation

The next analytical target is a coupled fixed point in the mixed weighted space, with the single-spectral S-wave lift included. Its invariant positive cone must be justified on the finite energy interval, including the heavy compensator band. At high energy, the remaining window is $c_1\sqrt{s\log s}<\ell<K\sqrt s\log s$. An optimized transfer-integrated contour estimate could give the Gaussian decay suggested by the matched analytic exponent, while retaining the necessary $1/s$ normalization. The exact positive Laplace coefficients give a second route. A global linear real-to-imaginary sector cannot simply be imposed after the light cut is generated, and the absolute Hölder norm does not supply a relative modulus at the moving spectral edge.

For an approximation route, the next concrete target remains a family satisfying the uniform hypotheses of the compactness criterion. Increasing a numerical cutoff without boundary control or a fixed lower coefficient would not establish the requested result. No numerical scan was run; a direct scalar evaluation checked the displayed parameter window, while the substantive results are analytical estimates.

## Record

The focused notes contain complete derivations of the stated elementary results, source labels, failed shortcuts, and unresolved hypotheses. [The source update](../work/source-update.md) records a newly accepted APS paper whose available abstract concerns finite-energy averaged bounds; it is not treated as a solution of the present existence question. The pinned input and entry were left unchanged.
