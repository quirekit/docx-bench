# C08-12 VML legacy shapes

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-12/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-12/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md

C08 Pictures and drawing · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Move or modify the fill color of a VML shape
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-12.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Missing | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Partial | — |
| [GenOffice](#genoffice) | Wrong | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Wrong | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | Unavailable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Lost | Lost |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C08/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Missing · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: VML shapes are not rendered; only a "preserved graphic" placeholder box is shown, overlapping the body text

**Editing** (UI verdict: Partial): Clicking the VML rectangle lets "Shape fill" change its color, but the VML ellipse and triangle show only a "preserved graphic" placeholder and cannot be changed.

**Export check** (Preserved): Shapes 5→5; new fill colors: ['f5b942']; VML position styles changed: none (XML comparison only).

*QuireKit Classic display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Selected the VML triangle and changed its fill to yellow in the right property panel; the export has fillcolor=#FFFF00

**Export check** (Preserved): Shapes 5→5; new fill colors: ['ffff00']; VML position styles changed: ['roundRect', 'line'] (XML comparison only).

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C08/p13.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-12-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The floating rounded rectangle shifts right and its shadow is missing, and body text also wraps around its right side; after the round trip the rectangular text box moves to the right and the shadow is lost

**Editing** (UI verdict: Editable): The VML triangle can be selected; right-click → Area changes the fill to purple, and the export has fillcolor="purple"

**Export check** (Preserved): Shapes 5→5; new fill colors: ['800080']; VML position styles changed: none (XML comparison only).

*LibreOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p12.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p11.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-12-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All VML shapes are shown, but the rectangular text box is placed below the ellipse and triangle on a new line, and the floating rounded rectangle is shown with square corners

**Editing** (UI verdict: Editable): The VML ellipse can be selected with a single click; Shape Format → Shape Fill changed to green, exported as 00B050; on export this ellipse is rewritten from VML to a DrawingML shape

**Export check** (Preserved): Shapes 5→5; new fill colors: ['00b050']; VML position styles changed: none (XML comparison only).

*MROffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: VML rectangle, gradient ellipse and triangle are correct; the floating rounded rectangle is shifted right and down with its shadow missing, and body text also wraps on its right side; the purple dashed arrow is shown as a solid line; the same changes after the round trip

**Editing** (UI verdict: Editable): Selected the VML triangle and changed Shape Format → Shape Fill from green to dark teal

**Export check** (Preserved): Shapes 5→5; new fill colors: ['156082']; VML position styles changed: none (XML comparison only).

*WordCraft display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three VML shapes are stacked in one column, and the ellipse gradient is shown as solid; the purple dashed arrow shows only an "embedded object" placeholder; the floating rounded rectangle moves below the page and overlaps the body text without wrapping; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Selected the VML rectangle text box → Shape Fill → yellow, and the interface turns yellow immediately; after saving, the exported v:rect is still fillcolor=#deebf7, and the change is not written back

**Export check** (Not reflected): Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only).

*GenOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The rectangular text box, triangle and floating rounded rectangle wrap correctly; the ellipse gradient is light at the top and dark at the bottom (Word: light on the left and dark on the right), and the arrowhead at the end of the dashed arrow is larger; round trip: the gray shadow of the floating rounded rectangle is lost

*Euro-Office display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C08/p12.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: wrapping of the VML rectangle text box, triangle and floating rounded rectangle is correct; the ellipse gradient runs light at top to dark at bottom (light left to dark right in Word); the arrowhead at the end of the dashed arrow is slightly larger than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Click the VML triangle to select it, and the shape settings on the right change the fill from green to red

**Export check** (Preserved): Shapes 5→5; new fill colors: ['ff0000', 'ffffff']; VML position styles changed: none (XML comparison only).

*ONLYOFFICE display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p12.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-12-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The rectangular text box and rounded rectangle display, the ellipse and triangle show only an "Unsupported shape" placeholder, and the body text to the right of the rounded rectangle is squeezed into a one-character-wide vertical column

**Editing** (UI verdict: Preserved only): The VML ellipse and triangle show only an "Unsupported shape" placeholder; the VML rectangular text box can be selected, and after dragging its position is {"x":96,"y":193,"w":203,"h":75} → {"x":96,"y":193,"w":203,"h":75}; there is no entry point for fill color

**Export check** (Not reflected): Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only).

*docx-editor display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: No VML shape is rendered; only the text inside them remains.

**Editing** (UI verdict: Unavailable): The product’s own HTML preview does not render VML shapes (Display dimension is Missing), and it was opened to confirm with no modification made; VML shapes can only be read through the generic path and have no properties such as fill color

**Export check** (Not reflected): Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only).

*OfficeCLI display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C08/p12.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Only the ellipse is shown; the rectangular text box and triangle are missing, the rectangle's text overlaps the title, the rounded rectangle has no fill or border, and the dashed arrow is missing. These shapes are lost after export.

**Editing** (UI verdict: Partial): The VML ellipse can be selected; on the Format Shape tab the fill is changed to green and the shape dragged; the fill change is kept in the export, but the original shape is displayed incorrectly, and the export also rewrites it as an in-line DrawingML shape

**Export check** (Partial): Shapes 5→1; new fill colors: ['0da471']; VML position styles changed: none (XML comparison only); the change is there, but the other shapes are lost in export.

*Univer display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The rectangular text box, gradient ellipse, triangle, floating rounded rectangle and dashed arrow are all not displayed, and only the text box text remains; these shapes are lost after export

**Editing** (UI verdict: Unavailable): The VML rectangle, gradient ellipse, triangle, floating rounded rectangle and dashed arrow are all not shown; only the text box text remains, and it cannot be moved or have its fill color changed

**Export check** (Not reflected): These shapes are not in the export (originally 5); the shapes are lost.

*JitWord display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C08/p06.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p07.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-after.webp)

[← C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md) · [C09-01 Column chart and bar chart →](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
