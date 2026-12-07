# C14-04 Combine characters (two lines in one)

> HTML: https://quirekit.github.io/docx-bench/en/probes/C14-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md

C14 Special Chinese typography · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text and brackets of combined characters (two lines in one)
- **Test file**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C14-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Missing | Unavailable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Missing | — | Preserved | — |
| [GenOffice](#genoffice) | Wrong | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | — | Lost | Lost |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; the brackets are slightly large (font substitution); round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C14/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Combine characters (two lines in one) does not take effect: shown as ordinary single-line text and the brackets are not shown either.

**Editing** (UI verdict: Unavailable): The combined text can be rewritten directly and its properties are kept, but it is shown as ordinary single-line text, and there is no entry for combine characters or its brackets.

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Combine characters with the four bracket types matches Word. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C14/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip the brace group is split into two paragraphs (ABCD separated from "双行")

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p04.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two lines of combined text are overprinted on the same line and cannot be read; the brackets are shown as a single line at body font size.

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Combine characters (two lines in one) does not take effect: shown as ordinary single-line text and the brackets are lost. Round trip: combine characters and the brackets are kept.

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two lines of combined text are pulled apart, placed above and below the body line with a gap between them; the brackets are shown as a single line at body font size and do not enclose the two lines, and the line spacing of the four lines is enlarged by nearly double. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Combine characters (two lines in one) does not take effect: all four groups are shown as ordinary single-line text and the brackets disappear. Round trip: combine characters is lost, the brackets disappear, and the text becomes ordinary single-line text.

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C14/p04.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Combine characters (two lines in one) does not take effect: shown as ordinary single-line text. Round trip: combine characters is lost and becomes a single line.

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either.

**Editing** (UI verdict: Unavailable): Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown. Text can be typed and changed, but there is no entry for combine characters, so the brackets cannot be changed.

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either.

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C14/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either. After the round trip, combine characters is lost and becomes ordinary text.

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown. After the round trip, combine characters is lost and becomes ordinary text.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

[← C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md) · [C14-05 Combine characters (merged characters) →](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
