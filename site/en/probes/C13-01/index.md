# C13-01 Inline equation

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md

C13 Equation · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change one letter in an inline equation
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Wrong | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Editable | Partial | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C13/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inline fraction, radical, subscript and baseline alignment are correct; the skewed fraction 3/8 is clearly smaller than in Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Double-click the inline equation to open the equation editor; in "LaTeX source" change mc² to mv² and confirm. The equation updates.

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=mv^{2}')]

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inline fraction, radical, subscript and baseline alignment are correct, and the linear and skewed fractions are correct; equation digits are shown italic (font substitution, not a check point); the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

**Editing** (UI verdict: Editable): Click into an inline equation, delete m and type M; the export is E=Mc2

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C13/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The inline fraction is not shrunk and enlarges the line spacing, and the skewed fraction is shown as a stacked fraction; after the round trip the skewed fraction becomes a stacked fraction

**Editing** (UI verdict: Editable): Double-clicking the equation enters the equation editor, and in the command window m is changed to M; exit with Esc (clicking outside the equation crashes LibreOffice)

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p01.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inline fraction, radical, subscript and baseline alignment are correct; the skewed fraction 3/8 is clearly smaller than in Word; the as-opened export is byte-identical to the original file, and 【已编辑】 appears only at the end of the first-line heading

**Editing** (UI verdict: Editable): Double-clicking the equation opens the equation editor; after m is changed to M and clicking outside the page to commit, the exported OMML is E=Mc²

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The skewed fraction 3/8 is shrunk to small superscript and subscript glyphs, clearly smaller than Word's full-size skewed fraction; the other inline equations match

**Editing** (UI verdict: Editable): Click into an inline equation to enter equation editing (the Equation tab appears), delete m and type n, E=mc² becomes E=nc², and after exiting the baseline and font size are normal

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=nc^{2}')]

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The mass–energy equation, inline fraction, radical and subscript are correct; the linear fraction 1/4 is shown as a stacked vertical fraction, and the skewed fraction 3/8 is also shown as a small vertical fraction (a slash style in Word); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Double-click the inline equation to open a LaTeX edit box (with preview); change the m in E=mc² to M and update. Export is still an OMML superscript structure. Note that the inline linear fraction 1/4 opens in LaTeX as only "1", so editing this kind of equation loses content.

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word (line spacing across the whole document is too tight, caused by the document grid and not downgraded)

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C13/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Click after m in the inline equation E=mc², select m and change it to M, and the rest of the equation is unchanged

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The linear and skewed fractions lose their slash and are shown as “14” and “38”, which read as other numbers; equations use font substitution and paragraph spacing is tight; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Preserved only): The equation is a single object: a single click can only place the cursor before or after the equation, and a double click selects the whole equation (after the double click the selection shows no text and the font box shows Cambria Math); there is no equation editor (no equation entry in the Insert menu, right-click or double click), so a single letter cannot be changed; text can be typed next to it (not in the menu: Insert → Equation)

**Export check** (Not reflected): Equations 6→6; changes: none

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The linear fraction 1/4 and the skewed fraction 3/8 are both shown as stacked fractions (HTML preview, equations use font substitution); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): set inline equation formula=E=mv^2: the whole expression is rewritten in LaTeX, changing c to v

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=mv^{2}')]

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C13/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Preserved

**Display and round trip**: The inline fraction is not shrunk and enlarges the line spacing, and the linear fraction 1/4 and skewed fraction 3/8 are both shown as stacked fractions; after the round trip both become stacked fractions as well; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading

**Editing** (UI verdict: Editable): Clicking an inline equation opens the LaTeX edit box; E=mc² is changed to E=Mc² and Update is clicked; the exported OMML is preserved

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: The Word view is one continuous unpaginated sheet (not a downgrade); inline fractions, radicals and subscripts are correct, but the linear fraction 1/4 and the skewed fraction 3/8 are both shown as stacked fractions; in word/document.xml of the exported DOCX the "&" in the equation text is not escaped, so the XML is invalid, and both the as-opened export and the edited export report errors and cannot be opened in Word

**Editing** (UI verdict: Partial): Double-clicking the equation opens the "LaTeX equation editor"; after the source E=mc^2 is changed to E=Mc^2 and inserted, display and exported OMML are correct; only the LaTeX source can be changed

**Export check** (Preserved): Equations 6→6; changes [('E=mc^{2}', 'E=Mc^{2}')]

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-after.webp)

[← C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md) · [C13-02 Display equations and equation numbers →](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
