# C08-04 Crop, rotate and flip

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md

C08 Pictures and drawing · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the crop range and rotation angle, and flip horizontally
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | — | Partial | — |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Preserved | Partial |
| [JitWord](#jitword) | Wrong | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C08/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Crop and rotation/flip directions are correct; the rotated picture moves up out of its cell, and the caption “rotated 30° clockwise” is covered

**Editing** (UI verdict: Editable): In the picture panel, "Crop Picture" changes the crop to 16:9, and "Rotate & Flip" changes the angle to 45° with a horizontal flip; the result is correct.

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C08/p05.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Direction is correct; the row height is stretched by the rotated bounding box, so the table layout differs from Word; the same change after the round trip

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p04.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Crop and horizontal and vertical flip are correct, but “rotate 90° and flip horizontally” is handled as rotate first then flip, so the corner colors differ from Word; the picture rotated 30° stretches its cell to the bounding box

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Crop, rotation and flip directions are correct, but the table rows are stretched by the rotated bounding box, so the layout differs from Word

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Crop and rotation/flip directions are correct; the picture rotated 30° clockwise moves up past the top border of the cell; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Crop, rotation and flip directions match Word

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C08/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Crop and flip directions are correct, but the picture rotated 30° is shrunk and does not extend beyond its cell

**Editing** (UI verdict: Preserved only): Selected the picture and opened “More → Image properties”; the four crop items are grayed out and unavailable (crop items unavailable); there is no entry for rotation angle or horizontal flip

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Crop and rotation/flip directions are correct, but the picture rotated 30° crosses the top border of the table

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C08/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Partial

**Display and round trip**: Crop, rotation and flip directions are correct, but the picture rotated 30° stretches its cell to the bounding box; in the edited export the font of “°” in “90°” changes

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C08/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Crop is correct, but the three pictures with horizontal flip, vertical flip and rotate 90° plus horizontal flip are not flipped, and the picture rotated 30° extends out of its cell and presses on the one above; after export the three flips are lost

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

[← C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md) · [C08-05 Preset shapes with fill and line →](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
