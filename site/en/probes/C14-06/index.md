# C14-06 Vertical text

> HTML: https://quirekit.github.io/docx-bench/en/probes/C14-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md

C14 Special Chinese typography · Ordinary

- **Display check**: Whole-section vertical text and text box vertical text
- **Edit operation**: Type text in the vertical text box and change vertical to horizontal.
- **Test file**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C14-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Missing | Unavailable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Partial | — |
| [MROffice](#mroffice) | Wrong | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | — | Partial | Partial |
| [docx-editor](#docx-editor) | Wrong | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Vertical text takes effect and the column spacing in the interface is normal (the large column spacing appears only in the PDF); colons and some other punctuation are not switched to vertical glyphs; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Text box vertical text and whole-section vertical text (p07) are both displayed as horizontal

**Editing** (UI verdict: Unavailable): Text can be entered in the text box via "Edit text", but both the text in the box and the whole-section vertical text are displayed as horizontal, and the object toolbar has no text direction entry.

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Text box vertical text and whole-section vertical text are both correct, with digits standing upright horizontally and punctuation using vertical glyphs; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C14/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C14/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Text box and whole-section vertical text are both correct; after the round trip the note paragraph below the text box becomes distributed

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p06.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Text box vertical text takes effect but the text column sits against the left side of the box (Word: right); whole-section vertical text (p07) is displayed as horizontal

*MROffice display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C14/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Text box vertical text and whole-section vertical text (p07) both take effect, but the colon in the whole-section vertical text is not changed to the vertical glyph (two dots, horizontal); round trip: both vertical texts are preserved, and character spacing inside the text box is slightly tight

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Text box vertical text and whole-section vertical text are both correct, with digits standing upright horizontally, Latin letters rotated, and punctuation using vertical glyphs; the text box border is rounded and there is slightly more blank space before and after vertical digits; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p06-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C14/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text (textDirection tbRl) is lost and becomes horizontal

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C14/p06.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text is lost

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p06.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The text inside the text box is rotated 90 degrees as a whole, with Chinese glyphs lying sideways; whole-section vertical text (p07) is displayed as horizontal

**Editing** (UI verdict: Preserved only): In the vertical text box, click the text and double-click the text, then type "（加）"; the text lands in the anchor paragraph outside the text box and nothing can be typed inside the box (the text in the box is rotated 90 degrees as a whole, with Chinese characters lying sideways). After selecting the text box, neither "More" nor the right-click menu has a text direction entry, so vertical cannot be changed to horizontal.

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Text box vertical text is correct, but whole-section vertical text (p07) is displayed as horizontal

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C14/p06.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Text box vertical text and whole-section vertical text (p07) are both displayed as horizontal; after the round trip both vertical texts become horizontal

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C14/p06.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Text box vertical text and whole-section vertical text are both displayed as horizontal; after the round trip the whole-section vertical text (tbRl) is preserved, and the text box vertical text (eaVert) is lost and becomes horizontal

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C14/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

[← C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md) · [C15-01 Content controls →](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
