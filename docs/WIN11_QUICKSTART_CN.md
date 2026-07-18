# MathUniverse v0.5.0：Windows 11 快速开始

## A. 直接运行发行版

```powershell
cd MathUniverse
python start.py --cn
```

English：

```powershell
python start.py --en
```

停止服务：在 PowerShell 中按 `Ctrl+C`。

其他参数：

```powershell
python start.py --cn --port 8765
python start.py --en --port 0
python start.py --cn --no-browser
```

发行版已包含 `dist/`，直接运行不需要安装 Node.js 或 Python 第三方包。

## B. 从自己的 PDF 完整重建

```powershell
cd MathUniverse
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

若 PowerShell 拦截激活脚本：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

将合法取得的 PDF 放到：

```text
source/The-Princeton-Companion-to-Mathematics.pdf
```

执行完整深度语料管线：

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

该流程会重建：

- 192 篇文章与 794 个编号小节；
- 定义、理论陈述和 9,000+ 公式候选；
- 展开引用和 2,273 个印刷索引条目；
- 中英文 Markdown；
- `public/data` 与 `dist/data` 图 JSON；
- 验证报告。

公式并行参数：

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --formula-workers 8 `
  --formula-chunk-pages 80
```

只重建旧版结构层、不提取深度数学内容：

```powershell
python tools\pipeline.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --no-deep-math
```

## C. 修改前端源码后重建

安装 `package.json` 所要求的 Node.js，然后：

```powershell
npm install
npm run build
python tools\validate.py
```

或：

```powershell
python tools\pipeline.py --skip-extract --build-site --install-js
```

## D. 只修改 Markdown

```powershell
python tools\build_graph.py --all
python tools\validate.py
python start.py --cn
```

若执行了：

```powershell
python tools\generate_markdown.py --clean
```

必须紧接着执行：

```powershell
python tools\enrich_math_markdown.py
python tools\build_graph.py --all
```

否则结构重建会暂时移除自动生成的深度理论区和印刷索引卡。

## E. 人工复核公式

知识卡中的每个公式均显示：

- Markdown-LaTeX；
- PDF 页码；
- 原始 Unicode 转写；
- 英文上下文；
- `high` / `medium` / `low` 置信度。

正式使用前，至少核对全部 `medium` 和 `low` 项。可在 3D 节点详情中直接查看，也可搜索：

```powershell
Select-String -Path content\en\**\*.md -Pattern '`low`'
Select-String -Path content\en\**\*.md -Pattern '`medium`'
```

## F. 常见问题

### `python` 找不到

```powershell
py --version
py -3.10 start.py --cn
```

### 端口被占用

```powershell
python start.py --cn --port 8765
```

### 页面节点过多

默认只打开主知识层。需要时再开启“原书编号章节”“原书印刷索引”和“原书交叉引用”。完整图有 3,309 个节点、10,893 条关系。

### 数学公式未显示

使用当前版 Edge 或 Chrome。v0.5 使用原生 MathML；旧浏览器可能只显示回退文本。

### 数据更新后仍显示旧内容

```powershell
python tools\build_graph.py --all
```

随后在浏览器按 `Ctrl+F5`。

### 不要打包哪些目录

```text
source/The-Princeton-Companion-to-Mathematics.pdf
work/
node_modules/
.venv/
config/*.user.json
```
