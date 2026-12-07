# WPS Office (desktop): DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/wps/ · zh-CN: https://quirekit.github.io/docx-bench/products/wps/index.md · en: https://quirekit.github.io/docx-bench/en/products/wps/index.md

Benchmark · ranked #1 by total score

- **Version tested**: 12.1.29182 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: macOS desktop app
- **DOCX read/write**: Native
- **Project**: [https://www.wps.cn/](https://www.wps.cn/)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |

only 13 deviations among common probes, with no wrong or missing items. The deviations concentrate on equation math-font fallback, pie-chart labels moved outside, and deletions not shown inline.

Results reflect only the version tested. Later updates to WPS Office (desktop) are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (20 below full marks, 97 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#wps) | Common | Deviation | pct25 pattern shading is drawn as blue dots, while Word shows a solid light blue; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#wps) | Common | Deviation | All alignments take effect; distributed alignment breaks English into letters on the last line to stretch it (line spacing is normal in the interface; the enlarged line spacing appears only in the PDF export). Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph. |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#wps) | Common | Deviation | Alignment is correct; dash leaders are drawn on the baseline and middle-dot leaders are drawn as periods. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph. |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#wps) | Common | Deviation | Heading numbering takes effect, but there is an extra gap between "第" and the digit in "第 1 章"; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#wps) | Common | Deviation | The A2/A3 border conflict is shown as a thin blue line (Word shows a red double line), and the green 3 pt border is too thin; shading is correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#wps) | Common | Deviation | Pie labels for 乙, 丙 and 丁 move outside the slices with leader lines; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#wps) | Common | Deviation | Continuation across pages takes effect, but the footnote area on the continuation page still has a short separator and the “(continued on next page)” notice is missing; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#wps) | Common | Deviation | Judged in the interface (all markup): inserted rows display inline, and deletions are not inline and are only listed in the right comment box; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#wps) | Common | Deviation | The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#wps) | Common | Deviation | The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#wps) | Common | Deviation | The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#wps) | Common | Deviation | The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#wps) | Common | Deviation | The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#wps) | Ordinary | Deviation | Gradient and wave are correct, the arch text is clearly smaller with less curvature; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#wps) | Ordinary | Deviation | Maximum of the vertical axis is 10 (Word: 12), and the points and trendline are correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#wps) | Ordinary | Deviation | Continuation takes effect, but the continuation separator does not follow the text-area width, and the continuation page body is empty; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#wps) | Ordinary | Deviation | Judged in the interface: a move is shown as a plain insertion, the deletion at the original position is only listed in the comment box, and there is no move mark; after the round trip the author color order of the move changes |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#wps) | Ordinary | Deviation | Judged in the interface: inserted rows are marked correctly, and deleted rows are not shown in the table and are only listed in the comment box; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#wps) | Ordinary | Deviation | Vertical text takes effect and the column spacing in the interface is normal (the large column spacing appears only in the PDF); colons and some other punctuation are not switched to vertical glyphs; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md#wps) | Rare | Deviation | In the interface, Devanagari and Thai glyph combinations are correct (letter-by-letter scattering appears only in the PDF), and the long Thai sentence wraps in the middle of the word "ภาษา"; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph |

### Screenshots of display deductions

*C01-07 Highlight and character shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)

*C02-05 Tab stops · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C11/p04.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C11/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C11/p06.webp)

*C12-01 Insertion and deletion tracked changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C13/p01.webp)

*C13-02 Display equations and equation numbers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C13/p03.webp)

*C13-04 Matrix and piecewise function · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)

*C08-10 WordArt · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C08/p12.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C09/p04.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C11/p09.webp)

*C12-03 Moved tracked change · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)

*C12-04 Table row insert and delete tracked changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C12/p04.webp)

*C14-06 Vertical text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)

*C16-03 Complex scripts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)

## Editing deductions (0 below full marks, 0 full marks)

No deductions.

## Round trip deductions (3 below full marks, 114 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#wps) | Common | Partial | In the interface, the Symbol dot, Wingdings arrow/square/check mark and picture bullets are all correct (the missing ones appear only in the PDF); after the round trip the picture bullet is clearly enlarged in Word |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#wps) | Common | Partial | Judged in the interface: comments, replies and resolved (grayed out) are all shown in the comments sidebar; after the round trip comments lose the author abbreviation ([甲1] becomes [1]) |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#wps) | Common | Partial | Judged in the interface: tracked changes and comments are colored by author, and comment replies are shown as a thread; after the round trip some comments lose the author abbreviation |

### Screenshots of round trip deductions

*C04-06 Bullets · Round trip Partial · Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

*C12-05 Comments, replies and resolved · Round trip Partial · Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors · Round trip Partial · Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

## Compare with another editor

[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-kdocs/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/wps-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/wps-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wps-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/wps-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/wps-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/wps-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/wps-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/wps-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/wps-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/wps-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
