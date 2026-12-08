# C15-04 Embedded Excel object

> HTML: https://quirekit.github.io/docx-bench/en/probes/C15-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md

C15 Controls and objects · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Double-click the embedded Excel object to change the data, or at least be able to select and move it
- **Test file**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C15-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Pending review | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Pending review | Partial | Pending review | Pending review |
| [WPS Office (web)](#kdocs) | Pending review | — | Preserved | Preserved |
| [MROffice](#mroffice) | Pending review | — | Pending review | Pending review |
| [LibreOffice](#libreoffice) | Pending review | — | Pending review | — |
| [WordCraft](#wordcraft) | Pending review | — | Pending review | — |
| [GenOffice](#genoffice) | Pending review | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Pending review | — |
| [ONLYOFFICE](#onlyoffice) | Pending review | — | Pending review | Pending review |
| [docx-editor](#docx-editor) | Pending review | Preserved only | Pending review | Pending review |
| [OfficeCLI](#officecli) | Pending review | — | Pending review | Pending review |
| [Univer](#univer) | Pending review | — | Pending review | Pending review |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Pending review · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image is shown by all products; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C15/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image is shown by all products

**Editing** (UI verdict: Partial): The embedded Excel preview can be selected with a single click, but double-click has no edit entry and dragging cannot move it; the only way is to cut it and paste at the start of the next paragraph.

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C15/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image displays normally; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C15/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image displays correctly

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C15/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image is shown by all products

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image displays normally, and it is still there after the round trip

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image displays correctly; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C15/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image displays normally; round trip: the preview image is preserved, but the probe has no real embedded workbook

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C15/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; the current preview image is shown by all products; round trip: the probe has not yet been made by hand in Word

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Preserved only · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; recorded as Pending review, following the verdict for the same kind

**Editing** (UI verdict: Preserved only): The embedded object is shown as a preview image and cannot be selected as an object with a single click (the "More" menu has no picture items); dragging cannot move it; there is no entry for double-clicking to edit the workbook (the probe carries only a preview image and is itself not editable).

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; recorded as Pending review, following the verdict for the same kind

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C15/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded workbook made by hand in Word; recorded as Pending review, following the verdict for the same kind

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C15/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The probe does not yet contain a real embedded workbook, and the object preview image is also not displayed (only blank is left); the export contains no preview image, and it is lost after the round trip

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

[← C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md) · [C15-05 Embedded fonts →](https://quirekit.github.io/docx-bench/en/probes/C15-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
