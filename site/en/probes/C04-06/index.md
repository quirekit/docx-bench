# C04-06 Bullets

> HTML: https://quirekit.github.io/docx-bench/en/probes/C04-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md

C04 Numbering and lists · Common

- **Display check**: Symbol font, picture bullets
- **Edit operation**: Change a bullet to another symbol or a picture
- **Test file**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C04-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Partial | Partial |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Partial | Partial |
| [MROffice](#mroffice) | Wrong | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [WordCraft](#wordcraft) | Wrong | Editable | Partial | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Editable | Partial | Partial |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: In the interface, the Symbol dot, Wingdings arrow/square/check mark and picture bullets are all correct (the missing ones appear only in the PDF); after the round trip the picture bullet is clearly enlarged in Word

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C04/p06.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Symbol dot, Wingdings arrow/square/check mark, 宋体 ●, and the blue square picture bullet are all correct; the check mark glyph differs slightly (font substitution)

**Editing** (UI verdict: Editable): Home → Bullets drop-down: choose "Diamond", and the level-1 symbol changes to ◆.

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '◆'

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Judged by interface screenshots; symbol font bullets are correct; the picture bullet (blue square) displays as a black dot; round trip: the picture bullet is clearly enlarged after reopening

**Editing** (UI verdict: Editable): Home → Bullets drop-down: choose another preset symbol (Wingdings diamond); export takes effect; there are only 8 presets, with no entry for custom symbols or picture bullets.

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '\uf075'

*WPS Office (web) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export-edited/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Symbol and Wingdings bullets are correct (the square is small and grayish); the level 5 宋体 ● is shown as a small dot; the two picture bullets are shown as ordinary dots •

**Editing** (UI verdict: Editable): Home → Bullets drop-down library: choose ◆, and the level-1 symbol changes to a diamond; export is a new bullet definition.

**Export check** (Preserved): The bullet of "Wingdi" changes from '\uf0d8' to '◆'

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display: the level-5 SimSun (宋体) ● bullet becomes a small dot, and the picture symbol is slightly larger; round trip: the picture bullet is enlarged about twofold and its line spacing grows

**Editing** (UI verdict: Editable): Format → Bullets and Numbering → Unordered changes the level 1 dot to a square symbol and leaves other levels unchanged (the Image page offers picture symbols)

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '\uf057'

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p06.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C04/reopen/export/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •, and the level-5 SimSun ● becomes smaller; round trip: the export loses the picture bullets (lvlPicBulletId and the image), and they become dots in Word

**Editing** (UI verdict: Editable): Home → Bullets drop-down changes the round bullet to the diamond ◆, taking effect immediately; there is also a Define New Bullet custom entry.

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '◆'

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Symbol dot, Wingdings arrow/square/check mark and picture bullets are all shown; the picture bullets are clearly larger than Word's 9 pt, and 宋体 ● is smaller than in Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Home → Bullets → Define New Bullet (with Symbol and Picture pages) changed to ★, but it applies only to the current paragraph and changes the indent, and the same-level "回到第一级" does not change.

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '★'

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C04/p06.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C04/reopen/export/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots

**Editing** (UI verdict: Editable): Home → Bullets drop-down: replace the Symbol round bullet with another symbol from the bullet library.

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '§'

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Symbol-font and picture bullets are correct; the level-5 SimSun ● is shown as a small dot

**Editing** (UI verdict: Preserved only): The bullets button only toggles the list, and there is no entry to choose a symbol or picture bullet

**Export check** (Not reflected): The bullet character, font and picture settings of each level are all identical to the source.

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Symbol-font bullets are correct; picture bullets are about three times the size in Word and enlarge the line spacing of their lines

**Editing** (UI verdict: Editable): set /numbering/abstractNum[@id=5]/level[0] lvlText=■ font=宋体 changes the bullet to a square; there is no property for picture bullets

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '■'

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C04/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The Symbol font dot and the two picture bullets are shown as boxes; the level 5 宋体 ● becomes a small dot; Wingdings arrow, square and check mark are correct

**Editing** (UI verdict: Partial): The bullet presets in the numbering drop-down can change the symbol to ❖, but the original Symbol-font and picture bullets are shown as squares, and there is no entry for custom symbols or picture symbols

**Export check** (Not reflected): The bullet character, font and picture settings of each level are all identical to the source.

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The Symbol font dot is shown as a box (missing glyph), and the two picture bullets are also shown as boxes; Wingdings arrow, square, check mark and 宋体 ● are correct; after the round trip the Symbol dot is restored, and the picture bullets become ordinary dots

**Editing** (UI verdict: Partial): The unordered list has no symbol library or picture bullet entry; the only workaround is to type ◆ by hand in the template box of "Numbering dropdown → Word numbering settings", and the export is the decimal format plus the text ◆

**Export check** (Preserved): The bullet of "Symbol" changes from 'sym-dot' to '◆'

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-after.webp)

[← C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md) · [C04-07 Tab and space after the number →](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
