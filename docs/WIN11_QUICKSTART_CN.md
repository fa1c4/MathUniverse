# Windows 11 快速开始

## A. 直接打开已构建项目

```powershell
cd MathUniverse
python start.py --cn
```

英文版：

```powershell
python start.py --en
```

停止服务：在 PowerShell 中按 `Ctrl+C`。

## B. 从自己的 PDF 重建双语 Markdown 和图数据

```powershell
cd MathUniverse
py -3.10 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

若激活脚本被拦截：

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

把 PDF 放到：

```text
source/The-Princeton-Companion-to-Mathematics.pdf
```

运行：

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

完成后：

```powershell
python start.py --cn
python start.py --en
```

## C. 修改前端源码后重建

安装与 `package.json` 兼容的 Node.js，然后：

```powershell
npm install
npm run build
python tools\validate.py
```

或一条命令：

```powershell
python tools\pipeline.py --skip-extract --build-site --install-js
```

## D. 只修改 Markdown

```powershell
python tools\build_graph.py --all
python tools\validate.py
python start.py --cn
```

## E. 可选：在本机生成更深入的双语内容

发行版已经可以直接使用。下面步骤只适用于你希望用自己的合法 PDF 和本地 Ollama 模型补充更深入的摘要、直觉、主要对象和关键思想时。

先生成私有正文缓存：

```powershell
python tools\extract_book.py `
  --pdf source\The-Princeton-Companion-to-Mathematics.pdf `
  --output build\book_catalog.json `
  --level sections `
  --cache-text
```

先检查 10 个分析分支条目：

```powershell
python tools\enrich_content_ollama.py `
  --model YOUR_INSTALLED_MODEL `
  --scope sections `
  --branch analysis `
  --limit 10 `
  --dry-run
```

正式生成并重建：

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

结果保存在 `config/content_enrichment.user.json`。脚本支持断点续跑；加入 `--overwrite` 可重做已有条目。建议分支逐批运行并人工复核。准备公开分享项目前，请先执行 `python tools\sanitize_catalog.py`，并且不要分发原 PDF、私有正文缓存或 `*.user.json`。

## F. 常见问题

### `python` 找不到

尝试：

```powershell
py --version
py -3.10 start.py --cn
```

### 端口被占用

```powershell
python start.py --cn --port 8765
```

### 页面打开但节点很多

794 个来源小节和 2,682 条原书引用默认关闭。用左侧“节点层级”和“关系层级”逐步开启，不建议一开始全部显示。

### 只看到黑屏

确认浏览器启用了 WebGL，并尝试更新显卡驱动或使用当前版 Edge/Chrome。还可以先关闭自动旋转、隐藏来源小节和原书引用层。

### 数据修改后页面仍旧

先运行：

```powershell
python tools\build_graph.py --all
```

随后在浏览器中执行强制刷新：`Ctrl+F5`。
