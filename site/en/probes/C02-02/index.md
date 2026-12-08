# C02-02 Indent

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md

C02 Paragraph · Common

- **Display check**: Left and right indents, first-line indent 2 characters, hanging indent
- **Edit operation**: Change a 2-character first-line indent to a 2-character hanging indent and change the left indent
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indent is correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C02/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Special format choose "Hanging indent" 2 characters and change before text to 3 characters; the display changes accordingly

**Export check** (Partial): The first-line indent paragraph was not changed to hanging; sample paragraphs with changed left indent: [0]; the hanging indent appears in another paragraph (sample 1)

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C02/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): Right-click → Paragraph opens the paragraph panel on the right; change Special to hanging indent 2 characters and Before Text to 4 characters; export hanging and leftChars are correct.

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C02/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): In the Home → Paragraph group dialog, choose hanging 2 characters for Special and left indent 2 characters; export ind is left 420, hanging 420.

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C02/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: After the round trip, line-break positions change in some lines; indents are unchanged.

**Editing** (UI verdict: Editable): Format → Paragraph → Indents & Spacing: in character units, the first line 2 characters is changed to left indent 2 characters with first line -2 characters (hanging 2 characters)

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1, 2]

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Paragraph dialog: special format changed to hanging 0.74 cm (about 2 characters) and left indent to 1 cm, displayed correctly; the indent unit is only centimeters and cannot be set by characters

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left and right indents, first-line indent and hanging indent are correct; each line breaks one character earlier than in Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Format → Paragraph dialog: changing first-line indent to hanging indent and left indent to 1 cm both take effect; but the indent unit is locked to centimeters and cannot be set as "2 characters", so only 0.74 cm can be entered as an approximation

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Indent is correct; line spacing is tighter than in Word (document grid not applied), and line break positions differ slightly

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C02/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indent is correct; line spacing is tighter than in Word (document grid not applied); judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Paragraph Advanced Settings → Indents and Spacing: change Special to hanging 21 pt (2 characters at size 五号) and left indent to 42 pt; this can only be entered as a length, with no "character" unit.

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [0, 1]

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): In the paragraph dialog of "Format → Line spacing options…", change the first-line indent to a hanging indent of 0.29 inch (about 2 characters) and the left indent to 0.5 inch; indent units are inches only, with no "character" unit (read back: Hanging 0.29, left 0.5).

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Indent is correct; line spacing is tight (see C02-03)

**Editing** (UI verdict: Editable): set paragraph firstLineChars=0, hangingChars=200 changes the first-line indent of 2 characters to a hanging indent of 2 characters, and leftChars=400 changes the left indent; the two first-line indent properties must be cleared separately

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C02/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Right-click Paragraph Settings and change the first-line indent to hanging 28px and left indent to 56px; export is ind left=840 hanging=420. The panel shows 0 for the original values.

**Export check** (Preserved): The first-line indent paragraph was changed to hanging; sample paragraphs with changed left indent: [1]

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C02/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): In the "Home → Paragraph indent" panel, first line is changed to 0, hanging to 2 em and left indent to 2 em, and the editor shows a hanging indent of 2 characters; but in the exported DOCX all indents of this paragraph are lost (no w:ind)

**Export check** (Not reflected): The first-line indent paragraph was not changed to hanging; sample paragraphs with changed left indent: none

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-after.webp)

[← C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md) · [C02-03 Line spacing →](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
