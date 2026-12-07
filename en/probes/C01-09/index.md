# C01-09 Emphasis mark

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md

C01 Character formatting · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Add an emphasis mark to a piece of text
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-09.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Wrong | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Preserved only | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | Unavailable | Lost | Lost |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Missing | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Missing | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C01/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Dot-type emphasis marks are correct, and comma-type emphasis marks are not displayed

**Editing** (UI verdict: Editable): Format Settings → Text → Emphasis mark choose "Dot"; the comma-shaped emphasis mark changes to a dot

**Export check** (Partial): Only the type of the existing emphasis-mark text was changed (dot); it was not added to new text.

*QuireKit Classic display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Partial): The Home tab, the right-click → Font panel and the underline styles have no emphasis mark entry; it can only be copied with Format Painter from existing emphasis-mark text, and export is em=dot.

**Export check** (Preserved): Added emphasis marks on 7 characters, type dot

*WPS Office (web) display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C01/p09.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Dot-type emphasis marks are drawn above the characters (Word: below)

**Editing** (UI verdict: Editable): Format → Character → Font Effects → Emphasis mark: choosing Dot, placed above or below the text; exported as w:em dot

**Export check** (Preserved): Added emphasis marks on 4 characters, type dot

*LibreOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p09.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The comma-style emphasis mark sits a little far from the character

**Editing** (UI verdict: Editable): Choose "点" (dot) in the emphasis mark drop-down of the font dialog; the page shows a dot under each character. Export writes underDot (the sample was originally dot); it is still an emphasis mark.

**Export check** (Preserved): Added emphasis marks on 10 characters, type underDot

*MROffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C01/p09.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Dot-type emphasis marks are drawn above the characters (Word: below), and comma-shaped emphasis marks are drawn as small dots above the characters

**Editing** (UI verdict: Preserved only): Dot-type emphasis marks display correctly; neither the ribbon, the Font dialog (⌘D) nor the right-click menu has an emphasis mark entry, so an emphasis mark cannot be added

**Export check** (Not reflected): There is no way to add an emphasis mark or change its type

*WordCraft display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Dot-type emphasis marks are below the characters and comma-type above, matching Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Font… → choose "点" (dot) in the emphasis mark drop-down to add a dot emphasis mark to the paragraph "着重号与 Word 一致"; a dot under each character is shown and export is em dot.

**Export check** (Preserved): Added emphasis marks on 10 characters, type dot

*GenOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Dot-type and comma-type emphasis marks are both not displayed; round trip: dot-type and comma-type emphasis marks are lost

*Euro-Office display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C01/p09.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither kind of emphasis mark is shown; round trip: the emphasis marks are lost

**Editing** (UI verdict: Unavailable): Emphasis marks are not displayed; neither the Home tab nor Advanced Paragraph Settings → Font has an emphasis mark setting, so it cannot be changed

**Export check** (Not reflected): There is no way to add an emphasis mark or change its type

*ONLYOFFICE display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Neither kind of emphasis mark is shown (still kept in the round trip)

**Editing** (UI verdict: Unavailable): Emphasis marks themselves are not displayed, and neither the Format menu, toolbar nor right-click menu has an emphasis mark entry

**Export check** (Not reflected): There is no way to add an emphasis mark or change its type

*docx-editor display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Dot-type emphasis marks are drawn above the characters (Word: below), and comma-type are correct

**Editing** (UI verdict: Editable): set run em=dot adds a dot emphasis mark to the label text "着重号（逗号）："

**Export check** (Preserved): Added emphasis marks on 8 characters, type dot

*OfficeCLI display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C01/p09.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Neither kind of emphasis mark is shown; the emphasis marks are lost after the round trip

**Editing** (UI verdict: Unavailable): Emphasis marks are not displayed, and neither the Home tab, right-click menu nor the paragraph handle menu has an emphasis mark entry

**Export check** (Not reflected): There is no way to add an emphasis mark or change its type

*Univer display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Dot-type and comma-type emphasis marks are both not displayed; the export contains no emphasis marks

**Editing** (UI verdict: Unavailable): Neither the imported dot-style nor the comma-style emphasis marks are shown; the underline and case drop-downs on "Home" and the ribbons have no entry for emphasis marks.

**Export check** (Not reflected): There is no way to add an emphasis mark or change its type

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-after.webp)

[← C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md) · [C01-10 Hidden text →](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
