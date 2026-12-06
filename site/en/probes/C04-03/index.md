# C04-03 Heading numbering linked to heading styles

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md

C04 Numbering and lists · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change a body paragraph to Heading 2; it gets a heading number automatically
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Damaged | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbering takes effect, but there is an extra gap between "第" and the digit in "第 1 章"; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "第1章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; the level 2 heading takes two lines on the grid, so the paragraph spacing is larger than in Word (document grid, see C05-05); font substitution

**Editing** (UI verdict: Editable): Changing a body paragraph to "Heading 2" in the paragraph style box automatically gives it number 1.3, and later headings are not affected

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; numbering and style linkage are correct; "第2章" is pushed to the next page (pagination difference not counted); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Home → Styles drop-down changes the body paragraph to Heading 2, automatically shown as 1.3; export pStyle is Heading 2 and the numbering comes through the style; after the change, this group of headings is pushed to the next page as a whole.

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*WPS Office (web) display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C04/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C04/p04.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Heading numbers are correct; level-2 headings take two lines per the grid, and spacing between paragraphs is larger than in Word (document grid)

**Editing** (UI verdict: Editable): Styles → Heading 2 changes a body paragraph to Heading 2, and it automatically gets numbering 1.3

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "第1章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; the Chinese characters "第" and "章" in the numbering are not bold

**Editing** (UI verdict: Editable): "Heading 2" in the ribbon style gallery applies only the built-in look and carries no numbering; applying heading 2 instead from "In the document" in the styles pane makes the new heading automatically numbered 1.3

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Heading spacing is larger than Word's (document grid)

**Editing** (UI verdict: Editable): Home → Style gallery changes the body paragraph to "Heading 2" and it automatically gets number 1.3, and the Navigation pane updates accordingly.

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "第 1 章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; but there is extra space between "第" and the number, and the Chinese in headings is not bold; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): After applying "Heading 2" in the Styles pane, the paragraph gets the heading font but not the style-linked automatic numbering (should be 1.3)

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Heading numbers are correct; font substitution

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C04/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers are correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Home → Style gallery: choose "Heading 2" and the paragraph automatically gets the heading number 1.3.

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers are generated correctly, but the "第1章" number is not bold

**Editing** (UI verdict: Partial): Changing a body paragraph to Heading 2 from the style list gives the paragraph start the number "目标"

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers are generated correctly, but the number is not bold, the font differs, and the gap after the number is wider

**Editing** (UI verdict: Editable): set paragraph style=2 (Heading 2): the paragraph automatically gets the numbering 1.3 linked to the heading style

**Export check** (Preserved): This paragraph has heading level 2 and numbering “%1.%2”

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C04/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Damaged): Applying Heading 2 to a body paragraph gives only heading spacing, with no number and no heading font, and the preceding "1.2 目标" is renumbered as "1.1"

**Export check** (Partial): This paragraph has heading level 2 and no numbering (a heading style is applied but there is no numbering)

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C04/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "第1章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; but the whole line of Chinese in Heading 1 "第1章 概述" is not shown as bold (HeiTi at regular weight); the number digits are in a light weight (font substitution)

**Editing** (UI verdict: Partial): The "Home → paragraph type drop-down" can change a body paragraph to a level 2 heading (exported as Heading2), but in the editor this paragraph neither gets the "1.3" heading number nor changes to the heading look

**Export check** (Partial): This paragraph has heading level 2 and no numbering (a heading style is applied but there is no numbering)

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-after.webp)

[← C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md) · [C04-04 Continue numbering and restart →](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
