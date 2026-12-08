# C02-03 Line spacing

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md

C02 Paragraph · Common

- **Display check**: Single, 1.5 lines, multiple, at least, exactly 28 pt
- **Edit operation**: Change 1.5-line spacing to exactly 20 pt and at-least line spacing to 2 lines.
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, single, 1.5-line, multiple 2.5, at least and exactly line spacing are all correct (single taking two grid cells and 1.5 lines being the same as single appear only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C02/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single, 1.5 lines, 2.5 lines, at least 20 pt and exactly 28 pt line spacing all match Word

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Line spacing type: 1.5 lines changed to exactly 20 pt, and at least changed to multiple 2 lines

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C02/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The five line spacings match Word; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

**Editing** (UI verdict: Editable): Paragraph panel line spacing: the 1.5-line paragraph changed to exactly 20 pt and the at-least paragraph changed to 2 lines; the export is correct in both; the first entry of the exact value did not take effect, and it was saved only after reselecting and entering again

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C02/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Paragraph dialog changes line spacing to exactly 20 pt (export line 400 exact) and another paragraph to double line spacing (line 480 auto)

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C02/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: After the round trip, line breaks change slightly; line spacing is unchanged.

**Editing** (UI verdict: Editable): Format → Paragraph → Line Spacing: the 1.5 lines paragraph changed to Fixed 20 pt and the at least paragraph to Double; reflows immediately in the UI

**Export check** (Partial): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is atLeast 400 (expected auto 480)

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Paragraph dialog → Line spacing: 1.5 lines changed to exactly 20 pt and at least changed to double; the display changes accordingly

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single, 1.5 lines, multiple 2.5, at least 20 pt and exactly 28 pt line spacing all match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Paragraph → Line spacing: 1.5 lines changed to exactly 20 pt and at least changed to 2 lines both take effect (after OK the view jumps elsewhere and must be scrolled back manually)

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C02/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: At least and exactly are correct, but single and multiple line spacing do not take the document grid (15.6 pt) as the base: single is about 14 pt and 2.5 lines about 34 pt (Word: about 15.6 pt and 39 pt)

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C02/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All kinds of line spacing take effect, but the document grid (15.6 pt) is not used as the base, and single and multiple line spacing are both smaller than in Word (2.5 lines is about 34 pt; Word about 39 pt). Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): Right-click → Paragraph Advanced Settings → Indents and Spacing → Line spacing: change the 1.5-lines paragraph to exactly 20 pt and the at-least paragraph to multiple 2 (Home → Line Spacing drop-down can also set it).

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): In the paragraph dialog, change 1.5-line spacing to exactly 20 pt and at-least line spacing to 2 lines (read back: Exactly 20; Multiple 2).

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 1.5 lines, 2.5 lines, at least and exactly are correct; single line spacing is about 13 pt and does not use the 15.6 pt from the document grid

**Editing** (UI verdict: Editable): set paragraph lineSpacing=20pt lineRule=exact (1.5 lines → exactly 20 pt), and lineSpacing=2x lineRule=auto (at least → 2 lines)

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C02/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Right-click Paragraph Settings and change Line Space to Exactly 26.67px and Multi 2; export is exactly 401 and 2 lines.

**Export check** (Preserved): The original 1.5 lines paragraph is exact 401 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C02/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single, 1.5 lines, 2.5 lines and exactly 28 pt are correct; at least 20 pt is shown as about 32 pt (Word 20 pt)

**Editing** (UI verdict: Editable): "Home → Line spacing" drop-down: the 1.5 lines paragraph changed to exactly 20 pt and the at least paragraph to 2 lines; display and export (exact 400 / auto 480) are correct

**Export check** (Preserved): The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is auto 480 (expected auto 480)

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-03-after.webp)

[← C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md) · [C02-04 Spacing before and after →](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
