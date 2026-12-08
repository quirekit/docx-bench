# C06-03 Link to previous section and unlink

> HTML: https://quirekit.github.io/docx-bench/en/probes/C06-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md

C06 Headers, footers and page numbers · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Break the link of the second section's header to the previous section, edit it, then restore the link
- **Test file**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C06-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [WordCraft](#wordcraft) | Correct | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Linking and unlinking are both correct; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C06/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C06/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header of section 2 inherits section 1, and the footer is this section’s own content

**Editing** (UI verdict: Editable): In the section 2 header, clear "Link to previous" in "Header and Footer Options", type new text, and then link again; the result is correct.

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*QuireKit Classic display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C06/p05.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C06/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): In header editing state only a static “Same as previous” label is shown, with no entry to unlink or relink, and the link relationship is preserved in the export

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*WPS Office (web) display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C06/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C06/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header of section 2 inherits section 1, and the footer shows this section’s own content

**Editing** (UI verdict: Editable): On the Header & Footer tab, cleared “Link to Previous” and typed text, then re-checked it to restore the previous section’s header; run on its own, the export no longer has headerReference for that section, which inherits the previous section

**Export check** (Undecidable): There is no edit/export-ops.docx

*MROffice display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C06/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C06/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Linking and unlinking are both correct; after the round trip the last body line is distributed-aligned, and headers and footers are unchanged

**Editing** (UI verdict: Partial): After import, each section is an independent page style; the section 2 header can be edited directly without affecting section 1; there is no "Link to Previous" switch, so the link cannot be restored.

**Export check** (Partial): The header of section 2 differs from section 1 (unlinked and modified, but the link was not restored)

*LibreOffice display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The header linked to the previous section and the unlinked footer are both correct

**Editing** (UI verdict: Preserved only): Section 2 correctly inherits the header of section 1, but Insert → Header, the right-click menu and Page Setup have no “Link to Previous”, so neither unlinking nor relinking is possible

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*WordCraft display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header of section 2 inherits section 1, and the footer is this section’s own content; Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Double-click the section 2 header, then Header and Footer → clear "Link to Previous"; the header can then be edited separately ("【第二节已断开】" added, section 1 unchanged, kept on export). After unlinking, clicking "Link to Previous" again has no effect: the button stays unselected and the link cannot be restored.

**Export check** (Partial): The header of section 2 differs from section 1 (unlinked and modified, but the link was not restored)

*GenOffice display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C06/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Header link and footer unlink are both correct

*Euro-Office display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C06/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C06/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Linking and unlinking are both correct; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Double-click the section 2 header, clear Header and Footer → Link to Previous, and add text at the end of the header; section 1 is unaffected. Checking Link to Previous again restores the section 2 header to match section 1.

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*ONLYOFFICE display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Linking and unlinking are both correct

**Editing** (UI verdict: Editable): After unlinking the header of section 2 (marked Same as previous) with “Options → Unlink from previous” and editing it: the section 1 header is “C06-03 第一节页眉（第二节链接到本节）” and section 2 is “4（第二节断开后修改）C06-03 第一节页眉（第二节链接到本节）”; after relinking with “Options → Link to previous”, section 2 is “C06-03 第一节页眉（第二节链接到本节）”

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*docx-editor display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p05.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The header of section 2 inherits section 1 and the footer is this section’s own; an extra blank page p06 appears before the section

**Editing** (UI verdict: Editable): add /section[4] --type header type=default breaks the link to the previous header of the second section and writes new text (the middle screenshot is unlinked), and remove on that header restores "Link to previous"

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*OfficeCLI display (p06-p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C06/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C06/p07.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C06/p08.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Linking and unlinking are both correct

**Editing** (UI verdict: Editable): On the Header & Footer tab, Link to previous is cleared, text is typed into the second section's header, and Link to previous is checked again; the change is kept in both display and export

**Export check** (Partial): The link is restored, but changes remain in section 1 header.even and section 2 header.even

*Univer display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C06/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C06/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The headers and footers of sections 1 and 2 are both not displayed, so linking and unlinking cannot be shown; preserved in the round trip

**Editing** (UI verdict: Unavailable): Continuous view has only one header layer and one footer layer, headers and footers of sections 1 and 2 are both not displayed, and there is no “Link to previous” switch

**Export check** (Undecidable): The header of section 2 inherits section 1 with no leftover, same as the original file; XML cannot distinguish “unlinked, modified, then relinked” from “no operation”, so the operation screenshots are needed

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-after.webp)

[← C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md) · [C06-04 Page number format and restart →](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
