# C02-10 Outline level

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md

C02 Paragraph · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change a paragraph's outline level from level 2 to level 1; the Navigation pane changes accordingly
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-10.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Partial | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Navigation pane levels cannot be checked from the printed page. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS Office (desktop) p14](https://quirekit.github.io/docx-bench/img/wps/C02/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indents and bold (stroked bold for Chinese) of the outline-level paragraphs are correct; the Navigation pane levels cannot be checked from the printed page.

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Outline level changes level 2 to level 1, and the outline on the left updates accordingly

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*QuireKit Classic display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C02/p14.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-10-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indent and levels are correct; outline paragraphs are bold across the whole line in Word, but in the interface only the digits are bold and the Chinese is not; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

**Editing** (UI verdict: Editable): In the paragraph panel on the right, change outline level 2 to 1; the Navigation pane stays in sync and export has outlineLvl=0.

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*WPS Office (web) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-10-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The Navigation pane levels cannot be checked from the printed page.

**Editing** (UI verdict: Editable): Format → Paragraph → Outline & List changes the "实施步骤" paragraph from Level 2 to Level 1, and the Navigation pane level changes accordingly

**Export check** (Preserved): The outline level of "大纲2级：实施步" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*LibreOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p14.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-10-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indents of the outline-level paragraphs are correct, but the Chinese in the paragraphs is not shown bold (only the digits are bold); the Navigation pane levels cannot be checked from the page.

**Editing** (UI verdict: Editable): Paragraph dialog outline level changed to "Level 1"; the Navigation pane then lists the paragraph as level 1, and the export has outlineLvl 0

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*MROffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-10-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The Navigation pane levels cannot be checked from the printed page.

**Editing** (UI verdict: Partial): View → Outline → Level drop-down changed the “Outline level 2” paragraph to level 1, and the Navigation pane levels update; but the paragraph is given the Heading 1 style, its font size and color change, and the paragraph dialog has no outline level item

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*WordCraft display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p14.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Navigation pane levels cannot be checked from the printed page. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Right-click → Paragraph… → Outline level drop-down: change "大纲 2 级：适用范围" to level 1; in View → Navigation pane the entry moves up to level 1, the original sub-items are grouped under it, and export is outlineLvl 0.

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*GenOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Bold and indentation of the outline paragraphs at each level match Word; the Navigation pane levels cannot be checked from the printed page.

*Euro-Office display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C02/p14.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: bold and indent of each outline-level paragraph match Word; the screenshot does not include the Navigation pane, so levels were not checked; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Paragraph Advanced Settings → Indents and Spacing → Outline level: change "Level 2" to "Level 1"; the paragraph moves up to level 1 in the left navigation.

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*ONLYOFFICE display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p14.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-10-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Navigation pane levels cannot be checked from the page.

**Editing** (UI verdict: Preserved only): The paragraph dialog has no outline level item, and only the paragraph style can be changed; the Navigation pane can be opened, but level 2 cannot be changed to level 1

**Export check** (Not reflected): The outline level of the original level 2 paragraph is still [1, 1]

*docx-editor display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p14.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indent is correct and Chinese bold is correct, but uneven paragraph spacing appears between levels; Navigation pane levels cannot be checked from the page

**Editing** (UI verdict: Editable): set paragraph outlineLvl=0 changes "适用范围" from outline level 2 to level 1 (the product's own preview has no Navigation pane; w:outlineLvl=0 was checked in the exported XML)

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*OfficeCLI display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C02/p14.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-10-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indents of the outline-level paragraphs are correct, but the Chinese in the paragraphs is not shown bold (only the digits are bold); the Navigation pane levels cannot be checked from the page.

**Editing** (UI verdict: Preserved only): Outline levels are preserved, but paragraph settings have no outline level, the Heading drop-down can only apply heading styles, and the interface has no Navigation pane.

**Export check** (Not reflected): The outline level of the original level 2 paragraph is still [1, 1]

*Univer display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Indent and bold are displayed correctly, and navigation levels cannot be checked from the page; the export loses the outline levels, so appearance in Word is unchanged but the paragraphs no longer appear in the Navigation pane

**Editing** (UI verdict: Partial): Imported outline-level paragraphs become heading nodes; changing the "outline level 2" paragraph to a level-1 heading with "Home → Paragraph Type" leaves its look unchanged and the "Outline" navigation on the left is promoted accordingly; but export writes it as the "Heading 1" style rather than as an outline level.

**Export check** (Preserved): The outline level of "大纲2级：适用范" changes from level 2 to level 1 (the actual Navigation pane display must be checked in the UI)

*JitWord display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)
- ![JitWord p07](https://quirekit.github.io/docx-bench/img/jitword/C02/p07.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p08.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p08.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-after.webp)

[← C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md) · [C03-01 Style inheritance chain →](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
