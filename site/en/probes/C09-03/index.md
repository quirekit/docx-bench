# C09-03 Pie and doughnut charts

> HTML: https://quirekit.github.io/docx-bench/en/probes/C09-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md

C09 Charts · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the value and data label of one sector of a pie chart
- **Test file**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C09-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Preserved only | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Partial | Partial |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Pie labels for 乙, 丙 and 丁 move outside the slices with leader lines; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The sector colors and the "category: percentage" labels are correct, but the label positions differ from Word, and some labels in the pie chart overlap each other.

**Editing** (UI verdict: Partial): "Edit chart data" can change the values of the pie chart sectors, but has no entry point for data label settings.

**Export check** (Partial): Series with changed values ['占比'], series with changed data labels: none

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the pie chart labels "产品丁" and "产品乙" move outside the slices with leader lines added (Word: inside the slices); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): The chart is treated as a picture; the toolbar, double-click and right-click have no entry for changing the series color or sectors; the exported chart is kept.

**Export check** (Partial): Series with changed values: none, series with changed data labels ['占比']

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C09/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The sectors, start angle and donut hole are correct, but both the pie chart and the donut chart lack the "category: percentage" data labels.

**Editing** (UI verdict: Editable): Edit data changed the first pie slice from 42 to 60; Add Chart Element → Data Labels → Outside End changed the label position; the exported value is 60 and dLblPos is outEnd; after choosing the position, the label content changes from “category: percentage” to the value (showVal=1)

**Export check** (Partial): Series with changed values ['占比'], series with changed data labels: none

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余扇区标签在扇区内换行显示；字体替换

**Editing** (UI verdict: Editable): View → Data table changed product 丁 from 14 to 30, and the slice changes accordingly; selected the data labels → Format Selection → checked “Show value as number” (after the labels wrap, the numbers are split in the display)

**Export check** (Preserved): Series with changed values ['占比'], series with changed data labels ['占比', '占比']

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Pie and doughnut slices are correct, but the “category: percentage” data labels are all not displayed

**Editing** (UI verdict: Preserved only): The pie chart can be displayed (data labels not shown), and there is no chart editing entry, so slice values and data labels cannot be changed

**Export check** (Not reflected): Series with changed values: none, series with changed data labels: none

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Pie and doughnut slices, colors, start angle and in-slice label positions are correct; the data label separator is a comma “产品甲，42%” (Word uses a colon “产品甲：42%”); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Preserved only): Pie and doughnut charts cannot have labels, slices or hole size edited, and double-clicking only selects the title text, which cannot be changed; the exported chart part is kept as is

**Export check** (Not reflected): Series with changed values: none, series with changed data labels: none

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The data labels of pie slices 丙 and 丁 are placed outside the slices (inside in Word); the doughnut chart label positions are correct

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C09/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The data labels of pie slices 丙 and 丁 are placed outside the slices (inside in Word); judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): Selected the pie chart, Chart Design → Edit Data changed product 丁 from 14 to 30, and the proportions of all slices are recalculated correctly; Chart Elements → Data Labels → Center can move the labels, but a value like “3000%” immediately appears in the label; the data labels in advanced chart settings have only series name, category name and value, with no percentage option, so the original “category: percentage” label cannot be kept

**Export check** (Preserved): Series with changed values ['占比'], series with changed data labels ['占比']

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The pie chart label “产品丁：14%” is placed above and outside the slice (inside the slice in Word), the rest is correct

**Editing** (UI verdict: Partial): In the chart panel, change the value of 产品甲 to 80, and the sector share goes from 42% to 58%. Data labels can only be switched on or off as a whole (after turning off, there is 1 chart with "category: percentage" labels; after turning on again, 1, with labels turned into plain values and the original "category: percentage" format lost), with no label content, position or format settings.

**Export check** (Partial): Series with changed values ['占比'], series with changed data labels: none

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Neither the pie nor the doughnut chart has “category: percentage” data labels, legend text wraps one character per line vertically, and there is no chart outer border

**Editing** (UI verdict: Partial): set series values= changes the sector values (workbook synchronized); set /chart[5] labelPos=inEnd, labelfont=12:C00000 can change label position and font, but set dataLabels=category,value is written only at the chart-group level and is overridden by the series' own "category: percentage", so the label content cannot be changed; series-level dataLabels is not supported

**Export check** (Preserved): Series with changed values ['占比'], series with changed data labels ['占比']

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C09/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Data labels become "产品甲：(42%)" as colored text in parentheses and are all placed outside the slices, with no chart frame; after the round trip the labels become two lines "category/percentage", move outside the slices, and the font size increases

**Editing** (UI verdict: Editable): In the chart editor, Customize → Pie changes the label position to Inside, and Data changes 42 to 50; both display and export take effect (export c:v=50, dLblPos=ctr).

**Export check** (Preserved): Series with changed values ['占比'], series with changed data labels ['占比']

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither the pie nor the doughnut chart is displayed, leaving only the caption text; the export contains no charts, and the charts are lost in Word

**Editing** (UI verdict: Unavailable): Neither the pie nor the doughnut chart is displayed, leaving only the caption text, and slice values or data labels cannot be changed

**Export check** (Not reflected): There is no chart part in the export (originally 2).

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-after.webp)

[← C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md) · [C09-04 Scatter chart →](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
