# C04-02 Chinese numbering

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md

C04 Numbering and lists · Common

- **Display check**: 一、 / （一） / 1. / （1） / ①
- **Edit operation**: Change the level-1 numbering format to "第一、" and change the start value
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Number format and position match; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C04/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The format of the five levels of Chinese numbering is correct, but the text start after the numbers of level 2 (一) and level 4 (1) is about 8 to 13 pt further left than in Word (the tab stop after the number is calculated differently)

**Editing** (UI verdict: Editable): Home → Numbering drop-down → Custom…: change the number style to "第%1、" and the start number to 3; shown as "第三、" and "第四、".

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 3

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): Chinese numbering is displayed correctly; the Home → Numbering drop-down has only preset numberings, and right-click offers only restart numbering/continue numbering/undo auto numbering, with no entry point for custom numbering format and start value

**Export check** (Not reflected): Level 1 numbering chineseCounting "%1、", start value 1

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C04/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Number format is correct, but an extra tab gap of about 20 pt follows level-1 “一、”, and “总则” and “职责” shift clearly to the right

**Editing** (UI verdict: Editable): Format → Bullets and Numbering → Customize: adding the prefix "第" to level 1 numbering gives the "第一、" style, and changing the start value to 3 shows "第三、"

**Export check** (Preserved): Level 1 numbering chineseCountingThousand "第%1、", start value 3

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Home → Numbering drop-down "Define New Number Format…": choose 一, 二, 三, text before "第", text after "、", start value 2; shown as "第二、", and export has startOverride 2.

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 2

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Number format is correct, but an extra tab gap follows level-1 “一、”, and “总则” and “职责” shift clearly to the right

**Editing** (UI verdict: Partial): Multilevel List → Define New Multilevel List: change the level 1 format to "第%1、" and the start number to 3, and the current paragraph shows "第三、"; but it applies only to the current paragraph, the "二、职责" in the same list keeps the original format, and the list is split. The number style drop-down has no Chinese numerals.

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 3

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The format and position of the five levels of Chinese numbering match; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Home → Numbering → Define New Number Format: Chinese numerals can be chosen, start value set to 2 and format "第%1、", but it applies only to the current paragraph (a new list starts and the indent changes), and the same-level "二、职责" does not become "第三、".

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 2

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 一、/（一）/1./（1）/① format and position match; line spacing is too tight (document grid)

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C04/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: 一、/（一）/1./（1）/① format and position match; line spacing is too tight (document grid); judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Home → Numbering drop-down → List Settings: change the number format to "第一、"; right-click → Set Numbering Value changes the start value to 3, and the following level-1 numbers become 第四、.

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 3

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Numbering has only the bullet/number toggles and indent increase/decrease, and no entry for defining the number format or setting a start value (neither the right-click menu nor “More → List formatting” has it), so it cannot be changed to “第一、”

**Export check** (Not reflected): Level 1 numbering chineseCounting "%1、", start value 1

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Number format is correct, but level 1 extends into the left margin, the indents of each level differ from Word, and a narrow space follows the number

**Editing** (UI verdict: Editable): set /numbering/abstractNum[@id=1]/level[0] lvlText=第%1、 start=3 changes level 1 numbering to start at "第三、"

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 3

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C04/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Level-5 ①② are shown as ordinary numerals 1, 2; an extra tab gap follows level-1 “一、”

**Editing** (UI verdict: Preserved only): Chinese numbering can be displayed, but the Home tab Numbering drop-down has only 6 Western presets, with no "第一、" format or start value setting, and right-click has no numbering option either

**Export check** (Not reflected): Level 1 numbering chineseCounting "%1、", start value 1

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The format of the five levels of Chinese numbering is correct, but the numbers and text of level 2 (一) and level 4 (1) are about 12 to 22 pt further left than in Word

**Editing** (UI verdict: Editable): "Home → Numbering drop-down → Word numbering settings" changes the level 1 template to "第%1、" and the start value to 3 and applies it, showing "第三、" and "第四、"; the export has lvlText/start correct

**Export check** (Preserved): Level 1 numbering chineseCounting "第%1、", start value 3

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-02-after.webp)

[← C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md) · [C04-03 Heading numbering linked to heading styles →](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
