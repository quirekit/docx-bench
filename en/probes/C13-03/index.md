# C13-03 Fraction, radical, superscript/subscript

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md

C13 Equation · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the numerator of a fraction and add a degree to a radical
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Unavailable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Deviation | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C13/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size (close to body size in Word), and the spacing between the first and second equations is tight

**Editing** (UI verdict: Editable): Double-clicking the fraction equation changes the numerator x+1 to x+2, and double-clicking the radical equation changes √(x+y) to a cube root; both take effect.

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C13/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Fraction, nested fraction, radical and superscript/subscript structures are correct; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

**Editing** (UI verdict: Unavailable): Characters typed in the numerator of a fraction are not shown and the original character is deleted (restored by undo); neither the right-click menu nor the toolbar inside the equation has an entry for the radical degree.

**Export check** (Not reflected): New numerators appear: none; radicals with a degree 1→1

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C13/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: In the superscript of e, the minus sign moves into the numerator (-t/τ); after the round trip it is likewise changed to -t/τ, and the spacing of x+1 changes

**Editing** (UI verdict: Editable): In the equation editor command window, the numerator is changed to x+2 and the first radical to a fourth root

**Export check** (Preserved): New numerators appear ['x+2', '−t']; radicals with a degree 1→2

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size (close to body size in Word)

**Editing** (UI verdict: Partial): The numerator x+1 can be changed directly to x+2; a degree cannot be added to the radical in place, and the only way is to replace it with the Equation → Structure → Radical → degree radical template and re-enter 3 and x+y; the exported m:deg is 3

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The line spacing between the three equations is compressed so they almost touch, and the nested fraction 1/2 has too small a font size

**Editing** (UI verdict: Editable): The 1 in the numerator x+1 is backspaced and changed to 2; right-clicking the radical → Show Degree and typing 4 turns √(x+y) into a fourth root

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Fraction, nested fraction, radical and superscript/subscript structures are correct; there is no paragraph spacing between the three equations and they are crowded together, and there is extra space after √(x+y); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): In the equation edit box, the fraction numerator x+1 is changed to x+2 and √(x+y) is changed to \sqrt[4]{x+y} to add degree 4; exported as m:f and m:rad with m:deg, with correct structure

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The line spacing of the three equations is compressed, and the cube root degree "3" is positioned too high and far from the radical sign

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C13/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The line spacing of the three equations is compressed, and the cube root index "3" is positioned too high; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Move the cursor into the fraction numerator and change x+1 to x+2; right-click the radical → Show degree, enter 4 in the degree box that appears, and √(x+y) becomes a fourth root

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The fractions in display equations shrink to script size as a whole (x+1/x−1 is very small), and the line spacing of the three equations is tight

**Editing** (UI verdict: Preserved only): The fraction and radical are single equation objects (after a double click the selection shows no text and the font box shows Cambria Math), there is no equation editing entry, and the numerator cannot be changed or a degree added to the radical; text can be typed next to them (not in the menu: Insert → Equation)

**Export check** (Not reflected): New numerators appear: none; radicals with a degree 1→1

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Structure is correct, but the spacing between the three equations is clearly too large, and the nested fraction 1/2 shrinks to script size (font substitution)

**Editing** (UI verdict: Editable): set formula rewrite: the fraction numerator x+1 is changed to x+2, and \sqrt[4]{x+y} adds degree 4 to the radical

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C13/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The nested fraction 1/2 in the numerator shrinks to script size, and the line spacing of the three equations is compressed

**Editing** (UI verdict: Editable): In the LaTeX edit box, the numerator x+1 is changed to x+2 and a degree 3 is added to the radical; both are kept in the exported OMML

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C13/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size and the line spacing of the three equations is squeezed; the export cannot be opened because “&” is not escaped

**Editing** (UI verdict: Partial): In the LaTeX equation editor the numerator x+1 was changed to x+2 and degree 4 added to the radical; display and export (m:deg=4) are correct; only the source can be edited

**Export check** (Preserved): New numerators appear ['x+2']; radicals with a degree 1→2

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-after.webp)

[← C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md) · [C13-04 Matrix and piecewise function →](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
