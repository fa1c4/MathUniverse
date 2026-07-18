# Source PDF location

Place your legally obtained copy here:

```text
The-Princeton-Companion-to-Mathematics.pdf
```

Then run from the project root:

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf
```

For a full front-end rebuild as well:

```powershell
python tools\pipeline.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --build-site --install-js
```

The PDF is intentionally excluded from the MathUniverse release.
