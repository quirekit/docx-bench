# C15-05 Embedded fonts

> HTML: https://quirekit.github.io/docx-bench/en/probes/C15-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-05/index.md

C15 Controls and objects · Rare

- **Display check**: Looks the same as in Word
- **Edit operation**: Type new characters in text that uses the embedded font
- **Test file**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C15-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Pending review | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Pending review | Editable | Pending review | Pending review |
| [WPS Office (web)](#kdocs) | Pending review | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Pending review | — | Pending review | — |
| [MROffice](#mroffice) | Pending review | — | Pending review | Pending review |
| [WordCraft](#wordcraft) | Pending review | — | Pending review | — |
| [GenOffice](#genoffice) | Pending review | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Pending review | — |
| [ONLYOFFICE](#onlyoffice) | Pending review | — | Pending review | Pending review |
| [docx-editor](#docx-editor) | Pending review | Partial | Pending review | Pending review |
| [OfficeCLI](#officecli) | Pending review | — | Pending review | Pending review |
| [Univer](#univer) | Pending review | — | Pending review | Pending review |
| [JitWord](#jitword) | Pending review | — | Pending review | Pending review |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Pending review · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C15/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable

**Editing** (UI verdict: Editable): Type "暮春之初" in the Source Han Serif sample text; the new characters keep the original font and size (the sample does not actually embed the font file).

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C15/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C15/p05.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p05.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C15/p05.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; after the round trip the sample Latin text changes to a sans-serif font

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p05.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Pending review · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C15/p05.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: —

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; round trip: the Latin glyphs on the page reopened in Word differ from the reference page (font settings unchanged; the probe does not actually embed a font)

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C15/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; Undecidable; round trip: the probe has not yet been made by hand in Word

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p05.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; recorded as Pending review, following the verdict for the same kind

**Editing** (UI verdict: Partial): Typing "新字" after the sample text succeeds (font Source Han Serif SC); the probe does not yet have a real embedded font made in Word, so whether the new characters display with the embedded font cannot be verified.

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; recorded as Pending review, following the verdict for the same kind

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C15/p05.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; recorded as Pending review, following the verdict for the same kind

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C15/p05.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Pending review · Editing: — · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: The probe does not yet contain a real embedded font made by hand in Word; recorded as Pending review, following the verdict for the same kind

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C15/p02.webp)

[← C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md) · [C16-01 Right-to-left paragraphs and tables →](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
