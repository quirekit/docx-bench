# C09-01 Column chart and bar chart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C09-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md

C09 Charts · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change chart data, and the graphic updates accordingly; change the chart title
- **Test file**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C09-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Preserved only | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C09/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The third series is shown in green (should be gray), the axis tick intervals differ from Word (30/100 versus 20/50), and the chart has no outer border; round trip matches the original file, and 【已编辑】 appears only in the first paragraph

**Editing** (UI verdict: Partial): After selecting the chart, “Edit chart data” can change values and the graphic updates accordingly, but the edit box of the native column chart has no chart title entry.

**Export check** (Partial): Charts with changed data [1], charts with changed title none (cached values only; the embedded workbook was not checked)

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): The chart is treated as a picture; the toolbar has only "More picture features", double-click does nothing, and right-click has no entry for editing data; the exported chart is kept.

**Export check** (Not reflected): Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked)

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C09/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Series colors, order and axes of the clustered column chart and stacked bar chart match Word; the as-opened export is byte-identical to the original file; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading and other parts are unchanged

**Editing** (UI verdict: Editable): After selecting the chart, Chart Design → Edit Data: changed East China Q1 from 120 to 200 in the table and the title to “各地区季度销售额（已改）” in the same dialog; the columns and vertical axis update accordingly, and the exported chart1 values and title are both updated

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Double-clicking the chart enters editing; View → Data table changes 华东 Q1 to 60, and the columns update accordingly; double-clicking the title appends "（已改）"

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The data and colors of the two charts are correct, but the axis scales differ: the column chart's vertical axis maximum is 175 with step 25 (Word 180, step 20), and the bar chart's horizontal axis goes to 500 with step 100 (Word 450, step 50)

**Editing** (UI verdict: Preserved only): The chart is displayed correctly; selecting, double-clicking and right-clicking offer no entry for editing data or the title (right-click has only generic text items and text wrapping).

**Export check** (Not reflected): Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked)

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The type, colors and stacking direction of the column and bar charts are correct; the axis scales differ from Word (column chart maximum 200 with interval 50, Word 180/20; bar chart maximum 400 with interval 100, Word 450/50), and the bars are thicker; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Preserved only): A chart is a read-only object: single-click and double-click show no chart tools or data editing, the right-click menu has only generic text items, and data, type or format cannot be changed; export keeps chart1-7 as they were.

**Export check** (Not reflected): Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked)

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C09/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Selected the column chart, Chart Design → Edit Data, changed East China Q1 from 120 to 60 in the chart editor and the column gets shorter; then clicked the chart title to edit the text and added “（修订）” at the end

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The value axis of the clustered column chart is 0–200 with an interval of 50 (Word: 0–180, interval 20), the rest is correct; round trip matches the original file, and 【已编辑】 appears only in the first paragraph

**Editing** (UI verdict: Editable): Selected the column chart and opened the chart panel via “More → Edit chart…”, changed East China Q1 to 190 and the title to “各地区季度销售额（已改）”, and the columns and title update accordingly

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Neither chart has a chart border, axis text is clearly too small, the bar chart's vertical axis category names are truncated ("1季度") and the legend order is reversed to 华北, 华南, 华东; round trip saves as opened, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): set /chart[1]/series[1] values= changes the data; the cache and the embedded workbook are updated together and the columns change accordingly; set /chart[1] title= changes the title but makes it bold, so title.bold=false must also be set to keep it as it was

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C09/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Data, colors and axes of the column and bar charts are all correct, but neither chart has a chart frame and the legend font size is larger; the round trip matches the original file, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): Double-clicking the chart opens the chart editor; Customize changes the title and Data changes 120 to 200; display and export (chart title and c:v=200) both take effect

**Export check** (Preserved): Charts with changed data [1], charts with changed title [1] (cached values only; the embedded workbook was not checked)

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The Word view is one continuous unpaginated sheet (not a downgrade); the column chart and bar chart are not shown, leaving only the caption text; the exported DOCX contains no chart parts, and the charts are lost when opened in Word; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export

**Editing** (UI verdict: Unavailable): The column chart and bar chart are both not displayed; only the description text remains, and the chart data or title cannot be changed

**Export check** (Not reflected): There is no chart part in the export (originally 2); the charts may have been converted to pictures or lost.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-after.webp)

[← C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md) · [C09-02 Line chart and combo chart →](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
