# Froissart growth with exact elastic unitarity

**精确弹性酉性与 Froissart 增长界的可达性**

Anonymous manuscript for review · 匿名审阅稿

| Material / 材料 | 中文 | English |
| --- | --- | --- |
| Full paper with references / 含参考文献的全文 | [PDF，29 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF, 31 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance / 独立重要性说明 | [PDF，2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF, 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

## Result · 结论

For the four-dimensional class of Problem 61 of the *Theoretical Physics Research Atlas* (revision `a722fedb`, [Definition 2.1](tex/setting.tex)), Theorem 2.2 gives a proposed analytic construction of a single crossing-symmetric amplitude with exact elasticity for $4<s\le T$ and a strict even-wave disk inequality for $s>T$. For each fixed $16\le T\le17$ it gives every sufficiently small positive value of the limit of $\sigma_A(s)/(\log s)^2$. The upper bound in Lemma 2.3 and the example concern growth order. The optimal coefficient and a full multiparticle completion are outside the claim.

在定义 2.1 的全同标量四点函数类中，定理 2.2 给出待审的解析构造。任取固定的 $T\in[16,17]$，同一振幅在 $4<s\le T$ 满足精确弹性酉性，所有偶偏波在 $s>T$ 严格进入酉性圆盘，奇偏波恒为零。$\sigma_A(s)/(\log s)^2$ 的极限可取遍某个小正数区间。取 $T=16$ 可以在原题的弹性区间之上立即得到严格不等式。取 $T=17$ 则保留较早构造的延迟阈值。结果不确定最优系数，也不重建局域量子场论。

**Verification boundary.** There are compiled Lean results for specific steps and conditional assembly with $T=17$. The supplement fixes the 54 local modules at `f8e67b8` and distinguishes the individual compilations from three recorded import checks covering 304 distinct declarations. The seed and coupled analytic solution have not been furnished as a complete formal witness. There is no Comparator acceptance of the existence theorem. No Lean build or replay was made for this review package.

**核验边界。** 纸面证明独立于 Lean。版本 `f8e67b8` 保存 54 个本地模块的逐件编译记录，三轮导入后的公理查询共覆盖 304 个不同声明。已有结果包括若干局部定理和 $T=17$ 的条件合成。具体种子、谱不动点及全部一致估计尚未合成完整形式化见证。原题未通过 Comparator，打包期间没有编译或重核验 Lean。

## Reading guide · 审阅入口

* [Proof review / 逐段核对](REVIEW.md) gives the source revisions, changes to the proof and order of the uniform estimates. Start with §2 and its table of energy intervals. For the main points of difficulty, see Lemma 4.3 on moving support, Lemma 5.2 on joint bank limits, (6.11)–(6.15) on the phase and exact deficit, and (7.4), (8.5)–(8.7) on the uniform comparison.
* [Prior work / 先行结果](PRIOR.md) distinguishes the classical input, corrected exponents, current journal versions, numerical work and searchable catalogue evidence. The papers give 15 references in the same order.
* [Lean correspondence / 形式化对照](lean/README.md) identifies individual hypotheses, the exact raw declaration types and archived checks. [Attribution / 归属与许可](lean/NOTICE.md) identifies the adapted sources. The [license table](lean/vendor/README.md) lists pinned external packages.

## Reproduction · 独立复现

The directory is self-contained apart from standard software and the external dependencies pinned for optional Lean work. It needs no parent Git history, sibling checkout, account or private link. The standalone private review copy `output/review.zip` contains the files in [MANIFEST.sha256](MANIFEST.sha256) and the manifest itself. The [packaging script](pack.py) rebuilds that copy from this directory, using only relative paths and a common timestamp. The four review copies also have a separate [PDF checksum list](output/pdf/SHA256SUMS).

在本目录运行以下命令即可离线核对文件完整性和固定参数。脚本只使用 Python 3.9 及以上版本的标准库。可选项 `--pdf` 调用 Poppler 的 `pdfinfo` 和 `pdftotext` 核对匿名信息、外链和文字提取。脚本不启动 Lean、Lake 或网络请求。

```sh
shasum -a 256 -c MANIFEST.sha256
uv run --no-project python -B check.py --pdf
uv run --no-project python -B pack.py
```

第三条命令仅在本地生成匿名审阅包 `output/review.zip`，清单以外的文件不会写入包中。若已有同名包，脚本仅比较其内容。解压后进入 `froissart-elastic/` 即可按同一入口复现。

The second command also works with `python3 -B check.py --pdf`. Omit `--pdf` when Poppler is unavailable. The integrity script checks the exact rational comparisons, examples of the finite filter identity, pairwise formula and citation consistency, and the contents of the recorded evidence. It supplies no substitute for the analytic proof.

The [typesetting entry](typeset.sh) builds the four documents one by one with XeLaTeX and latexmk. A single document can be selected by name. It writes to `tex/.aux/` and leaves `output/pdf/` intact. For a shared macOS installation, setting `TEX_LOCK` to an absolute lock filename selects the low-priority locked invocation for each document. Use it without a second enclosing lock.

```sh
sh typeset.sh
uv run --no-project python -B check.py --pdf --logs
```

An individual example is `sh typeset.sh paper-zh`. A standard TeX Live installation with XeTeX, STIX Two Text and Math, Libertinus Sans, Inconsolata, Fandol, xeCJK, unicode-math, mathtools and the usual article packages suffices. [The common layout](tex/style.tex) uses `yurie-thm` if available and otherwise provides theorem environments with `amsthm`. No bibliography processor, downloaded figure or local font path is needed. The reference PDFs use TeX Live 2025, the engine marker in each entry file and `SOURCE_DATE_EPOCH=1797033600`. Toolchain differences can change pagination and binary digests. A build of the Chinese article with the personal TeX tree disabled used the stock theorem environments and retained both the 29-page count and the theorem numbering. The manifest identifies the archived edition only.

中英文共享 [论文主体](tex/paper.tex)、[说明主体](tex/note.tex)、[样式](tex/style.tex) 及 [参考文献](tex/reference.tex)。每段的 `\bi{English}{中文}` 保留独立表述，共用展示公式。构建后加 `--logs` 可检查四份日志、标签与参考文献编号。TeX 版本或字体改变时，分页和二进制摘要可能变化。此处摘要用于核对已交付版本。

## Review copy · 审阅版

The package retains required third-party credits. Original material is supplied for private review. No public release or licensing of the manuscript is implied. Local TeX build logs, caches, SyncTeX files and history are excluded from the manifest.

匿名审阅版保留必要的第三方版权与来源声明。原稿和随附本地证明没有据此另授公开许可。本地 TeX 编译日志、缓存、同步定位文件和版本库历史无需随稿移交。
