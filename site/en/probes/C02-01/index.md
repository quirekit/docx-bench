# C02-01 Alignment

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md

C02 Paragraph · Common

- **Display check**: Left, center, right, justified and distributed alignment
- **Edit operation**: Change a centered paragraph to distributed
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Unavailable | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Partial | Partial |
| [JitWord](#jitword) | Deviation | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All alignments take effect; distributed alignment breaks English into letters on the last line to stretch it (line spacing is normal in the interface; the enlarged line spacing appears only in the PDF export). Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left, center, right, justified and distributed alignment all match Word, and the distributed last line stretches by word; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): Home → Distributed changes the centered paragraph to distributed alignment, displayed correctly.

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All alignments take effect; distributed alignment breaks English words into letters on the last line to stretch it (Word keeps words whole). Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): Home → Distributed button changes the centered paragraph to distributed alignment; export jc=distribute.

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C02/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: After the round trip, the line-break position of the first line changes slightly (the punctuation hanging setting changes).

**Editing** (UI verdict: Editable): Format → Paragraph → Alignment: the centered paragraph changed to Justified with the last line also set to Justified, i.e. distributed alignment

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Editable): Home → Distributed button; the exported paragraph jc is distribute.

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Left, center, right and justified alignment are correct; distributed alignment breaks English into letters on the last line to stretch it letter by letter (Word distributes by word); after the round trip, the line-break position of the first line of the justified paragraph changes slightly.

**Editing** (UI verdict: Editable): The shortcut ⌘⇧J changes the centered paragraph to distributed alignment, displayed correctly; neither the ribbon nor the alignment drop-down of the paragraph dialog has distributed alignment, so it can only be done by shortcut.

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left, center, right and single-line distributed are all correct; the first line of the justified paragraph does not fill to the right edge (it looks left-aligned), and punctuation is not compressed, so each line holds one character fewer than in Word; distributed alignment breaks English words into letters on the last line to stretch it letter by letter. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Home → Distributed button changes the centered paragraph to distributed alignment; the last line also stretches to full width; takes effect.

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Distributed alignment does not take effect: the last line of a multi-line paragraph and a single-line short paragraph are shown left-aligned; round trip: distributed alignment is changed to justified, and the last line and single-line short paragraph are no longer distributed

**Engine sample · edit**: Same as ONLYOFFICE: the Home tab and paragraph advanced settings → Alignment offer only left, center, right and justified, with no distributed alignment; the original distributed short sentence is not stretched to fill the line

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C02/p01.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p01.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C02/edit/C02-01-before.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; round trip: distributed alignment is lost

**Editing** (UI verdict: Unavailable): The Home tab and Paragraph Advanced Settings → Alignment have only left, center, right and justified, with no distributed alignment, so the centered paragraph cannot be changed to distributed; the existing distributed paragraph is shown as justified, and a single short line is not stretched to full width.

**Export check** (Not reflected): The alignment of the centered paragraph is center, not distributed.

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Partial): The toolbar alignment drop-down and the paragraph dialog have only Left/Centered/Right/Justified, with no distributed alignment; the centered paragraph can only be changed to justified.

**Export check** (Not reflected): The alignment of the centered paragraph is both (justified), not distributed.

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All alignments take effect; distributed alignment breaks English into letters on the last line to stretch it letter by letter; single line spacing is tight (see C02-03); in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): set paragraph align=distribute changes the centered paragraph to distributed alignment

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C02/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; after the round trip distributed alignment is lost and becomes left-aligned; in the edited export, "【已编辑】" appears only at the end of this probe's heading

**Editing** (UI verdict: Unavailable): Distributed alignment is shown as justified, the Home tab has only four alignments (left/center/right/justified) and no distributed alignment entry, and the alignment value is also dropped in the export

**Export check** (Not reflected): The alignment of the centered paragraph is center, not distributed.

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left, center, right, justified and single-line distributed are all correct; distributed alignment breaks English words into letters on the last line to stretch it letter by letter (Word works per word); the Word view does not paginate, and export loses page break before; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): With the cursor in the centered paragraph, choosing distributed alignment from the "Home → Text alignment" drop-down; display and export jc=distribute are correct

**Export check** (Preserved): The alignment of the centered paragraph is distribute.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-01-after.webp)

[← C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md) · [C02-02 Indent →](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
