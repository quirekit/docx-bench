# C10-01 Table of contents

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md

C10 Fields and references · Common

- **Display check**: Multilevel indents, leaders, page numbers and hyperlinks
- **Edit operation**: Add a heading, then update the table of contents
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, the table of contents content and line spacing are correct (double line spacing appears only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C10/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The table of contents multilevel indents, leaders, page numbers and entry line spacing match Word; the round trip matches the original file, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Editable): After adding a paragraph and setting it to "Heading 2" in the paragraph style box, the table of contents shows the new entry via "Insert → References → Table of Contents → Update Table".

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['适用范围', '新增小节']; appearing in the table of contents ['新增小节']

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C10/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The table of contents multilevel indents, dotted leaders and right-aligned page numbers match Word; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): After applying "Heading 2" to a new paragraph, the TOC tool's "Update entire table" shows the new entry; but the new heading is pushed alone to the next page in WPS Office (web), and the TOC page number still reads 1, so the display and the TOC disagree

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['新增小节']; appearing in the table of contents ['新增小节']

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The table of contents multilevel indents, dotted leaders and right-aligned page numbers match Word; the as-opened export is byte-identical to the original file; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, and other parts are unchanged

**Editing** (UI verdict: Editable): Press Enter at the end of this page and type "新增小节"; apply heading 2 from the In Document list of the styles pane, then References → Update Table, choosing "Update entire table"; a new level-2 entry appears in the table of contents, and export has the TOC2 entry and pStyle correct; the new heading does not automatically get a chapter number.

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['范围调整', '新增小节']; appearing in the table of contents ['新增小节']

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C10/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: After the round trip, the table of contents entries lose the dot leader and right-aligned page numbers.

**Editing** (UI verdict: Editable): After adding Heading 2 "新增小节" and right-clicking the table of contents → Update Table, the new entry appears and later numbers shift

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['新增小节', '目的（改）']; appearing in the table of contents ['新增小节', '目的（改）']

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p01.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): After adding heading 1.2 NEW (Heading 2 style) and using References → Update Table, the table of contents shows the new entry and keeps the indent and leader

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['NEWY', '范围Z']; appearing in the table of contents ['NEWY', '范围Z']

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Multilevel indents, dot leaders and right-aligned page numbers match Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Add a paragraph and set it to Heading 2 through the Styles pane; after References → Update Table, the new entry appears; but the automatic numbering of the original entries (1, 1.1, 1.2.1, etc.) is all lost

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['适用对象与范围', '1.3 新增小节']; appearing in the table of contents ['适用对象与范围', '1.3 新增小节']

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Line spacing of the whole document is tight (document grid), not downgraded

**Engine sample · edit**: Same as ONLYOFFICE: pressing Enter at the end of this page, typing NEW and applying "Heading 2", then Reference → Update table, makes "1.3 NEW" appear in the table of contents with a page number

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C10/p01.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C10/edit/C10-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Press Enter at the end of this page, apply "Heading 2" and type a new heading; References → Update Table → Update entire table, the table of contents shows the new entry with a page number

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['范围（修订）', '新增小节']; appearing in the table of contents ['新增小节']

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The round trip matches the original file, and "【已编辑】" appears only in the first paragraph.

**Editing** (UI verdict: Editable): Press Enter at the end of chapter 2, apply Heading 1 and type "新增标题"; after right-clicking the table of contents and choosing "Refresh table of contents", the new heading appears in the table of contents.

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['新增标题']; appearing in the table of contents ['新增标题']

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The table of contents leader displays as a solid line instead of dotted, the space between number and heading text is missing ("1概述"), and entry line spacing is larger; round trip saves as opened, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Partial): add paragraph style=2 adds a level 2 heading; after refresh (no Word on macOS, so the HTML fallback is used) rebuilds the table of contents, the new entry appears; but the rebuilt table of contents loses heading numbers, dotted leaders and page numbers

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['适用范围', '新增标题']; appearing in the table of contents ['适用范围', '新增标题']

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C10/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The table of contents multilevel indents, leaders and page numbers are correct; spacing before the body headings is small (not a checkpoint); the round trip matches the original file, and "【已编辑】" appears only in the first paragraph

**Editing** (UI verdict: Preserved only): A Heading 2 paragraph can be added, but the table of contents does not update with it, and neither the menu nor right-click has an update table of contents entry

**Export check** (Partial): Headings in the whole text 6→7; new headings ['1.3 新增标题']; appearing in the table of contents: none; the table of contents has no new entry

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C10/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The Word view is one continuous unpaginated sheet (not a downgrade); the table of contents shows multilevel indents, dotted leaders and page numbers, but the leaders end before the page numbers, page numbers are not right-aligned to the text area edge, entry line spacing is too large, and the text uses font substitution; after the round trip the TOC field is kept, but the indents of level 2 and 3 entries become smaller and the font size of level 1 entries becomes larger; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export

**Editing** (UI verdict: Partial): After setting a new paragraph as a level-2 heading, the TOC block's "Update Table" can add the new entry; but after the update all entries' page numbers become 1 (chapter 2 was originally on page 2), and the new heading has no 1.3 number either; the export is the same

**Export check** (Preserved): Headings in the whole text 6→7; new headings ['新增标题']; appearing in the table of contents ['新增标题']

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-after.webp)

[← C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md) · [C10-02 Caption →](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
