# C01-01 Separate East Asian and Latin fonts

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md

C01 Character formatting · Common

- **Display check**: The same paragraph uses SimSun (宋体) for Chinese and Times New Roman for English.
- **Edit operation**: Change one Chinese passage to SimHei (黑体) and the Latin text to Arial
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, SimSun/SimHei/FangSong/KaiTi and Times/Arial/Courier New/Georgia are each correct (uniform glyphs appear only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C01/p01.webp)

*WPS Office (desktop) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-after.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Separate East Asian and Latin fonts are correct; font substitution: KaiTi is replaced by LXGW WenKai; the line spacing above the "仿宋+Courier New" line is slightly large; in the edited export, "【已编辑】" appears only at the end of this probe's heading

**Editing** (UI verdict: Partial): Home → Format → Text can set Chinese and Latin fonts separately: Chinese is changed to "Noto 黑体" (the font list has no "黑体"); the Latin font Arial is not among the available fonts, and adding Arimo in the font center also failed, so the Latin font could not be changed.

**Export check** (Partial): East Asian font Noto Sans SC, Latin font Times New Roman (the Chinese font was changed to a non-SimHei one)

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C01/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, separate East Asian and Latin fonts are correct (SimSun, SimHei, FangSong, KaiTi and the corresponding Latin fonts are all distinguished); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): After selecting Chinese text, chose SimHei in the Home → Font box, and after selecting English chose Arial; in the export the Chinese run is SimHei and the English run is Arial

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C01/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Font substitution: KaiTi Chinese falls back to Heiti-style glyphs (SimHei falls back to MiSans), and the Latin fonts are correct.

**Editing** (UI verdict: Editable): Format → Character: with the whole line selected, the Western font changed to Arial and the Asian font to 黑体 (SimHei); takes effect immediately in the UI

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution: KaiTi Chinese falls back to Heiti-style glyphs and the comma and period glyphs differ on that line; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): In the "Advanced Font Settings" dialog at the lower right of the Home → Font group, choose Arial for the Latin font and SimHei for the Chinese font; the exported run has ascii/hAnsi Arial and eastAsia SimHei.

**Export check** (Preserved): East Asian font SimHei, Latin font Arial

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Separate East Asian and Latin fonts are correct; font substitution: KaiTi Chinese is shown with a HeiTi-like glyph

**Editing** (UI verdict: Editable): Home → Font box: select the Chinese and change to SimHei, and select the English and change to Arial; both take effect immediately.

**Export check** (Preserved): East Asian font Heiti TC/SimSun (宋体), Latin font Arial

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Separate East Asian and Latin fonts are correct; font substitution: HeiTi Chinese is replaced by a thinner sans-serif glyph; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Home → Font drop-down: select the Chinese text in the first line and change it to SimHei (黑体), then select the English and change it to Arial; each takes effect separately.

**Export check** (Partial): East Asian font SimSun (宋体), Latin font Arial (the Latin font has been changed to Arial)

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Font substitution: SimHei, FangSong and KaiTi Chinese fall back to the same glyph, and the Latin fonts are correct; line spacing is tighter than in Word (the document grid is not used; not counted against this item).

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C01/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution: SimHei and KaiTi Chinese fall back to the same glyph, and the Latin fonts are correct. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): Home → Font box: change the Chinese in the first line to SimHei and the English to Arial; each takes effect.

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution: KaiTi Chinese falls back to Heiti-style glyphs and Courier New Latin text is too bold; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): Selected the Chinese in the first row and changed it to SimHei and the English to Arial; the entry is the toolbar font list (searchable)

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution: FangSong and KaiTi Chinese both fall back to Heiti-style glyphs, and Chinese punctuation is set at half width; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Editable): set font.ea=黑体 and font.latin=Arial on a run in the paragraph changes the East Asian and Latin fonts separately

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C01/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Font substitution: KaiTi Chinese falls back to Heiti-style glyphs; in the edited export, "【已编辑】" appears only at the end of this probe's heading.

**Editing** (UI verdict: Partial): Changing the Chinese and English fonts separately in the Home tab font box: changing English to Arial succeeded, but the font list has only system fonts and no "黑体"; typing 黑体 matches only "冬青黑体简体中文", so the Chinese font cannot be changed to the target font.

**Export check** (Preserved): East Asian font 冬青黑体简体中文 (Hiragino Sans GB), Latin font Arial

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C01/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Separate East Asian and Latin fonts are correct; the product's Word view is continuous unpaginated paper (slices do not correspond to real pages), the export loses the page break before on each probe heading, and the whole text runs together when opened in Word; in the edited export, "【已编辑】" appears only at the end of this probe's heading

**Editing** (UI verdict: Editable): Changed the selected Chinese paragraph to SimHei and the English paragraph to Arial through the “Home → Font” list; display and export (eastAsia=SimHei, ascii=Arial) are both correct

**Export check** (Preserved): East Asian font SimHei (黑体), Latin font Arial

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C01/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-01-after.webp)

[C01-02 Font size and Chinese size names →](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
