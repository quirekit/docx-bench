# C11-01 Footnote number format and per-page restart

> HTML: https://quirekit.github.io/docx-bench/en/probes/C11-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md

C11 Footnotes and endnotes · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Add a footnote; later numbers update; change the footnote number format
- **Test file**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C11-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Wrong | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Partial | Partial | — |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C11/p01.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C11/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Circled numbering and per-page restart are correct, and lines containing footnote references no longer grow taller; the round trip matches the original file, and "【已编辑】" appears only in the first paragraph.

**Editing** (UI verdict: Editable): After the citation, add a footnote via "Insert → Note → Footnote" and type the content; then in the "Footnotes and Endnotes" side panel change the number format to a, b, c and apply; the following footnotes renumber.

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→lowerLetter

*QuireKit Classic display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C11/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C11/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Circled-number numbering and per-page restart are correct. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): After inserting a footnote before the first citation, the following numbers shift; the footnote settings change the number format to A,B,C, and export is upperLetter with restart on each page kept.

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→upperLetter

*WPS Office (web) display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C11/p01.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C11/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Restart every page takes effect, but footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled digits, and the footnote text size is larger than in Word; the as-opened export is byte-identical to the original file, "【已编辑】" appears only at the end of the first line's heading, and nothing else is changed

**Editing** (UI verdict: Partial): After dragging to select to "第二处引用" and using References → Insert Footnote, the new footnote on the page is numbered 2 and later ones shift; Footnote and Endnote settings change the number format to a, b, c and keep restart every page, and the exported numFmt lowerLetter is correct; but in the export the new footnote's reference points to an empty footnote (id 13), the text lands in id 14 which has no reference, and the format list lacks the original's circled digits

**Export check** (Partial): Footnote references 5→6 (with an empty footnote); number format decimalEnclosedCircleChinese→lowerLetter; the new footnote is empty

*MROffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C11/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Page 2 is not renumbered and shows ④⑤; after the round trip the footnotes follow the body text in mid-page, and page 2 still shows ④⑤

**Editing** (UI verdict: Partial): Insert → Footnote and Endnote → Footnote; the new footnote is numbered 2 and later ones shift to 3, 4; Tools → Footnote and Endnote settings change the number format, the interface shows 1, 2, 3, but the export is decimalFullWidth (full-width digits); restart every page had already become per section on opening (the unedited export is the same)

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→decimalFullWidth

*LibreOffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p02.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Circled numbering and per-page restart are correct, but the numbers in the body and footnote area are not superscript and are shown at body font size.

**Editing** (UI verdict: Editable): References → Insert Footnote adds a footnote and the following numbers shift to ③④; after the Footnote and Endnote dialog changes the number format to a, b, c, all footnotes update (the list has no circled numbers, and the original format is shown as empty).

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→lowerLetter

*WordCraft display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Restart every page takes effect, but footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled digits; line spacing in the footnote area is slightly larger; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): References → Insert Footnote adds a footnote before the original footnote, and the following numbers shift to 2, 3, 4; right-click footnote → Footnote and Endnote Options changes the number format to a, b, c and applies it; the new footnote text is saved but is not shown at the bottom of the page.

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→lowerLetter

*GenOffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C11/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled numerals (per-page restart is correct); round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade)

**Engine sample · edit**: Same as ONLYOFFICE: after Reference → Footnote inserts a new footnote, the numbering follows on; the note setting changed to i, ii, iii and applied to the whole file takes effect; but the original enclosed numbers are shown as 1, 2, 3, and the format field in the settings box shows "15"

*Euro-Office display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C11/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C11/p02.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C11/edit/C11-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled numerals; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): References → Footnotes → Insert Footnote can add a footnote, and the following numbers shift; note settings take effect after changing the number format to i, ii, iii with restart each page (when "Apply changes to" is set to "Current section", it actually changed the last section of the document; "Whole file" must be chosen). But the original circled-number format is not shown (shown as 1, 2, 3), the format field in the settings box shows "15" and the numbering field shows "每节重编行号", and the format list has no circled numbers, so the original format cannot be restored.

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→lowerRoman

*ONLYOFFICE display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The round trip matches the original file, and "【已编辑】" appears only in the first paragraph.

**Editing** (UI verdict: Editable): After the second citation, add a footnote with "Insert → Insert Footnote"; the following footnotes change to ③④ in turn. In the footnote area, "Options → Footnote & Endnote Properties" changes the number format to I, II, III and the footnote numbers change accordingly.

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→upperRoman

*docx-editor display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the preview the same set of footnotes appears more than ten times, numbered with Arabic numerals and not restarted per page (page 2 shows 4, 5); the preview has 47 pages, mostly blank; saved unchanged in the round trip, and 【已编辑】 appears only in the first paragraph

**Editing** (UI verdict: Editable): add --type footnote adds a footnote (the reference mark is added at the end of the paragraph), and set /section[1] footnotePr.numFmt=lowerRoman changes the footnote number format (the product's own HTML preview does not show the number format; w:numFmt=lowerRoman was checked in the exported XML)

**Export check** (Preserved): Footnote references 5→6; number format decimalEnclosedCircleChinese→lowerRoman

*OfficeCLI display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C11/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C11/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Footnote numbers are shown as Arabic numerals 1, 2, 3 (should be circled numerals ①②③), and per-page restart is correct; 7 pages in total (Word: 9 pages); round trip matches the original file, and 【已编辑】 appears only in the first paragraph

**Editing** (UI verdict: Unavailable): Footnote numbers are shown as 1, 2, 3 instead of ①②③, and neither the Insert menu nor right-click has an entry to insert or edit footnotes

**Export check** (Not reflected): Footnote references 5→5; number format decimalEnclosedCircleChinese→decimalEnclosedCircleChinese

*Univer display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C11/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The Word view is one continuous unpaginated sheet (not a downgrade); footnote reference marks in the body and footnotes at the page bottom are all not shown; in the export, footnote references and footnote content are all lost (footnotes.xml keeps only the separators); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export

**Editing** (UI verdict: Unavailable): After import, footnote references and footnote content are all lost, and the interface (Insert, Review and other tabs) has no entry for inserting footnotes or setting the number format; export has no footnoteReference.

**Export check** (Not reflected): Footnote references 5→0; number format decimalEnclosedCircleChinese→decimalEnclosedCircleChinese

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-after.webp)

[← C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md) · [C11-02 Long footnote continued across pages →](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
