# C04-04 Continue numbering and restart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md

C04 Numbering and lists · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change a list from "continue numbering" to "restart at 1".
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continue, restart and start-at values are all correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C04/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continued numbering 4, 5, restart 1, 2, and start-at 10, 11 are all correct

**Editing** (UI verdict: Editable): Clicking the number pops up "Restart numbering / Continue numbering", and after choosing "Restart numbering" the item starts from 1

**Export check** (Preserved): This item has numId 15 (list A has 4), start value 1; the next item has numId 15

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C04/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Right-click → Renumber: "继续编号 4/5" restarts from 1, and export is a new numbering instance.

**Export check** (Preserved): This item has numId 5 (list A has 4), start value 1; the next item has numId 5

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C04/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Continue, restart and start-at values are all correct

**Editing** (UI verdict: Editable): Right-click → List → Restart Numbering: the continued numbers 4 and 5 restart from 1.

**Export check** (Partial): This item has numId 15 (list A has 4), start value 1; the next item has numId 4 (the next item is still attached to the original list and will continue the original numbering instead of 2)

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Right-click numbering → Restart at 1; export is a new numId with startOverride 1.

**Export check** (Preserved): This item has numId 18 (list A has 4), start value 1; the next item has numId 18

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C04/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Home → Numbering drop-down → Restart at 1: the continued 4 and 5 become 1 and 2.

**Export check** (Preserved): This item has numId 15 (list A has 4), start value 1; the next item has numId 15

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continued numbering 4, 5, restart 1, 2, and start-at 10, 11 are all correct; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Restart Numbering: the originally continued 4 and 5 become 1 and 2, and later lists are unaffected.

**Export check** (Preserved): This item has numId 15 (list A has 4), start value 1; the next item has numId 15

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C04/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Continue, restart and start-at values are all correct

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C04/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continue, restart and start-at values are all correct; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Start New List: the "继续编号" item restarts from 1 and the next item is 2.

**Export check** (Preserved): This item has numId 14 (list A has 4), start value 1; the next item has numId 14

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): The right-click menu, toolbar and "More → List formatting" have no "Restart numbering / Continue numbering" entry, so the list cannot be restarted at 1.

**Export check** (Not reflected): Still has numId 4 like list A, so it continues the numbering

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continue, restart and start-at values are correct; extra paragraph spacing appears between list items

**Editing** (UI verdict: Editable): add /numbering --type num (abstractNumId=3, startOverride.0=1) creates a new list instance, and then set points the numId of two items to it, changing from continued numbering to restarting at 1

**Export check** (Preserved): This item has numId 14 (list A has 4), start value 1; the next item has numId 14

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C04/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): There is no "Restart at 1" entry; the only way is to reapply a numbering preset to the two items so that they start from 1, and the indents change at the same time

**Export check** (Preserved): This item has numId 14 (list A has 4), start value 1; the next item has numId 14

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C04/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continued numbering 4, 5, restart 1, 2, and start-at 10, 11 are all correct

**Editing** (UI verdict: Editable): With the cursor at "继续编号：应为 4", after "Numbering drop-down → Restart" that list becomes 1, 2, and the export has a new list instance with startOverride=1

**Export check** (Preserved): This item has numId 15 (list A has 14), start value 1; the next item has numId 15

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-04-after.webp)

[← C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md) · [C04-05 Legal-style numbering →](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
