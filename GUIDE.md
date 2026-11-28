# 翻译项目说明（Hadwiger 覆盖猜想 · 中文版）

## 项目目标
把 arXiv:2611.32334v2（Dror Aiger, Sariel Har-Peled, Goran Žužić，
"Hadwiger's Covering Conjecture in Three Dimensions"，21 页数学论文）
全文忠实翻译成中文，用 ctexart 排版，xelatex 编译成 PDF。

## 工程目录
./

    source/srcparts/src_01_intro.tex     原文第 1 节（Introduction）
    source/srcparts/src_02_prelim.tex    原文第 2 节（Preliminaries and Illumination Equivalence）
    source/srcparts/src_03_curves.tex    原文第 3 节（Covering Short Curves by a Single Homothet）
    source/srcparts/src_04_shadow.tex    原文第 4 节（Shadow Boundaries ...）
    source/srcparts/src_05_meanwidth.tex 原文第 5 节（Mean Width in John's Position）
    source/srcparts/src_06_length.tex    原文第 6 节（Average Length of the Shadow Boundary）
    source/srcparts/src_07_appendix.tex  原文附录（Formal Verification in Lean 4）
    parts/                              译文输出目录（只写分配给你的文件）
    preamble-zh.tex                     已写好的中文导言区（含全部宏与定理环境）
    main.tex                            由 Lead 组装，不要改
    check.sh                            单文件编译自检脚本
    source/hadwiger_3d.tex              完整原文（查上下文用）
    source/prefix.tex                   原文导言区（查宏定义用）

## 分工
    parts/00_front.tex      标题/摘要          Lead
    parts/01_intro.tex      src_01_intro       t-intro
    parts/02_prelim.tex     src_02_prelim      t-prelim
    parts/03_curves.tex     src_03_curves      t-curves
    parts/04_shadow.tex     src_04_shadow      t-shadow
    parts/05_meanwidth.tex  src_05_meanwidth   t-curves
    parts/06_length.tex     src_06_length      t-length
    parts/07_appendix.tex   src_07_appendix    t-intro

## 铁律（违反会导致编译失败或内容错误）
1. 只把英文散文译成中文。所有数学一字不改：行内数学 $...$、行间数学 \[...\]、align*、equation
   环境内部的内容，以及 \R、\Shad{K}{w}、\sigmatilde、\pth{}、\set{}、\brc{}、\cardin{}、
   \iprod{}{}、\norm{}、\conv、\aff、\relint、\interior、\vol、\Sym、\GL、\Orth、\Bclosed、
   \SegFree{}、\GenDir{}、\ind{}、\abs{}、\sgn、\tr 等宏，全部照抄原样。公式中的空格、下标、
   符号、标点都不要动。
2. 保留全部 LaTeX 结构：\section{...}、\subsection{...}、\paragraph{...} 的大括号内标题译成中文，
   紧跟的 \seclab{...} 等参数不动；环境名 \begin{theorem}/\begin{lemma}/\begin{proposition}/
   \begin{definition}/\begin{proof}/\begin{proofof}/\begin{figure}/\begin{compactenumi}/
   \begin{itemize}/\begin{enumerate} 一律不改；\thmlab、\lemlab、\proplab、\deflab、\label、
   \cite、\figlab、\figref、\lemref、\thmref、\propref、\secref、\Eqref 的参数一律不改。
3. 不增不删内容：逐段忠实翻译，不概括、不省略、不添加原文没有的解释。段落划分照原文。
4. 不写导言区、不写 \begin{document}/\end{document}、不写 \bibliography。输出即可直接被 \input
   的正文片段：从 \section 或 \subsection 开始，到最后一行正文结束。附录片段不含 \appendix
   （Lead 在 main.tex 加），也不含 \end{document}。
5. 图：\includegraphics 原样保留（路径 figs/...），\caption 译成中文，\figlab 参数不动。
6. 参考文献（source/hadwiger_3d.bbl）原样保留，不需要翻译；正文 \cite 键不动。
7. 不改宏名、不新增宏。确实需要新宏时先问 Lead。

## 中文写作规范
- 学术书面语，简洁准确。全角标点：，。；：、（）——“”《》；中英文、数学之间不手动加空格（ctex 自动处理）。
- 关键术语首次出现写「中文（English）」，如「凸体（convex body）」「影子边界（shadow boundary）」，
  之后只用中文。人名、软件名保留英文：Levi、Hadwiger、Gohberg、Markus、Boltyanski、Lassak、
  Papadoperakis、Prymak、Helly、John、Cauchy、Fatou、Ewald、Lean 4、Mathlib、Gemini 4 Carbon。
  \etal 已定义为「等」，直接沿用。
- 年份写「1955 年」；数字与范围用阿拉伯数字。定理、公式编号由 LaTeX 生成，不要手写。
- 原文第一人称 we 译作「我们」。不要口语化，不要额外发挥。

## 术语表（必须统一）
| 英文 | 中文 |
|---|---|
| convex body | 凸体 |
| compact convex set | 紧凸集 |
| covering number c(K) | 覆盖数 c(K) |
| smaller positive homothet | 较小的正位似副本 |
| homothetic copy / homothet | 位似副本 / 位似体 |
| parallelepiped | 平行六面体 |
| cube | 立方体 |
| boundary illumination | 边界照明 |
| illuminates ∂K | 照亮 ∂K |
| illuminating direction | 照明方向 |
| interior / boundary | 内部 / 边界 |
| support function | 支撑函数 |
| shadow boundary | 影子边界 |
| shadow boundary arc | 影子边界弧 |
| segment-free direction | 无段方向 |
| direction parallel to a boundary segment | 与边界线段平行的方向 |
| difference body | 差分体 |
| halved difference body | 半差分体 |
| centrally symmetric | 中心对称 |
| John's position | John 位置 |
| mean width | 平均宽度 |
| width function | 宽度函数 |
| C-length / C-variation | C-长度 / C-变差 |
| Minkowski gauge / Minkowski norm | Minkowski 规范 / Minkowski 范数 |
| outer polyhedral approximation | 外多面体逼近 |
| outer polytope | 外多胞形 |
| irredundant polytope | 无冗余多胞形 |
| polytope / polygon | 多胞形 / 多边形 |
| Helly's theorem | Helly 定理 |
| Fatou's lemma | Fatou 引理 |
| Cauchy's planar perimeter formula | Cauchy 平面周长公式 |
| spherical measure | 球面测度 |
| spherical average | 球面平均 |
| Lebesgue / Borel measure | Lebesgue 测度 / Borel 测度 |
| lower semicontinuity | 下半连续性 |
| variation of a curve | 曲线的变差 |
| regular / smooth curve | 正则曲线 / 光滑曲线 |
| arc | 弧段 |
| contiguous arcs | 相邻接的弧段 |
| translate / translation | 平移 |
| affine-invariant | 仿射不变 |
| equality case | 等号成立情形 |
| rigidity | 刚性 |
| orthogonal cube | 正交立方体 |
| approximation trap | 逼近陷阱 |
| formal verification | 形式化验证 |
| independent audit | 独立审计 |
| self-contained | 自足的 |
| unconditional | 无条件的 |
| proof overview | 证明概览 |
| ancillary files | 附属文件 |

## 质量自检（必做）
在 . 下运行：
    bash check.sh parts/你的文件.tex
要求 0 个 LaTeX Error（未定义引用的 Warning 可忽略，因为其他章节还没接上）。有错改到通过为止。
再自查：
- 公式是否被改坏：拿源文件对比关键公式片段，确认 $...$ 内部字符一致。
- 是否漏段：源文件与译文段落数大体对应。
- theorem/lemma/proposition/definition/proof 环境数量与源文件一致。

## 完成后
1. 在共享任务板上把自己的任务标 completed。
2. 用 send_message 给 lead 发简报：文件路径、编译结果、源文件行数、拿不准的术语或内容。
