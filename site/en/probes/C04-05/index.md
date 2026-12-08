# C04-05 Legal-style numbering

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md

C04 Numbering and lists · Common

- **Display check**: Level 2 shows Arabic numerals when it refers to level 1
- **Edit operation**: After legal-form numbering is turned off, the displayed reference changes accordingly
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Preserved only | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Preserved only | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Preserved only | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Preserved only | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Legal-style numbering is correct; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C04/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Level 2 shows 1.1/1.2/2.1 and level 3 keeps “一.1.1”

**Editing** (UI verdict: Preserved only): Legal-style numbering displays correctly, but neither the custom numbering dialog (style, indent and font pages) nor the right-click menu has a "Legal-style numbering" switch

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C04/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): The numbering drop-down has only preset styles, right-click has only renumber/continue numbering, there is no entry for legal-form numbering settings, and the export keeps the original settings

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C04/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): The Define New Multilevel List dialog (checked level by level, levels 1-3), the list style dialog and the right-click menu have no "Legal style numbering" option; as-opened export has isLgl.

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C04/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Legal-style numbering is correct; after the round trip the note paragraph loses punctuation compression and wraps onto one extra line, and the numbering is not affected

**Editing** (UI verdict: Editable): Format → Bullets and Numbering → Customize: clearing All sublevels Arabic at level 2 changes the displayed reference from 1.1 to 一.1

**Export check** (Preserved): All 3 second-level sample items are no longer in legal form (the original is in legal form)

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p05.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): Multilevel List → Define New Multilevel List → clear "Legal style numbering" at level 2, and the current paragraph becomes "一.1"; but it applies only to the current paragraph, and the next item in the same list still shows "1.2".

**Export check** (Partial): Only 1/3 of the level-2 sample items have legal style numbering turned off.

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Level 2 shows 1.1/1.2/2.1 and level 3 keeps “一.1.1”; Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): The existing list cannot be modified: right-click offers only restart/continue numbering, set numbering value and adjust indents; Home → Multilevel List → Define New Multilevel List… does have a "Legal style numbering" check box, but it can only create a new list and applies only to the current paragraph (level 1 changed to Chinese numerals and level 2 without legal style shows "一.1." for that paragraph, with changed indents), while the other items in the same list, 1.2 and 2.1, are unchanged.

**Export check** (Partial): Only 1/3 of the level-2 sample items have legal style numbering turned off.

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Legal-style numbering is correct; the note paragraph's punctuation is not compressed and wraps onto one extra line

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C04/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Legal-style numbering is correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Preserved only): Legal-style numbering displays as usual; Home → Multilevel List dropdown → List Settings has only type, number format and levels, with no "Legal-style numbering" option, so it cannot be turned on or off

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no numbering definition dialog, so "Legal-style numbering" cannot be turned off

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Legal-style numbering is correct, but level 1 extends into the left margin and the level-2 number is indented, unlike Word's positions

**Editing** (UI verdict: Editable): set /numbering/abstractNum[@id=4]/level[1] isLgl=false turns off legal-form numbering at level 2, and the referenced level 1 then shows "一.1"

**Export check** (Preserved): All 3 second-level sample items are no longer in legal form (the original is in legal form)

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C04/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Numbering is displayed and preserved, but the numbering drop-down has only presets, and right-click has no “legal-form numbering” or multilevel list definition entry either

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C04/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Preserved only · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Level 2 shows 1.1/1.2/2.1 and level 3 shows “一.1.1”, correct, but level 1 “第一部分” extends about 44 pt into the left margin; after the round trip level 3 becomes “1.1.1”

**Editing** (UI verdict: Preserved only): "Numbering drop-down → Word numbering settings" has only start value, format, template, alignment, suffix and position, and no "legal-form numbering" switch, so it cannot be turned off (level 1 still extends into the left margin)

**Export check** (Not reflected): Level 2 is still in legal form (isLgl)

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-after.webp)

[← C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md) · [C04-06 Bullets →](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
