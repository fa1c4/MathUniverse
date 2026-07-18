# Changelog

All notable changes to MathUniverse are recorded here. The project uses semantic versions for the application, while the Markdown schema and mathematical corpus have independent version identifiers in `VERSION`.

## [0.5.0] - 2026-07-18

### Added

- Deterministic extraction of definition statements, theorem/theory statements, mathematical concept markers, display/inline formula candidates, and expanded source references from the supplied PDF text layer and page geometry.
- A deep mathematical catalogue at `build/math_content_catalog.json` with source-page coordinates and confidence metadata.
- Full deep-theory sections in all 986 article/numbered-section cards in both languages.
- 2,273 printed-index cards per language and the `source-index` / `indexed_at` graph layer.
- Native MathML rendering in the node-detail panel for Markdown-LaTeX formulae.
- Parallel formula re-extraction and abbreviated printed-page-range repair tools.
- `VERSION`, this changelog, exact changed-file reports, and a reproducible v0.5 pipeline.

### Changed

- Graph size increased from 1,036 to 3,309 nodes per language and from 4,251 to 10,893 relations per language.
- The Markdown schema now exposes mathematical-content counts, transcription confidence, source evidence, and index-term nodes.
- `start.py` now publishes application/schema/corpus versions through `runtime-config.json`.
- `package.json` now includes KaTeX as a parser while the production renderer emits native MathML and does not require bundled KaTeX font assets.

### Verification boundary

- Formula transcription is automatic and deliberately broad. Each expression carries `high`, `medium`, or `low` confidence and must be compared with the cited PDF page before formal reuse.
- Chinese cards provide Chinese structure, terminology where mapped, and the original English mathematical statement. They are not claimed to be expert-reviewed sentence-by-sentence translations of every extracted statement.

## [0.4.0] - Initial public development release

This was the first packaged development release delivered to the project owner. The number reflected four internal milestones; versions 0.1.0 through 0.3.0 were not separately published.

### Added

- Bilingual Markdown-driven graph data.
- 3D node/link interaction and source-section layers.
- PDF hierarchy extraction, Windows launch scripts, and validation tooling.
- `start.py --cn` and `start.py --en`.
