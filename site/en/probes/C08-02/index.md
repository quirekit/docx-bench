# C08-02 Wrapping style

> HTML: https://quirekit.github.io/docx-bench/en/probes/C08-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md

C08 Pictures and drawing · Common

- **Display check**: Square, tight, through, top and bottom, behind text, in front of text.
- **Edit operation**: Change square wrapping to top and bottom, drag the floating picture; the body text reflows accordingly
- **Test file**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C08-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Damaged | Preserved | Preserved |
| [Univer](#univer) | Pending review | Partial | Partial | Partial |
| [JitWord](#jitword) | Wrong | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The six wrapping types are correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C08/p02.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C08/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All six wrapping types take effect, and tight and through wrap along the circular outline

**Editing** (UI verdict: Partial): "Text wrapping" can change square to top and bottom, and the body text reflows, but a square or top-and-bottom picture returns to its original position when released after dragging; only pictures in front of text can be dragged.

**Export check** (Partial): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: none (only XML offsets are compared, so the reflow effect cannot be judged)

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Right-click "Text wrapping" and change to top and bottom; after dragging the floating picture, the body text reflows, and export is wrapTopAndBottom with the new position.

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C08/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The six wrapping types match Word

**Editing** (UI verdict: Editable): Right-click → Wrap → None (top and bottom): the body text moves below the picture; click once to select, then drag to move the picture, and the body text reflows accordingly.

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Square, top and bottom, behind text and in front of text are correct, but tight and through wrap around the rectangular bounding box and do not follow the circular outline, and the last line of the tight paragraph is pushed to the right by the wrap area of the circle below; the bold of "【…型】" is not shown.

**Editing** (UI verdict: Partial): After selecting the square-wrapped picture, Picture → Wrap Text changed it to top and bottom and the picture was dragged; the body text reflows accordingly; but after switching the wrapping the picture jumps away from its original position, and the exported vertical offset (about 3.5 cm) does not match the actual drag distance

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The six wrapping types match Word

**Editing** (UI verdict: Editable): Right-click → Wrap Text: change square to top and bottom, and the body text moves below the picture; drag the tight-wrap circle into the middle of a paragraph, and the text wraps around both sides.

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [2] (only XML offsets are compared, so the reflow effect cannot be judged)

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All six wrapping types take effect; tight and through wrap around the rectangular bounding box instead of the circular outline, and the distance between text and circle is too large; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Picture Format → Wrap Text → Top and Bottom can change square to top and bottom (the picture is also moved to the center); the tight-wrap circle can be dragged into the middle of a paragraph and the text reflows, but for a picture set to wrap on both sides, the left side is left empty and the text is laid out only on the right.

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [2] (only XML offsets are compared, so the reflow effect cannot be judged)

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: All six wrapping types take effect, but there is a large blank gap in the middle of the first line of the through wrapping

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C08/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All six wrapping types take effect; a large blank gap appears in the middle of the first line of the through wrapping; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Selected the square-wrapped picture, Layout → Wrap → Top and Bottom, and the body text moves below the picture; then dragged the picture to the lower right with the mouse, and the body text reflows accordingly

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The six wrapping types match Word

**Editing** (UI verdict: Editable): Dragging the square-wrapped floating picture (in-page position 96,168 → 346,208) reflows the body text wrapping (x of the paragraph's first text 229 → 97); then "More → Wrap text → Top and Bottom" changes it to top and bottom (x of the paragraph's first text → 97)

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two pictures behind text and in front of text jump to the top of the page and cover the heading and the first paragraph

**Editing** (UI verdict: Damaged): set picture wrap=topandbottom changes to top and bottom wrapping successfully; moving the picture with set hPosition=6cm does not remove the existing hAlign, so positionH contains both align and posOffset, which violates the schema (validate reports an error), and hAlign cannot be set

**Export check** (Preserved): The first picture wraps as wrapTopAndBottom; pictures with changed position/size: [1] (only XML offsets are compared, so the reflow effect cannot be judged)

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C08/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The product page screenshot captures only an enlarged part, so it cannot be judged; after export, the square, tight and through objects move to the page edge, and the positions of pictures behind text and in front of text shift

**Editing** (UI verdict: Editable): The wrap button on the picture floating toolbar changes square to Top and Bottom, and dragging the picture changes its position; the text reflows as top and bottom.

**Export check** (Not reflected): The first picture wraps as wrapSquare; pictures with changed position/size: none (only XML offsets are compared, so the reflow effect cannot be judged)

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C08/p02.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The square, tight and through pictures are all pushed to the left over the body text and the text does not wrap around them; the tight picture moves from the right side to the left, and the top-and-bottom picture is left-aligned instead of centered; behind text and in front of text are correct. After export, the tight picture moves to the left and the top-and-bottom picture is left-aligned.

**Editing** (UI verdict: Partial): The picture floating bar can change square to "block picture" (equivalent to top and bottom, the body text moves below the picture); a floating picture can be dragged to a new position, but the body text does not wrap around it and the picture covers the text, and export is wrapNone (tight/through wrapping was already lost).

**Export check** (Partial): The first picture wraps in line; pictures with changed position/size: [2, 3] (only XML offsets are compared, so the reflow effect cannot be judged)

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C08/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-after.webp)

[← C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md) · [C08-03 Positioning base →](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
