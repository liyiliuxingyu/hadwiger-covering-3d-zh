# 三维中的 Hadwiger 覆盖猜想 · 中文译本

**Hadwiger's Covering Conjecture in Three Dimensions — Chinese Translation**

[arXiv:2611.32334v2](https://arxiv.org/abs/2611.32334) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

这是 arXiv:2611.32334v2 的**中文全译本**：正文逐段翻译，数学公式、定理编号、交叉引用、插图与参考文献保持原文样式，使用 LaTeX 的 **ctexart** 文档类与 **XeLaTeX** 编译，共 23 页。

## 成品

- [中文译本 PDF](paper/hadwiger-covering-3d-zh.pdf)
- [Lean 4 形式化代码](lean/)（原论文附属文件，零 `sorry` 完整证明）
- LaTeX 源码在仓库根目录，可自行编译、修改

## 原文信息

| 项目 | 内容 |
|---|---|
| 标题 | Hadwiger's Covering Conjecture in Three Dimensions |
| 作者 | Dror Aiger（Google）、Sariel Har-Peled（University of Illinois）、Goran Žužić（Google Research） |
| 分类 | math.MG（Metric Geometry）；cs.CG |
| 版本 | arXiv:2611.32334v2，2026 年 11 月 26 日 |
| 许可 | CC BY 4.0 |
| 篇幅 | 英文原文 21 页 → 中文译本 23 页 |

## 编译

需要 TeX Live（含 ctex、xeCJK、fandol 字体）与 XeLaTeX：

```bash
xelatex main.tex
xelatex main.tex      # 第二遍用于交叉引用收敛
```

或 `latexmk -xelatex main.tex`。

## 仓库结构

```
main.tex                 主文件（ctexart + XeLaTeX）
preamble-zh.tex          中文导言区：宏、定理环境、引用宏
parts/                   按节拆分的译文（00 封面摘要 … 07 附录）
figs/                    原论文插图（PDF）
hadwiger_3d.bbl          参考文献（保留英文原文，未翻译）
lean_listing_unicode.tex Lean 4 代码列表的 Unicode 映射
source/                  英文原文 LaTeX 源码（CC BY 4.0，对照用）
lean/                    原论文 Lean 4 形式化代码（CC BY 4.0，原样收录）
tools/check.sh           单文件编译自检
tools/qc.py              与原文逐节比对公式/标签/引用的校验脚本
paper/                   编译好的中文 PDF
GUIDE.md                 术语表与翻译规范
```

## 翻译说明

- 直接基于 arXiv 的 **LaTeX e-print 源码**翻译，而不是从 PDF 抽取文字：公式、定理/引理/定义/证明环境、编号、及 `\cite`、`\label` 等全部原样保留。
- 所有自然语言（标题、摘要、正文、图注、定理标题）译为中文；参考文献条目保留英文原文。
- 术语按 GUIDE.md 的统一术语表（凸体、影子边界、半差分体、John 位置、平均宽度、无段方向、正交立方体等），关键术语首次出现附英文原文。
- 公式中三处 `\text{ and }` / `\text{ with }` 按中文语序改为 `\text{ 且 }` / `\text{ 满足 }`，其余公式一字未改。
- 由 DeepSeek Harness 的智能体团队并行翻译并组装；自动化脚本确认每节数学片段多重集、标签与引用键均与原文一致；最终 PDF 经 xelatex 三遍编译，0 错误、0 overfull、0 未定义引用。
- **非官方译本**：如与英文原文有出入，以原文为准。

## Lean 4 形式化代码

原论文附带的 Lean 4 形式化文件（arXiv:2611.32334v2 的 ancillary files，CC BY 4.0）原样收录于 `lean/` 目录：

- `Challenge.lean`：18 行独立定理陈述 `hadwiger_covering_3d`（不含自定义定义）
- `ChallengeAudit.lean`：机器验证的等价表述与锐度（`[0,1]³` 不能被 7 个更小位似体覆盖）
- `Solution/`：基于 Lean 4 v4.33.1 与标准 Mathlib v4.33.1 的完整零 `sorry` 证明（34 个文件）
- `config.json`、`lakefile.lean`、`scripts/check_clean.py`：构建与洁净性检查配置
- 构建方法（在 `lean/` 目录）：

```bash
lake exe cache get
lake build Challenge ChallengeAudit Solution
python3 scripts/check_clean.py .
lake env comparator config.json
```

说明：以上文件为原论文附属代码的原样收录，本次未在本机（无 Lean 工具链）重新编译验证；详细说明见 `lean/README.md`。

## 引用原文

```bibtex
@misc{aiger2026hadwiger,
  title         = {Hadwiger's Covering Conjecture in Three Dimensions},
  author        = {Aiger, Dror and Har-Peled, Sariel and Žužić, Goran},
  year          = {2026},
  eprint        = {2611.32334},
  archivePrefix = {arXiv},
  primaryClass  = {math.MG},
  doi           = {10.48550/arXiv.2611.32334}
}
```

## 许可与署名

本译文是原论文的衍生作品，依据原文的 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可发布，同样以 CC BY 4.0 提供。

- 原文作者：Dror Aiger、Sariel Har-Peled、Goran Žužić
- 中文翻译：DeepSeek Harness 智能体团队
- Lean 4 形式化代码：原文作者，CC BY 4.0，原样收录于 `lean/`

再分发或引用时请保留以上署名、注明「译自 arXiv:2611.32334v2」，并说明本译本为翻译（内容有改动）。

[![](https://img.shields.io/badge/powered_by-dsh-4D6BFE?style=flat-square&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)
