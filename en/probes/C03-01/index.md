# C03-01 Style inheritance chain

> HTML: https://quirekit.github.io/docx-bench/en/probes/C03-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md

C03 Styles · Common

- **Display check**: Multilevel inheritance and overrides based on styles
- **Edit operation**: Change the font of a middle-level style, and the derived styles change accordingly
- **Test file**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C03-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The inheritance chain is correct, with font substitution in headings; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C03/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Multilevel inheritance is correct: 1.5-line spacing at levels 2 and 3 takes effect, and level 2 bold and level 3 overridden to non-bold, italic, red are all correct; font substitution: KaiTi is replaced by LXGW WenKai; the edited export has "【已编辑】" only at the end of this probe's heading.

**Editing** (UI verdict: Editable): Format Settings → Paragraph → Paragraph style → Manage Styles → modify the Chinese font of "inheritance level 1" to SimHei and save; levels 2 and 3 change accordingly

**Export check** (Preserved): The style font of "继承层级1" is changed to Times New Roman + 黑体, and the derived "继承层级3" changes accordingly

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C03/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the KaiTi, bold, italic red and indents of inheritance levels 1 to 3 are all correct; Heading 2 is pushed to the next page (pagination difference not counted); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Style dropdown → Manage Styles → the edit button of inheritance level 2: the Chinese font is changed from KaiTi (楷体) to SimHei (黑体), the derived inheritance level 3 becomes SimHei as well, and the exported style chain is correct

**Export check** (Preserved): The style font of "继承层级2" is changed to Times New Roman + 黑体, and the derived "继承层级3" changes accordingly

*WPS Office (web) display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C03/p01.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C03/p02.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Inheritance and overrides are basically correct, but the Chinese in level 3 is not shown italic; font substitution

**Editing** (UI verdict: Editable): Styles → Edit Style changes the Chinese font of "Heading 1" to PingFang, and headings derived from it change accordingly

**Export check** (Preserved): The style font of "一级标题" is changed to Times New Roman + PingFang SC, and the derived "派生标题" changes accordingly

*LibreOffice display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p02.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are basically correct (color, font size, 1.5-line spacing, level 3 not bold or italic); the Chinese in level 2 and in Heading 1 and the derived heading is not shown bold (only the digits are bold); font substitution: KaiTi falls back to a sans-serif (Hei) face; in the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Partial): In the Styles pane "In document" page, modifying "inheritance level 2": the style base is grayed out and wrongly shown as Normal, the single font box writes a CSS font string into rFonts, no change is visible at level 3, and a "File problem" message pops up after the modification

**Export check** (Preserved): The style font of "继承层级2" is changed to "SimHei", "黑体", "Heiti SC", "PingFang SC", "Microsoft YaHei", sans-serif + 楷体, and the derived "继承层级3" changes accordingly

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Inheritance and overrides (color, bold, font size, indent, italic) are correct; font substitution: KaiTi is shown as a sans-serif (Hei) face; line spacing of Heading 1 and the 1.5-line paragraph is about twice that in Word (difference from document grid rounding, not a downgrade), and Heading 2 is pushed to the next page

**Editing** (UI verdict: Editable): Style gallery right-click "Heading 1" → Modify: changing the font to Courier New changes the Latin characters in Heading 1 and in the derived heading based on it; the modify style dialog has a single font box and does not separate East Asian and Latin fonts

**Export check** (Preserved): The style font of "一级标题" is changed to Courier New + 宋体, and the derived "派生标题" changes accordingly

*WordCraft display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p02.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Multilevel inheritance is correct: level 2 bold with 1.5-line spacing and level 3 non-bold, italic, red with left indent all take effect; the Chinese in Heading 2 is not bold (the digits are bold). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Styles pane → Modify…: changing the East Asian font of "inheritance level 2" from KaiTi to SimHei makes "inheritance level 3", based on it, SimHei as well

**Export check** (Preserved): The style font of "继承层级2" is changed to Times New Roman + 黑体, and the derived "继承层级3" changes accordingly

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C03/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Inheritance and overrides are correct; font substitution (KaiTi fallback); derived heading line spacing and spacing before are clearly larger than in Word

**Engine sample · edit**: Same as ONLYOFFICE: selecting a level 2 paragraph, changing the font to Andale Mono, and right-click → Format as style → Update style makes the derived level 3 change accordingly; there is no Modify Style dialog

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C03/p01.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C03/edit/C03-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are correct; font substitution; derived heading line spacing is larger than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Selected the level 2 paragraph and changed the font to SimHei, then right-click → Format as Style → Update Style; the derived level 3 turns SimHei too. There is no Modify Style dialog, only “Update style to match selection”

**Export check** (Preserved): The style font of "继承层级2" is changed to 黑体 + 黑体, and the derived "继承层级3" changes accordingly

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are correct; font substitution: KaiTi falls back to a sans-serif (Hei) face; in the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Preserved only): The style list (Normal, Heading 1, Heading 2, Probe Title, Probe Check, derived heading, inheritance level 1, inheritance level 2, inheritance level 3, no-base style) can only apply styles; neither the right-click nor the Format menu has a "Modify style" entry, so the font of the intermediate-level style cannot be changed

**Export check** (Not reflected): The effective font of every group of Heading 1 / inheritance levels is unchanged

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are correct; font substitution: KaiTi falls back to a sans-serif (Hei) face; in the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Editable): set /styles/21 (inheritance level 2) font.ea=黑体, and inheritance level 3 based on it changes to 黑体 accordingly

**Export check** (Preserved): The style font of "继承层级2" is changed to Times New Roman + 黑体, and the derived "继承层级3" changes accordingly

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C03/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are basically correct (level 2 KaiTi bold is correct); but the Chinese in “一级标题（标题 1）” and the derived heading is not shown bold (same weight as regular text of the same size on the same page, only the digits are bold); font substitution: KaiTi falls back to a sans-serif (Hei) face; derived heading line spacing is larger than in Word; in the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Preserved only): The Heading drop-down on the Home tab can only apply Normal/Title/Heading 1-5; the menu, right-click and panels have no entry for creating or modifying style definitions.

**Export check** (Not reflected): The effective font of every group of Heading 1 / inheritance levels is unchanged

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Inheritance and overrides are correct; line spacing of derived headings and inherited levels is about 20% larger than in Word; the Word view does not paginate, and the export loses page break before; in the edited export, “【已编辑】” appears only at the end of this probe’s heading

**Editing** (UI verdict: Preserved only): Style inheritance is displayed mostly correctly, and typing around it is possible; but Home has only a paragraph/heading level 1-6 node type dropdown and no entry to modify style definitions, so the font of an intermediate-level style cannot be changed

**Export check** (Not reflected): The effective font of every group of Heading 1 / inheritance levels is unchanged

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C03/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-after.webp)

[← C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md) · [C03-02 Document defaults and the Normal style →](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
