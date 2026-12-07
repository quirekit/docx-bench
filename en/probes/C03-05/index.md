# C03-05 Direct formatting overriding styles

> HTML: https://quirekit.github.io/docx-bench/en/probes/C03-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md

C03 Styles · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Clear direct formatting on a styled paragraph, restoring it to the style's formatting.
- **Test file**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C03-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Damaged | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Partial | Partial |
| [JitWord](#jitword) | Wrong | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C03/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Direct formatting override, remove bold, style bold + direct bold, and the bold toggle property (not bold after character style + paragraph style bold) all match Word; font substitution: KaiTi is replaced by LXGW WenKai

**Editing** (UI verdict: Partial): Home → Clear Formatting removes the direct formatting of red and size Small 3, but also resets the paragraph style to "Body"; "Heading 1" must be chosen again in the style box to restore the style formatting.

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots (200% recheck); in "Heading 1 + direct formatting" and "Keep source formatting" the Chinese is not bold, and the KaiTi paragraph's bold is normal; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Home → Clear Formatting clears the paragraph, including the Heading 1 style, back to body text, and Heading 1 must then be applied again in style management to restore pure style formatting; applying Heading 1 directly does not clear direct formatting, and Ctrl+Space has no effect; the final export has only pStyle with no direct formatting.

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; font substitution

**Editing** (UI verdict: Editable): Format → Clear Direct Formatting: the red Small 4 direct formatting is cleared, and the paragraph keeps the "Heading 1" style and returns to the style's formatting

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared (3 paragraphs in total)

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Direct formatting override, centering and green are correct; the Chinese in "Keep source formatting" and "paragraph style bold + direct bold" is not shown bold; font substitution: KaiTi falls back to a SimHei-like font

**Editing** (UI verdict: Damaged): Ctrl+Space does nothing; Home → Clear Formatting clears the direct formatting together with the "Heading 1" paragraph style (pStyle disappears from the export); reapplying Heading 1 from the style gallery gives direct formatting with the built-in look

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Paragraph style bold + character style bold should toggle to not bold, but the product still shows bold; the other overrides are correct; font substitution: KaiTi displays as a SimHei-like font; the 1.5-line paragraph's line spacing is about twice Word's (document grid, not downgraded)

**Editing** (UI verdict: Partial): Home → Clear All Formatting also resets the paragraph style to body text; Ctrl+Space has no effect; only reapplying the "Heading 1" style to the paragraph removes the red and size Small 3 and restores the style formatting.

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Direct formatting override, remove bold, style bold + direct bold, and the bold toggle property all match Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): After selecting the paragraph, reapplying “Heading 1” in the Styles pane clears the direct red and Small 3 formatting and restores the style formatting; “Clear All Formatting” also resets to Normal (same as Word’s Clear Formatting button)

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Heading 1 line spacing is larger than in Word

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C03/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Selected a Heading 1 paragraph with direct formatting and pressed Ctrl+Space: the red color and Small 3 size are removed, and the Heading 1 style formatting is restored

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): "Format → Clear formatting" removes the red Small 3 direct formatting (rgb(255, 0, 0) → rgb(0, 0, 0)), but also resets the paragraph style to Normal, so Heading 1 formatting is lost too; Heading 1 must be reapplied from the style list to restore the style's formatting (Ctrl+Space has no effect)

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Chinese in "保留样式格式" is not shown as bold

**Editing** (UI verdict: Partial): There is no "Clear Formatting" command, and color/size cannot be set empty either (color=auto only writes another override value); the only way is to edit the source: raw-set deletes the w:rPr of each run in the paragraph, restoring the Heading 1 style

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C03/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Chinese in "保留样式格式" and "标题 1 + 直接格式" is not shown as bold; after the round trip it also becomes bold in Word

**Editing** (UI verdict: Partial): "Clear Formatting" on the Home tab removes direct formatting, but also removes the Heading 1 style and turns it into Normal direct formatting; direct formatting cannot be cleared while keeping the style.

**Export check** (Preserved): The direct formatting of "标题1+直接格式" is cleared

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the other overrides are correct; after the round trip it also becomes bold in Word

**Editing** (UI verdict: Partial): "Home → Clear" clears direct formatting but also clears the formatting that comes from styles: Heading 1 loses bold and the style font, the inheritance level 1 paragraph loses the KaiTi dark blue color but keeps centering, and it is not restored to the style's formatting

**Export check** (Partial): Only part of the direct formatting of "标题1+直接格式" is cleared

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-after.webp)

[← C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md) · [C04-01 Multilevel list →](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
