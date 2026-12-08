# C01-12 Text effects

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-12/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-12/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md

C01 Character formatting · Ordinary

- **Display check**: Shadow, outline, engrave, emboss
- **Edit operation**: Add a shadow to a piece of text and remove the outline effect
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-12.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Wrong | — | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | — | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | — | Lost | Lost |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Lost | Lost |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, shadow, hollow, engrave and emboss all display (missing engrave and emboss appear only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C01/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All four effects are reflected, but the hollow Chinese text is still solid, and engrave and emboss are drawn as the same blurred shadow, which differs from Word's appearance.

**Editing** (UI verdict: Editable): Format Settings → Text → Text effects: tick shadow and untick outline (hollow); the display changes accordingly

*QuireKit Classic display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-12-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, shadow, hollow, engrave and emboss all display as ordinary text (in the exported PDF, hollow is drawn as bold, and engrave and emboss are likewise missing); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C01/p12.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Shadow takes effect; outline is hollow only for Latin text and gray solid for Chinese; engrave and emboss are drawn with the same drop-shadow effect as the shadow

*MROffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C01/p12.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Shadow and outline are correct; engrave and emboss are drawn as a light gray relief, unlike Word’s dark offset effect

*LibreOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p12.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Shadow and outline match the Word reference; engrave and emboss are not displayed and are drawn as ordinary text

*WordCraft display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p12.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: All four effects are reflected, but the shadow is very faint, the hollow Chinese text is still solid, and engrave and emboss are both drawn as light gray hollow text, unlike Word's blurred 3D look. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Shadow, outline, engrave and emboss are all not displayed and are drawn as ordinary text; round trip: shadow, outline, engrave and emboss are lost and become ordinary text

*Euro-Office display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C01/p12.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Shadow, outline, engrave and emboss are all not displayed; round trip: shadow, outline, engrave and emboss are lost

*ONLYOFFICE display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p12.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p12.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Shadow, outline, engrave and emboss are all not displayed (still preserved in the round trip)

**Editing** (UI verdict: Unavailable): The shadow, outline, engrave and emboss effects themselves are not displayed, and there is no text effects entry

*docx-editor display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Shadow and outline take effect; engrave and emboss are both drawn as a light drop shadow similar to the shadow, unlike Word’s offset effect

*OfficeCLI display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C01/p12.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Shadow, outline, engrave and emboss are all not displayed; after the round trip all four effects are lost

*Univer display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C01/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p12.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Shadow, outline, engrave and emboss are all shown as ordinary text; the export contains none of these four effects

*JitWord display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

[← C01-11 All caps and small caps](https://quirekit.github.io/docx-bench/en/probes/C01-11/index.md) · [C01-13 Theme fonts and theme colors →](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
