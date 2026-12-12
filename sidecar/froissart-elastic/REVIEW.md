# Proof review

[The English paper](output/pdf/paper-en.pdf) is the reference text. [The Chinese paper](output/pdf/paper-zh.pdf) is a complete independent reading of the same proof. They use the same theorem, equation and citation numbers. The papers include the statement and analytic arguments. The [formal correspondence](lean/README.md) identifies the exact proof dependencies and the verification evidence.

## Revision

| Record | Fixed version and role |
| --- | --- |
| Question | *Theoretical Physics Research Atlas*, Problem 61, *Froissart growth with exact elastic unitarity*, revision `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The [source comparison](PRIOR.md) gives the textual check and the published background. |
| Formal statement | Revision `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. The [challenge](lean/comparison/Challenge.lean) and [definition](lean/ResearchAtlas/Atlas0061FroissartGrowthElasticUnitarity/Definition.lean) retain their original bytes. |
| Analytic construction | Revision `24a73e0d7c19ea565a487a7d06c62f5df3103600`, unit tree `78e9695c48ac8f9e425a2e7bc2b9cc4a65bbad3a`. The SHA-256 of `existence-proof.md` is `5cd93f4fc9cc78730ada64bbb72e38c5f2f012b87d4bd502f3af831fdd7d5216`. The earlier optical term is retained in [Appendix A](tex/alternate.tex). |
| Previous review edition | Revision `44e1592470de50bff397cfb79d1d720b5d63f6c0` described partial formal work through `f8e67b8c64a941e1e7b0232ed972597543798315`. Its fixed-ellipse comparison is retained and the main theorem now states the exact original target. Its additional conclusions are separated below. |
| Completed proof | Revision `be6f0d33eabd18599f75b857cf39426b74192dc1`, [solution](lean/Froissart/Solution.lean#L12-L19) and [recorded comparison](lean/audit/Comparator.json). The follow-up `e387a5207c3f677c0a665b8732494206b9d2e26e` supplied the [input inventory](lean/audit/Input.sha256) and documentation. It changed no proof file or judgment. |

## What is proved

1. **Theorem 2.2** is the compared existence assertion. One holomorphic crossing-symmetric function and its bank family work for every nonnegative integer spin and every required energy. Exact equality holds for $4<s\le16$. Equality is still permitted above $16$. There are positive constants bounding the cross section divided by $(\log s)^2$ from below and above at all sufficiently large real energies.
2. **The construction inside the proof** uses the optical term in §3 and a background starting at $17$. Its elastic identity holds through $17$. The ordinary limit $\varepsilon c_B$ for the corrected amplitude supplies the bounds in (2.5). These intermediate facts explain why the target follows. The judgment names one existential declaration.
3. **Lemma 2.3 and Theorem 2.4** have separate paper proofs. The class admits an amplitude-dependent upper bound. For each fixed $16\le T\le17$ the construction gives $n=3/2$, a common local exponent $1/8$, strict disk inequalities for all even waves at every $s>T$ and every sufficiently small positive limiting coefficient. The interval of coefficients may depend on $T$. No optimal coefficient, uniform lower bound on that interval, or complete multiparticle theory follows.
4. **Appendix A** supplies an alternative analytic input with its own proof and coefficient. The change of input in the formal construction does not settle the individual estimates of the original manuscript. No mathematical error in that input is inferred from the change.

## Optical component

Both choices use a crossing sum over the three distinguished channels, a removable divided difference at zero transfer and the same elementary positive background. The following distinctions affect the sign calculation and the normalization.

| Feature | [§3, proof at $T=17$](tex/seed.tex) | [Appendix A, earlier variant](tex/alternate.tex) |
| --- | --- | --- |
| Nearest cuts | Background at $T$, optical term at $19$. | Both at $T$. The earlier manuscript fixed $T=17$. |
| Trajectory | $a=\sqrt{19}$, $g=10^{-6}$, $\gamma(\xi)=g(e^{-\sqrt{a-\xi}}-e^{-\sqrt a})$. | $a=\sqrt T$, $g=1/2000$, fractional square-root trajectory. |
| Logarithm | Twice the logarithm of the mean of the roots at $21$ and $20$. The distinguished argument is unshifted. | A smooth probability window on $[18,19]$. The distinguished argument is shifted by one. |
| Averaging and damping | The triangular law of $1+(U_1+U_2)/2$, mean $3/2$, and sixteenth power in $\beta$. | Smooth probability density on $[1,2]$ and eighth power in $\beta$. |
| Forward value | The primitive has no secant. Its imaginary part at zero transfer contains $h_0^2-\pi^2$ on the upper lip, by (3.4). The coefficient uses $\mathcal L(0)$ in (3.3). | Differentiating the secant adds $\pi^2$ before taking the imaginary part. The remaining factor is $J_0^2$. The coefficient uses $L_B(1)$ in (A.2). |
| Direct wave | Positive Lévy densities, the sine quotient square and expansion about $8-i\pi$. Positivity of $h-8$ is in coefficient order. The pointwise value can be negative. | Convolution domination and the real tangent and squared secant series. The coefficient estimate uses $\log(11/7)$ and the pointwise logarithmic lower bound is used for $s\ge22$. |
| Error comparison | The full ellipse of transfer vertex $17.1$ fits below $19$. The interval $[17.01,17.02]$ gives the background lower bound. | A slit ellipse is needed on the compact band. The Cauchy integral over the short slit is bounded by the background resolvent. |

The unscaled optical coefficient in either column is positive. The component alone is never used as a unitary output. The two constructions can give different corrected amplitudes.

## Argument

| Starting argument | Location | Check |
| --- | --- | --- |
| Amplitude and normalization | [Definition 2.1](tex/setting.tex), (2.1)–(2.5) | At an intersection one specifies both incident lips independently. Threshold limits use the same upper trace as the Legendre and forward projections. Crossing eliminates the odd waves. |
| Fixed data and support | (2.10)–(2.14) | $H=35/2$, $L=18$, $[R_1,R_2]=[37/2,20]$, $Y=144/7$, $Y_H=560/27$. The switch begins strictly between $Y$ and $Y_H$. With $q_0=49/50$ and $\kappa=1/10$, the minimum of $p$ on the strip absorbs the growth of either seed. |
| Higher-wave identity | [§4.1–§4.2](tex/kernel.tex) | Two translations in a positive integral prove the product on the unbounded Landau branch. Subtraction at the angular origin and evenness give $2/(\pi\sqrt{x(x-4)})$. Applying the product to absolute values justifies Fubini. The square uses one conjugate. |
| Moving support | Lemma 4.3 | Center both rapidities. Keep the nonsingular factor inside the weighted translation estimate, then move the row and interpolate. The vanishing factor at $x=4$ absorbs the singular shift. The stronger rectangular estimate is applied to the resulting fixed point. |
| Light extension and compensation | [§5](tex/filter.tex), (5.1)–(5.12) | The extension is affine on each ball. Its added terms cancel in differences. The taper ends at $141/8$ and the positive buffer is one on $[283/16,285/16]$. The degree interpolation preserves the jump. The exact factorization in (5.5) gives the lower bound after projection. |
| Reconstruction | (5.13)–(5.17) | All six ordered terms occur with both subtractions. Disjoint supports give distinct formulas for physical absorption and transfer feedback. Half-plane Cauchy estimates allow joint bank limits. The reciprocal-energy bound $63/32<2$ suffices for inversion. The direct integral in Lemma 5.2 yields the stronger $3/2$. |
| Scalar equation | [§6.1–§6.2](tex/completion.tex) | Equation (6.3) carries $(s-4)^{3/2}$. For each trial density the lift is solved on $[4,H]$ and tapered to zero at $71/4$. Its real contribution returns to the quadratic map. Both contractions have constants fixed on balls. |
| Cone and exact defect | §6.3–§6.5 | Prove the quadrant on trial states before applying the contraction theorem. The low comparison uses the scalar identity. The high comparison uses the buffer. At the fixed point (6.6) and (6.15) give equality through $T$ and a positive even-wave margin above $T$ through $H$. |
| Signed interval | Lemma 6.2 | For $H\le s\le20$ the imaginary part of the transfer jump vanishes through transfer $18$. The signed error beyond it is controlled by inversion for higher degrees and directly for degree zero. For $20<s\le22$ the absorption is nonnegative. Doubling the angle at $3.6$ gives a transfer of at least $17.28>17.1$. |
| Integrated projection | [§7](tex/contour.tex) | The contour integral retains the transfer Jacobian of order $1/s$. Pair the linear subtractions only in the region where $p<1$. One ellipse of vertex $21/20$ bounds the waves and the forward value. The formal estimate (7.6) costs one logarithm and (7.7) costs two. The paper gives the sharper (7.4)–(7.5) separately. |
| Light square and all spins | [§8.1–§8.2](tex/margin.tex) | The mixed resolvent and a first moment replace the moving saddle and the division into spin ranges at high energy. The argument gives both finite positive approximants and a convergent series calculation. The square of input transfers forces $c\varepsilon^2s$ on $[81/20,41/10]$. The comparison uses $4(21/20)>83/20$. |
| Compact square | §8.3 | Positivity at $(4,0)$ gives a short S-wave interval. Its width is chosen before the square, with $\delta_0=\min(\eta/2,1/100)$. The lower bound on $[15,31/2]$ and the squared upper estimate both have order $\varepsilon^4$. The gap is $4(3.99)>15.75$. |
| Forward limit | §8.4, [§9](tex/scope.tex) | For the same chosen coupling the mass bound yields $C(s+i0,0)=o(s)$. Half and three halves of $\varepsilon c_B$ give the common eventual bounds. The sharper forward estimate gives an error of order $\varepsilon^2s^{q_0-1}$ in the cross section. |

## Order of choice

1. Fix $T$ and the optical input. Choose the background, intervals, cutoffs, weights, ball coefficient and buffer. None of these depends on an unknown spectral row.
2. Secure the two contractions, the cone, the comparison through $22$ and the seed margin on a common preliminary interval $0<\varepsilon\le\bar\varepsilon$.
3. The bound in (8.7) is uniform in that interval and in every even degree. The strict power gap below $-1/1000$ absorbs $(\log s)^4\exp(C_4\sqrt{\log s})$. Fix $S_1$ first.
4. On $[22,S_1]$ choose the spin cutoff independently of $\varepsilon$ by cancellation of the two fourth powers. Shrink the coupling interval once more for the finitely many remaining even waves. The previous uniform estimates continue to apply.
5. For Theorem 2.2 choose one positive coupling. For Theorem 2.4 take $\varepsilon=c_A/c_B$ and solve again at the new coupling. Scaling an already completed nonzero elastic wave destroys equality.

The [offline checks](check.py) verify the rational comparisons and illustrate the filter algebra at 84 exact rational test points. The argument covering all energies and degrees is contained in the paper.
