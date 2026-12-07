# C13-05 Integral, summation and limit

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md

C13 Equation · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the integral limits
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Damaged | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Wrong | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Correct | Partial | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Integral, summation, limit and double-integral limits match Word (font substitution)

**Editing** (UI verdict: Editable): Double-click the integral and change the limits 0 and 1 to -1 and 2 in the equation editor; after confirming, the equation updates.

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('-1', '2')]

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Integral, summation, limit and double-integral limits match Word; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

**Editing** (UI verdict: Damaged): Selected the integral upper limit and typed 2; the whole integral was replaced with “2” (undone to restore), so only the limits cannot be changed

**Export check** (Not reflected): n-ary operators 3→3; new upper and lower limits: none

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C13/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The integral limits were changed to above/below placement, and the n(n+1) parentheses are displayed abnormally; after the round trip lim becomes italic and the double integral shrinks to inline size

**Editing** (UI verdict: Editable): The equation editor changes the integral limits to 1 to 2 and the result to 7/3

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('1', '2')]

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p05.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p05.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Integral, summation, limit and double-integral limits match Word (font substitution)

**Editing** (UI verdict: Editable): In the equation editor, the integral limits are changed to 1 and 2, and the exported OMML is correct

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('1', '2')]

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The integral sign, double-integral sign and summation sign are drawn at inline size and look small, the integral limits sit right against the integral sign, and equation line spacing is squeezed

**Editing** (UI verdict: Editable): Changed the integral limits from 0→1 to 1→2; clicking a limit puts the cursor before the integral sign, and the arrow keys (right to enter the lower limit, up to enter the upper limit) are needed to position it before backspacing and typing

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('1', '2')]

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Integral, summation, limit and double-integral structure and limits are correct; the four equations have no spacing between them and are crowded together, and the subscript D of the double integral sits too low; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): In the integral equation edit box, the upper limit 1 changed to 2 and the result to 8/3 update, and the exported m:nary limits are correct; after opening the limit equation only “lim” remains, and editing it loses content

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('0', '2')]

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The line spacing of the equations is compressed, and the gap between the subscript D of the double integral and the integrand is clearly larger than in Word

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C13/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The line spacing of the equations is compressed, and the positions of the integral limits differ slightly from Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Move the cursor into the limits of the definite integral and change ∫₀¹ to ∫₁²; the integral sign and integrand are unchanged

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('1', '2')]

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The limit degenerates into plain text "limn→∞(1+1n)n = e", the integral bounds are crowded to the right of the integral sign, and the fraction shrinks to script size

**Editing** (UI verdict: Preserved only): The integral is a single equation object (after double-clicking the selection shows no text and the font box shows Cambria Math), it has no equation editing entry point, and the integral limits cannot be changed; typing next to it works (the menu has no Insert → Equation)

**Export check** (Not reflected): n-ary operators 3→3; new upper and lower limits: none

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All structures are present, but the integral and summation signs are not enlarged, the integral limits are positioned differently from Word, and the spacing between equations is large

**Editing** (UI verdict: Editable): set formula=\int_1^2 x^2dx=\frac{7}{3} changes the integral limits

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('1', '2')]

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C13/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The definite integral and double integral degrade to plain text "01x2dx=13" and "Dfx, ydxdy", and the lower limit of lim is placed at the lower right; after the round trip the integrals likewise become plain text.

**Editing** (UI verdict: Unavailable): Large-operator equations such as the integral are shown as plain text, and clicking does not open an equation edit box

**Export check** (Not reflected): n-ary operators 3→1; new upper and lower limits: none

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: Integral, summation, limit and double-integral structure and limits are correct (font substitution); the export cannot be opened because “&” is not escaped

**Editing** (UI verdict: Partial): In the LaTeX equation editor the integral upper limit 1 was changed to 2; display and exported OMML are correct; only the source can be edited

**Export check** (Preserved): n-ary operators 3→3; new upper and lower limits [('0', '2')]

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-after.webp)

[← C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md) · [C13-06 Legacy equation object →](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
