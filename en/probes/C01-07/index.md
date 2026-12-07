# C01-07 Highlight and character shading

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md

C01 Character formatting · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change yellow highlight to green and add character shading to a passage of text
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Partial | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: pct25 pattern shading is drawn as blue dots, while Word shows a solid light blue; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Home → Highlighter drop-down: choose green to change the yellow highlight to green; Home → Text Background Color adds character shading to a piece of text.

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 绿色突出显示：

*QuireKit Classic display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C01/p07.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: pct25 pattern shading is drawn as blue dots, while Word shows a solid light blue; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes

**Editing** (UI verdict: Partial): Home → Highlight drop-down changes yellow to green: succeeded; neither the Home or Page tabs nor the text/paragraph panels on the right have a character shading entry, so character shading cannot be added.

**Export check** (Partial): The yellow line sample became green; text newly given character shading: none

*WPS Office (web) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C01/p07.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): The toolbar highlight color changes yellow to green; Format → Character → Background adds character shading to the words "突出". Note that the Background page and highlight are two different properties and are easy to confuse when unfamiliar.

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 突出

*LibreOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p07.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): The green in the highlight palette is exported as shading instead of a highlight; using “Custom highlight color” with #00FF00 exports as highlight green; the Home → Character Shading button adds shading

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 黄色突出显示：

*MROffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C01/p07.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Yellow and green highlight and gray shading are correct, and pct25 pattern shading is not shown; round trip: pattern shading is exported as a solid white fill and lost in Word

**Editing** (UI verdict: Editable): Home → Highlight drop-down changes yellow to green; selecting the label text and adding orange shading with the "Shading" drop-down applies only to the selected text.

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 黄色突出显示

*WordCraft display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The highlight color is slightly lighter; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Home → Highlight drop-down changes yellow to green; Home → Character Shading button adds gray shading to the label text; both take effect.

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 黄色突出显示

*GenOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C01/p07.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C01/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): Home → Highlight changes yellow to green: succeeded; there is no character shading entry (only paragraph shading and highlight), so character shading cannot be added to text.

**Export check** (Partial): The yellow line sample became green; text newly given character shading: none

*ONLYOFFICE display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p07.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): The yellow highlight was changed to green through the toolbar highlight color (background rgb(0, 255, 0)); there is no character shading entry, so highlight can only stand in for it

**Export check** (Partial): The yellow line sample became green; text newly given character shading: none

*docx-editor display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p07.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Highlight and gray shading are correct; pattern shading is not shown

**Editing** (UI verdict: Editable): set run highlight=green changes the yellow highlight to green, and set shading=clear;D9D9D9;auto adds gray character shading to the label text

**Export check** (Preserved): The yellow line sample became green; text newly given character shading: 黄色突出显示：

*OfficeCLI display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C01/p07.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Highlight and gray shading are correct; pattern shading is not shown (still preserved in the round trip)

**Editing** (UI verdict: Partial): The "Text Background Color" on the Home tab changes yellow to green and adds gray shading to text; the display is correct, but export writes shd shading rather than highlight.

**Export check** (Partial): The yellow line sample became green; text newly given character shading: none

*Univer display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C01/p07.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): Only one entry, "Home → Background Color": changing yellow highlight to green turns it into shading (export has w:shd rather than w:highlight); adding shading to text works normally.

**Export check** (Partial): The yellow line sample became green; text newly given character shading: none

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-after.webp)

[← C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md) · [C01-08 Character border →](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
