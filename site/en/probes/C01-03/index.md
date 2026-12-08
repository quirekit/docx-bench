# C01-03 Underline type

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md

C01 Character formatting · Common

- **Display check**: Single, double, thick, dotted, wavy, dashed lines and underline colors
- **Edit operation**: Change a single underline to wavy and change the underline color
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Wrong | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Unavailable | Lost | Lost |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Preserved only | Partial | Partial |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line style, words-only underline and red are all correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C01/p03.webp)

*WPS Office (desktop) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-03-before.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The seven line styles, words-only underline and red underline are all correct

**Editing** (UI verdict: Editable): Format Settings → Text → Underline choose "Wavy" and line color red; the display changes accordingly

**Export check** (Preserved): Underline is wave, color E5484D

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C01/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single, double, thick, dotted, wavy, dashed, dot-dash and red are correct; in the UI the "words-only underline" line has no underline at all (it does in the PDF exported by Kingsoft); the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

**Editing** (UI verdict: Editable): Right-click → Font opens the text panel on the right; choose wavy for the underline type and blue for the line color; export is a blue wavy underline (heavy wavy, wavyHeavy).

**Export check** (Preserved): Underline is wavyHeavy, color 0070C0

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The seven line styles, words-only underline and red underline are all correct

**Editing** (UI verdict: Editable): Home → Underline drop-down "Underline style and color": choose wavy and red; export is a wave underline with color DC2626.

**Export check** (Preserved): Underline is wave, color DC2626

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C01/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip "words only" underline becomes a continuous underline

**Editing** (UI verdict: Editable): Format → Character → Font Effects: underline changed to Wave (wavy line) and underline color changed to brick red; takes effect immediately in the UI

**Export check** (Preserved): Underline is wave, color FF4000

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C01/reopen/export/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Single, double, thick, dotted, wavy, dashed, dot-dash, words-only and red underlines are all correct

**Editing** (UI verdict: Editable): Home → Underline drop-down: change single underline to wavy, and change the color to blue in the "Underline color" submenu; both take effect.

**Export check** (Preserved): Underline is wave, color 0F9ED5

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single, double, thick, dotted, wavy, dashed, dot-dash and red underlines are all correct; the words-only underline is drawn as a continuous underline (with a line under the spaces too); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Font dialog: the underline style is changed to wavy, and the underline color is changed from "Automatic" to blue; both take effect

**Export check** (Preserved): Underline is wave, color 0000FF

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C01/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the red underline is shown as black. Round trip: the underline styles are kept, but the red underline color is lost and becomes black.

**Engine sample · edit**: Same as ONLYOFFICE: all underline styles are shown as a black single line; the U button is only a toggle, and paragraph advanced settings → Font has no underline style or color either

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C01/p03.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p03.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C01/edit/C01-03-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the underline color is not shown as red. Round trip: double, thick, dotted, wavy, dashed, dot-dash and words-only underlines all become single, and the underline color is lost.

**Editing** (UI verdict: Unavailable): All underlines are shown as black single lines and the underline color is not shown either; the Home tab has only a single-underline toggle, and Paragraph Advanced Settings → Font has no underline style or color, so it cannot be changed to wavy.

**Export check** (Not reflected): Still single, no color

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The seven line styles and red are correct, but the words-only underline is drawn as a continuous line

**Editing** (UI verdict: Preserved only): The toolbar and the Format menu have only a single underline toggle, with no entry for underline style or underline color, so it cannot be changed to wavy or recolored; typing next to it works.

**Export check** (Not reflected): Still single, no color

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line style and red are correct, but the words-only underline is drawn as a continuous line; the underline is offset in height at the boundary between Asian and Latin text

**Editing** (UI verdict: Editable): set run underline=wave and underline.color=#0070C0 change the single underline to a blue wavy line

**Export check** (Preserved): Underline is wave, color 0070C0

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C01/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Preserved only · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The words-only underline is drawn as a continuous line, and the red underline is shown in black; after the round trip the underline color is lost and becomes black

**Editing** (UI verdict: Preserved only): Underline types such as wavy can be displayed and are preserved after typing next to them, but the Home tab has only an underline toggle, and neither the menu, right-click menu nor panel has an underline style entry, so the style cannot be changed

**Export check** (Not reflected): Still single, no color

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Double, dotted, wavy, dashed and red underlines are correct, but thick is drawn as a plain single line, dot-dash as dashed, and words only as a continuous line. After the round trip, all line styles become single and the red underline color is lost.

**Editing** (UI verdict: Partial): The "Home → Underline" drop-down can choose a wavy line and set red in the color palette, and the editor shows it correctly; but the exported DOCX falls back to a single line and loses the underline color

**Export check** (Not reflected): Still single, no color

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-after.webp)

[← C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md) · [C01-04 Strikethrough and double strikethrough →](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
