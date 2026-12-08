# C04-07 Tab and space after the number

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md

C04 Numbering and lists · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the tab after the number to a space and change the tab stop position
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four kinds of separators and the line-break alignment are consistent. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C04/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The default tab, the individual 42 pt tab stop (first line 42 pt, wrapped lines 63 pt), space after number, and no-separator groups all match Word

**Editing** (UI verdict: Partial): Custom numbering → Indent → After number can change the tab to a space; but the dialog has no tab stop position for the number, the tab stop is not visible in the paragraph “Tabs…” dialog either, and the tab stop position cannot be changed

*QuireKit Classic display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C04/p07.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C04/p08.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The first line of text in the group with only a 42 pt tab stop set lands at 63 pt (the custom tab stop is ignored); the groups with the default tab character, spaces and no separator are correct

*MROffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The four kinds of separators are consistent; after the round trip the line-breaking positions of the body text change slightly (punctuation compression), while tab and indent positions are unchanged.

*LibreOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*WordCraft display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p07.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four kinds of separators and the line-break alignment are consistent; each line breaks one character earlier than in Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C04/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The four kinds of separators and the line-break alignment are consistent.

*Euro-Office display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C04/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four kinds of separators and the line-break alignment are consistent. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

*ONLYOFFICE display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p07.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no entry to set the character after the number (tab/space); the paragraph dialog can change tab stops but does not cover the separator after the number; typing next to it is possible

*docx-editor display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p07.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Number position and hanging indent are both wrong: with the tab suffix the numbers shift right and wrapped lines do not align with the text, and with the “no separator” suffix the numbers are far from the left margin

*OfficeCLI display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C04/p07.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four kinds of separators are correct; the body text does not wrap, so line-break alignment cannot be checked (character width differences).

*Univer display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C04/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The default tab and no-separator groups are correct; in the group with the individual 42 pt tab stop the first-line text falls at 63 pt, and the “space after number” group is still displayed with a tab and hanging indent; after the round trip the custom 42 pt tab stop is lost and the first-line text falls at about 60 pt

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C04/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

[← C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md) · [C05-01 Mixed paper sizes and orientations →](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
