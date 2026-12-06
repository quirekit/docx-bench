# C01-11 All caps and small caps

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-11/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-11/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-11/index.md

C01 Character formatting · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Set a passage of text to small caps
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-11.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C01/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Text → tick "Small caps"

*QuireKit Classic display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C01/p11.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-11-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

*WPS Office (web) display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C01/p11.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*LibreOffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p11.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

Not tested on this probe.

*MROffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C01/p11.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*WordCraft display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p11.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C01/p11.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C01/p11.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p11.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no all caps / small caps entry, and the Word shortcut ⌘⇧K does not work either (small-caps); typing next to it is possible

*docx-editor display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p11.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

Not tested on this probe.

*OfficeCLI display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C01/p11.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

Not tested on this probe.

*Univer display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C01/p11.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

Not tested on this probe.

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p11.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

[← C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md) · [C01-12 Text effects →](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
