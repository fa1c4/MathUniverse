# MathUniverse：双语 3D 数学知识宇宙

MathUniverse 把《The Princeton Companion to Mathematics》的**文章层级、编号小节、页码、作者信息和显式书内交叉引用**整理成可编辑的中英文 Markdown，再把这些 Markdown 编译为可旋转、缩放、筛选、拖动并点击展开的 3D 知识图谱。

## 当前发行版

每种语言都包含：

- **1,036 个图节点**：242 个主知识节点 + 794 个原书编号小节节点；
- **4,251 条关系**：711 条人工语义关系、809 条来源层级关系、49 条小节与主知识节点的语义对齐关系、2,682 条原书显式交叉引用；
- **12 个数学分支区域**；
- **1,050 个 Markdown 文件**：1,036 个知识条目，另有分支索引和关系索引；
- Part I–V、VII–VIII 共 **192 篇非传记类文章**的完整条目覆盖；
- 原书中检测出的 **794 个编号小节**全部进入来源层；
- 已构建好的 `dist/`，直接运行时只需要 Python，不需要 Node.js。

### “全部提取”的边界

本项目中的“全部”有可验证的含义：

1. 覆盖上述 192 篇专门设置的导论、历史、概念、数学分支、定理/问题、应用和方法文章；
2. 覆盖其中全部 794 个可由排版可靠识别的编号小节；
3. 提取形如 `[III.27]`、`[IV.11 §3]` 的显式交叉引用，并保存引用次数及 PDF 页码；
4. 为每个条目提供原创的结构化中英文知识卡。

它**不是**原书全文复制，也不是逐段中英翻译；不会把正文中的每一个普通名词都机械地当成独立概念。这样既避免侵害原书版权，也避免生成大量重复、含混或错误的伪节点。更精细的定义、公式和定理陈述可以在你自己的本地副本上继续扩展。

## Windows 11：直接运行

解压后进入目录：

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
start_cn.bat   中文版
start_en.bat   English version
```

常用参数：

```powershell
python start.py --cn --port 8765
python start.py --en --no-browser
python start.py --cn --host 0.0.0.0
```

`--cn` 与 `--en` 互斥；未指定时默认中文。服务地址通常是：

```text
http://localhost:8000/?lang=cn
http://localhost:8000/?lang=en
```

如果 8000 端口被占用，启动器会自动尝试后续端口。

## 3D 图谱怎么操作

- 左键拖动空白区域：旋转视角；
- 滚轮：拉近或推远；
- 右键拖动空白区域：平移；
- 拖动节点：调整并固定局部布局；
- 右键单击节点：解除固定；
- 点击节点：查看双语名称、概要、原书位置、完整 Markdown、上级文章和邻接关系；
- 点击关系线：查看方向、关系类型、解释、聚合次数和证据页码；
- 左侧筛选器：按分支、节点层级和关系层过滤；
- “一跳/两跳邻域”：只观察当前概念周围的局部网络；
- “原书编号章节”默认关闭，开启后会显示 794 个细粒度来源节点；
- “原书交叉引用”默认关闭，开启后会显示 2,682 条来源关系，避免初始画面过密。

## 从 PDF 重新生成全部 Markdown

### 1. 创建 Python 环境

建议使用 Python 3.10 或更高版本：

```powershell
cd MathUniverse
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

若 PowerShell 不允许执行 `Activate.ps1`，可为当前用户启用已签名/本地脚本：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

也可以不激活虚拟环境，直接调用：

```powershell
.venv\Scripts\python.exe tools\pipeline.py --help
```

### 2. 放入你合法取得的 PDF

把文件放到：

```text
MathUniverse/source/The-Princeton-Companion-to-Mathematics.pdf
```

发行包不会附带原书 PDF。

### 3. Python-only 一键重建

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

这会依次执行：

```text
PDF 文本层、目录与字体排版信息
  → 192 篇文章范围
  → 794 个编号小节
  → 页码、作者、标题和显式交叉引用
  → content/cn 与 content/en Markdown
  → public/data 与 dist/data 双语图 JSON
  → 中英文一致性和来源覆盖验证
```

由于发行包已经包含 `dist/`，只修改知识数据时不需要 Node.js。

### 4. 连前端一起完整重建

只有修改了 `src/main.js`、`src/styles.css`、`index.html` 或需要从零创建 `dist/` 时，才需要 Node.js。当前项目的 `package.json` 要求 Node.js `^20.19.0` 或 `>=22.12.0`。

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --build-site `
  --install-js
```

等价的分步命令：

```powershell
python tools\extract_book.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --level sections
python tools\generate_markdown.py --clean
python tools\build_graph.py --all
npm install
npm run build
python tools\validate.py
```

提取器使用 PDF 自带文本层、坐标和字体信息，不默认调用 OCR。

## 只改 Markdown，不重新读 PDF

编辑：

```text
content/cn/<branch>/<node-id>.md
content/en/<branch>/<node-id>.md
```

然后执行：

```powershell
python tools\build_graph.py --all
python tools\validate.py
```

`build_graph.py` 会同时更新 `public/` 和现有 `dist/` 中的数据。如果还修改了前端源码，再追加：

```powershell
npm run build
```

也可以统一运行：

```powershell
python tools\pipeline.py --skip-extract
```

## 使用本地 Ollama 润色新增标题

发行版的 794 个来源小节标题已经人工校订。以后从其他版本或其他数学书中提取出新标题时，可以让本地模型生成待审核的中文标题映射：

```powershell
python tools\enrich_ollama.py --model YOUR_INSTALLED_MODEL
python tools\generate_markdown.py --clean
python tools\build_graph.py --all
python tools\validate.py
```

该脚本默认只把**短标题**发送到本机 `http://127.0.0.1:11434/api/generate`，不会把整本书正文发送出去。生成结果写入：

```text
config/title_translations.user.json
```

请把模型输出视为草稿并人工复核。

## 使用本地 Ollama 生成更深入的双语内容卡

发行包默认保存的是**完整结构层**：文章、小节、页码、作者、分支、原书交叉引用，以及原创的结构化概述。它不会逐段复制或逐段翻译原书。若你在自己的电脑上持有合法 PDF，并希望为每个来源文章或小节补充更深入的中英文摘要、直觉、主要对象和关键思想，可以使用可选的本地内容增强工具。

先生成仅保留在本机的正文缓存：

```powershell
python tools\extract_book.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --output build\book_catalog.json `
  --level sections `
  --cache-text
```

先做少量试运行，检查将要处理的条目：

```powershell
python tools\enrich_content_ollama.py `
  --model YOUR_INSTALLED_MODEL `
  --scope sections `
  --branch analysis `
  --limit 10 `
  --dry-run
```

确认后生成内容增强文件：

```powershell
python tools\enrich_content_ollama.py `
  --model YOUR_INSTALLED_MODEL `
  --scope sections `
  --branch analysis `
  --limit 10

python tools\generate_markdown.py --clean
python tools\build_graph.py --all
python tools\validate.py
```

输出写入：

```text
config/content_enrichment.user.json
```

数据格式示例见 `config/content_enrichment.example.json`。脚本默认断点续跑；需要重新生成已有条目时加入 `--overwrite`。建议按 `--branch` 或 `--part` 分批处理并人工审核。若对 794 个来源小节全部增强，通常意味着约 794 次本地模型调用，耗时取决于模型和显卡。正文缓存、模型调用和结果文件都留在本机；用户增强文件默认被 `.gitignore` 排除，不会进入发布包。

完成私有增强后，如需制作可分发版本，先运行：

```powershell
python tools\sanitize_catalog.py
```

它会从发行用目录中移除来源正文和缓存路径，但保留标题、层级、页码、哈希和关系统计。

## 新增一个数学概念节点

中文和英文各建立一个文件，必须使用相同的稳定 `id`。最小中文示例：

```yaml
---
id: concept-my-topic
lang: cn
name: 我的数学概念
name_other: My Mathematical Topic
name_cn: 我的数学概念
name_en: My Mathematical Topic
kind: concept
branch: analysis
branch_name: 分析
summary: 用自己的话说明研究对象、核心思想和用途。
summary_cn: 用自己的话说明研究对象、核心思想和用途。
summary_en: Explain the object, main idea, and role in your own words.
questions:
  - 它解决什么问题？
section: custom
book_page: null
pdf_page: null
level: 2
value: 3.2
color: '#fb7185'
keywords: [我的数学概念, My Mathematical Topic]
content_status: user-authored
translation_quality: reviewed
content_path: cn/analysis/concept-my-topic.md
relations:
  - target: concept-fourier-transform
    type: related
    label: 相关
    note: 说明两个数学对象为什么相关。
    directed: false
    weight: 1.0
    hidden: false
    layer: curated
---
```

front matter 后面的普通 Markdown 会在点击节点时完整展开。字段定义见 [docs/MARKDOWN_SCHEMA.md](docs/MARKDOWN_SCHEMA.md)。

## 关系数据

关系保存在起点节点的 `relations` 数组中：

```yaml
- target: concept-wavelets
  type: prerequisite
  label: 先修
  note: 小波分析建立在傅里叶分析的频率分解思想之上。
  directed: true
  weight: 0.95
  hidden: false
  layer: curated
```

主要层级：

- `curated`：人工整理的数学语义关系；
- `source-structure`：文章与小节的层级关系；
- `source-alignment`：来源小节与主概念节点的对齐；
- `book-crossref`：原书明确写出的交叉引用。

`book-crossref` 只说明“原书从这里指向那里”，不能自动解释成先修、推论、推广或逻辑蕴含。

## 目录结构

```text
MathUniverse/
├─ content/
│  ├─ cn/                         中文 Markdown
│  └─ en/                         English Markdown
├─ config/
│  ├─ branches.json               分支名称、颜色和核心问题
│  ├─ relations.json              双语关系标签
│  ├─ extra_articles.json         导论/历史/方法文章配置
│  ├─ title_translations.json     已复核的小节标题译名
│  └─ content_enrichment.example.json  私有内容增强格式示例
├─ data/
│  └─ seedGraph.json              242 个主节点与 711 条人工关系
├─ build/
│  └─ book_catalog.json           来源结构目录；发行版已移除原书正文
├─ public/
│  ├─ content/                    Vite 的公开 Markdown
│  └─ data/                       运行时图 JSON
├─ dist/                          已构建、可直接启动的静态站点
├─ reports/                       提取与验证报告
├─ source/                        你自己的 PDF 放置目录
├─ src/                           3D 前端源码
├─ tools/
│  ├─ extract_book.py             PDF 结构与交叉引用提取
│  ├─ generate_markdown.py        双语 Markdown 生成
│  ├─ build_graph.py              Markdown → 图 JSON
│  ├─ pipeline.py                 一键构建
│  ├─ enrich_ollama.py            可选的本地标题润色
│  ├─ enrich_content_ollama.py    可选的本地双语内容增强
│  ├─ sanitize_catalog.py         发布前移除来源正文
│  └─ validate.py                 一致性验证
├─ start.py                       --cn / --en 启动器
└─ package.json
```

更短的 Windows 操作清单见 [docs/WIN11_QUICKSTART_CN.md](docs/WIN11_QUICKSTART_CN.md)，覆盖统计见 [CORPUS_REPORT.md](CORPUS_REPORT.md)。
