# C16-03 Complex scripts

> HTML: https://quirekit.github.io/docx-bench/en/probes/C16-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C16-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md

C16 Internationalization · Rare

- **Display check**: Hindi, Thai
- **Edit operation**: Type text in the Hindi and Thai paragraphs and delete one character.
- **Test file**: [documents/probes/docx/C16-国际化.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C16-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Wrong | — | Preserved | Preserved |
| [JitWord](#jitword) | Correct | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, Devanagari and Thai glyph combinations are correct (letter-by-letter scattering appears only in the PDF), and the long Thai sentence wraps in the middle of the word "ภาษา"; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari conjuncts and Thai tone mark stacking are correct; line-break positions differ from Word (Word itself also breaks mid-word); spell-check squiggles appear on the page.

**Editing** (UI verdict: Editable): After typing a new word in the Hindi and Thai paragraphs, Backspace deletes one character (a whole grapheme cluster); the result is correct.

*QuireKit Classic display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C16/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Thai tone mark stacking and line breaking are correct; Devanagari consonant conjuncts are not combined (स्ते, न्दी, प्र display as separate glyphs with half-form marks); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C16/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Glyphs are correct, and Thai breaks lines at word boundaries.

*LibreOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari conjuncts and Thai tone mark stacking are correct; Thai breaks lines at word boundaries, and the break positions differ from Word (Word itself breaks mid-word).

*MROffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C16/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word; the Devanagari combinations and Thai word-based line breaking are correct

*WordCraft display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari conjuncts and Thai tone mark stacking are correct; Thai breaks lines at word boundaries, and the break positions differ from Word (Word itself breaks mid-word). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

*GenOffice display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C16/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Devanagari and Thai glyph composition is correct, and Thai breaks lines at word boundaries (line spacing is tight).

*Euro-Office display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C16/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word (line spacing slightly tight); judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari conjuncts and Thai tone mark stacking are correct, and line breaking matches Word.

**Editing** (UI verdict: Editable): After typing "नया" at the end of the Hindi sentence, one Backspace gives " नय"; after typing "ใหม่" at the end of the Thai sentence, one Backspace gives "กใหม"; both delete one character.

*docx-editor display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Glyph composition is correct and Thai breaks lines at word boundaries; line spacing is tight, and the top line of the Devanagari presses into the Chinese on the line above.

*OfficeCLI display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C16/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari and Thai glyphs are correct, but the long Thai sentence does not wrap and is cut off at the right page margin.

*Univer display (p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Devanagari conjuncts and Thai tone mark stacking are correct; Thai breaks lines at word boundaries (Word breaks mid-word), and line spacing is larger.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

[← C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md) · [C17-01 Restrict editing and read-only recommended →](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
