# C01-05 Superscript and subscript, raised and lowered position

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md

C01 Character formatting · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change one superscript to subscript, then raise the position by 3 pt
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Partial | Partial |
| [JitWord](#jitword) | Correct | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C01/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Text → Subscript changes the superscript in m2 to subscript; entering 3 pt in the position box changes lowered text to raised 3 pt

**Export check** (Partial): Superscript 1→0, subscript 1→2; new text raised 3 pt: none

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Partial): The subscript button in the text panel on the right changes the superscript of m² to subscript; neither the text panel nor the Home tab has a character position (raise/lower) setting, so raising by 3 pt is not possible; existing raise/lower is kept.

**Export check** (Partial): Superscript 1→0, subscript 1→2; new text raised 3 pt: none

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C01/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Selected the 2 in m², then Home → Subscript button takes effect; “lowered” changed the position to raised 3 pt on the Advanced page of the Font dialog, and the export has position 6

**Export check** (Preserved): Superscript 1→0, subscript 1→2; new text raised 3 pt: 降低

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C01/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Extra space between Chinese and Western text

**Editing** (UI verdict: Editable): Format → Character → Position: superscript changed to subscript; the raise position is entered as a percentage of font size, 29%%, and exported as position 6 half-points, i.e. 3 pt

**Export check** (Preserved): Superscript 1→0, subscript 1→2; new text raised 3 pt: ：降

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p05.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): Home → Subscript button changes the superscript of m² to subscript: succeeded; the font dialog (⌘D) has only character spacing, with no position raise/lower, so raising by 3 pt cannot be done.

**Export check** (Partial): Superscript 1→1, subscript 1→2; new text raised 3 pt: none (the subscript was added elsewhere, and the superscript is still there)

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Home → Subscript button changes the superscript of m² to subscript; Format → Font → Advanced → Position "Raised by 3 pt"; both take effect.

**Export check** (Preserved): Superscript 1→0, subscript 1→2; new text raised 3 pt: 2

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C01/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Home → Subscript button changes the superscript of "m2" to subscript; right-click → Paragraph Advanced Settings → Font → Position set to 3 pt.

**Export check** (Preserved): Superscript 1→0, subscript 1→2; new text raised 3 pt: 2

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): Change the superscript of m² to subscript via "More → Subscript"; there is no entry for raising/lowering the character position.

**Export check** (Partial): Superscript 1→0, subscript 1→2; new text raised 3 pt: none

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): set run vertAlign=subscript changes the superscript of m² to subscript, and set position=3pt raises "水分子" by 3 pt

**Export check** (Preserved): Superscript 1→0, subscript 1→2; new text raised 3 pt: 水分子

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C01/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Superscript and subscript are correct, but raising 3 pt and lowering 3 pt do not take effect and are shown on the baseline; after the round trip the raised and lowered positions are lost

**Editing** (UI verdict: Partial): The superscript/subscript buttons on the Home tab change the superscript to subscript: succeeded, but the character raise/lower position is neither shown nor has an entry.

**Export check** (Partial): Superscript 1→0, subscript 1→2; new text raised 3 pt: none

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Display is correct; after the round trip superscript/subscript is preserved, but the raised and lowered position of 3 pt is lost and returns to the baseline

**Editing** (UI verdict: Partial): "Home → Superscript/Subscript" can change m² to subscript (superscript must be cleared first), exported as vertAlign=subscript; there is no entry point for raising or lowering character position

**Export check** (Partial): Superscript 1→0, subscript 1→2; new text raised 3 pt: none

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-after.webp)

[← C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md) · [C01-06 Character spacing and scale →](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
