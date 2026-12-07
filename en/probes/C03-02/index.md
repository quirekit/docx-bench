# C03-02 Document defaults and the Normal style

> HTML: https://quirekit.github.io/docx-bench/en/probes/C03-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md

C03 Styles · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the font size and spacing after of the body style
- **Test file**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C03-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C03/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The body text is dark gray #111827 rather than pure black

**Editing** (UI verdict: Partial): After changing the font size of "Normal" to 12 pt in Manage Styles, the whole document changes accordingly; but the style form has only font, size, color, alignment and line spacing, with no spacing before/after, so spacing after cannot be changed

**Export check** (Partial): Normal style font size 21→24, spacing after none→none; the sample paragraph's actual font size is 24, spacing after None (only one item was changed)

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Manage Styles → the Normal edit button: the font size is changed to 12 pt (Small 4) and spacing after to 1 line; paragraphs with no style change accordingly, and the exported Normal style is correct

**Export check** (Preserved): Normal style font size 21→24, spacing after none→313; the sample paragraph's actual font size is 24, spacing after 313

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C03/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip the character spacing and line breaks of the "paragraph with no base style" become those of ordinary body text

**Editing** (UI verdict: Editable): Styles → Edit Style changes the body style (Default Paragraph Style) font size to 12 pt and spacing after to 10 pt, and the body paragraphs change accordingly

**Export check** (Preserved): Normal style font size 21→24, spacing after none→200; the sample paragraph's actual font size is 24, spacing after 200

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C03/reopen/export/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): In the Styles pane "All" page, modifying Normal to a 12 pt font size takes effect (exported sz 24), but in the modify dialog spacing before/after and the "Paragraph…" button are grayed out, with a message that the DOCX style graph is preserved faithfully, so the paragraph spacing of the Normal style cannot be changed

**Export check** (Partial): Normal style font size 21→24, spacing after none→none; the sample paragraph's actual font size is 24, spacing after None (only one item was changed)

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Line breaking of the paragraph with no base style differs slightly from Word (punctuation not compressed)

**Editing** (UI verdict: Editable): Style gallery right-click "Body" → Modify: changing the font size to 14 and spacing after to 12 pt changes the paragraphs using the Body style, while paragraphs not based on the style are unchanged

**Export check** (Preserved): Normal style font size 21→28, spacing after none→240; the sample paragraph's actual font size is 28, spacing after 240

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Styles pane → Modify…: set the Normal style's font size to 14 and spacing after to 12 pt; paragraphs with no style and with explicit Normal change accordingly, and the no-base-style paragraph is unaffected

**Export check** (Preserved): Normal style font size 21→28, spacing after none→240; the sample paragraph's actual font size is 28, spacing after 240

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C03/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Selected a paragraph with no style and changed it to Small 4 with 12 pt spacing after, then right-click → Format as Style → Update “Normal” style; explicit Normal paragraphs change accordingly. There is no Modify Style dialog, only update to match selection

**Export check** (Preserved): Normal style font size 21→24, spacing after none→240; the sample paragraph's actual font size is 24, spacing after 240

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no entry to modify the "Normal" style (the style list can only apply: Normal, Heading 1, Heading 2, Probe Title…); the only way is to change the font size and spacing after of the paragraph directly, which does not change the style itself

**Export check** (Not reflected): Normal style font size 21→21, spacing after none→none; the sample paragraph's actual font size is 21, spacing after None

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Single line spacing is too tight (document grid, see C02-03)

**Editing** (UI verdict: Editable): set /styles/a (body) size=12pt, spaceAfter=6pt; paragraphs with no style and paragraphs with explicit body style change together

**Export check** (Preserved): Normal style font size 21→24, spacing after none→120; the sample paragraph's actual font size is 24, spacing after 120

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C03/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Styles can be displayed and applied, but there is no dialog to modify a style (font, paragraph, based on), so style definitions cannot be edited

**Export check** (Not reflected): Normal style font size 21→21, spacing after none→0; the sample paragraph's actual font size is 21, spacing after 0

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C03/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Body text and default formatting display correctly; there is no entry to manage styles or modify the Normal style, so the Normal font size and spacing after cannot be changed

**Export check** (Not reflected): Normal style font size 21→21, spacing after none→none; the sample paragraph's actual font size is 21, spacing after None

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C03/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-after.webp)

[← C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md) · [C03-03 Character styles and linked styles →](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
