# C13-06 Legacy equation object

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md

C13 Equation · Common

- **Display check**: Equation 3.0 / MathType OLE shows a preview image
- **Edit operation**: Change the legacy equation object, or at least be able to select and move it
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Pending review | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Pending review | Partial | Pending review | Pending review |
| [WPS Office (web)](#kdocs) | Pending review | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Pending review | Partial | Pending review | — |
| [MROffice](#mroffice) | Pending review | Editable | Pending review | Pending review |
| [WordCraft](#wordcraft) | Pending review | Editable | Pending review | — |
| [GenOffice](#genoffice) | Pending review | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Pending review | — |
| [ONLYOFFICE](#onlyoffice) | Pending review | Editable | Pending review | Pending review |
| [docx-editor](#docx-editor) | Pending review | Preserved only | Pending review | Pending review |
| [OfficeCLI](#officecli) | Pending review | Partial | Pending review | Pending review |
| [Univer](#univer) | Pending review | Unavailable | Pending review | Pending review |
| [JitWord](#jitword) | Missing | Unavailable | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Pending review · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image is shown by all products; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C13/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image is shown by all products

**Editing** (UI verdict: Partial): The legacy equation object can be selected with a single click, but double-click has no editing entry and dragging does not move it; the only way is to cut and paste it to the start of the paragraph.

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→0 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image displays normally; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): The preview image of the legacy equation can be selected and dragged to the end of the line, and the exported position changes; the probe contains only a preview image, with no OLE object that can be edited by double-click

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C13/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image is shown by all products

**Editing** (UI verdict: Partial): The legacy equation object can be selected, and cut and paste can move it to the end of the line (dragging changes only the vertical offset); the object has only a preview image, and the equation content cannot be changed

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; in addition mroffice does not display even the current preview image, and the object position is blank

**Editing** (UI verdict: Editable): The legacy equation object (preview image only) can be selected with a single click and dragged to the end of the paragraph; in the export w:pict moves to the end of the paragraph and appears only once; the object itself has no editing entry, as expected for the sample

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C13/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image displays normally, and it is still there after the round trip

**Editing** (UI verdict: Editable): The legacy equation object (preview image only) is selected with a single click and the Picture Format tab appears; it is dragged to after "的图片。" at the end of the paragraph; on export the VML w:pict is converted into a DrawingML picture, positioned at the end of the paragraph

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image displays normally; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): The legacy equation preview image (no OLE data) is selected with a single click and picture format tools appear; after dragging it to the end of the paragraph, the exported picture moves with it and appears only once; double-click has no editing entry (the sample itself contains no editable OLE)

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C13/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image displays normally; round trip: the preview image is preserved, but the probe has no real OLE object

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C13/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; the current preview image is shown by all products; round trip: the probe has not yet been made by hand in Word

**Editing** (UI verdict: Editable): The legacy equation object displays as a preview image; a single click selects it (handles appear), and dragging it to the end of the paragraph completes the move; double-click does not enter equation editing, and the content cannot be changed

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→26 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Preserved only · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; recorded as Pending review, following the verdict for the same kind

**Editing** (UI verdict: Preserved only): The legacy equation object displays as a preview image, and a single click does not select it as an object (the "More" menu has no picture item); dragging does not move it (194,217 → 194,217); there is no entry to edit the object (the preview image itself being non-editable is expected)

**Export check** (Undecidable): The object is still in its original position and unchanged; the XML cannot show whether it was selected or clicked, so this can only be judged from the operation record.

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; recorded as Pending review, following the verdict for the same kind

**Editing** (UI verdict: Partial): The legacy equation object is exposed only as an ordinary run (query ole returns nothing), and move can place it after "x²+y²=r²"; there is no entry to edit the object's content

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→22 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C13/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Unavailable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real OLE object made by hand in Word; recorded as Pending review, following the verdict for the same kind

**Editing** (UI verdict: Unavailable): The legacy equation object is treated as a picture and can only be selected and dragged; double-click only opens a picture preview, and the export is an ordinary picture, so the OLE object is lost

**Export check** (Preserved): The object's position in the paragraph changed (preceding text 7→11 characters); the preview image is still there and the content is unchanged (the sample is expected to be non-editable).

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C13/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: The preview image x²+y²=r² of the legacy equation object is not displayed, and only the surrounding text remains (the probe is not yet a real OLE object); the export cannot be opened because "&" is not escaped

**Editing** (UI verdict: Unavailable): The preview image of the legacy equation object is not displayed, only the surrounding text remains, and it cannot be selected or moved

**Export check** (Not reflected): No legacy equation object can be found in the export (the preview image is lost).

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-after.webp)

[← C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md) · [C14-01 Phonetic guide →](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
