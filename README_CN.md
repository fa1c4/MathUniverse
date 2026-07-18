# MathUniverse v0.5.0：双语 3D 数学知识宇宙

MathUniverse 把 *The Princeton Companion to Mathematics* 的文章层级、编号小节、数学定义、数学表达式、理论陈述、显式交叉引用与印刷索引组织为可编辑的中英文 Markdown，并编译成可旋转、缩放、拖动、筛选和点击展开的 3D 知识图谱。

版本信息见 `VERSION`：

```text
app_version=0.5.0
schema_version=0.2.0
corpus_version=pcm-2008-bilingual-r2
```

## 本发行包的规模

每种语言包含：

| 项目 | 数量 |
|---|---:|
| 图谱节点 | 3,309 |
| 主知识节点 | 242 |
| 原书编号小节节点 | 794 |
| 原书印刷索引节点 | 2,273 |
| 图谱关系 | 10,893 |
| 人工整理语义关系 | 711 |
| 来源层级关系 | 809 |
| 来源到主概念对齐关系 | 49 |
| 原书交叉引用关系 | 2,717 |
| 印刷索引定位关系 | 6,607 |
| Markdown 文件 | 3,324 |

深度数学语料层覆盖：

| 项目 | 数量 |
|---|---:|
| 非传记类原书文章 | 192 / 192 |
| 编号小节 | 794 / 794 |
| 被填充完整理论卡的来源条目 | 986 |
| 定义性陈述 | 3,614 |
| 理论/定理性陈述 | 4,532 |
| 去重后的数学公式候选 | 9,259 |
| 公式在文章/小节卡中的放置次数 | 16,361 |
| 数学概念标记 | 12,343 |
| 展开的引用记录 | 2,661 |
| 印刷索引条目 | 2,273 |

公式置信度：`high` 6,492 条、`medium` 1,091 条、`low` 1,676 条。每条公式都记录 PDF 页码、原始 Unicode 转写、Markdown-LaTeX、上下文与置信度。

## 严谨性与审核边界

v0.5.0 不再只是目录或概要层。每个来源文章和编号小节卡都加入了：

- 定义与定义性陈述；
- Markdown-LaTeX 数学表达式；
- 理论、命题、定理、猜想和性质陈述；
- 文中强调的数学概念清单；
- 展开的全部显式书内引用与证据上下文；
- 页码和置信度。

同时必须区分“来源严谨性”和“自动转写准确率”：

1. 数学陈述来自原 PDF 的文本层与版面，而不是由模型凭空生成；
2. 复杂分式、矩阵、多行公式、根号、上下标或特殊字体仍可能被 PDF 文本层拆错；
3. `medium` 和 `low` 公式必须对照知识卡所列 PDF 页复核后，才能用于论文、证明或正式教材；
4. 中文卡提供中文章节结构、术语映射和结构化解释，并保留完整英文数学陈述，以防自动翻译改变逻辑量词。它不是对全部英文陈述逐句完成的专家审定译本。

## Windows 11：直接运行

解压后进入仓库根目录：

```powershell
cd MathUniverse
```

启动中文版：

```powershell
python start.py --cn
```

启动 English 版：

```powershell
python start.py --en
```

也可以双击：

```text
start_cn.bat
start_en.bat
```

常用参数：

```powershell
python start.py --cn --port 8765
python start.py --en --port 0
python start.py --cn --no-browser
python start.py --cn --host 0.0.0.0
```

运行发行版只需要 Python 标准库；不需要先安装 Node.js。当前版公式使用浏览器原生 MathML 渲染，Windows 11 的当前版 Edge/Chrome 可直接显示。

## 3D 图谱操作

- 左键拖动空白处：旋转；
- 鼠标滚轮：拉近或推远；
- 右键拖动空白处：平移；
- 拖动节点：调整并固定位置；
- 右键单击节点：解除固定；
- 点击节点：展开知识卡、定义、公式、理论和引用；
- 点击关系线：展开关系方向、说明、证据页和聚合次数；
- 一跳/两跳：显示选中概念的局部邻域；
- 左侧筛选：按数学分支、节点层、关系层控制密度。

`原书编号章节`、`原书印刷索引`、`原书交叉引用`默认关闭，防止启动时一次显示全部密集来源层。

## 仓库结构

```text
MathUniverse/
├─ VERSION
├─ CHANGELOG.md
├─ start.py
├─ content/
│  ├─ cn/<branch>/*.md
│  └─ en/<branch>/*.md
├─ build/
│  ├─ book_catalog.json
│  ├─ book_catalog.full.json
│  └─ math_content_catalog.json
├─ tools/
│  ├─ extract_book.py
│  ├─ extract_math_content.py
│  ├─ reextract_formulas_parallel.py
│  ├─ repair_index_entries.py
│  ├─ enrich_math_markdown.py
│  ├─ generate_markdown.py
│  ├─ build_graph.py
│  ├─ validate.py
│  └─ pipeline.py
├─ public/data/
├─ dist/
├─ src/
├─ docs/
└─ reports/
```

## 从自己的 PDF 完整重建

发行 zip 不包含原书 PDF。将合法取得的 PDF 放到：

```text
source/The-Princeton-Companion-to-Mathematics.pdf
```

创建 Python 3.10+ 环境：

```powershell
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

一键重建深度数学语料、双语 Markdown 与图数据：

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

此命令依次执行：

```text
PDF 文章/小节/印刷索引结构
  → 定义、理论陈述、公式候选和显式引用
  → 并行重提取公式
  → 修复印刷索引缩写页码
  → 生成双语结构 Markdown
  → 填充 986 张深度理论卡和 2,273 张索引卡
  → 编译双语图 JSON
  → 完整验证
```

完整分步命令：

```powershell
python tools\extract_book.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --output build\book_catalog.full.json `
  --report reports\extraction_report_full.md `
  --level index

python tools\extract_math_content.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --catalog build\book_catalog.full.json `
  --output build\math_content_catalog.json `
  --no-include-index

python tools\reextract_formulas_parallel.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --book-catalog build\book_catalog.full.json `
  --math-catalog build\math_content_catalog.json `
  --workers 8

python tools\repair_index_entries.py
python tools\sanitize_catalog.py `
  --input build\book_catalog.full.json `
  --output build\book_catalog.json
python tools\generate_markdown.py --clean
python tools\enrich_math_markdown.py
python tools\build_graph.py --all
python tools\validate.py
```

深度提取会分析 1,057 页，耗时和内存取决于 CPU、SSD 和 PDF 文本层。公式步骤支持 `--workers` 与 `--chunk-pages`。

## 重新构建前端

修改 `src/main.js`、`src/styles.css`、`index.html` 或依赖后，安装 `package.json` 指定的 Node.js 版本：

```powershell
npm install
npm run build
python tools\validate.py
```

或：

```powershell
python tools\pipeline.py --skip-extract --build-site --install-js
```

## 只修改 Markdown

修改：

```text
content/cn/<branch>/<node-id>.md
content/en/<branch>/<node-id>.md
```

然后：

```powershell
python tools\build_graph.py --all
python tools\validate.py
```

不要再次执行 `generate_markdown.py --clean`，除非随后也执行 `enrich_math_markdown.py`，否则自动生成的深度理论区和印刷索引卡会被结构层重建覆盖。

## 关键输出

- `build/math_content_catalog.json`：定义、理论、公式、引用和索引的机器可读总目录；
- `content/{cn,en}/**/*.md`：完整双语知识卡；
- `content/{cn,en}/index/*.md`：印刷索引卡；
- `public/data/mathGraph.{cn,en}.json`：开发运行图数据；
- `dist/data/mathGraph.{cn,en}.json`：发行运行图数据；
- `reports/validation_report.json`：一致性与覆盖验证；
- `reports/REPOSITORY_UPDATE.md`：本次更新路径分组说明；
- `reports/changed_files.json`：相对原始上传仓库的精确文件清单。

## 不应公开提交的本地文件

```text
source/The-Princeton-Companion-to-Mathematics.pdf
work/source_text/
.venv/
node_modules/
config/*.user.json
```

`build/math_content_catalog.json` 保存来源定位、数学转写和短证据陈述，但发行包不包含原 PDF 或本地逐页正文缓存。
