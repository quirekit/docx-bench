# Data and reproduction

> HTML: https://quirekit.github.io/docx-bench/en/data/ · zh-CN: https://quirekit.github.io/docx-bench/data/index.md · en: https://quirekit.github.io/docx-bench/en/data/index.md

Every verdict, score and test file is public, so you can recompute with your own weights or re-test with the same files.

- [all.csv](https://quirekit.github.io/docx-bench/data/2026-12-05/all.csv) / [all.json](https://quirekit.github.io/docx-bench/data/2026-12-05/all.json): one row per probe × editor with the display, editing, round-trip and export-check grades and notes (notes in Chinese).
- [scores.json](https://quirekit.github.io/docx-bench/data/2026-12-05/scores.json): totals and scores by dimension and tier.
- [catalog.yaml](https://quirekit.github.io/docx-bench/data/2026-12-05/catalog.yaml): the probe list with weights, display checks and edit operations.
- Raw sheets: `verdicts/` (display and round trip), `edit/` (editing), `edit-check/` (export check), `kernel-check/` (engine sampling), in the [repository](https://github.com/quirekit/docx-bench/tree/main/results/2026-12-05).
- Test files: [documents/probes/docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx), 17 category documents, one probe per page, all saved by Word.
- Scripts: [tools/](https://github.com/quirekit/docx-bench/tree/main/tools), covering rendering, edit operations, export-check assertions, scoring and this site.
- English translations of the notes: [i18n/en](https://github.com/quirekit/docx-bench/tree/main/i18n/en).

License: text and data under CC BY 4.0; please cite “QuireKit DOCX Compatibility Benchmark 2026-12” with a link. Code under MIT.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
