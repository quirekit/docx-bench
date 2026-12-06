# C05-02 Margins and gutter

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md

C05 Pages and sections · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the margins and gutter position
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and gutter match; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C05/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and the 1 cm left gutter both take effect, and body width and line breaks match Word

**Editing** (UI verdict: Partial): Page → Margins → Custom Margins can change top, bottom, left and right and apply them to the current section, but there are no settings for the gutter and its position

**Export check** (Partial): Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed)

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C05/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Page → Margins → More settings changed this section’s top margin to 3 cm and left margin to 3.5 cm, which takes effect; the margins dialog has no gutter option, so the gutter position cannot be changed (the original 1 cm gutter is kept)

**Export check** (Partial): Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed)

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C05/p04.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Margins and gutter match (there are also spread-out line numbers)

**Editing** (UI verdict: Editable): Format → Page Style → Page: left margin changed to 3 cm, gutter to 1.5 cm, and gutter position from Left to Top; the text area moves accordingly

**Export check** (Preserved): Margin changed: left; gutter width 567→850, gutter at top=True

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and gutter match

**Editing** (UI verdict: Editable): Layout → Margins → Custom Margins… changes the top margin to 3.5, left to 3 and gutter to 1.2 cm and sets it to top; export pgMar and settings gutterAtTop are correct.

**Export check** (Preserved): Margin changed: top, left; gutter width 567→680, gutter at top=True

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Margins and gutter match (space before the heading is slightly larger)

**Editing** (UI verdict: Partial): Layout → Margins → Custom Margins: change the top margin to 3 cm and the gutter to 1.5 cm, and the text area moves accordingly; the Page Setup dialog has no gutter position (left/top) option.

**Export check** (Partial): Margin changed: top; gutter width 567→850, gutter at top=False (gutter position not changed)

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Top, bottom, left and right margins and the 1 cm left gutter match, and the body text line width is the same as in Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Layout → Margins → Custom Margins changes the top and left margins to 3 cm, applying only to this section; the dialog has only top, bottom, left, right and "Normal / Mirror margins", with no gutter width or position.

**Export check** (Partial): Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed)

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Margins and gutter match (line spacing is tight)

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C05/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and gutter match; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Layout → Margins → Custom Margins: change the left margin to 90 pt and the top margin to 100 pt, and the gutter position from left to top.

**Export check** (Preserved): Margin changed: top, left; gutter width 567→567, gutter at top=True

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and gutter match

**Editing** (UI verdict: Partial): "File → Page setup" can change margins (top 1.46→1.2 in, left 1.1→1.3 in), but has no setting for the gutter and its position

**Export check** (Partial): Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed)

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Top, bottom and right margins take effect, but the 1 cm gutter is not counted, and the body text starts at 2.8 cm from the left

**Editing** (UI verdict: Editable): set /section[4] marginTop/marginLeft/marginGutter changes the margins and gutter width, and set / gutterAtTop=true moves the gutter to the top

**Export check** (Preserved): Margin changed: top, left; gutter width 567→850, gutter at top=True

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The product page screenshot captures only the lower half of the page, so margins and gutter cannot be checked

**Editing** (UI verdict: Partial): Right-click Section Settings and change the top margin to 120px and left margin to 113.4px; the text area changes accordingly, but the panel has no gutter setting.

**Export check** (Partial): Margin changed: top, left; gutter width 567→0, gutter at top=False (gutter position not changed)

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C05/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Continuous paper is uniformly laid out with 2.54 cm margins, so this section’s 3.7/2.6/2.8 cm margins and 1 cm gutter are not displayed; the round trip preserves margins and gutter

**Editing** (UI verdict: Partial): The "Page Setup" dialog on the right can change the top/left margins (after changing to 3.0 cm the text area changes accordingly), but there is no gutter setting; and the exported DOCX still has the original margins, so the change was not kept.

**Export check** (Not reflected): Margins and gutter are both the same as the original file

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-after.webp)

[← C05-01 Mixed paper sizes and orientations](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md) · [C05-03 Section break types →](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
