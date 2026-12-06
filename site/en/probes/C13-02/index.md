# C13-02 Display equations and equation numbers

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md

C13 Equation · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the display equation content and the equation number
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display equations are centered and the numbers (1)(2) are right-aligned, matching Word

**Editing** (UI verdict: Editable): Double-click the displayed equation and, in the equation editor, change c² to d²; then select the tab-stop number "(1)" and change it to "(3)". Both take effect.

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C13/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display equations are centered and the numbers (1)(2) are right-aligned, matching Word; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): In the displayed equation, select a letter and change it to g (F=ga), and change the number (1) to (3); export is correct for both.

**Export check** (Preserved): Equation content changes [('F=ma', 'F=ga')]; numbers ['1', '2']→['3', '2']

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C13/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The fraction in equation (2) is enlarged to display size, and the row height of the number and equation changes

**Editing** (UI verdict: Editable): Double-click the displayed equation and change c to d in the command window; the equation number is plain text and can be changed directly to (3).

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display equations are centered and the numbers (1)(2) are right-aligned, matching Word (font substitution)

**Editing** (UI verdict: Editable): In the equation editor, "+d" is appended at the end and exported; the equation number (1) is body text and is changed directly to (3)

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=c^{2}+d')]; numbers ['1', '2']→['3', '2']

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C13/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Editable): Click into a display equation, press Backspace twice after the base with a superscript (the first press only selects) and type; a²+b²=c² is changed to d²+b²=c²; the number is body text, and (1) is changed directly to (3). Typing directly after selecting the base inserts beside it instead of replacing, and newly typed characters are not displayed during editing

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'd^{2}+b^{2}=c^{2}')]; numbers ['1', '2']→['3', '2']

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display equations are centered and the numbers (1)(2) are right-aligned, matching Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Selected the display equation and clicked the “Edit” button on the right, changed c² to d² and updated; the exported OMML is correct; the number “(1)” is ordinary text, changed directly to “(3)” and preserved on export

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C13/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word; the equation and its number are positioned correctly (line spacing too tight)

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C13/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Click the display equation a²+b²=c² and change c to d; the number (1) on the right of the equation is ordinary text and is changed directly to (3)

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Display equations are centered and numbers are right-aligned, matching Word (font substitution)

**Editing** (UI verdict: Partial): The number “(1)” is ordinary text, and selecting the digit and changing it to 3 succeeds; the equation itself is a single object (after double-clicking the selection shows no text and the font box shows Cambria Math), it has no equation editing entry point, and the display equation content cannot be changed (the menu has no Insert → Equation)

**Export check** (Partial): Equation content changes: none; numbers ['1', '2']→['3', '2']

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Structure and numbering are correct (font substitution), and the spacing above and below the equations is large

**Editing** (UI verdict: Editable): set /body/oMathPara[1] formula=a^2+b^2=d^2 changes the display equation, and set number run text=(3) changes the equation number (the tab is kept)

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C13/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The fraction in equation (2) is enlarged to display size and is taller than in Word

**Editing** (UI verdict: Editable): Clicking a display equation opens the LaTeX edit box, where c² is changed to d²; the number (2) is plain text and changed to (3); the exported OMML and number are both preserved

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['1', '3']

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: Unnumbered display equations are centered correctly, but the two numbered equations are not centered, the number follows the equation instead of being right-aligned, and the fraction in equation (2) shrinks to inline size; the export cannot be opened because "&" is not escaped

**Editing** (UI verdict: Partial): In the LaTeX equation editor the display equation c² was changed to d², and the equation number (1) was edited directly to (3); export is correct; only the source can be edited, and the number is ordinary text

**Export check** (Preserved): Equation content changes [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]; numbers ['1', '2']→['3', '2']

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-after.webp)

[← C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md) · [C13-03 Fraction, radical, superscript/subscript →](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
