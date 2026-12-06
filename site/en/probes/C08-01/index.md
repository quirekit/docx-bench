# C08-01 In-line pictures

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md

C08 Pictures and drawing · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Drag to resize an inline picture, and replace the picture
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Damaged | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C08/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word

**Editing** (UI verdict: Editable): Selected the in-line picture and dragged the bottom-right corner to resize it, then replaced it with a new picture through the picture panel “Replace picture”; the result is correct.

**Export check** (Preserved): Picture 2 was resized and replaced

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C08/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Dragging the bottom-right handle resizes an inline picture; the right-click menu has a "Change picture" entry, but clicking it only opens the system file picker; the test environment cannot select a file, so the replacement was not verified

**Export check** (Partial): The picture was resized, but the picture content was not replaced.

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C08/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Editable): Dragging a corner handle of the small inline picture enlarges it to 1.60×1.20 cm; right-click → Replace… changes it to a green picture, keeping 12×9 cm

**Export check** (Partial): The picture was replaced, but the size did not change.

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word; the as-opened export is byte-identical to the original file; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading, and other parts are unchanged

**Editing** (UI verdict: Editable): Selected the in-line picture and dragged the bottom-right control point to shrink it proportionally to about 8.8 × 6.6 cm; right-click → Change Picture → From this device… replaced it and the resized size is kept; the export extent and new picture are correct

**Export check** (Preserved): Picture 2 was resized and replaced

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C08/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Editable): Dragging the bottom-right corner of a small inline picture enlarges it; right-click → Change picture replaces it with a purple picture, keeping the inline position and size

**Export check** (Preserved): Picture 1 was resized and replaced

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Selected the in-line picture and dragged a corner to scale it proportionally to 6.8×9.05 cm; Picture Format → Replace Picture replaced it with a new picture and kept the resized size

**Export check** (Preserved): Picture 2 was resized and replaced

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C08/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Small inline picture, large centered picture and bordered in-line picture match

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C08/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Click to select the in-line picture and drag the bottom right handle to enlarge it; Picture settings on the right → Replace image → import from file swaps in another picture, and it is still in line

**Export check** (Preserved): Picture 2 was resized and replaced

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Partial): Selected the large centered picture and dragged the bottom-right handle to resize (454×340 → 369×276px); there is no “Change picture” entry, and the picture can only be deleted and reinserted through “Insert → Image” (6 pictures on this page after insertion)

**Export check** (Preserved): Picture 2 was resized and replaced

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three pictures match Word (line spacing too tight); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Damaged): set picture width/height resizes successfully; replacing the picture with set src deletes relationship rId4, which is shared by 5 other pictures, so all in-line small pictures and floating pictures (square, top and bottom, etc.) lose their images, and validate reports that rId4 does not exist

**Export check** (Not reflected): Picture 1 is lost (no picture content)

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C08/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Partial): Selected the in-line picture and dragging the control point to shrink it succeeded, but the floating toolbar and the Edit Image panel have only wrapping, crop and arrange, with no replace picture entry

**Export check** (Partial): The picture was resized, but the picture content was not replaced.

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C08/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Small inline picture, large centered picture and bordered picture match Word (picture corners are slightly rounded); the export loses all page break before settings, so the document goes from 12 pages to 7 in Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading, and the rest matches the as-opened export

**Editing** (UI verdict: Editable): Selected the picture and dragged a corner handle to scale proportionally (12 cm wide → about 7.1 cm); after replacing the picture with the picture floating bar’s “Replace picture”, the size is kept; the export extent and the new picture are both correct

**Export check** (Preserved): Picture 2 was resized and replaced

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C08/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-01-after.webp)

[← C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md) · [C08-02 Wrapping style →](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
