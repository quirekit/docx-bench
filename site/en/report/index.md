# DOCX Compatibility Benchmark Report (2026-12-05, round 1)

> HTML: https://quirekit.github.io/docx-bench/en/report/ · zh-CN: https://quirekit.github.io/docx-bench/report/index.md · en: https://quirekit.github.io/docx-bench/en/report/index.md

The same Word documents were opened in 13 editors to check three things: does the document look right after opening (display), can it be changed in the interface (editing), and is the saved file intact when opened in Word (round trip). The method, scoring and fairness conventions are in [METHODOLOGY.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/METHODOLOGY.zh-CN.md) (Chinese); the edit protocol is in [tools/edit/PROTOCOL.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/tools/edit/PROTOCOL.zh-CN.md) (Chinese). Every screenshot, exported file and verdict is in this round's folder, so the whole process can be repeated.

## 1. Conclusions

- **WPS Office (desktop) is the only product close to Word**: display 94.1, and after local edits it matches Word page by page. WPS Office (web) is second on display at 85.6, but offers noticeably fewer editing entry points than the desktop version (67.1).
- **Among mature engines, LibreOffice edits best and ONLYOFFICE is weaker on round trip**: LibreOffice scores 86.3 on editing, with an entry point for almost every common probe. ONLYOFFICE scores 68.0 on display; it lacks many formats common in Chinese documents, such as underline styles, distributed alignment, emphasis marks, phonetic guides and the document grid, and round trips often drop them as well.
- **The new wave of open-source and AI editors varies widely**: QuireKit Classic, WordCraft, MROffice and GenOffice score 68–84 on display; common formatting mostly works, and the problems concentrate in charts, floating objects, equations and Asian typography. docx-editor scores 76.9 on display, but most of its editing is "Preserved only". Univer, OfficeCLI and JitWord score below 56 on display.
- **Round trip is generally better than display**: most products do not rewrite unchanged parts when saving, so Word reopens the files essentially intact. The exceptions are JitWord, Univer and LibreOffice (round trip 50.5, 73.1 and 78.7).
- **Products that reuse an engine mostly match it**: all 9 sampled edits in Euro-Office matched ONLYOFFICE. Most display and round-trip samples of ElyDoc matched LibreOffice; its editing has fewer entry points because of its own interface.

## 2. Total scores

Total = display : editing : round trip = 5 : 3 : 2. Within each dimension, probes are weighted common 3, ordinary 2, rare 1; Correct / Editable / Preserved earn full credit, Deviation / Partial earn half. Editing compares only the 73 common probes every product was tested on. WPS Office (desktop) is credited full editing by convention (as the reference line of a mature office suite, it was not operated probe by probe). A probe judged "Editable" in the interface counts as "Partial" if the DOCX exported after the edit carries only part of the change or none of it (see section 6).

| Editor | Total | Display | Editing | Round trip | Display (common) | Display (ordinary) | Display (rare) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| WPS Office (desktop) | 96.8 | 94.1 | 100.0 | 98.5 | 94.4 | 93.0 | 100.0 |
| QuireKit Classic | 84.6 | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 |
| WPS Office (web) | 82.5 | 85.6 | 67.1 | 97.7 | 88.2 | 79.1 | 83.3 |
| MROffice | 78.8 | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 |
| LibreOffice | 78.6 | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 |
| WordCraft | 77.6 | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 |
| GenOffice | 76.9 | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 |
| Euro-Office | 75.0* | 66.4 | 80.1* | 88.6 | 68.1 | 62.8 | 50.0 |
| ONLYOFFICE | 74.7 | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 |
| docx-editor | 72.6 | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 |
| OfficeCLI | 68.6 | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 |
| Univer | 53.0 | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 |
| JitWord | 38.9 | 37.1 | 34.2 | 50.5 | 40.3 | 28.4 | 66.7 |

* Euro-Office's editing was only sampled under the engine-lineage rule; all 9 samples matched ONLYOFFICE, so it inherits ONLYOFFICE's editing score.

QuireKit Classic is developed by the authors of this benchmark. It used the same test files and grading rules as every other product, and its failures are equally public (see [classic-backlog.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/classic-backlog.zh-CN.md), Chinese). OfficeCLI has no editing interface; its editing score comes from its command-line `set` operations and is not fully comparable with the interface operations of other products. Display is judged on the editing interface only: the Word reference and every product are page-view screenshots of the interface, WordCraft is its editor canvas's page rendering, and OfficeCLI, which has no editing interface, is its HTML preview. PDF is used only for the separate "PDF export" check, which does not count toward the total. Display was re-judged on this basis on 2026-12-09; the changes are in [rejudge/diff.csv](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/rejudge/diff.csv).

### Raw counts (unweighted)

The editing column shows the interface verdicts, before the export-check downgrade.

| Editor | Display: Correct / Deviation / Wrong / Missing | Editing: Editable / Partial / Preserved only / Damaged / Unavailable | Round trip: Preserved / Partial / Lost / Corrupted |
| --- | --- | --- | --- |
| WPS Office (desktop) | 104 / 14 / 0 / 0 | full credit by convention | 228 / 6 / 0 / 0 |
| WPS Office (web) | 88 / 24 / 5 / 1 | 42 / 17 / 11 / 3 / 1 | 228 / 10 / 0 / 0 |
| QuireKit Classic | 88 / 16 / 6 / 7 | 68 / 29 / 12 / 1 / 7 (117 probes) | 232 / 2 / 0 / 0 |
| LibreOffice | 72 / 30 / 11 / 5 | 61 / 11 / 0 / 0 / 1 | 75 / 33 / 9 / 0 |
| ONLYOFFICE | 68 / 23 / 15 / 12 | 55 / 11 / 1 / 0 / 7 | 169 / 39 / 22 / 0 |
| Euro-Office | 65 / 25 / 16 / 12 | 9 sampled | 97 / 12 / 8 / 0 |
| MROffice | 65 / 32 / 16 / 4 | 50 / 19 / 1 / 4 / 0 | 214 / 0 / 0 / 0 |
| WordCraft | 65 / 36 / 12 / 5 | 50 / 15 / 6 / 1 / 1 | 103 / 14 / 1 / 0 |
| GenOffice | 66 / 28 / 20 / 4 | 44 / 26 / 3 / 1 / 0 | 242 / 0 / 0 / 0 |
| docx-editor | 79 / 16 / 10 / 11 | 33 / 24 / 47 / 2 / 11 (117 probes) | 234 / 0 / 0 / 0 |
| OfficeCLI | 33 / 43 / 32 / 9 | 55 / 15 / 0 / 2 / 2 | 234 / 0 / 0 / 0 |
| Univer | 49 / 23 / 27 / 17 | 17 / 26 / 16 / 1 / 14 | 142 / 52 / 39 / 0 |
| JitWord | 31 / 25 / 23 / 40 | 11 / 29 / 8 / 0 / 26 | 85 / 62 / 79 / 12 |

Display has 121 probes; items "Pending review" are not counted (2–5 per product, mostly because the probe itself still needs work). Round trip counts the as-opened export and the after-edit export once each; desktop apps (LibreOffice, WordCraft, Euro-Office) were only exported as opened.

## 3. Typical differences

In each figure Word is at the top left and the other products follow in total-score order, with each product's display verdict beside its title.

**Diagonal header (C07-05, common)**: WPS, Classic, MROffice, GenOffice, docx-editor and OfficeCLI draw both diagonal lines; LibreOffice, the ONLYOFFICE family, WordCraft, Univer and JitWord draw none.

[![C07-05 diagonal header](https://quirekit.github.io/docx-bench/img/overview/en/C07-05.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C07-05.webp)

**Phonetic guide (C14-01, common)**: ONLYOFFICE, Euro-Office and docx-editor drop the base text together with the guide, so readers see a sentence with missing characters; LibreOffice leaves only scattered letters; Univer and JitWord put the pinyin and the characters on one line.

[![C14-01 phonetic guide](https://quirekit.github.io/docx-bench/img/overview/en/C14-01.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C14-01.webp)

**Underline styles (C01-03, common)**: ONLYOFFICE and Euro-Office draw all six styles as a single line; Univer, docx-editor, OfficeCLI and JitWord draw "words only" as a continuous line; WPS Office (web) draws no "words only" underline on the whole line.

[![C01-03 underline styles](https://quirekit.github.io/docx-bench/img/overview/en/C01-03.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C01-03.webp)

**Linked text boxes (C08-08)**: both WPS versions, Classic, LibreOffice and WordCraft flow the text from the first box into the second; in the other products the second box is empty and the first overflows or is cut off.

[![C08-08 text boxes and linked text boxes](https://quirekit.github.io/docx-bench/img/overview/en/C08-08.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C08-08.webp)

**Combo chart (C09-02)**: GenOffice and WordCraft drop the line series and the secondary axis, leaving only the columns; JitWord does not show the chart at all, and its export has no chart either.

[![C09-02 line and combo charts](https://quirekit.github.io/docx-bench/img/overview/en/C09-02.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C09-02.webp)

**Piecewise function (C13-04)**: Univer, GenOffice, LibreOffice, docx-editor and JitWord show the alignment character `&` as text, so the piecewise function degrades into a line of text.

[![C13-04 matrices and piecewise functions](https://quirekit.github.io/docx-bench/img/overview/en/C13-04.webp)](https://quirekit.github.io/docx-bench/img/overview/en/C13-04.webp)

These are only a few representative examples. Every one of the 121 probes has the same overview figure, plus each editor's full-size page and verdict reason, on the site's [probe pages](https://quirekit.github.io/docx-bench/en/probes/); the figures are drawn by `tools/report/figures.py`.

## 4. Notes on each product

Only facts measured in this round, in total-score order. Each product has one figure of the problems its note names: Word on the left, the product on the right, with the display verdict beside each title. Per-probe notes are in `verdicts/C*.csv` and `edit/<product>.csv`; screenshots of every item are on the product and probe pages of the website.

- **WPS Office (desktop)**: only 8 deviations among common probes, with no wrong or missing items. The deviations concentrate on table border conflicts, pie-chart labels moved outside, deletions not shown inline, and continued long footnotes. [![Typical display problems of WPS Office (desktop): Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-wps.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-wps.webp)
- **QuireKit Classic**: 88.7 on common display probes; round trip preserves almost everything. The problems are the comma-style emphasis mark, unequal-width columns, gradient and pattern fills on shapes, legacy VML shapes, and tracked changes coloured by type instead of by author. On editing, 10 common items, including header/footer page-number settings, gutter and section-break type, are not yet "Editable"; they are in the backlog and being fixed. [![Typical display problems of QuireKit Classic: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-classic.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-classic.webp)
- **WPS Office (web)**: display is close to the desktop version, but a "continuous" section break is treated as next page, and the export lowers the compatibility mode to Word 2010, so after reopening the last line of justified paragraphs and the spacing between Asian and Latin text change. Editing lacks entry points for distributed alignment, phonetic guides and others. [![Typical display problems of WPS Office (web): Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-kdocs.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-kdocs.webp)
- **LibreOffice**: the most complete set of editing entry points (61 of 73 common probes editable). On display, captions and cross-references show "Error: Reference source not found", footnotes do not restart numbering per page, and Asian typography (punctuation compression, line-breaking rule switches) has no effect; round trip has 9 Lost and 33 Partial items. [![Typical display problems of LibreOffice: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-libreoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-libreoffice.webp)
- **MROffice**: every judged round-trip item is preserved (unchanged parts stay byte for byte); the review file failed to export and the edited exports of the Chinese typography and document settings files lack the edit, so those items are pending review. On display, picture bullets, linked text boxes, SECTIONPAGES and endnote position are wrong; in editing, saving failed after changing header/footer "different first page", the page-number format and inserting page numbers, judged Damaged. [![Typical display problems of MROffice: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-mroffice.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-mroffice.webp)
- **WordCraft**: many deviations, few errors on display; the main errors are decimal tab stops, punctuation compression, picture bullets, combo charts, and a text watermark spreading across the whole document. [![Typical display problems of WordCraft: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-wordcraft.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-wordcraft.webp)
- **GenOffice**: round trip preserves everything. On display, equations (skewed fractions, piecewise functions), combo charts, preset shape fills and linked text boxes are wrong; pagination often leaves a paragraph's first character "第" on the previous page. [![Typical display problems of GenOffice: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-genoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-genoffice.webp)
- **ONLYOFFICE / Euro-Office**: the two display almost identically. Underline styles, distributed alignment, emphasis marks, phonetic guides, document grid, odd/even-page section breaks and picture bullets are the main gaps among common probes, and round trips mostly drop these settings too. [![Typical display problems of ONLYOFFICE / Euro-Office: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-onlyoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-onlyoffice.webp)
- **docx-editor**: 81.4 on common display probes, near the top; but 47 of 117 probes can only be preserved with no way to change them, for an editing score of 47.3. Phonetic guides are not shown, and linear fractions in equations lose the slash. [![Typical display problems of docx-editor: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-docx-editor.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-docx-editor.webp)
- **OfficeCLI**: no editing interface; display comes from its HTML preview, with many errors in sections, page numbers, footnotes, columns and chart labels (display 47.0). Command-line edits and export are stable, and round trip preserves everything. [![Typical display problems of OfficeCLI: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-officecli.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-officecli.webp)
- **Univer**: many problems with charts, equations, bullets and the document grid (one character per line, one page expanding to about 24); round trip loses 39 items. [![Typical display problems of Univer: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-univer.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-univer.webp)
- **JitWord**: the Word view is one continuous unpaginated sheet, and pages, sections, headers and footers, charts and footnotes are not shown; export regenerates the file, losing every chart and footnote, and equation documents cannot be opened in Word because `&` is not escaped. [![Typical display problems of JitWord: Word on the left, the product on the right](https://quirekit.github.io/docx-bench/img/overview/en/evidence-jitword.webp)](https://quirekit.github.io/docx-bench/img/overview/en/evidence-jitword.webp)

## 5. Engine lineage

Products that reuse a mature engine are only sampled, and the conclusion is stated as "matches / does not match engine X". Sample details are in `kernel-check/`.

| Product | Engine | Display | Editing | Round trip |
| --- | --- | --- | --- | --- |
| Euro-Office 9.3.8 | ONLYOFFICE fork (interface and behaviour same as ONLYOFFICE Desktop Editors) | Fully tested, 66.4, close to ONLYOFFICE's 68.0 with the same common gaps | 9 sampled, all match ONLYOFFICE | Fully tested, 88.6 |
| ElyDoc (ElyOffice 0.1.18) | LibreOfficeKit 26.2.6.3 (vendor build, called through `ely-lok-worker`), own Rust/GPUI interface | 10 sampled, 8 match LibreOffice 26.8 | 8 sampled, 4 match | 5 sampled, 4 match |

How ElyDoc differs from LibreOffice:

- **Display**: the comma-style emphasis mark is not shown (LibreOffice shows it); in the equation e^(−t/τ) the minus sign stays outside the fraction, closer to Word than LibreOffice, but equation variables are upright. This may come from the engine version (26.2 vs 26.8) or the font environment.
- **Editing**: ElyDoc replaces LibreOffice's dialogs with its own format panel, which has fewer entry points. Underline has no style or colour, alignment has no distributed option, tracked changes filtered by author cannot all be accepted at once, and there is no phonetic guide entry: these 4 items are below LibreOffice. Splitting and merging table cells, footnotes, diagonal headers and updating the table of contents match LibreOffice.
- **Round trip**: saved files behave in Word essentially like LibreOffice exports; the difference is that spacing around equation operators is compressed.

## 6. Export check of edits

After editing, every product exported `edit/export-ops.docx`, and these exports were checked in two ways.

**Can Word open them?** Of 178 exports, Word opened 176; Classic's C11 footnotes and endnotes and OfficeCLI's C08 pictures and drawings failed to open twice in a row.

**Did the change stay in the export?** `tools/edit/check` has 73 assertions, one per probe, comparing each export's XML with the original to decide whether the target state of the edit appears in the export. Results are in `edit-check/<product>.csv`.

| Editor | Preserved | Partial | Not reflected | Undecidable |
| --- | --- | --- | --- | --- |
| OfficeCLI | 65 | 3 | 3 | 2 |
| LibreOffice | 58 | 14 | 0 | 1 |
| ONLYOFFICE | 57 | 7 | 7 | 2 |
| WordCraft | 57 | 8 | 6 | 2 |
| GenOffice | 55 | 12 | 5 | 1 |
| MROffice | 54 | 10 | 1 | 8 |
| Classic | 48 | 19 | 4 | 2 |
| WPS Office (web) | 46 | 14 | 10 | 3 |
| docx-editor | 28 | 16 | 26 | 3 |
| JitWord | 20 | 17 | 34 | 2 |
| Univer | 20 | 23 | 29 | 1 |

Most "Not reflected" items are probes already judged Unavailable in the interface. The cases that matter are below: **the change was made in the interface but is missing from the export, or only partly there**.

**Changed in the interface, completely missing from the export:** - docx-editor: C02-01, distributed alignment exported as justified. - GenOffice: C08-12, the shape's new fill colour. - JitWord: C01-03 underline, C02-02 hanging indent, C05-02 margins and gutter, C13-04 equation. The equation disappears from the export entirely; charts, phonetic guides, footnotes and endnotes are lost as whole blocks in the same way. - Univer: C04-06 bullets, C08-02 picture wrapping, C09-02 line colour and markers, C10-04 hyperlink target.

**Judged "Editable" in the interface, only partly in the export:** - Classic: - C01-05 raise by 3 pt. - C01-06 condensed character spacing. - C02-02 the hanging indent landed on the adjacent paragraph. - C07-10 the row-level centring remains and may override the table's right alignment. - LibreOffice: - C02-03 "at least" line spacing. - C02-07 page break before is lost. - C04-04 restart numbering applied only to the first item. - C06-01 change to the first-page header. - C08-01 picture size. - WPS Office (web): C02-07 keep with next. - GenOffice: C01-01 Chinese font, C10-02 caption number. - docx-editor, MROffice: C12-01 after accepting some tracked changes, the remaining revision marks also disappear; both have an empty C15-01 check box. - OfficeCLI: C11-02 a long footnote lost about half its text. - WordCraft: C05-09 a text watermark is laid over the picture-watermark page; C11-03 endnote position changed to end of document. - Univer: C06-03 the change made while unlinking stays in the even-page header; C07-02 every table row became a header row.

**What the program cannot decide:** - C06-03 after a successful operation is identical to the original file, so the XML cannot tell whether it was done. - Position, wrapping and visual effects are compared only by XML offsets, which do not represent the layout. - Where comparison is impossible, such as check boxes or phonetic guides written as EQ fields, the interface verdict stands.

This check is counted in the editing score: a probe judged "Editable" in the interface whose export is "Partial" or "Not reflected" counts as "Partial".

## 7. Not covered and pending review

- **Yozo Office**: no macOS desktop version, not tested this round.
- **SuperDoc**: its engine licence does not permit benchmarking, so it is not in this report.
- **Composite documents** (official documents GW01–GW08, theses and reports PA01–PA13): screenshots and exports were collected for every product; per-item verdicts are left for the next round.
- **Pending review**: the probes C08-09 SmartArt, C12-05 comment cards, C13-06 legacy equation objects, C15-04 embedded Excel and C15-05 embedded fonts are not finished yet and are not scored for any product.
- **Exports Word cannot open**: the edit export of composite document PA10 from ONLYOFFICE (web), the as-opened export of C01 from WPS Office (web), and the as-opened export of composite document GW01 from WPS Office (web) raise errors in Word and need the repair prompt handled manually before checking.
- **Tester identity**: author and commenter names in exported files were all replaced with "测评者" ("tester").

## 8. Environment

macOS 26.5.2; reference Microsoft Word for Mac 16.115.2. Product versions are in [products/README.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/products/README.zh-CN.md) (Chinese) and [environment.json](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/environment.json). A different page count or page breaks moving are recorded, not judged as defects. Glyph substitution caused by missing fonts is noted separately and not counted as a layout error.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
