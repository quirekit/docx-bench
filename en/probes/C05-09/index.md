# C05-09 Text watermark and picture watermark

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md

C05 Pages and sections · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the watermark text and delete the picture watermark
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-09.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Wrong | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | Partial | Partial | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Partial | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Damaged | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Pending review | Unavailable | Partial | Partial |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text watermark and washout picture watermark match; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p16-p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS Office (desktop) p16](https://quirekit.github.io/docx-bench/img/wps/C05/p16.webp)
- ![WPS Office (desktop) p17](https://quirekit.github.io/docx-bench/img/wps/C05/p17.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text watermark and washout picture watermark both match Word

**Editing** (UI verdict: Partial): Page → Watermark can change the text to “严禁复制”, but when changing the text “Apply to current section” is unavailable and it can only apply to the whole document, and the picture-watermark pages are also replaced by the text watermark; removing the watermark can apply to the current section, and the two cannot each be applied to this section only

**Export check** (Partial): Text watermark ['内部资料']→['严禁复制']; the picture page has no picture watermark and has a text watermark overlaid on it

*QuireKit Classic display (p15-p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)
- ![QuireKit Classic p16](https://quirekit.github.io/docx-bench/img/classic/C05/p16.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Page → Watermark → Custom text watermark applied to this section, double-clicked the header to select the picture watermark and deleted it; both changes take effect in the export

**Export check** (Preserved): Text watermark ['内部资料']→['内部资料修订版']; the picture page has no picture watermark

*WPS Office (web) display (p16-p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS Office (web) p16](https://quirekit.github.io/docx-bench/img/kdocs/C05/p16.webp)
- ![WPS Office (web) p17](https://quirekit.github.io/docx-bench/img/kdocs/C05/p17.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The text watermark and washout picture watermark match

**Editing** (UI verdict: Partial): Format → Watermark does not recognize the Word watermark (the text is empty; only a new watermark can be added); instead, select the watermark shape in the header through Drawing objects in the Navigation pane, double-click and change the text to "严禁外传"; a picture watermark is likewise selected and then deleted

**Export check** (Preserved): Text watermark ['内部资料']→['严禁外传']; the picture page has no picture watermark

*LibreOffice display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p14.webp)
- ![LibreOffice p15](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p15.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text watermark and picture watermark display in this section (the text watermark is small), but the text watermark spreads to every page of the other sections, including the page in C05-10 cut off by an empty header

**Editing** (UI verdict: Partial): The Design → Watermark dialog can change the text watermark to “机密文件”, but it is a document-level setting, so the export writes that text watermark into all headers and also overlays text on the picture-watermark pages; the picture watermark cannot be selected by click, double-click or right-click in header mode, so it cannot be edited

**Export check** (Partial): Text watermark ['内部资料']→['机密文件']; the picture page still has the picture watermark and has a text watermark overlaid on it

*MROffice display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![MROffice p15](https://quirekit.github.io/docx-bench/img/mroffice/C05/p15.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The text watermark and washout picture watermark are themselves correct, but the text watermark spreads to every page of the document (including the picture watermark page and the C05-10 section whose header is empty); after the round trip the text watermark in Word is only two very faint diagonal lines and appears on every page of the document, and the picture watermark is preserved

**Editing** (UI verdict: Editable): Design → Watermark → Custom Watermark changed the text to “仅供评测”; double-clicked the header to select the picture watermark and deleted it with the Delete key

**Export check** (Partial): Text watermark ['内部资料']→['仅供评测']; the picture page has no picture watermark and has a text watermark overlaid on it

*WordCraft display (p15-p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![WordCraft p16](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p16.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The tilted semi-transparent text watermark and the washed-out picture watermark match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Design → Watermark: “Remove Watermark” and “Custom Watermark…” both apply to the whole document, not this section; after deleting and then inserting the text watermark “已改水印”, the picture watermark is deleted and the text is changed, but the new text watermark is added both to the original picture-watermark pages and to other sections; the dialog does not read the existing watermark, and the watermark object cannot be selected in header editing state either

**Export check** (Partial): Text watermark ['内部资料']→['已改水印']; the picture page has no picture watermark and has a text watermark overlaid on it

*GenOffice display (p15-p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)
- ![GenOffice p16](https://quirekit.github.io/docx-bench/img/genoffice/C05/p16.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The text watermark is correct; the picture watermark is not washed out, shows in the original dark colors, and gains a black border; round trip: the text watermark is preserved, the picture watermark's washout effect is lost and it shows in the original dark colors

*Euro-Office display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C05/p14.webp)
- ![Euro-Office p15](https://quirekit.github.io/docx-bench/img/euro-office/C05/p15.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p15.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The text watermark is correct; the picture watermark is not washed out and shows in the original dark colors; round trip: the text watermark is preserved, the picture watermark's washout effect is lost

**Editing** (UI verdict: Partial): Double-click the header to edit it. Select the "内部资料" WordArt watermark in the middle of the page and change it to "绝密资料"; only this section is affected. Then enter the header of the picture-watermark page, select the picture watermark and delete it with Delete. Layout → Watermark → Custom Watermark recognizes the text watermark, but a text change is applied to all sections of the document, and it does not recognize the picture watermark; it can only be edited directly in the header.

**Export check** (Preserved): Text watermark ['内部资料']→['绝密资料']; the picture page has no picture watermark

*ONLYOFFICE display (p14-p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![ONLYOFFICE p15](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p15.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text watermark and washout picture watermark match

**Editing** (UI verdict: Damaged): "Insert → Watermark" can change the text watermark "内部资料" to "内部资料（已改）", but the dialog acts on the whole document: after the change, new text watermarks appear on pages 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 and 17 (the original has only a text watermark on page 15 and a picture watermark on page 16), and the picture watermark is replaced with a text watermark (opening the dialog on the picture watermark page shows a text watermark, option number 2); after choosing "No watermark" on the picture watermark page, all watermarks disappear together (pages still showing the new watermark: none)

**Export check** (Partial): Text watermark ['内部资料']→[]; the picture page has no picture watermark (the text watermark was not changed to the new text)

*docx-editor display (p15-p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)
- ![docx-editor p16](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p16.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text watermark "内部资料" appears on all pages before this section, and the picture watermark page (p25) has neither the picture watermark nor the text watermark

**Editing** (UI verdict: Partial): set /watermark text=保密资料 changes the text watermark; remove /watermark deletes the text watermark and the picture watermark together, and the picture watermark has no separate path, so the source must be changed: raw-set /header[1] deletes the run containing w:pict

**Export check** (Preserved): Text watermark ['内部资料']→['保密资料']; the picture page has no picture watermark

*OfficeCLI display (p01-p25)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Unavailable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The product page screenshot is cut off, so the watermark cannot be checked; after export the text watermark becomes large unrotated text beside the heading, and the picture watermark moves to the top left corner of the page and covers the body text

**Editing** (UI verdict: Unavailable): After double-clicking the header, the text watermark can only be selected as a picture, and the floating toolbar has no entry for editing its text. The picture watermark is still there after selecting it and pressing Delete, and is still there on export. Export lost the text watermark.

**Export check** (Not reflected): Text watermark ['内部资料']→[]; the picture page still has the picture watermark

*Univer display (p37-p38)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Neither the tilted text watermark "内部资料" nor the washed-out picture watermark is shown; both watermarks are kept in the round trip

**Editing** (UI verdict: Unavailable): Both the imported text watermark and picture watermark are not shown; "Page Setup → Watermark Settings" has the watermark enabled as off, does not recognize the imported watermarks, and the watermark text cannot be changed nor the picture watermark deleted.

**Export check** (Not reflected): Text watermark ['内部资料']→['内部资料']; the picture page still has the picture watermark

*JitWord display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-after.webp)

[← C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md) · [C05-10 Page background color →](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
