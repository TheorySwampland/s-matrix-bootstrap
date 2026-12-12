# Mathematical correspondence · 数学结论对照

**Status.** The paper is an analytic construction for review. The formal supplement is partial. One conditional result is [`Froissart.exists_of_filtered`](Froissart/Floor.lean#L474-L495), whose [printed type](audit/Transfer.log#L208) ends with the existence statement of Problem 61 and begins with substantial hypotheses. A further compiled theorem, [`exists_of_bands`](Froissart/Compact.lean#L238-L252), with [full type](audit/Compact.log#L292), reduces the compact condition to two sets of estimates. There is no Lean construction of all the required inputs here. The original challenge has no accepted Comparator result here.

**状态。** 论文给出待审的解析构造。此版 Lean 证明为局部结果。条件定理的结论部分与原题存在式一致，前提仍需具体见证。没有把已编译或已检查传递公理的带前提结论计作整题通过 Comparator。本文证明的可变阈值、严格不等式及正系数区间也未作为完整的 Lean 定理交付。

## Snapshot · 版本

* The first two import checks are preserved at revision `ad04f8a044a3537bc89dfc889f0171b1d0676278`, original project tree `0f5a1783497c709954b63926183abc30e86cd45c`. The packaged source is fixed at `f8e67b8c64a941e1e7b0232ed972597543798315` (12 December 2026, 04:47 UTC), project tree `89c3cd7638ec1f8dad3975f2aa46ba1ae9c3d0b6`. This adds seven modules and seven imports. The [entry module](Froissart.lean) collects the imports. The external dependency versions are in [lake-manifest.json](lake-manifest.json), with Lean `4.37.0-rc1` and Mathlib `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.
* The [definition](ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean) fixes the domain, signed approaches, closed bank pieces, Legendre normalization, optical theorem and admissibility. SHA-256 `3716bf8158169aa813ed1ea9b17e4764f88d9032194f547780aaf32eac42b407`. The comparison statement is pinned at `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. Its challenge has SHA-256 `926898a8680fb3610888df1c2c7f3c1645453264cd9f2b4b85994c204e71dff5`. No challenge proof or replacement axiom is imported.
* The [incremental record](audit/Build.tsv) contains the completion time, exit code and relative source path of the successful invocations. It covers 54 distinct files under `Froissart/`, the problem definitions, two TauCeti modules and the three separate import checks. The other 27 TauCeti modules used pre-existing matching imports. The original record had SHA-256 `1bbaad2e3d1c63ed042148ab4b3da709fc2d6b447b9610e5d7a06a3ece9accbc`. Timing overhead was omitted and the audit paths were made relative here.
* [Core](audit/Core.lean) and [its log](audit/Core.log) are the existing check at 04:14:19 UTC on 12 December 2026. There are 184 recorded axiom reports for 177 distinct declarations in the first group of modules. [Transfer](audit/Transfer.lean) and [its log](audit/Transfer.log) at 04:32:38 UTC add 35 reports for inversion and the density bounds.
* The four subsequent modules [EllipseIntegrated](Froissart/EllipseIntegrated.lean), [RateCompact](Froissart/RateCompact.lean), [Compact](Froissart/Compact.lean) and [Signed](Froissart/Signed.lean) each have a successful incremental record. The third [import check](audit/Compact.lean) and [its log](audit/Compact.log) at 04:45:35 UTC cover these and three further modules. There are 111 reports in this group. The three logs together contain 330 reports for 304 distinct declarations. Every listed report gives only `propext`, `Classical.choice` and `Quot.sound`. This is evidence for those declarations with their stated hypotheses.
* The checks used existing incremental imports. The final incremental entry at 04:46:21 UTC records a separate successful compilation of [Ellipse](Froissart/Ellipse.lean#L237) after a tactic cleanup. It postdates the three import checks. There is no separate build record here for the root import file or a clean rebuild of the packaged tree. No Lean, Lake or Comparator command was run to prepare the review edition.
* For anonymity, comments in [Rate](Froissart/Rate.lean#L15-L16) and [RatePositive](Froissart/RatePositive.lean#L2) were edited. Their original SHA-256 values are `956f8aebf15b3e9431273c37fa6bbb6b78f98a56e11914dc465af5a5336c2826` and `27dcf81d7fc1c3477ced754d5be1da9bf3a21c916f1b43953c37f8ac86bc73ed`. All proof terms and imports are unchanged. The three audit sources and logs are byte copies. See [attribution](NOTICE.md) for the excerpts, dependencies and rights.

固定版本共 54 个本地模块有逐件编译记录。三轮独立导入复用了增量构建的依赖，330 条查询记录去重后覆盖 304 个声明。椭圆模块在清理一处策略写法后单独编译通过，时间晚于第三轮导入。打包时仅改动两个证明文件中的注释。这里未重新编译、重跑公理查询或运行 Comparator。复现入口与现有证据分别列出。

## Correspondence · 对照表

References to numbered equations and lemmas use the common numbering of both papers. Names in the second column are in the `Froissart` namespace unless further qualified.

| Paper / 正文 | Compiled declaration / 已编译声明 | Scope and remaining inputs / 适用条件与缺口 |
| --- | --- | --- |
| §2, (2.1)–(2.4) | [`partialWave_threshold`](Froissart/BoundaryWave.lean#L130), [`partialWave_odd`](Froissart/Odd.lean#L17), [`Amplitude.admissible`](Froissart/Wave.lean#L86) | Thresholds follow from bank data, odd waves from crossing. The last implication needs even-wave equalities and inequalities. 具体振幅的边值与偶波条件仍需提供。 |
| §3 | [`Background.product_block`](Froissart/BoundarySeed.lean#L161), [`Background.absorption`](Froissart/BoundarySeed.lean#L218), [`Background.product_jump`](Froissart/BoundarySeed.lean#L237), [`forward_linear`](Froissart/Floor.lean#L370) | The square-root background $G$ and its jumps are explicit. The forward linear lower bound assumes a positive optical limit. 种子的共轭轨迹、截距导数、实部扇形估计及正极限仍属纸面证明。 |
| (2.6), (4.1) | [`qLeg_eq_integral`](Froissart/Resolvent.lean#L113), [`qLeg_mul` and `integrableOn_qLeg_landau`](Froissart/Landau.lean#L71-L86) | Real second-kind function with arguments greater than one, all nonnegative integer degrees, upper-root branch. 实轴核的正性、归一化及乘积积分收敛均已证明。 |
| (4.2)–(4.4), (6.15) | [`quadratic_projection`](Froissart/Projection.lean#L281), [`higher_defect`](Froissart/Projection.lean#L479), [`Amplitude.inversion`](Froissart/Inversion.lean#L684), [`LowInput.of_defect`](Froissart/Inversion.lean#L735) | The projection identity needs measurable input and an integrable weighted jump. Inversion follows for analytic data with $0\le p<2$, $s>4$ and even $\ell\ge2$. The S wave and matched density remain separate. 反演的低阶减除不涵盖零阶。 |
| Lemma 4.3 | [`BoundedHolder.mixed_increment`](Froissart/ScalarHolder.lean#L84) | A rectangular increment estimate in a given nested Hölder space. 对移动支撑的双线性算子估计、权重及坐标变换未在此构成完整形式化。 |
| §5, (5.4)–(5.15) | [`Rate.tail_factor`](Froissart/RateFactor.lean#L98), [`Rate.tail_projection_nonneg`](Froissart/RateFilter.lean#L116), [`Cauchy.Regular.bank_jump`](Froissart/CauchyJump.lean#L151), [`Reconstruction.Rows.reconstruct`](Froissart/BoundaryDensity.lean#L535) | The real remainder factors exactly. The Cauchy result requires regular densities. The reconstruction uses compressed rows with [joint hypotheses](Froissart/BoundaryDensity.lean#L371-L385) and gives exponent $2-\mu$ in its own notation. 它不直接证明正文的 $3/2$ 次界或具体滤波行的全套混合估计。 |
| (5.13)–(5.15) | [`Reconstruction.Family.reconstruction`](Froissart/BoundaryEnergy.lean#L166), [`feedback`](Froissart/BoundaryEnergy.lean#L266), [`high_absorption`](Froissart/BoundaryEnergy.lean#L305), [`compact_absorption`](Froissart/BoundaryEnergy.lean#L426), [`light_double_jump`](Froissart/BoundaryEnergy.lean#L449) | These identities for the unbounded energy integral require [row estimates](Froissart/BoundaryEnergy.lean#L109-L116), support separation and the stated jump data. The raw alternating difference is $(2i)^2$ times the density. The factor $1/\pi$ is in [the six-term sum](Froissart/BoundaryDensity.lean#L529). 对固定行可以用 [`ofSeparate`](Froissart/BoundaryEnergy.lean#L574) 损失一半指数，但这不能代替每轮迭代均需保持的混合范数界。 |
| (6.4)–(6.5) | [`Scalar.Window.analyticBlock`](Froissart/ScalarOperator.lean#L300), [`T_norm`](Froissart/ScalarOperator.lean#L464) | A concrete bounded real operator is available for a [piecewise linear cutoff](Froissart/ScalarOperator.lean#L89) ending at $71/4$ with $H=35/2$. It includes $2/\pi$ in the density. 正文可用光滑截断，所需的有界性只用到 Lipschitz 正则性。 |
| (6.6)–(6.8) | [`Scalar.exists_unique`](Froissart/Scalar.lean#L160), [`Scalar.solve_sub_le`](Froissart/Scalar.lean#L179), [`Scalar.lift_defect`](Froissart/ScalarHolder.lean#L172) | Bounded operator, regular small data and the prescribed real and imaginary parts are inputs. 具体小数据与吸收部的识别、全谱压缩映射和相位锥不变性仍需正文的证明。 |
| (7.1)–(7.5) | [`partialWave_eq_ellipseIntegral`](Froissart/EllipseWave.lean#L140), [`partialWave_le_integrated`](Froissart/EllipseBound.lean#L124), [`forward_limit_of_mass`](Froissart/Wave.lean#L388) | The projection with a factor $2\log(s)/s$ applies at $s\ge16$ and $1\le\tau<4$. It uses the contour mass. 交叉配对、实际围道质量估计与种子的前向极限是另外的输入。 |
| (8.1)–(8.5) | [`resolvent_pair`](Froissart/Wave.lean#L256), [`light_resolvent_lower`](Froissart/Wave.lean#L266), [`Rate.resolvent_lower`](Froissart/RateMoment.lean#L59), [`Rate.partialWave_im_lower`](Froissart/RateFilter.lean#L470) | The formal argument uses finite positive polynomial approximants and a moment inequality. The analytic text differentiates a convergent series. A nonnegative continuous density, a floor and a physical row identity are needed to pass to a wave. 固定端点为 $4.1$ 与 $4.15$。 |
| (8.4), (8.10) | [`light_floor`](Froissart/Floor.lean#L188), [`compact_floor`](Froissart/Floor.lean#L303) | Pointwise conclusions under matching, phase and size hypotheses. The formal proof extends almost-everywhere comparisons by continuity at each fixed transfer. 正文先对每个输出能量证明绝对可积，再取正方形子域。 |
| (8.6)–(8.8), (8.12) | [`Rate.fixed_gap`](Froissart/RateFixed.lean#L56), [`Rate.uniform_fixed`](Froissart/RateFixed.lean#L141), [`filtered_tail`](Froissart/Floor.lean#L451), [`exists_of_estimates`](Froissart/Projection.lean#L681) | The power gap is unconditional for the fixed parameters. Uniform comparison assumes matching estimates. 各假设必须对同一振幅和同一个耦合区间成立。 |
| (7.3)–(7.4) | [`contourMass_le_localized`](Froissart/EllipseIntegrated.lean#L367), [`partialWave_le_of_mass`](Froissart/EllipseIntegrated.lean#L397) | An assumed endpoint envelope of order two yields a contour bound with an extra $\log s$. The proof in §7 integrates the sharper order-five term and absorbs the order-one contribution. 这里区分从逐点估计导出的形式化围道上界与纸面更强的对数次数。 |
| Lemma 6.2, (8.9)–(8.11) | [`signed_transfer_bound`](Froissart/Signed.lean#L92), [`Rate.partialWave_im_compact`](Froissart/RateCompact.lean#L281), [`compact_of_bands`](Froissart/Compact.lean#L220) | The signed inversion bound for even degrees at least two assumes a nonnegative imaginary jump through transfer $18$ and a lower bound $-Ct^p$ beyond it. The paper estimates the absorptive function on an ellipse, including degree zero. 紧区间下界需要真实滤波行和阈值小区间的下界，比较点为 $15.75$。 |

## Conditional theorem · 条件定理

In [`exists_of_filtered`](Froissart/Floor.lean#L474), the formal parameters `A,B` are the interior function and bank values of the seed. `F ε,G ε` are those of the correction. Thus `B` in the formal hypotheses is a trace, while $B$ in the paper denotes the entire seed. The following dictionary is for the specialization $T=17$ only.

| Hypothesis | Analytic realization in the paper |
| --- | --- |
| `hp`, `hp'`, `hR`, `ha`, `hseed`, `hc`, `hl` | Use the global exponent $p=3/2$ and the positive upper coupling limit $\bar\varepsilon$. The formal `R` is this limit, distinct from the ball coefficient in §6. Lemmas 3.1 and 3.4 supply (3.2), the seed signs and the high-energy sector. §9 extends the quadratic margin to every $s>35/2$. |
| `hf`, the [coupled hypotheses](Froissart/Floor.lean#L344-L362) | For every $0<\varepsilon\le\bar\varepsilon$, use (5.13), (6.4) and the fixed point (6.8). Equations (6.6), (5.2), (5.15) and (6.15) give the low-energy data with inversion. Equations (6.11)–(6.14) give the quadrant. For every $s\ge22$ the row in (5.6) satisfies (5.14) and its light matching with degree offset `U = 7`. |
| `hcompact` | The [compact condition](Froissart/Projection.lean#L565) concerns the correction. The argument in §9 uses Lemma 6.2 and (8.11) to give the appropriate constant for each $S\ge22$. |
| `hreal` | The lower bound (6.13) holds uniformly on $[81/20,41/10]$ for all large transfers and all couplings in the preliminary interval. |
| `hm` | Lemma 7.2 bounds the integral of the modulus on the ellipse with $\tau=21/20$ and permits `M = 0` for that integral. The logarithm in (7.4) comes from the projection kernel. |

In [`exists_of_bands`](Froissart/Compact.lean#L238), the compact hypothesis alone is replaced as follows. The other inputs are unchanged.

* [`Early`](Froissart/Compact.lean#L82-L93) is on $H<s\le22$. The positive gap $\alpha_s(17.1)-\alpha_s(17)$ has a positive minimum on $[H,22]$. It absorbs the polynomial loss in (3.4), giving a lower bound $q e^{-\ell\alpha_s(17.1)}$ with $q>0$ independent of spin. The proof of Lemma 6.2 gives a uniform $O(\varepsilon^2)$ bound for the correction on the contour with vertex $3.6$ and an absorptive error bounded below by $-D\varepsilon^2e^{-\ell\alpha_s(18)}$. For $s\ge Y$ the error is nonnegative.
* [`Late`](Froissart/Compact.lean#L148-L158) uses strict seed absorption above and at $22$, (8.9) for $15\le x\le15.5$ and $4+\delta\le y\le4+2\delta$ with $\delta=1/100$, and the correction bound $O_S(\varepsilon^2)$ on the contour with vertex $3.99$. The latter follows for each fixed $S$ from Lemma 5.2 and (6.4). The large-spin comparison cancels the two fourth powers of the coupling.

The conclusion requires one amplitude and an eventual two-sided inequality. The paper obtains the stronger ordinary limit. The dictionary identifies the analytic arguments supplying each input on paper. It is not a Lean term inhabiting their conjunction.

## Independent reproduction · 独立复现

The [review directory](../README.md) includes a lightweight integrity check which reads files only. On a separate machine with elan, the optional commands below are sufficient to request an independent build of this supplement from this directory. They require the pinned external packages and may need network access to obtain them. They are provided for a future reviewer. They were not run in packaging.

```sh
export LEAN_NUM_THREADS=1
lake exe cache get
lake build Froissart
lake env lean audit/Core.lean
lake env lean audit/Transfer.lean
lake env lean audit/Compact.lean
```

If the locked dependencies and build cache already exist, omit the cache request. No source from a sibling directory or local override file is needed. A successful replay would establish compilation of the indicated implementations and output their queried assumptions. It would leave the formal input construction and the original Comparator problem open.

本目录是独立工程。上述命令供另行复现，已有依赖与缓存时可省去缓存请求。现有的三份输出是增量工程中导入后查询的记录。本匿名版未执行这些命令。即使复现成功，原题的完整形式化见证仍须另行提供。
