# 13 editors open the same Word documents. Which ones display, edit and save them intact?

> HTML: https://quirekit.github.io/docx-bench/en/ · zh-CN: https://quirekit.github.io/docx-bench/index.md · en: https://quirekit.github.io/docx-bench/en/index.md

Round 1 · tested 2026-12-05 to 2026-12-06

The same 121 Word feature probes, opened in 13 document editors including WPS, LibreOffice, ONLYOFFICE and QuireKit Classic, and judged against Microsoft Word for display after opening, editing in the UI, and whether the saved file is intact in Word. Every verdict comes with screenshots and a reason.

Results reflect only the versions tested at that time. Later updates to any product are not covered; future rounds will re-test. Probe coverage is limited: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.

- **121** feature probes
- **13** editors
- **73 / 44 / 4** common / ordinary / rare
- **5 : 3 : 2** display : editing : round trip

## Total scores

Each dimension is scored out of 100. Probes are weighted common 3, ordinary 2, rare 1; Correct, Editable and Preserved earn full credit, Deviation and Partial earn half. Editing compares only the 73 common probes every product was tested on. Click a product to see every deduction and its reason. Scoring rules are on the [method page](https://quirekit.github.io/docx-bench/en/method/index.md).

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) | **96.8** | 94.1 | 100.0 | 98.5 | 94.4 | 93.0 | 100.0 | 12.1.29182 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.6** | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 | main 0402ffd43f |
| 3 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) | **82.5** | 85.6 | 67.1 | 97.7 | 88.2 | 79.1 | 83.3 | 2026-12 |
| 4 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |
| 5 | [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) | **78.6** | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 | 26.8.3 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **77.6** | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 | 0.20.1 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) | **75.0*** | 66.4 | 80.1* | 88.6 | 68.1 | 62.8 | 50.0 | 9.3.8 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) | **74.7** | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 | Docs Community / Desktop 10.0.0 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) | **68.6** | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 | 1.0.163 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) | **53.0** | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 | 1.6.3 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) | **38.9** | 37.1 | 34.2 | 50.5 | 40.3 | 28.4 | 66.7 | 4.4 |

* Euro-Office is an ONLYOFFICE fork; its editing was sampled on 9 probes, all matching ONLYOFFICE, so it inherits ONLYOFFICE's editing score. WPS Office (desktop) is the reference line of a mature office suite and is credited full editing by convention, without per-probe operation. OfficeCLI has no editing UI; its edits were made on the command line.

## Key findings

- **WPS Office (desktop) is the only product close to Word**: display 94.1, and after local edits it matches Word page by page. WPS Office (web) is second on display at 85.6, but offers noticeably fewer editing entry points than the desktop version (67.1).
- **Among mature engines, LibreOffice edits best and ONLYOFFICE is weaker on round trip**: LibreOffice scores 86.3 on editing, with an entry point for almost every common probe. ONLYOFFICE scores 68.0 on display; it lacks many formats common in Chinese documents, such as underline styles, distributed alignment, emphasis marks, phonetic guides and the document grid, and round trips often drop them as well.
- **The new wave of open-source and AI editors varies widely**: QuireKit Classic, WordCraft, MROffice and GenOffice score 68–84 on display; common formatting mostly works, and the problems concentrate in charts, floating objects, equations and Asian typography. docx-editor scores 76.9 on display, but most of its editing is "Preserved only". Univer, OfficeCLI and JitWord score below 56 on display.
- **Round trip is generally better than display**: most products do not rewrite unchanged parts when saving, so Word reopens the files essentially intact. The exceptions are JitWord, Univer and LibreOffice (round trip 50.5, 73.1 and 78.7).
- **Products that reuse an engine mostly match it**: all 9 sampled edits in Euro-Office matched ONLYOFFICE. Most display and round-trip samples of ElyDoc matched LibreOffice; its editing has fewer entry points because of its own interface.

## How to read this benchmark

- [**All probes**](https://quirekit.github.io/docx-bench/en/probes/index.md): Verdict matrix of 121 probes × 13 editors. Click any cell for screenshots and reasons.
- [**Head-to-head**](https://quirekit.github.io/docx-bench/en/compare/index.md): Pick any two editors and see probe by probe who got what right.
- [**Method and scoring**](https://quirekit.github.io/docx-bench/en/method/index.md): Which probes are common, ordinary and rare, the grading rules and the formula.
- [**Why we built this**](https://quirekit.github.io/docx-bench/en/why/index.md): QuireKit builds Classic, one of the tested editors. Why we measure it in public.
- [**Fairness**](https://quirekit.github.io/docx-bench/en/fairness/index.md): How we keep the results objective, and the blind-review results.
- [**Full report**](https://quirekit.github.io/docx-bench/en/report/index.md): Conclusions, typical differences, notes per product and engine lineage.
- [**Data**](https://quirekit.github.io/docx-bench/en/data/index.md): Every verdict as CSV / JSON, the test files and all scripts, to recompute yourself.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
