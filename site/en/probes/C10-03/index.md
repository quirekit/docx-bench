# C10-03 Cross-reference

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md

C10 Fields and references · Common

- **Display check**: Cross-references to heading numbers, captions and page numbers
- **Edit operation**: Insert a cross-reference, change the referenced heading, then update the reference
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Editable | Lost | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C10/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers, text, page numbers and caption references are all correct

**Editing** (UI verdict: Editable): Inserted a reference to “1.2 范围” via Insert → Reference → Cross-reference; after modifying the referenced heading, the reference text updates automatically.

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 3, of which text-type references updated: 2, still the old result: 1 (the existing reference is still the old result; fields are not updated in batch).

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C10/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers, text, page numbers and caption references are all correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): Neither the Insert tab nor the right-click menu has a cross-reference entry, the right-click menu has no update field either, and the exported REF field is preserved

**Export check** (Not reflected): Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0.

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Editable · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Cross-references to figure and table captions show Error: Reference source not found; still error text after the round trip.

**Editing** (UI verdict: Editable): Insert → Cross-reference → Heading inserts the number and text of 1.2; after changing the heading to "目的（改）", Tools → Update → Update All changes the reference to "1.2目的（改）" (the existing figure/table caption references still show Error: Reference source not found)

**Export check** (Preserved): Reference fields 7→9; bookmarks whose heading was changed: 3, of which text-type references updated: 2, still the old result: 0.

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p03.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers, heading text, page numbers and caption references are all correct

**Editing** (UI verdict: Partial): References → Insert Cross-reference can insert a "heading text" reference, exported as REF bookmark \h; after the referenced heading is changed to "范围调整", the new reference updates on the page, but in export the result is still the old text "范围", and select-all F9 does not update the existing REF fields either.

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 3, of which text-type references updated: 2, still the old result: 0.

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C10/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): References → Cross-reference can insert a heading text reference (XNEW); the heading number and caption number references update correctly to 1.3 and 表 2-4 after F9, but after the referenced heading is changed to NEWY and the range to Z, neither right-click Update Field nor select-all F9 updates the heading text reference.

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 3, of which text-type references updated: 2, still the old result: 0.

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Heading numbers, heading text, page numbers and figure/table caption references are all correct; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Insert → Cross-reference… can insert a REF field by heading text (automatically adding a _Ref bookmark to the heading), and the export is correct; but after changing the referenced heading "适用对象" to "适用对象与范围", Select All then F9 updates only the table of contents, the new reference still shows the old text, it does not update after reopening the file either, and the interface has no update-fields entry

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 2, of which text-type references updated: 1, still the old result: 0.

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C10/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): References → Cross-reference with type Heading and reference to heading text inserts a new reference to "1.2 范围"; after changing the heading to "范围（修订）", right-click Reference → Update Field updates the reference text accordingly.

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 2, of which text-type references updated: 2, still the old result: 1 (the existing reference is still the old result; fields are not updated in batch).

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Neither the Insert menu nor the right-click menu has "Cross-reference" or "Update Field" entries, so a cross-reference cannot be inserted nor updated after changing the heading; typing next to it is possible (not in the menu: Insert → Cross)

**Export check** (Not reflected): Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0.

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The quoted content and page numbers are correct, and line spacing is tight (not a checkpoint).

**Editing** (UI verdict: Partial): add --type field fieldType=ref name=_Ref190000101 hyperlink=true inserts a cross-reference, but the result is only the placeholder "«_Ref190000101»"; after the referenced heading is changed to "适用范围", refresh updates no REF result, and the original reference still shows "范围"

**Export check** (Preserved): Reference fields 7→8; bookmarks whose heading was changed: 3, of which text-type references updated: 1, still the old result: 1 (the existing reference is still the old result; fields are not updated in batch).

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C10/p03.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): The cross-reference text can be kept, but neither the Insert tab nor right-click has an entry for a cross-reference or updating fields

**Export check** (Not reflected): Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0.

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C10/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The referenced heading numbers, text, page numbers and captions are all correct (page numbers are the original cached values); after the round trip the display is consistent, but REF/PAGEREF fields are flattened into static text and the _Ref bookmarks are lost.

**Editing** (UI verdict: Preserved only): The cross-reference is displayed correctly but as static text; the UI has no entry for inserting a cross-reference or updating fields

**Export check** (Not reflected): Reference fields 7→0; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0.

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-after.webp)

[← C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md) · [C10-04 Hyperlinks and bookmarks →](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
