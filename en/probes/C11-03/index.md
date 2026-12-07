# C11-03 Endnote position

> HTML: https://quirekit.github.io/docx-bench/en/probes/C11-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md

C11 Footnotes and endnotes · Common

- **Display check**: End of section and end of document
- **Edit operation**: Add an endnote and change the endnote position to end of section
- **Test file**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C11-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [MROffice](#mroffice) | Wrong | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C11/p07.webp)
- ![WPS Office (desktop) p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C11/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C11/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section-end endnotes i, ii and the document-end endnote iii are positioned correctly, the new section starts on a new page, and the line height of the endnote reference lines is normal

**Editing** (UI verdict: Editable): Added an endnote via Insert → Notes → Endnote, and in the “Footnotes and Endnotes” sidebar changed the endnote position to “End of section” and applied it; the document settings update accordingly.

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*QuireKit Classic display (p06, p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C11/p06.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C11/p09.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The endnotes follow the end of the section, and lowercase Roman numeral numbering is correct. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Partial): Insert → Footnote/Endnote dropdown → Insert Endnote adds the iii-th endnote and the export preserves it, but the endnote settings dialog has only number format, numbering method and apply-to scope, and no position (end of section / end of document) option

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C11/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: After the round trip, the end-of-section endnotes i and ii are moved to the end of the document.

**Editing** (UI verdict: Editable): The inserted endnote "新增尾注" is numbered iii and placed at the end of this section; Format → Section → Options → Footnotes/Endnotes has a "Collect at end of section" switch, checked for this section

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*LibreOffice display (p06-p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p09.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section-end endnotes i, ii do not appear at the end of this section (p06 has no endnotes) and are placed at the end of the whole text together with iii

**Editing** (UI verdict: Partial): References → Insert Endnote inserts a new endnote reference in the body, but the cursor does not enter the endnote area, text typed afterwards lands in the body, and the new endnote content in export is empty; the Footnote and Endnote settings dialog can switch the endnote position between "end of section / end of document", and after changing to end of document, export endnotePr pos is docEnd.

**Export check** (Partial): Endnote references 2→3 (with an empty endnote); position sectEnd→docEnd; the position is not end of section; the new endnote is empty.

*MROffice display (p06, p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C11/p09.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): References → Insert Endnote adds an endnote (nen), and the following numbers shift to iii and iv; in the Footnote and Endnote dialog, changing the endnote position from end of section to end of document moves this section's endnotes to the end of the document.

**Export check** (Partial): Endnote references 2→3; position sectEnd→docEnd; the position is not end of section.

*WordCraft display (p06-p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p06.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p09.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section-end endnotes i, ii are positioned correctly; the document-end endnote iii is drawn in the margin area above the body text on the last page (with a separator, in a sans-serif font), placed before the body text instead of after it; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Insert → Footnote…: choose "Endnote" with position "End of section", insert, and type the endnote text in the dialog; the new endnote is numbered iii and shown after the two endnotes at the end of this section; the exported endnote 4 and sectEnd settings are both correct

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*GenOffice display (p06, p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C11/p09.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Section-end endnotes i, ii and the document-end endnote iii are positioned correctly, but an extra blank page (p07) appears before this probe; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade)

*Euro-Office display (p08-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C11/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The endnote position is correct, but there is an extra blank page before this probe. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): References → Footnotes drop-down → Insert Endnote adds an endnote; in note settings choose endnotes and change the position to "End of document", and the endnotes move to the end of the document; changing back to "End of section", the endnotes return to the end of this section.

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*ONLYOFFICE display (p07-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Using "Insert → Insert Endnote" adds an endnote successfully; in the endnote area, "Options → Footnote & Endnote Properties" changes the endnote position to end of document and the endnote moves out of this section, then changing back to end of section returns the endnote to the end of this section

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*docx-editor display (p06, p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p09.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section-end endnotes i, ii are not placed at the end of this section and are piled up at the end of the document together with endnote iii

**Editing** (UI verdict: Partial): add --type endnote adds an endnote at the end of a paragraph; the endnote position can only be written to the section properties with set /section[3] endnotePr.pos=sectEnd, and the document-level endnote position that Word reads (settings) has no corresponding property, so only raw-set works

**Export check** (Preserved): Endnote references 2→3; position sectEnd→sectEnd.

*OfficeCLI display (p25, p47)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![OfficeCLI p25](https://quirekit.github.io/docx-bench/img/officecli/C11/p25.webp)
- ![OfficeCLI p47](https://quirekit.github.io/docx-bench/img/officecli/C11/p47.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Section-end endnotes i, ii and the document-end endnote iii are positioned correctly, and the new section starts on a new page

**Editing** (UI verdict: Preserved only): Endnotes are displayed and kept, but neither the Insert tab nor the right-click menu has an entry for inserting endnotes or setting the endnote position.

**Export check** (Not reflected): Endnote references 2→2; position sectEnd→sectEnd.

*Univer display (p05, p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C11/p05.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C11/p07.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Section-end endnotes i, ii and the document-end endnote iii and their reference marks are all not displayed; the export contains no endnotes.xml, and all endnotes are lost

**Editing** (UI verdict: Unavailable): Neither section-end nor document-end endnotes are displayed, and there is no entry to insert endnotes or set the endnote position

**Export check** (Not reflected): Endnote references 2→0; position sectEnd→docEnd; the position is not end of section.

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-after.webp)

[← C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md) · [C11-04 Footnote separator and continuation separator →](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
