# C14-02 Enclosed characters

> HTML: https://quirekit.github.io/docx-bench/en/probes/C14-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md

C14 Special Chinese typography · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text and shape of enclosed characters
- **Test file**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C14-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Missing | Unavailable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Missing | — | Lost | — |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | — | Partial | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Missing | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Partial | Partial |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Enclosed characters and combined characters are correct (font substitution). Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C14/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosed characters are not shown at all (empty after "缩小文字型/增大圈号型").

**Editing** (UI verdict: Unavailable): Enclosed characters (EQ field) are shown as blank; double-clicking offers no edit entry, and the ribbon has no enclosed characters command either.

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Both the shrink-text and the enlarge-circle enclosed characters are correct; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C14/p02.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: The enclosed characters are not shown; the enclosed characters are lost after the round trip.

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p02.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p02.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosed characters are combined wrongly: "①②㊊" merges into one large circle "12甲" and "③㊝" merges into "3优"; the size and position of the enclosures both differ from Word.

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The enclosures are drawn about 30% larger than in Word, and adjacent enclosures touch. Round trip: the enclosed structure is kept, but the font size settings of the enclosure and character are lost, so the enclosure shrinks and the characters overflow it.

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosure shapes (circle, square, triangle, diamond) and combined characters are correct, but the enclosures are generally too large: the circle for shrunk text exceeds the body text height, and the triangle and diamond are clearly larger than in Word, with the inner characters smaller. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The enclosed characters are not shown at all.

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C14/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosed characters are not shown at all. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p02.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosed characters are not shown at all.

**Editing** (UI verdict: Unavailable): The enclosed characters are not shown at all (empty after "缩小文字型："); the text in the enclosure and the enclosure shape cannot be changed, and there is no entry for enclosed characters; typing next to it works.

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The enclosed characters are not shown at all.

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C14/p02.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The enclosed characters are not shown at all; after the round trip the enclosures are still there, but the position of "优", "急" and "秘" relative to the enclosures shifts slightly down.

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C14/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p02.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The enclosed characters are not shown at all (empty after "缩小文字型/增大圈号型"); the enclosed characters are lost after the round trip.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

[← C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md) · [C14-03 Horizontal in vertical →](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
