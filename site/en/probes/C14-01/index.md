# C14-01 Phonetic guide

> HTML: https://quirekit.github.io/docx-bench/en/probes/C14-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md

C14 Special Chinese typography · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change one phonetic guide text and the phonetic guide font size
- **Test file**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C14-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Preserved only | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Partial | Lost | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Missing | — | Lost | — |
| [ONLYOFFICE](#onlyoffice) | Missing | Unavailable | Lost | Lost |
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Partial | Preserved | Preserved |
| [Univer](#univer) | Wrong | Unavailable | Lost | Preserved |
| [JitWord](#jitword) | Wrong | Unavailable | Lost | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word (font substitution); round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C14/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Phonetic guide position and content match Word; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

**Editing** (UI verdict: Partial): After fully selecting the imported pinyin, "Home → Phonetic Guide" only says that editing imported complex phonetic annotation is not supported yet; the only way is to retype "长大" as ordinary text and add pinyin, changed to cháng at 8 pt.

**Export check** (Preserved): Phonetic guides 11→11; new phonetic text ['cháng']; new phonetic font size (half-points) ['16']

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Phonetic guide position, polyphonic characters, and whole-word annotation of phrases match Word; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Preserved only): The Home tab (including overflow items), the text effects drop-down and right-click have no phonetic guide entry; the exported EQ phonetic fields are kept.

**Export check** (Undecidable): The phonetic text is written as 11 EQ fields instead of w:ruby, so only the field text can be compared and it cannot be confirmed whether it was changed

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C14/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: Phonetic guides show only scattered letters (such as n, ng, è); most phonetic characters are missing; after the round trip the phonetic text is likewise incomplete

**Editing** (UI verdict: Partial): Format → Phonetic Guide dialog changes the phonetic text of "长" to cháng; the dialog has no font size, only the phonetic character style can be changed, and all phonetic text becomes 8 pt together; the original phonetic text consists of several segments, only the last segment remains after import, and the export loses it likewise (already present before editing)

**Export check** (Partial): Phonetic guides 11→11; new phonetic text ['n', 'n', 'n']; new phonetic font size (half-points) ['16']; the phonetic text changes in several places at once, as if the export corrupted the original phonetic text

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p01.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Phonetic guide position and content match Word; after clicking the body text, focus stays on the window frame and keyboard input does not reach the editor, so the edited export is the same as the as-opened export; the as-opened export is byte-identical to the original file; p08-p33 under pages are leftover screenshots from an earlier round, and the verdict relies only on p01-p07

**Editing** (UI verdict: Partial): In Print Layout this file stays in “Draft preview” and cannot be edited, so it has to be switched to Web Layout; after switching, clicked the pinyin of “长” → Home → Phonetic Guide, changed the pinyin to cháng and the size from 5 to 8 pt, and the interface updates immediately; the export has w:rt cháng and hps=16, and the other pinyin is unchanged

**Export check** (Preserved): Phonetic guides 11→11; new phonetic text ['cháng']; new phonetic font size (half-points) ['16']

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Editable): Selected a single character with pinyin → Home → Phonetic Guide; the dialog loads the original pinyin, and changing it to chang and the size from 5 to 8 takes effect; selecting two characters that already have pinyin gives “Can only be added to plain text”, so they have to be changed one by one

**Export check** (Preserved): Phonetic guides 11→11; new phonetic text ['chang']; new phonetic font size (half-points) ['16']

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Phonetic guide position and content match Word; there are slight gaps between base characters with phonetic text (such as "拼 音", "长 大"), and line spacing is tighter than Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Selected “行” → Format → Asian typography → Phonetic Guide…: changed the pinyin from háng to xíng and the size from 5 to 7 pt, and the interface updates immediately; the export has w:rt xíng and hps=14, and the other pinyin is unchanged

**Export check** (Preserved): Phonetic guides 11→11; new phonetic text ['xíng']; new phonetic font size (half-points) ['14']

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text.

**Engine sample · edit**: Same as ONLYOFFICE: the phonetic guide is not shown together with its base text; neither the Home nor the Insert tab has a phonetic guide entry

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C14/p01.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p01.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C14/edit/C14-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text.

**Editing** (UI verdict: Unavailable): The phonetic text of the phonetic guide is not displayed; neither the Home nor Insert tab has a phonetic guide entry, so it cannot be changed

**Export check** (Not reflected): There is no phonetic guide in the export (originally 11); the phonetic guides are lost.

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading.

**Editing** (UI verdict: Unavailable): The base text with phonetic guides and the pinyin are not shown at all (only "：每个汉字上方标注拼音。" remains); the pinyin text and its size cannot be selected or changed, and there is no phonetic guide entry; typing next to it works.

**Export check** (Not reflected): Phonetic guides 11→11; new phonetic text none; new phonetic font size (half-points) none

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Phonetic guide position and content match Word, with slightly tight line spacing; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

**Editing** (UI verdict: Partial): Via the generic path, set .../ruby[1]/rt[1]/r[2] text=ǐ changed the pinyin text, and each rt run size=7pt changed the pinyin font size; setting the phonetic guide properties rubyPr/hps reports success but is not written, and ruby is not an element in help

**Export check** (Partial): Phonetic guides 11→11; new phonetic text ['pǐn']; new phonetic font size (half-points) none

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C14/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Preserved

**Display and round trip**: The phonetic text is not placed above the characters but shrunk to small text together with the base text on one line (such as "pīn 拼 yīn 音"); after the round trip it is likewise expanded into small inline text and the phonetic guide is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

**Editing** (UI verdict: Unavailable): The phonetic text and base text are expanded into one line of small text, and the interface has no phonetic guide entry

**Export check** (Not reflected): There is no phonetic guide in the export (originally 11); the phonetic guides are lost.

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Preserved

**Display and round trip**: The phonetic text is not placed above the characters but laid out on one line with the base text (such as "pīn拼yīn音"); after the round trip it is likewise expanded into inline text and the ruby structure is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading; the Word view is continuous unpaginated paper, so the slices do not correspond to real pages

**Editing** (UI verdict: Unavailable): After import, the phonetic guide is expanded into inline text (the phonetic text is not above the characters); there is no phonetic guide entry, and changing "zhǎng" to "cháng" and setting size 6 (六号) only edits ordinary text; the export has no ruby

**Export check** (Not reflected): There is no phonetic guide in the export (originally 11); the phonetic guides are lost.

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-after.webp)

[← C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md) · [C14-02 Enclosed characters →](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
