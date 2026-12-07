# C08-05 Preset shapes with fill and line

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md

C08 Pictures and drawing · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the shape fill color and line style, and type text in the shape
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Wrong | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | Partial | Partial | — |
| [GenOffice](#genoffice) | Wrong | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Partial | Partial |
| [JitWord](#jitword) | Wrong | Partial | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C08/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Gradient fill and pattern fill display as blank, the "渐变填充" text is missing, the arrow shadow is missing, and the star's double-line border displays as a thick single line

**Editing** (UI verdict: Editable): After selecting the shape, the toolbar changed the fill color and dashed line style, and “Edit text” typed text in the shape; the result is correct.

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Selected the shape and clicked Edit to open the right property panel, changed the fill to green and the line to dashed, and double-clicked the shape to type text; the export has 00B050, dash and the text

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C08/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The star's double-line border displays as a thick single line; after the round trip the star border likewise becomes a thick single line

**Editing** (UI verdict: Editable): After clicking the shape text and pressing Esc to select the shape, right-click → Area changes the fill to green and the line to long dotted 0.1 cm; double-clicking the triangle types "（已改）" at the end of its text box (the text box has a fixed size, and overflowing text shows a red arrow)

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p05.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Fill, line style and shadow of the eight shapes match; the text in the shapes is shown in a bold sans-serif font (the original file sets no bold, and Word shows regular weight; recorded as font substitution), and the text in the "no fill" triangle is not clipped

**Editing** (UI verdict: Editable): Selected the rectangle, Shape Format → Shape Fill drop-down chose red, Shape Outline → Dashes chose “Dash”, and double-clicking the shape can type text in it; the export has solidFill FF0000, prstDash dash, and the shape text is “纯色填充（新）”

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The ellipse's diagonal-hatch pattern fill displays as solid red, the cloud displays as an ellipse, and the star's double-line border displays as a thick single line; after the round trip these three are likewise lost

**Editing** (UI verdict: Partial): Shape Format → Shape Fill changes to dark green, and Format Shape changes the outline to a 3 pt dashed line; a shape that already has text can be double-clicked to add text, but the heart without text has no "Add Text" entry, and typing after double-clicking replaces the whole embedded shape.

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The eight in-line shapes are each stacked on their own line; gradient and diagonal-stripe pattern fills are shown as solid, the dashed triangle line and the dotted cloud line are shown as solid, and the arrow shadow is missing; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Selected the shape → Shape Format: changed shape fill to green, shape outline to red and weight to 3 pt, and double-clicking the shape can append text inside it; all preserved on export; the outline has only color and weight, with no dash style option

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The 4.5 pt double-line border of the five-pointed star is shown as a thick single line; the diagonal-stripe pattern of the ellipse becomes a denser dark grid; the text in the triangle wraps onto two lines

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C08/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The star's 4.5 pt double-line border displays as a thick single line, the rest is correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Click the heart to select it; the shape settings on the right change the fill to green and the border to a 1.5 pt red dashed line, and then typing "爱心" writes it into the shape

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Fill, gradient, pattern, dashed line, double line and shadow match Word.

**Editing** (UI verdict: Partial): Selecting the shape shows only resize handles, and neither “More” nor the right-click menu has fill color or line style settings; typing after the text in the shape succeeded

**Export check** (Partial): Shapes 8→8; changed: text; missing: fill, line style.

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The eight shapes are stacked vertically in one column; the five-pointed star, heart and cloud are shown as rectangles, and the arrow has no shadow

**Editing** (UI verdict: Partial): For the rectangle with text, /body/textbox[6] set fill/line.style/line.color changes the fill and dashes and add run enters text; the five-pointed star (/body/shape[1]) can change fill and line type, but add text to a shape without text writes a w:p that violates the schema (validate reports an error), so text cannot be entered in it

**Export check** (Preserved): Shapes 8→8; changed: fill, line style, text.

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C08/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The diagonal-hatch pattern fill displays as solid dark teal, the triangle's dashed line displays as solid, the star's double line displays as a thick single line, and the arrow shadow is missing; after export the pattern, dashes and shadow are lost

**Editing** (UI verdict: Partial): Selected the rectangle and in the Format Shape tab changed the fill to red and the line style to dotted, and double-clicked the shape to type text; the fill and text are preserved on export, and the line style is lost on export

**Export check** (Partial): Shapes 8→8; changed: fill, text; missing: line style.

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The seven shapes are stacked in one column: gradient and diagonal-stripe pattern fills are not shown, the dashed triangle line is shown as solid, the right arrow becomes a rectangle with no shadow, the heart is missing, and the cloud becomes a solid gray rectangle; the same losses after export

**Editing** (UI verdict: Partial): Text can be typed after the existing text inside the rectangle shape and is kept on export; selecting the shape shows only handles, with no entry for fill color or line style.

**Export check** (Partial): Shapes 8→7; changed: text; missing: fill, line style.

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-after.webp)

[← C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md) · [C08-06 Freeform curve and arrow →](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
