# Theorem and verification record

The original existence claim of Problem 61 is [Theorem 2.2](../tex/setting.tex). The [solution](Froissart/Solution.lean#L12-L19) proves `ResearchAtlas.Atlas0061FroissartGrowthElasticUnitarity.exists_froissart_amplitude` with no additional hypotheses. The [archived verdict](audit/Comparator.json) for that single declaration is **accepted**. This directory contains the source and the records of that run. Preparation of this edition involved no Lean, Lake, kernel or Comparator execution.

## Statement

The [challenge](comparison/Challenge.lean#L11-L15) and the [solution](Froissart/Solution.lean#L12-L16) have identical declaration text from `theorem` up to the proof assignment. Its SHA-256 is `31e3fc22bf095b1c635f6e4760100933ad950cad0682d3a1d1f3c5d49d7bab97`. Both use the unchanged [definition](ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean) from revision `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. Its SHA-256 is `3716bf8158169aa813ed1ea9b17e4764f88d9032194f547780aaf32eac42b407`.

* [The domain and its banks](ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean#L20-L62) use $u=4-s-t$. For every choice of incident lips, simultaneous approaches from the domain give the corresponding trace. Signs at coordinates off their cuts leave the approach unrestricted. A single positive exponent at most $1/2$ works on compact subsets of all closed bank pieces.
* [The two observables](ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean#L64-L79) use the same upper trace. They are (2.2) and (2.3), with the factors $1/(2\sqrt{s(s-4)})$ in the transfer integral and $8\pi/\sqrt{s(s-4)}$ in the forward formula.
* [Admissibility](ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean#L83) imposes holomorphy, conjugation symmetry, both generators of crossing, one global polynomial bound, the bank conditions, elastic equality for $4<s\le16$, the closed disk for $s>16$ and both threshold conditions for every natural degree. The disk includes the cap $\Im a_\ell\le1$.
* After choosing this amplitude and these banks, one chooses $0<c_-\le c_+$ and $s_*>16$. The same constants work for **every real** $s\ge s_*$. There is neither a spin cutoff nor an energy average.

In the final declaration `A` denotes the interior amplitude and `B` its bank values. In the paper $B$ is the unscaled seed. The final pair consists of $\varepsilon B+C_2(q)+U_Z$ and the traces of that sum. In the intermediate [assembly theorem](Froissart/Projection.lean#L649-L678), `A,B` denote the seed and its trace, and `F ε,D ε` the correction and its trace. The expression `Admissible (ε • A + F ε) (ε • B + D ε)` keeps the coupling, the nonlinear solution and every bank together.

## Evidence

The solution snapshot is `be6f0d33eabd18599f75b857cf39426b74192dc1`. Its project tree is `85e796eb352e1573ad1d48283dcfa206cfa637fa` and its verification tree is `32a65b58d3c7f9601e832de8e829f5ee15e6b74d`. The [toolchain](lean-toolchain) is Lean 4.37.0-rc1 with [Mathlib](lake-manifest.json) `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.

The [incremental build record](audit/Build.tsv) includes successful entries for all 186 proof modules, the definition, two TauCeti modules, the [library entry](Froissart.lean) and twelve separate import checks. Another 27 TauCeti modules used matching cached imports. Durations include waiting. The source paths in this raw record are historical. The twelve query files and their logs now reside in [audit](audit/).

| End time on 12 December 2026 UTC | Recorded event | Evidence |
| --- | --- | --- |
| 06:35:06 | The solution entry compiled. | [Build](audit/Build.tsv) |
| 06:35:22 | A separate import of the solution printed the predicates, both completed inputs, the proof term and its transitive axioms. | [Query](audit/Target.lean), [definitions](audit/Target.log#L1-L57) and [theorem](audit/Target.log#L58-L79) |
| 06:35:55 | The last group queried the profile, angular order, absolute bounds and final theorem. | [Profile](audit/Completion.log#L348), [sector](audit/Completion.log#L784), [size](audit/Completion.log#L1049), [conclusion](audit/Completion.log#L1083) and [target](audit/Completion.log#L1093) |
| 06:36:48 | The library entry compiled. | [Build](audit/Build.tsv) |
| 06:38:24 | Independent export of `Froissart.Solution`, 520,355,159 bytes. | [Invocation](audit/Compare.tsv#L2) and [digests](audit/Export.json) |
| 06:38:45 | Separate compilation of `Challenge`. | [Invocation](audit/Compare.tsv#L3) and [warning](audit/Challenge.log) |
| 06:39:06 | Independent export of `Challenge`, 179,010,155 bytes. | [Invocation](audit/Compare.tsv#L4) and [digests](audit/Export.json) |
| 06:41:21 | Comparator received the two existing exports. All four operations in this sequence exited with status zero. | [Invocation](audit/Compare.tsv#L5) and [raw verdict](audit/Comparator.json) |

The [configuration](comparator.json) names one theorem. There are no definition holes (`definition_names: null` in the report). The comparison target retains its original `sorry` as a placeholder, in a separate library outside the default build. The solution was exported before that separate compilation. Its import graph excludes the challenge. The [record of the export roots](audit/Export.json) also names standard primitives needed by the exporter. These roots do not enlarge the list of permitted axioms.

| Comparator 0.1.0 field | Judgment | Interpretation |
| --- | --- | --- |
| `compare_statements` | `success` | The specified declarations agree. |
| `check_axioms` | `success` | The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. The independent target import prints these same three. |
| `kernel_reports["Lean default"]` | `success` | Lean's default kernel rechecked the submitted solution. This is the only kernel report. |
| `resolve_dependencies` | `skipped` | Dependencies had already been resolved. |
| `build_solution` and `build_challenge` | `skipped` | Compilation took place outside the comparison command. |
| `export_solution` and `export_challenge` | `skipped` | The command used `--solution-from-export` and `--challenge-from-export`. |

The recorded macOS invocation used `--inadvisably-no-sandbox` and reports `sandboxed: false`. It relied on a shared incremental build, with no clean rebuild or optional external kernel. Across the twelve import logs, 2,088 axiom queries cover 2,058 distinct declarations. Each report lists the same three axioms. These are historical checks at successive stages, with repeated declarations. Only the final theorem was selected for comparison.

The two exported files and both compiled entry modules were read and hashed against [Export.json](audit/Export.json) when preparing this edition. The export sizes also agreed. Those large, environment-dependent files are excluded. The [offline checks](../check.py) compare the retained sources, declaration text, commands, report and log contents. They cannot regenerate or kernel-check the absent exports.

## Mathematical correspondence

Numbers refer to both [the English](../output/pdf/paper-en.pdf) and [the Chinese](../output/pdf/paper-zh.pdf) paper. The following links identify where the construction meets the hypotheses of its intermediate theorems. The [proof review](../REVIEW.md) treats the analytic variants separately.

### A single optical trace

The final term in [Target.log](audit/Target.log#L58-L79) applies `SeedWitness.exists_of_direct` to `high` and `profile`. The first supplies an all-even-wave bound on the direct pair. The second identifies the weighted jump of the whole optical term with a regular input. Both refer to the measure and banks of [SeedWitness](Froissart/SeedWitness.lean#L29-L52). The angular estimate and the jump estimate thus use the same optical component throughout.

In §3 the symbol $V$ denotes the unscaled exponential. In [SeedTrajectory](Froissart/SeedTrajectory.lean#L26-L70) the function `value` equals the paper's $\gamma(q)=g(V(q)-V(0))$ on the specified sheet. For $q^2=w$ the formal `U` and `V` give the half-sum of $\gamma(\pm q)$ and the divided difference $(\gamma(q)-\gamma(-q))/(2q)$, respectively. [The value at zero](Froissart/SeedTrajectory.lean#L101-L108) fixes both the sign and the factor of two.

| Paper | Source | Mathematical role |
| --- | --- | --- |
| §3.1, (3.1)–(3.2) | [Sheets](Froissart/SeedSheet.lean#L29-L62), [roots](Froissart/SeedSheet.lean#L142-L185), [trajectory](Froissart/SeedTrajectory.lean#L65), [primitive](Froissart/SeedPrimitive.lean#L114), [three terms](Froissart/SeedOptical.lean#L28-L54) | The cut starts at $19$. The trajectory uses $g=10^{-6}$ and $V(\xi)=\exp(-\sqrt{\sqrt{19}-\xi})$. The divided difference is regular at zero. The sixteenth power damps the crossed orientation. |
| (3.3)–(3.4) | [Average](Froissart/SeedAverage.lean), [forward term](Froissart/SeedOpticalLimit.lean#L93-L135), [coefficient](Froissart/SeedWitness.lean#L46-L52) | The law of $1+(U_1+U_2)/2$ has mean $3/2$. The unscaled optical limit is $32\pi d_\gamma(3/2)\,2/(\sqrt{21}+\sqrt{20})$. Adding the background preserves it. |
| Lemmas 3.2–3.3 | [Sine quotient](Froissart/SeedSinc.lean#L111), [Lévy integral](Froissart/SeedLevy.lean#L134), [sector](Froissart/SeedSectorWave.lean#L158), [absolute bounds](Froissart/SeedDirectBound.lean), [high](Froissart/SeedHigh.lean#L57-L97) | Projection order controls powers of $V$. The shift $h-8$ need only have nonnegative Legendre projections. For $s>e^{16}+100$ the direct pair has bounded nonnegative imaginary wave and real part bounded in modulus by 100 times that wave, at every even degree. |
| Lemma 3.1, transfer input | [Profile weight](Froissart/SeedWeight.lean#L204), [profile](Froissart/SeedTransfer.lean#L27-L62) | Sum three orientations for each bank before taking the transfer difference divided by $2i$. Restoring the weight gives the jump of that same trace on the half-strip. |
| Lemma 3.4 | [Physical split](Froissart/SeedWitness.lean#L65), [crossed bound](Froissart/SeedEllipseOptical.lean#L30-L67), [positive background](Froissart/SeedReserve.lean#L121), [combination](Froissart/BackgroundWave.lean#L583-L691), [low data](Froissart/SeedWindow.lean#L144-L192) | The full ellipse of transfer vertex $17.1$ fits below the optical cut. A background with threshold $17$ controls its contribution. The scale ensures a positive real part at $(4,0)$. The same seed supplies the scalar data and jump. |

### Nonlinear correction

| Paper | Source | Mathematical role |
| --- | --- | --- |
| (2.6), (4.1)–(4.4) | [Real normalization](Froissart/Resolvent.lean#L113), [product](Froissart/Landau.lean#L71-L86), [inversion](Froissart/Inversion.lean#L684), [projection](Froissart/Projection.lean#L281), [defect](Froissart/Projection.lean#L479) | The upper Landau branch and the twice-subtracted inversion convert the diagonal kernel into the square of the wave. Inversion applies for growth exponent below two and even degrees at least two. Degree zero is separate. |
| (2.13), Lemma 4.3 | [Spaces](Froissart/Profile.lean#L32-L57), [rectangular difference](Froissart/Profile.lean#L123), [weight](Froissart/State.lean#L75-L98), [realization](Froissart/KernelRealization.lean#L109) | In $(x,\log(y/4))$ the input exponents are $(1/8,1/8)$ and the state exponents $(1/8,1/4)$. The physical kernel realizes a continuous real bilinear map with one conjugation. A rectangular estimate with exponents $(1/16,1/8)$ suffices in the iteration. |
| (5.1)–(5.10) | [Support](Froissart/RateSlice.lean#L136), [extension](Froissart/RateExtend.lean#L41), [degrees](Froissart/RateInterpolation.lean#L29-L75), [factorization](Froissart/RateFactor.lean#L98), [phase](Froissart/RatePhase.lean#L133) | The cone and the fixed majorant preserve matching up to $17$. A convex combination of two consecutive remainders starts at degree $6+\lfloor(\log y)/10\rfloor$. The signed part leaves the light jump unchanged. |
| (5.11)–(5.17) | [Actual rows](Froissart/RateGlobal.lean#L69-L180), [six terms](Froissart/BoundaryDensity.lean#L529), [energy integral](Froissart/BoundaryEnergy.lean#L166), [feedback](Froissart/BoundaryEnergy.lean#L266), [high](Froissart/BoundaryEnergy.lean#L305), [compact](Froissart/BoundaryEnergy.lean#L426), [double discontinuity](Froissart/BoundaryEnergy.lean#L449) | The reciprocal-energy construction supplies simultaneous signed bank limits. The $y^{7/4}$ row bound and the passage from $1/16$ to $1/32$ allow the global exponent $2-1/32=63/32$. The raw alternating difference has a factor $(2i)^2$. |
| (6.1)–(6.8) | [Cutoff](Froissart/ScalarOperator.lean#L89), [operator](Froissart/ScalarOperator.lean#L455), [coupled solution](Froissart/ScalarCoupled.lean#L79), [seed data](Froissart/TrialBridge.lean#L145) | The compact scalar term is solved for each trial state with support through $71/4$. Its contribution to the real part is retained when the jump is updated. |
| (6.9)–(6.15) | [Reserve](Froissart/Reserve.lean#L119-L178), [phase](Froissart/PhaseBand.lean#L187-L216), [fixed point](Froissart/ModelFixed.lean#L116), [reconstruction](Froissart/Rebuild.lean#L128), [low waves](Froissart/Projection.lean#L595) | The quadrant makes the quadratic density nonnegative on the matching region. The scalar and higher-wave relations on the same solution give equality through $17$ and the disk inequality up to $H=35/2$. |
| Lemma 6.2 | [Signed inversion](Froissart/Signed.lean#L92), [actual jump](Froissart/CompactModel.lean#L40-L105) | On $H<s\le20$ the heavy part is bounded for even degrees at least two. For $s>20$ the correction has nonnegative even-wave absorption. On the compact band the scalar wave also has a direct size bound. |

### Uniform choice and conclusion

| Paper | Source | Mathematical role |
| --- | --- | --- |
| (7.1)–(7.3), (7.6)–(7.7) | [Integrated projection](Froissart/EllipseIntegrated.lean#L397), [filtered mass](Froissart/EllipseFilter.lean#L128-L144), [realization](Froissart/CompactModel.lean#L158-L164) | At $\tau=21/20$ the contour mass costs one logarithm and the projection costs a second. The mass also bounds the forward correction. |
| (8.1)–(8.5) | [Approximants](Froissart/RateApprox.lean#L32-L41), [derivative](Froissart/RateApprox.lean#L208), [mixed projection](Froissart/Wave.lean#L256), [moment](Froissart/RateMoment.lean#L59), [light square](Froissart/Floor.lean#L188), [row projection](Froissart/RateFilter.lean#L470) | Finite positive polynomials and their first moments give a lower bound with transfer vertices $4.1$ and $4.15$. The two-input square forces a lower bound of order $\varepsilon^2s$ in the density. |
| (8.6)–(8.8) | [Strict power gap](Froissart/RateFixed.lean#L56), [uniform estimate](Froissart/RateFixed.lean#L141), [tail](Froissart/Floor.lean#L451), [onset](Froissart/Projection.lean#L625) | The high-energy comparison is uniform in the even degree and in the preliminary small coupling interval. The logarithmic loss in the squared ratio is harmless. |
| (8.9)–(8.11) | [Threshold](Froissart/BoundaryFloor.lean#L81), [continuation](Froissart/Reserve.lean#L165), [window](Froissart/ModelExistence.lean#L83), [second square](Froissart/Floor.lean#L303), [compact projection](Froissart/RateCompact.lean#L281), [two bands](Froissart/Compact.lean#L220) | On $[22,S]$ the lower and squared upper estimates both contain $\varepsilon^4$. The spin division can be made before the last choice of coupling. |
| §8.4 and (8.12) | [Spectral family](Froissart/ModelExistence.lean#L121-L146), [admissibility](Froissart/Projection.lean#L649), [odd degrees](Froissart/Odd.lean#L17), [thresholds](Froissart/BoundaryWave.lean#L130), [forward limit](Froissart/Wave.lean#L388), [two-sided tail](Froissart/Wave.lean#L126), [last choice](Froissart/Projection.lean#L681-L698) | For a single selected $\varepsilon>0$, the ordinary limit $\varepsilon c_B>0$ is used inside the proof to obtain the required eventual bounds. The same trace obeys the disk condition even when equality persists on $(16,17]$. |

The formal construction uses $T=17$. The compared declaration quantifies over neither $T$ nor prescribed coefficients. Lemma 2.3, the family in Theorem 2.4, the strict disk inequality for all even waves above a selected endpoint, the stronger growth and regularity in §9.1, the sharper bounds (7.4)–(7.5) and the secant variant in Appendix A have their own analytic arguments. The verdict gives no separate certification of those claims.

## Source identity

* [Source.sha256](audit/Source.sha256) inventories the 217 original project files. The solution entry and its import closure account for 216 of them. The library entry is additional. Of the 217 files, 216 are byte copies. In [RatePositive](Froissart/RatePositive.lean#L2) one introductory credit was shortened for anonymity while retaining the source attribution. Its original SHA-256 is `27dcf81d7fc1c3477ced754d5be1da9bf3a21c916f1b43953c37f8ac86bc73ed`. The digest from `module` to end of file in both copies is `893e274518c4d7543f29c30e999ece1992184ca26f2bd5794fcc32b7465012f1`. All proof text and imports are preserved.
* The original [project file](audit/Project.toml) and the [standalone file](lakefile.toml) differ only in the source directory of the separate challenge library. The challenge itself has SHA-256 `926898a8680fb3610888df1c2c7f3c1645453264cd9f2b4b85994c204e71dff5`. The [input inventory](audit/Input.sha256) was added in documentation revision `e387a5207c3f677c0a665b8732494206b9d2e26e`. Its 39 fingerprints were compared with the original inputs at the proof revision. The two Lean inputs are supplied. The other historical paths identify provenance only.
* Use the [review manifest](../MANIFEST.sha256) to check the actual files in this edition. The historical inventories retain original paths and hashes. The [attribution record](NOTICE.md) and [dependency table](vendor/README.md) describe the third-party sources, adaptations and licenses.

## Independent reproduction

The [review entry](../README.md) describes the offline check. The following optional steps are for a future independent build in a separate copy of this `lean/` directory with elan and access to the pinned packages. Omit the cache request if suitable artifacts are present.

```sh
export LEAN_NUM_THREADS=1
lake exe cache get
lake build Froissart.Solution
lake env lean audit/Target.lean
```

The optional library build is `lake build Froissart`. To request a separate fresh sandboxed comparison, use another clean copy of this directory on Linux with bubblewrap and the pinned toolchain.

```sh
export LEAN_NUM_THREADS=1
lake comparator --json
```

This last command requests the standard build and export path. The [recorded split invocation](audit/Compare.tsv) instead received already produced exports on macOS. No private source directory, cached export or path override is needed to request a new comparison. A new run generates its own evidence.
