# C09-04 Scatter chart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C09-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md

C09 Charts · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the scatter chart axis range
- **Test file**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C09-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Partial | Partial |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Maximum of the vertical axis is 10 (Word: 12), and the points and trendline are correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C09/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The scatter draws only dots, the trendline has no markers, and the vertical axis maximum is 12, matching Word

**Editing** (UI verdict: Preserved only): In the scatter chart, "Edit chart data" can change the coordinate data and title, but there is no entry to change the axis range.

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C09/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the vertical axis maximum is 10 (Word: 12), and the points and trendline are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C09/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Scatter and trendline match Word

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C09/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Maximum of the vertical axis is 10 (Word: 12), the horizontal axis starts at 1 (Word: 0), and the points and trendline are correct

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Scatter points are not connected and the trendline is correct; the observed values are small dark diamonds (should be blue dots), the trendline has square markers (Word has none), the vertical axis maximum is 10 (Word: 12), and the horizontal axis tick interval is 2 (Word: 1); round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C09/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): The chart panel has only type, title, legend, data labels, axis and gridline switches, axis titles and data, with no axis minimum/maximum setting, so the axis range cannot be changed.

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The horizontal axis ticks are 0, 1.9, 3.8, 5.6, 7.5 (Word: integers 0 to 8), the legend observed values are shown with line markers, and there is no chart frame

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C09/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Maximum of the vertical axis is 10 (Word: 12), horizontal axis interval is 2, and the legend’s trendline has a dot marker; after the round trip the observed-value dots gain a dark outline

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C09/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The scatter chart is not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

[← C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md) · [C10-01 Table of contents →](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
