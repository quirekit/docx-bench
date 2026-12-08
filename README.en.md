# DOCX Compatibility Benchmark (docx-bench): Word compatibility of 13 document editors · 2026-12

**Report site: [https://quirekit.github.io/docx-bench/en/](https://quirekit.github.io/docx-bench/en/)**　|　[All probes](https://quirekit.github.io/docx-bench/en/probes/) · [Head-to-head](https://quirekit.github.io/docx-bench/en/compare/) · [Method](https://quirekit.github.io/docx-bench/en/method/) · [Why we built this](https://quirekit.github.io/docx-bench/en/why/) · [Fairness](https://quirekit.github.io/docx-bench/en/fairness/) · [Data](https://quirekit.github.io/docx-bench/en/data/)

**中文：[README.md](README.md) · [https://quirekit.github.io/docx-bench/](https://quirekit.github.io/docx-bench/)**

The same 121 Word feature probes, opened in 13 document editors including WPS, LibreOffice, ONLYOFFICE and QuireKit Classic, and judged against Microsoft Word for display after opening, editing in the UI, and whether the saved file is intact in Word. Every verdict comes with screenshots and a reason.

> **Point in time**: tested 2026-12-05 to 2026-12-06. Every product keeps changing; results reflect the versions below only, not later ones.
>
> **Limited probe coverage**: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.

## Total scores

Out of 100. Total = display × 0.5 + editing × 0.3 + round trip × 0.2; probes weighted common 3, ordinary 2, rare 1. Click an editor to see every deduction, its reason and screenshots.

| # | Editor | Version tested | Total | Display | Editing | Round trip |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/) | 12.1.29182 | **96.8** | 94.1 | 100.0 | 98.5 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/) | main 0402ffd43f | **84.6** | 83.8 | 76.0 | 99.7 |
| 3 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/) | 2026-12 | **82.5** | 85.6 | 67.1 | 97.7 |
| 4 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/) | 0.1.10 | **78.8** | 70.4 | 78.8 | 100.0 |
| 5 | [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/) | 26.8.3 | **78.6** | 73.9 | 86.3 | 78.7 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/) | 0.20.1 | **77.6** | 71.3 | 77.4 | 93.8 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/) | 0.14.96 | **76.9** | 68.7 | 75.3 | 100.0 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/) | 9.3.8 | **75.0*** | 66.4 | 80.1* | 88.6 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/) | Docs 社区版 / Desktop 10.0.0 | **74.7** | 68.0 | 80.1 | 83.1 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/) | 2.43.0 | **72.6** | 76.9 | 47.3 | 100.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/) | 1.0.163 | **68.6** | 47.0 | 83.6 | 100.0 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/) | 1.6.3 | **53.0** | 53.7 | 38.4 | 73.1 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/) | 4.4 | **38.9** | 37.1 | 34.2 | 50.5 |

\* Euro-Office is an ONLYOFFICE fork; its editing sample of 9 probes all matched ONLYOFFICE, so it inherits ONLYOFFICE's editing score. WPS Office (desktop) is the reference line of a mature office suite and is credited full editing by convention. OfficeCLI has no editing UI; its edits were made on the command line. Reference: Microsoft Word for Mac 16.115.2.

## Key findings

- **WPS Office (desktop) is the only product close to Word**: display 94.1, and after local edits it matches Word page by page. WPS Office (web) is second on display at 85.6, but offers noticeably fewer editing entry points than the desktop version (67.1).
- **Among mature engines, LibreOffice edits best and ONLYOFFICE is weaker on round trip**: LibreOffice scores 86.3 on editing, with an entry point for almost every common probe. ONLYOFFICE scores 68.0 on display; it lacks many formats common in Chinese documents, such as underline styles, distributed alignment, emphasis marks, phonetic guides and the document grid, and round trips often drop them as well.
- **The new wave of open-source and AI editors varies widely**: QuireKit Classic, WordCraft, MROffice and GenOffice score 68–84 on display; common formatting mostly works, and the problems concentrate in charts, floating objects, equations and Asian typography. docx-editor scores 76.9 on display, but most of its editing is "Preserved only". Univer, OfficeCLI and JitWord score below 56 on display.
- **Round trip is generally better than display**: most products do not rewrite unchanged parts when saving, so Word reopens the files essentially intact. The exceptions are JitWord, Univer and LibreOffice (round trip 50.5, 73.1 and 78.7).
- **Products that reuse an engine mostly match it**: all 9 sampled edits in Euro-Office matched ONLYOFFICE. Most display and round-trip samples of ElyDoc matched LibreOffice; its editing has fewer entry points because of its own interface.

## What was tested

- **121 feature probes** in 17 categories, each on its own page of a test document saved by Word.
- **Three tiers by how common the feature is**: 73 common (weight 3), 44 ordinary (weight 2), 4 rare (weight 1). See [which probes are in each tier](https://quirekit.github.io/docx-bench/en/method/#tiers).
- **Three dimensions**:
  - Display: does it look the same as in Word after opening.
  - Editing: can the probe's edit be done in the UI, and does the exported DOCX really contain the change.
  - Round trip: is the saved file intact when reopened in Word, checked both as opened and after editing.
- A different page count, page breaks moving and glyph substitution from missing fonts are recorded but not penalised.

## Why we built this

QuireKit builds document editors (QuireKit Classic, one of the tested products, is ours), so we need an objective yardstick for how far we and our peers are from Word. We publish the whole yardstick: test files, grading rules, the screenshots and reason behind every cell, and every script. Anyone can re-test, or use it to measure their own product.

New editors are hard to trust: nobody can predict whether a client's Word file will open correctly or still work after it is edited and saved. Rather than claim compatibility, we measured it in public. About Classic:

- **Not a wrapper**: the first line of its DOCX conversion was written in March 2026; it has its own document syntax tree (LitAST) and two-way editor ⇄ DOCX conversion, so the whole pipeline is our own code.
- **Open-source foundation**: the pagination and layout engine, canvas rendering and IME composition are open source under MIT at [quirekit/quirekit](https://github.com/quirekit/quirekit), and Classic is built on that framework.
- **Goals**: AI-native; opening, editing, displaying, converting and downloading all happen in the browser, and files never need to leave it.
- **Regression corpus**: 3,923 real DOCX files; in the 2026-11-19 baseline, 3,841 completed the full import, export and reopen cycle. The shortcomings found here are being fixed, ticked one by one on the [Classic progress checklist](https://quirekit.github.io/docx-bench/en/classic-progress/), and re-tested in the next round.

Because the tester also builds a tested product:

- Microsoft Word is the reference; every product opens the same files and follows the same edit protocol.
- Every verdict has screenshots and a reason; all data, test files and scripts are open, so anyone can re-test.
- Display verdicts were blind-reviewed: product names replaced by letters and re-judged by two independent judges. No bias in Classic's favour was found; the original verdicts were stricter on most competitors, and the ranking did not change.
- Classic's deductions are public like every other product's.

More: [why we built this](https://quirekit.github.io/docx-bench/en/why/) and [fairness](https://quirekit.github.io/docx-bench/en/fairness/). If a verdict looks wrong, open an [issue](https://github.com/quirekit/docx-bench/issues) with a screenshot or version details.

## Repository

```
documents/probes/    17 probe documents (docx) and catalog.yaml
documents/reference/ reference PDFs exported by Word
results/2026-12-05/   verdict sheets: verdicts/, edit/, edit-check/, kernel-check/, report and blind-review records (Chinese)
i18n/en/             English translations of the notes, method and report
tools/               rendering, edit operations, Word checks, export assertions, scoring and site generation
site/                the generated report site (GitHub Pages)
```

```bash
python3 tools/report/score.py results/2026-12-05            # recompute scores
python3 -m tools.edit.check.run results/2026-12-05          # re-run the export check of edits
python3 -m tools.site.build results/2026-12-05              # rebuild the site and both READMEs
```

## Citation and licence

Please cite “QuireKit DOCX Compatibility Benchmark 2026-12” with a link to https://quirekit.github.io/docx-bench/en/.
Scripts under MIT; test documents, verdict data and report text under CC BY 4.0.
