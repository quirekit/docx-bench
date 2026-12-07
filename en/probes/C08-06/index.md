# C08-06 Freeform curve and arrow

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md

C08 Pictures and drawing · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the line color and arrow style of a curve
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | — | Partial | — |
| [GenOffice](#genoffice) | Wrong | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Wrong | — | Partial | Partial |
| [JitWord](#jitword) | Wrong | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C08/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Curves, connectors and all kinds of arrows match Word

**Editing** (UI verdict: Partial): The curve color can be changed with "Shape Outline", but the outline line styles have no arrow style entry.

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C08/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p06.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The polyline polygon, Bezier curve, elbow and curved connectors and all kinds of arrows match Word

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The warped Bezier curve becomes a polyline, the dot at the start of the straight line becomes an arrow, the left-right arrow becomes a right arrow, and the curved arrow becomes a gray rectangle; after the round trip the curve warp, left-right arrow and curved arrow are likewise lost

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Each object takes its own line, stacked vertically; the arrowheads at the ends of the red curve and the elbow connector are missing, the dot at the start of the black straight line becomes an arrow, and the green dashed curve is shown as a solid line without an arrow. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Shapes and line styles are correct, but the line-end arrowheads are clearly larger than in Word.

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C08/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line-end arrowheads are clearly larger than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Curves, connectors and arrows all display, but the red Bezier curve is distorted

**Editing** (UI verdict: Preserved only): The curve can be selected (scale handles), but neither "More" nor the right-click menu has line color or arrow style settings.

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The freeform curve and connector are shown as rectangular boxes, the arrowheads are missing, and the shapes are stacked vertically

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C08/p06.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: All arrowheads are missing, and the green dashed curve is shown as a solid line with a different direction; after export, the arrowheads and dashes are lost.

*Univer display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The polyline polygon, straight arrow, elbow connector and green dashed curve display, but the red Bezier curve, orange left-right arrow and gray arc arrow are missing; these three objects are lost after export

*JitWord display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p04.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p04.webp)

[← C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md) · [C08-07 Group object →](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
