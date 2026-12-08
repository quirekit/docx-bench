# C14-03 Horizontal in vertical

> HTML: https://quirekit.github.io/docx-bench/en/probes/C14-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md

C14 Special Chinese typography · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text of horizontal in vertical
- **Test file**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C14-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Missing | Unavailable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Missing | — | Preserved | Pending review |
| [WordCraft](#wordcraft) | Missing | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | — | Lost | Lost |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C14/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text, not compressed or rotated

**Editing** (UI verdict: Unavailable): Horizontal-in-vertical text can be rewritten directly and keeps its properties, but the horizontal-in-vertical effect is not displayed and there is no setting entry point for it.

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal-in-vertical rotation takes effect, but “fit in line” does not compress 2026 to one character width, and the rotated text sits low and enlarges the line spacing; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C14/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Pending review

**Display and round trip**: 纵横混排的“12”“05”“AB”“2026”按普通横排显示，未旋转；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分）

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Horizontal in vertical does not take effect; “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; round trip: horizontal in vertical is preserved

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "12", "05", "AB" and "2026" are rotated, but after each rotated text there is extra blank space of about half a character width, which separates it from the following "月", "日", "。" and "件"; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Horizontal in vertical does not take effect; “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; round trip: horizontal in vertical is lost and exported as ordinary horizontal text

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C14/p03.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Horizontal in vertical does not take effect and is shown as ordinary text; round trip: horizontal in vertical is lost

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p03.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal in vertical does not take effect and is shown as ordinary horizontal text

**Editing** (UI verdict: Unavailable): Horizontal in vertical does not take effect and is shown as ordinary horizontal text; changing “05” to “06” works, but there is no horizontal-in-vertical entry point and the feature itself is not displayed

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal in vertical does not take effect and is shown as ordinary horizontal text

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C14/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; horizontal in vertical is lost after the round trip

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C14/p03.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; the export contains no eastAsianLayout, and horizontal in vertical is lost after the round trip

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

[← C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md) · [C14-04 Combine characters (two lines in one) →](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
