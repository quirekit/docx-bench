# C01-02 Font size and Chinese size names

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md

C01 Character formatting · Common

- **Display check**: Chu-hao through size 8, 5–72 pt, are laid out in order
- **Edit operation**: Change one line's font size to Small 4 (小四), then to 20 pt
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Editable | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font sizes are correct. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C01/p02.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C01/p03.webp)

*WPS Office (desktop) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-02-after.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Chu-hao through size 8, 5–36 pt, are correct in order (the actual maximum in the document is 36 pt)

**Editing** (UI verdict: Editable): Home → Font Size box: choose "小四" (Small 4) first and then type 20; the font size becomes 12 pt and then 20 pt.

**Export check** (Preserved): The "小初字号" line has a font size of 20 pt (sz=40)

*QuireKit Classic display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C01/p02.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font sizes are correct in sequence and do not overflow to the next page. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): Home → Font Size drop-down: change the "三号" (Size 3) line first to 小四 (Small 4), then type 20 in the font size box; export is 20 pt.

**Export check** (Preserved): The "三号字号" line has a font size of 20 pt (sz=40)

*WPS Office (web) display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C01/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Font sizes are correct; there is an extra gap between Chinese and digits.

**Editing** (UI verdict: Editable): Toolbar font size box: the English interface does not recognize "小四" (Small 4) (it becomes 2 pt after typing); typing 12 pt (Small 4) and then 20 pt both take effect; the font size drop-down has only point values.

**Export check** (Preserved): The "三号字号" line has a font size of 20 pt (sz=40)

*LibreOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): Neither the font size box nor the font size list in the font dialog has Chinese size names such as "小四" (Small 4); typing "小四" has no effect and only 12 can be typed; then typing 20 takes effect, and export is 20 pt.

**Export check** (Preserved): The "五号字号" line has a font size of 20 pt (sz=40)

*MROffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Home → Font Size drop-down: change the "五号" (Size 5) line to 12 pt (Small 4) and then to 20 pt; both take effect; the drop-down has only point values, and typing "小四" has no effect.

**Export check** (Preserved): The "五号字号" line has a font size of 20 pt (sz=40)

*WordCraft display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Chu-hao through size 8, 5–36 pt, are correct in order (the actual maximum in the document is 36 pt); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Home → Font Size drop-down: change the "三号" line first to 小四 (Small 4), then to 20 pt; the drop-down offers both Chinese size names and point values.

**Export check** (Preserved): The "三号字号" line has a font size of 20 pt (sz=40)

*GenOffice display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C01/p02.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Font sizes are correct; line height is not taken from the document grid and the small-size lines are crowded together (for the line spacing problem see C02-03).

*Euro-Office display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C01/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font sizes are correct; line height is not taken from the document grid and the small-size lines are crowded together (for the line spacing problem see C02-03). Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): Home → Font Size box: change the "三号" line first to 小四 (Small 4), then to 20 pt.

**Export check** (Preserved): The "三号字号" line has a font size of 20 pt (sz=40)

*ONLYOFFICE display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p02.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Change the "三号" line to 12 pt (Small 4) and then to 20 pt; the font size box has only values and no Chinese size names (measured 16px → 26.6667px).

**Export check** (Partial): The font size was changed but not to 20 pt: size 3 (三号) → ['32', '40']

*docx-editor display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p02.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font sizes are correct; line height is not taken from the document grid and the lines sit tightly together (for the line spacing problem see C02-03).

**Editing** (UI verdict: Editable): set paragraph size=12pt (Small 4) and then size=20pt; size does not accept Chinese size names such as "小四", only point values

**Export check** (Preserved): The "五号字号" line has a font size of 20 pt (sz=40)

*OfficeCLI display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C01/p02.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Typing 12 and 20 in the Home tab font size box takes effect in both display and export (export sz 24/40); the font size box accepts only numbers and offers no Chinese size names such as "小四".

**Export check** (Preserved): The "四号字号" line has a font size of 20 pt (sz=40)

*Univer display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C01/p02.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Chu-hao through size 8, 5–36 pt, are correct in order (the actual maximum in the document is 36 pt); line spacing at large font sizes is larger than in Word

**Editing** (UI verdict: Editable): Selected the “Size 4” line, and via the Home → Font size drop-down chose Small 4 (12) first and then 20; display and export sz=40 are correct

**Export check** (Preserved): The "四号字号" line has a font size of 20 pt (sz=40)

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C01/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-02-after.webp)

[← C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md) · [C01-03 Underline type →](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
