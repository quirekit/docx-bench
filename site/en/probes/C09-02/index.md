# C09-02 Line chart and combo chart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C09-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md

C09 Charts · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the line series color and data markers
- **Test file**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C09-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Wrong | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Preserved only | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Partial | Partial | Partial |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C09/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line markers and dashes, and the combo chart's orange line and secondary-axis percentages, all match Word; the title font is font substitution

**Editing** (UI verdict: Preserved only): "Edit chart data" can change only categories, values and series names, and has no entry point for changing the line series color and data markers.

**Export check** (Not reflected): Lines with changed color none, lines with changed markers none

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): The chart is treated as a picture; the toolbar, double-click and right-click have no entry for changing the chart title or axes; the exported chart is kept.

**Export check** (Not reflected): Lines with changed color none, lines with changed markers none

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C09/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line markers and dashes and the combo chart's secondary axis match Word

**Editing** (UI verdict: Partial): Format → Format Pane → Fill & Line can change the "访问量" series line to red, and the exported ln is FF0000; in the same pane, after changing the data marker type from circle to diamond, the export is still circle, so the marker change did not take effect

**Export check** (Partial): Lines with changed color ['访问量'], lines with changed markers none

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): In chart edit mode, select the "访问量" series with the element drop-down → Format Selection: change the line to red and the marker to a square of 0.35 cm.

**Export check** (Preserved): Lines with changed color ['访问量'], lines with changed markers ['访问量']

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The combo chart lacks the year-over-year growth line and the secondary axis on the right and shows only columns; the dashed registrations line in the line chart is drawn solid (should be dashed), and the legend marker is a square

**Editing** (UI verdict: Preserved only): The line chart displays, but there is no chart editing entry, so the series color and data markers cannot be changed (the registrations series is also not shown as a dashed square)

**Export check** (Not reflected): Lines with changed color none, lines with changed markers none

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The combo chart shows only the sales columns; the growth-rate line and the percentage secondary axis on the right are not shown; in the line chart the dashed registrations line becomes solid, visits use small dark-teal diamond markers (should be blue dots), and the vertical axis maximum is 800 (Word: 700); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Preserved only): The line chart and combo chart likewise have no chart tools or data table editing entry, and the right-click menu has no chart item; they can only be preserved as a whole, and the exported chart part matches the original file

**Export check** (Not reflected): Lines with changed color none, lines with changed markers none

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C09/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): After selecting the line chart, clicked the “访问量” line and changed the line to green in the right Shape Settings; then clicked that series’ data markers and changed the marker fill and border to green too. Advanced chart settings only have show/hide markers, with no marker shape or size options

**Export check** (Partial): Lines with changed color ['访问量'], lines with changed markers none

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The left axis of the combo chart is 0–200 with an interval of 50 (Word: 0–180, interval 20), the rest is correct

**Editing** (UI verdict: Partial): "Colors" in the chart panel can change the 注册量 series to #00B050; there is no data marker style or size setting, and "with/without data markers" can only be switched for the whole chart type.

**Export check** (Partial): Lines with changed color ['注册量'], lines with changed markers none

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The secondary axis of the combo chart shows decimals such as 0.1 and 0.2 instead of percentages and its labels are clipped, the line data points sit on category boundaries instead of the column centers, the legend shows the line as a color block, and the chart has no outer border

**Editing** (UI verdict: Editable): set /chart[3]/series[1] color=C00000, marker=diamond, markerColor and markerSize=8 change the line color and data markers

**Export check** (Preserved): Lines with changed color ['访问量'], lines with changed markers ['访问量']

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C09/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The dashed registrations line displays as solid, the combo chart's left axis interval becomes 10 and its labels crowd together, and there is no chart frame; after the round trip the dashed registrations line becomes solid and the combo chart's axis titles overlap the ticks

**Editing** (UI verdict: Partial): In the chart editor, Customize → Series can change the color and marker; on screen the line turns red and the markers become triangles, but the series to change cannot be chosen. After export, the color and marker both return to their original values.

**Export check** (Not reflected): Lines with changed color none, lines with changed markers none

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The line chart and combo chart are both not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word

**Editing** (UI verdict: Unavailable): The line chart and combo chart are both not displayed; only the description text remains, and the series color or data markers cannot be changed

**Export check** (Not reflected): There is no chart part in the export (originally 2).

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-after.webp)

[← C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md) · [C09-03 Pie and doughnut charts →](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
