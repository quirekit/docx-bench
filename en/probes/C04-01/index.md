# C04-01 Multilevel list

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md

C04 Numbering and lists · Common

- **Display check**: 1 / 1.1 / 1.1.1
- **Edit operation**: Insert an item in the multilevel list and demote it; the following numbers update.
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering and indents match; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C04/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 1 / 1.1 / 1.1.1 numbering and indents match Word; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Press Enter after "适用范围", press Tab to demote and type; the new item is shown as 1.1.1, and the following "术语" and "缩略语" shift to 1.1.2 and 1.1.3.

**Export check** (Preserved): Added "新增条款" at level 2, previous item at level 1; list of the original items ['1']

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C04/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Press Enter at the end of item 1.1 to create a new item and press Tab to demote it to 1.1.1; the original 1.1.1 and 1.1.2 update automatically to 1.1.2 and 1.1.3, and export is ilvl=2 in the same list.

**Export check** (Preserved): Added "新增项" at level 2, previous item at level 1; list of the original items ['2']

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C04/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Numbering and indents match

**Editing** (UI verdict: Editable): Press Enter after 1.1 to insert a new item, and Tab demotes it to 1.1.1; the original 1.1.1/1.1.2 shift to 1.1.2/1.1.3.

**Export check** (Preserved): Added "新增条款" at level 2, previous item at level 1; list of the original items ['1']

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering and indents match Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Partial): Press Enter at the end of a level-2 item, type a new item and press Tab to demote it to level 3; the page shows 1.1.1 and the following numbers shift. Export, however, moves the new item and the items after it to a new numId 15 and a separate abstract numbering, so the numbering in Word may break and renumber.

**Export check** (Preserved): Added "新增条目" at level 2, previous item at level 1; list of the original items ['1', '15']

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Press Enter after 1.1 to insert a new item and demote it to 1.1.1 with "Increase Indent" (⌘M); the following 1.1.2, 1.1.3 and 1.2 update automatically. Pressing Tab after the text does not demote.

**Export check** (Preserved): Added "新增项" at level 2, previous item at level 1; list of the original items ['1']

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 1 / 1.1 / 1.1.1 numbering and indents match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Press Enter after 1.1 to add an item and demote it to 1.1.1 with Home → Increase Indent; the following 1.1.2/1.1.3/1.2 update automatically. The Tab key cannot demote.

**Export check** (Preserved): Added "新增项" at level 2, previous item at level 1; list of the original items ['1']

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C04/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Numbering and indents match; line spacing is tighter than in Word (document grid), not counted against this item

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C04/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering and indents match; line spacing is tighter than in Word (not laid out with document grid line spacing, see C05-05), not counted against this item; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Press Enter after "1.1 适用范围" to add an item and press Tab to demote it to level 3, shown as 1.1.1; the following "术语" and "缩略语" shift to 1.1.2 and 1.1.3.

**Export check** (Preserved): Added "新增条目" at level 2, previous item at level 1; list of the original items ['1']

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering and indents match (the screenshot page is offset, content complete); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Press Enter after "1.1 适用范围" to add an item and press Tab to demote it to level 3; the new item is numbered 1.1.1, and the original "术语" and "缩略语" shift to 1.1.2 and 1.1.3 (checked by screenshot).

**Export check** (Preserved): Added "新增条目" at level 2, previous item at level 1; list of the original items ['1']

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering is correct, but the indents at each level are smaller than in Word, and the tab after the number is shown as a narrow space, so the text is not aligned; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): add paragraph --after 1.1 with numId=1 numLevel=1 inserts an item (becoming 1.2), and set numLevel=2 demotes it to 1.1.1, with later numbers following on

**Export check** (Preserved): Added "新插入的条目" at level 2, previous item at level 1; list of the original items ['1']

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C04/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Numbering and indents match Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Press Enter after "1.1 适用范围", press Tab on the empty item to demote it and type "新增条目"; the number automatically becomes 1.1.1 and the following items shift to 1.1.2 and 1.1.3.

**Export check** (Preserved): Added "新增条目" at level 2, previous item at level 1; list of the original items ['1']

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C04/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 1 / 1.1 / 1.1.1 numbering and indents match Word; the Word view does not paginate, and export loses page break before; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph

**Editing** (UI verdict: Editable): Press Enter at the end of "适用范围" to add an item and press Tab to demote it; the new item is numbered 1.1.1, the following "术语" and "缩略语" shift automatically to 1.1.2 and 1.1.3, and the exported levels are correct.

**Export check** (Preserved): Added "新增条目" at level 2, previous item at level 1; list of the original items ['2', '3', '4', '5', '6']

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-01-after.webp)

[← C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md) · [C04-02 Chinese numbering →](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
