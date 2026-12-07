# C01-06 Character spacing and scale

> HTML: https://quirekit.github.io/docx-bench/en/probes/C01-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md

C01 Character formatting · Common

- **Display check**: Expanded 3 pt, condensed 1 pt, scale 200% and 50%
- **Edit operation**: Change expanded 3 pt to condensed 1 pt, and change scale 200% to 150%
- **Test file**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C01-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Partial | Partial | Partial |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Wrong | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C01/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): Format Settings → Text → Character spacing: enter -1 pt and character scale 150%; the display changes accordingly

**Export check** (Partial): Expanded line spacing ['60'] (expected -20), scale line ['150'] (expected 150)

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Partial): In the text panel on the right, the scale drop-down 200%→150% is correct, but condensed character spacing can only be entered in centimeters with two decimals; the minimum 0.04 cm exports as condensed by 1.15 pt rather than 1 pt.

**Export check** (Partial): Expanded line spacing ['-23'] (expected -20), scale line ['150'] (expected 150)

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C01/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Editable): Format → Character → Position: character spacing changed from 3 pt to -1 pt and scale width from 200% to 150%; takes effect immediately in the UI

**Export check** (Preserved): Expanded line spacing ['-20'] (expected -20), scale line ['150'] (expected 150)

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Editable): On the Advanced page of the font dialog, enter -1 pt (condensed) for character spacing and 150% for "Scale"; export spacing is -20 and w changes from 200 to 150.

**Export check** (Preserved): Expanded line spacing ['-20'] (expected -20), scale line ['150'] (expected 150)

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): In the font dialog (⌘D), changing expanded 3 pt to spacing -1 pt (condensed) takes effect; the ribbon, font dialog and paragraph tools have no character scale entry, so 200%→150% cannot be done.

**Export check** (Partial): Expanded line spacing ['-20'] (expected -20), scale line ['200'] (expected 150)

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Expanded 3 pt and condensed 1 pt are correct; scale 200% and 50% do not stretch or squash the glyphs and only change character spacing, and the 50% line of text overlaps itself; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Font… → Advanced: change the spacing of the "加宽 3 磅" line to condensed 1 pt and the scale from 200% to 150%; export is spacing -20 and w 150 (the scale is still shown as expanded spacing on screen, a display problem).

**Export check** (Preserved): Expanded line spacing ['-20'] (expected -20), scale line ['150'] (expected 150)

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Expanded 3 pt and condensed 1 pt take effect; scale 200% and 50% do not take effect and are shown at 100%

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C01/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Expanded and condensed take effect; scale 200% and 50% do not take effect and are shown at 100%; round trip: expanded and condensed character spacing is kept, and the 200%/50% scale is lost

**Editing** (UI verdict: Partial): Selected the “expanded 3 pt” sample, right-click → Paragraph advanced settings → Font → Character spacing changed to -1 pt, and the text tightens; the dialog has no character scale item, the original 200% and 50% scales are also not displayed, and the scale cannot be changed

**Export check** (Partial): Expanded line spacing ['-20'] (expected -20), scale line ['None'] (expected 150)

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): There is no character spacing and scale entry (no Font dialog), so expanded cannot be changed to condensed and the scale cannot be changed; typing next to it is possible

**Export check** (Not reflected): Expanded line spacing ['60'] (expected -20), scale line ['200'] (expected 150)

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Expanded and condensed take effect; scale 200% and 50% do not take effect and are shown at 100%

**Editing** (UI verdict: Editable): set run charSpacing=-1pt changes expanded 3 pt to condensed 1 pt, and set run w=150 changes scale 200% to 150%; w is not listed in help, so it is written directly to w:w by rPr element name (the product's own HTML preview does not show scale; w:w=150 was checked in the exported XML)

**Export check** (Preserved): Expanded line spacing ['-20'] (expected -20), scale line ['150'] (expected 150)

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C01/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Preserved only): Character spacing and scale are displayed and exported unchanged, but neither the Home tab, the right-click menu nor paragraph settings has an entry for character spacing, scale or position, so they cannot be changed.

**Export check** (Not reflected): Expanded line spacing ['60'] (expected -20), scale line ['200'] (expected 150)

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C01/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Expanded and condensed are correct; scale 200% is drawn as wider character spacing instead of wider glyphs, and with scale 50% the characters overlap into a clump; after the round trip the scale is normal in Word

**Editing** (UI verdict: Partial): Selected the expanded-spacing paragraph and chose -1pt through “Home → Character spacing”, and selected the 200%-scale paragraph and chose 150% in the “Character scale” drop-down; the export spacing=-20 and w=150 are correct; but in the editor 150% is drawn by stretching the whole run, and characters overlap

**Export check** (Preserved): Expanded line spacing ['-20'] (expected -20), scale line ['150'] (expected 150)

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-after.webp)

[← C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md) · [C01-07 Highlight and character shading →](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
