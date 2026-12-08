# docx-editor: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/products/docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md

Peer · ranked #10 by total score

- **Version tested**: 2.43.0 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: docx-editor.dev online editor
- **DOCX read/write**: In-browser read/write (Apache-2.0 core)
- **Project**: [https://github.com/eigenpal/docx-editor](https://github.com/eigenpal/docx-editor)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

81.4 on common display probes, near the top; but 47 of 117 probes can only be preserved with no way to change them, for an editing score of 47.3. Phonetic guides are not shown, and linear fractions in equations lose the slash.

Results reflect only the version tested. Later updates to docx-editor are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (37 below full marks, 79 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#docx-editor) | Common | Missing | Neither kind of emphasis mark is shown (still kept in the round trip) |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#docx-editor) | Common | Wrong | The floating text box is correct, but linked text boxes do not flow on: the text in the left box is truncated and the right box is empty |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#docx-editor) | Common | Wrong | The rectangular text box and rounded rectangle display, the ellipse and triangle show only an "Unsupported shape" placeholder, and the body text to the right of the rounded rectangle is squeezed into a one-character-wide vertical column |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#docx-editor) | Common | Wrong | The linear and skewed fractions lose their slash and are shown as “14” and “38”, which read as other numbers; equations use font substitution and paragraph spacing is tight; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#docx-editor) | Common | Wrong | Matrix correct; the piecewise function degrades to a single line “{x,&x≥0-x,&x<0”, the brace is not stretched and & is shown as a literal character |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#docx-editor) | Common | Wrong | The limit degenerates into plain text "limn→∞(1+1n)n = e", the integral bounds are crowded to the right of the integral sign, and the fraction shrinks to script size |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#docx-editor) | Common | Missing | The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading. |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#docx-editor) | Common | Deviation | The seven line styles and red are correct, but the words-only underline is drawn as a continuous line |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#docx-editor) | Common | Deviation | Heading numbers are generated correctly, but the "第1章" number is not bold |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#docx-editor) | Common | Deviation | Symbol-font and picture bullets are correct; the level-5 SimSun ● is shown as a small dot |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#docx-editor) | Common | Deviation | Lines per page and line spacing are close to Word, but the character grid does not take effect, and the 28 characters per line are squeezed into about 70% of the text area width on the left |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#docx-editor) | Common | Deviation | Margins and vertical alignment are correct and rotate 270° is correct, but the vertical text and rotate 90° cells are displayed horizontally |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#docx-editor) | Common | Deviation | Border conflict with the red double line winning is correct, but the horizontal stripe shading is shown as solid color |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#docx-editor) | Common | Deviation | Column counts of each row and the positions of gridBefore/gridAfter are correct, but the top borders of 3-1 and 3-3 above the empty grid are missing. |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#docx-editor) | Common | Deviation | The value axis of the clustered column chart is 0–200 with an interval of 50 (Word: 0–180, interval 20), the rest is correct; round trip matches the original file, and 【已编辑】 appears only in the first paragraph |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#docx-editor) | Common | Deviation | The left axis of the combo chart is 0–200 with an interval of 50 (Word: 0–180, interval 20), the rest is correct |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#docx-editor) | Common | Deviation | The pie chart label “产品丁：14%” is placed above and outside the slice (inside the slice in Word), the rest is correct |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#docx-editor) | Common | Deviation | 界面：新格式（加粗、红色斜体、取消下划线、居中缩进）正确显示，但没有任何格式修订标示与修订竖线 |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#docx-editor) | Common | Deviation | The fractions in display equations shrink to script size as a whole (x+1/x−1 is very small), and the line spacing of the three equations is tight |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#docx-editor) | Ordinary | Missing | Shadow, outline, engrave and emboss are all not displayed (still preserved in the round trip) |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#docx-editor) | Ordinary | Missing | Line numbers are not displayed |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#docx-editor) | Ordinary | Missing | The light yellow page background is not shown; the export keeps w:background FFF2CC |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#docx-editor) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#docx-editor) | Ordinary | Wrong | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary colored bold text |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#docx-editor) | Ordinary | Wrong | The first index entry is split: “表格” is pushed to the right end and the page numbers “2, 6” start a new line, and the other entries are correct |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#docx-editor) | Ordinary | Missing | The enclosed characters are not shown at all. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#docx-editor) | Ordinary | Missing | Horizontal in vertical does not take effect and is shown as ordinary horizontal text |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#docx-editor) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#docx-editor) | Ordinary | Missing | The content of the combined characters is not shown. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#docx-editor) | Ordinary | Wrong | The text inside the text box is rotated 90 degrees as a whole, with Chinese glyphs lying sideways; whole-section vertical text (p07) is displayed as horizontal |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#docx-editor) | Ordinary | Wrong | In the same paragraph, Arabic letters mixed with Korean are not joined and are pressed onto the preceding Korean text. |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#docx-editor) | Ordinary | Deviation | Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines, and Word also indents line 4 |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#docx-editor) | Ordinary | Deviation | Conditional formatting all takes effect, and the header row and first column are bold correctly; the screenshot page is offset horizontally, and the last column of the table is cut off |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#docx-editor) | Ordinary | Deviation | Crop and flip directions are correct, but the picture rotated 30° is shrunk and does not extend beyond its cell |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#docx-editor) | Ordinary | Deviation | Curves, connectors and arrows all display, but the red Bezier curve is distorted |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#docx-editor) | Rare | Missing | The canvas shows only an "Unsupported drawing canvas" placeholder box |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#docx-editor) | Rare | Wrong | Arabic letters are not joined and overlap each other (first paragraph and mixed line), and the order of Arabic letters in the table is reversed; paragraph direction and table direction are correct; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |

### Screenshots of display deductions

*C01-09 Emphasis mark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*C08-12 VML legacy shapes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*C13-01 Inline equation · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-04 Matrix and piecewise function · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*C13-05 Integral, summation and limit · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C14-01 Phonetic guide · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*C01-03 Underline type · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*C04-06 Bullets · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*C05-05 Document grid · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*C07-11 Irregular table · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-02 Line chart and combo chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*C01-12 Text effects · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*C05-07 Line numbers · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*C05-10 Page background color · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p09.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*C10-08 Index · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p05.webp)

*C14-06 Vertical text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p04.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p04.webp)

*C08-06 Freeform curve and arrow · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*C08-11 Drawing canvas · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

## Editing deductions (87 below full marks, 30 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#docx-editor) | Common | Preserved only | The toolbar and the Format menu have only a single underline toggle, with no entry for underline style or underline color, so it cannot be changed to wavy or recolored; typing next to it works.; Export check: Still single, no color |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#docx-editor) | Common | Preserved only | There is no character spacing and scale entry (no Font dialog), so expanded cannot be changed to condensed and the scale cannot be changed; typing next to it is possible; Export check: Expanded line spacing ['60'] (expected -20), scale line ['200'] (expected 150) |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#docx-editor) | Common | Unavailable | Emphasis marks themselves are not displayed, and neither the Format menu, toolbar nor right-click menu has an emphasis mark entry; Export check: There is no way to add an emphasis mark or change its type |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#docx-editor) | Common | Preserved only | Neither the Format menu, the toolbar, the paragraph dialog nor the right-click menu has a paragraph border and shading entry (border and shading buttons appear only in tables), so the line style, color and shading cannot be changed; typing next to it is possible; Export check: Border line style not changed, color not changed, shading color not changed |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#docx-editor) | Common | Preserved only | There is no Asian typography setting entry (neither punctuation compression nor auto space between Asian and Latin text has a switch); typing next to it is possible; Export check: Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#docx-editor) | Common | Preserved only | The paragraph dialog has no outline level item, and only the paragraph style can be changed; the Navigation pane can be opened, but level 2 cannot be changed to level 1; Export check: The outline level of the original level 2 paragraph is still [1, 1] |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#docx-editor) | Common | Preserved only | The style list (Normal, Heading 1, Heading 2, Probe Title, Probe Check, derived heading, inheritance level 1, inheritance level 2, inheritance level 3, no-base style) can only apply styles; neither the right-click nor the Format menu has a "Modify style" entry, so the font of the intermediate-level style cannot be changed; Export check: The effective font of every group of Heading 1 / inheritance levels is unchanged |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#docx-editor) | Common | Preserved only | There is no entry to modify the "Normal" style (the style list can only apply: Normal, Heading 1, Heading 2, Probe Title…); the only way is to change the font size and spacing after of the paragraph directly, which does not change the style itself; Export check: Normal style font size 21→21, spacing after none→none; the sample paragraph's actual font size is 21, spacing after None |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#docx-editor) | Common | Preserved only | Numbering has only the bullet/number toggles and indent increase/decrease, and no entry for defining the number format or setting a start value (neither the right-click menu nor “More → List formatting” has it), so it cannot be changed to “第一、”; Export check: Level 1 numbering chineseCounting "%1、", start value 1 |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md#docx-editor) | Common | Preserved only | The right-click menu, toolbar and "More → List formatting" have no "Restart numbering / Continue numbering" entry, so the list cannot be restarted at 1.; Export check: Still has numId 4 like list A, so it continues the numbering |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#docx-editor) | Common | Preserved only | There is no numbering definition dialog, so "Legal-style numbering" cannot be turned off; Export check: Level 2 is still in legal form (isLgl) |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#docx-editor) | Common | Preserved only | The bullets button only toggles the list, and there is no entry to choose a symbol or picture bullet; Export check: The bullet character, font and picture settings of each level are all identical to the source. |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#docx-editor) | Common | Preserved only | Section break types cannot be changed (page setup has no section type), and "Insert → Break" has only Page break, Section break (next page) and Section break (continuous), with no odd page section break |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#docx-editor) | Common | Preserved only | There is no column setting entry (neither Page Setup nor the Format menu has one), and "Insert → Break" has no column break either, so it cannot be changed to three columns, the line between cannot be toggled, and a column break cannot be inserted; Export check: Columns 2→2, line between True→True, column breaks 1→1 |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#docx-editor) | Common | Preserved only | "File → Page setup" has only paper, orientation and margins, and no document grid setting (characters per line, lines per page); Export check: Converted to 28 characters per line and 22 lines per page, same as the original file |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#docx-editor) | Common | Damaged | "Insert → Watermark" can change the text watermark "内部资料" to "内部资料（已改）", but the dialog acts on the whole document: after the change, new text watermarks appear on pages 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 and 17 (the original has only a text watermark on page 15 and a picture watermark on page 16), and the picture watermark is replaced with a text watermark (opening the dialog on the picture watermark page shows a text watermark, option number 2); after choosing "No watermark" on the picture watermark page, all watermarks disappear together (pages still showing the new watermark: none); Export check: Text watermark ['内部资料']→[]; the picture page has no picture watermark (the text watermark was not changed to the new text) |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#docx-editor) | Common | Preserved only | The header and footer “Options” has only insert page number/total pages/section pages, different first page, different odd and even pages, link to previous, and header and footer distance, with no page number format or start-at setting; Export check: Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1] |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#docx-editor) | Common | Preserved only | After selecting the whole table, the toolbar “Align right” changes only the cell text alignment, and the table position is unchanged (cell displacement 0px); there is no entry for table alignment or left indent (no table properties); Export check: Centered table jc center→center (row level ['center']); left indent 840→840. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#docx-editor) | Common | Preserved only | In the irregular table, "Insert column left/right" in the right-click menu is grayed out and unavailable, so columns cannot be inserted; the right-click menu has only Delete row/Delete column/Delete table, and no way to delete a single cell; Export check: Grid columns 6→6; disappeared cells: none |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#docx-editor) | Common | Preserved only | The VML ellipse and triangle show only an "Unsupported shape" placeholder; the VML rectangular text box can be selected, and after dragging its position is {"x":96,"y":193,"w":203,"h":75} → {"x":96,"y":193,"w":203,"h":75}; there is no entry point for fill color; Export check: Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only). |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#docx-editor) | Common | Preserved only | Neither the Insert menu nor the right-click menu has a "Caption" entry, so a new caption cannot be inserted, and there is no update field to refresh the later numbers; typing next to it is possible (not in the menu: Insert → Caption); Export check: Captions 4→4, no new caption |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#docx-editor) | Common | Preserved only | Neither the Insert menu nor the right-click menu has "Cross-reference" or "Update Field" entries, so a cross-reference cannot be inserted nor updated after changing the heading; typing next to it is possible (not in the menu: Insert → Cross); Export check: Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0. |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#docx-editor) | Common | Preserved only | The equation is a single object: a single click can only place the cursor before or after the equation, and a double click selects the whole equation (after the double click the selection shows no text and the font box shows Cambria Math); there is no equation editor (no equation entry in the Insert menu, right-click or double click), so a single letter cannot be changed; text can be typed next to it (not in the menu: Insert → Equation); Export check: Equations 6→6; changes: none |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#docx-editor) | Common | Preserved only | The fraction and radical are single equation objects (after a double click the selection shows no text and the font box shows Cambria Math), there is no equation editing entry, and the numerator cannot be changed or a degree added to the radical; text can be typed next to them (not in the menu: Insert → Equation); Export check: New numerators appear: none; radicals with a degree 1→1 |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#docx-editor) | Common | Preserved only | The matrix and piecewise function are whole equation objects (after double-click the selection shows no text, and the font box shows Cambria Math), with no equation editing entry, so matrix elements cannot be changed nor rows added to the piecewise function; typing next to it is possible (not in the menu: Insert → Equation); Export check: Matrix elements unchanged (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted) |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#docx-editor) | Common | Preserved only | The integral is a single equation object (after double-clicking the selection shows no text and the font box shows Cambria Math), it has no equation editing entry point, and the integral limits cannot be changed; typing next to it works (the menu has no Insert → Equation); Export check: n-ary operators 3→3; new upper and lower limits: none |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#docx-editor) | Common | Preserved only | The legacy equation object displays as a preview image, and a single click does not select it as an object (the "More" menu has no picture item); dragging does not move it (194,217 → 194,217); there is no entry to edit the object (the preview image itself being non-editable is expected) |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#docx-editor) | Common | Unavailable | The base text with phonetic guides and the pinyin are not shown at all (only "：每个汉字上方标注拼音。" remains); the pinyin text and its size cannot be selected or changed, and there is no phonetic guide entry; typing next to it works.; Export check: Phonetic guides 11→11; new phonetic text none; new phonetic font size (half-points) none |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md#docx-editor) | Common | Partial | Change the "三号" line to 12 pt (Small 4) and then to 20 pt; the font size box has only values and no Chinese size names (measured 16px → 26.6667px).; Export check: The font size was changed but not to 20 pt: size 3 (三号) → ['32', '40'] |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#docx-editor) | Common | Partial | Change the superscript of m² to subscript via "More → Subscript"; there is no entry for raising/lowering the character position.; Export check: Superscript 1→0, subscript 1→2; new text raised 3 pt: none |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#docx-editor) | Common | Partial | The yellow highlight was changed to green through the toolbar highlight color (background rgb(0, 255, 0)); there is no character shading entry, so highlight can only stand in for it; Export check: The yellow line sample became green; text newly given character shading: none |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#docx-editor) | Common | Partial | The toolbar alignment drop-down and the paragraph dialog have only Left/Centered/Right/Justified, with no distributed alignment; the centered paragraph can only be changed to justified.; Export check: The alignment of the centered paragraph is both (justified), not distributed. |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#docx-editor) | Common | Partial | "Format → Clear formatting" removes the red Small 3 direct formatting (rgb(255, 0, 0) → rgb(0, 0, 0)), but also resets the paragraph style to Normal, so Heading 1 formatting is lost too; Heading 1 must be reapplied from the style list to restore the style's formatting (Ctrl+Space has no effect) |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#docx-editor) | Common | Partial | Changing a body paragraph to Heading 2 from the style list gives the paragraph start the number "目标" |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#docx-editor) | Common | Partial | "File → Page setup" can change margins (top 1.46→1.2 in, left 1.1→1.3 in), but has no setting for the gutter and its position; Export check: Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed) |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#docx-editor) | Common | Partial | In the header, “Options → Header distance from edge” can change the header distance from the edge from 0.39 to 0.6 inch; there is no entry for the header paragraph border line (neither the paragraph dialog nor the format menu has border settings); Export check: Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→864 |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md#docx-editor) | Common | Partial | Right-click "Insert row below" inserts a row below the header row: succeeded. Neither the right-click menu nor "More" has a "Repeat header row" switch (no table properties). |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#docx-editor) | Common | Partial | The diagonal-header text can be edited (typing after "季度" succeeded); "More → Borders" has only All borders/Outside borders/Inside borders/Top border/Bottom border/Left border/Right border/No borders/Border Color/Border Color/Border style/Border width, with no diagonal line, so the diagonal line cannot be removed; Export check: The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#docx-editor) | Common | Partial | The right-click menu "Vertical alignment" can change a cell to bottom alignment; there are no cell margin or text direction settings.; Export check: Cells changed: margins 0, vertical alignment 1, text direction 0; reflected: vertical alignment; missing: margins, text direction. |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#docx-editor) | Common | Partial | Dragging the right border of the first column changes the column width (80→120px); neither the right-click menu nor "More" has "AutoFit to contents"; Export check: Column widths [1200, 3000, 4826]→[1800, 2400, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md#docx-editor) | Common | Partial | Selected the large centered picture and dragged the bottom-right handle to resize (454×340 → 369×276px); there is no “Change picture” entry, and the picture can only be deleted and reinserted through “Insert → Image” (6 pictures on this page after insertion) |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#docx-editor) | Common | Partial | Selecting the shape shows only resize handles, and neither “More” nor the right-click menu has fill color or line style settings; typing after the text in the shape succeeded; Export check: Shapes 8→8; changed: text; missing: fill, line style. |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#docx-editor) | Common | Partial | Typing in the text box "链接文本框的文字…" succeeds; the text box has no border setting entry.; Export check: Text boxes 4→4; text changes 1, border changes 0 |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#docx-editor) | Common | Partial | "Colors" in the chart panel can change the 注册量 series to #00B050; there is no data marker style or size setting, and "with/without data markers" can only be switched for the whole chart type.; Export check: Lines with changed color ['注册量'], lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#docx-editor) | Common | Partial | In the chart panel, change the value of 产品甲 to 80, and the sector share goes from 42% to 58%. Data labels can only be switched on or off as a whole (after turning off, there is 1 chart with "category: percentage" labels; after turning on again, 1, with labels turned into plain values and the original "category: percentage" format lost), with no label content, position or format settings.; Export check: Series with changed values ['占比'], series with changed data labels: none |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#docx-editor) | Common | Partial | Right-click "Edit link" changes the address to https://example.net/changed; "Insert → Bookmark…" adds the bookmark "新书签". The link dialog has only display text and URL, with no "Place in This Document"; #新书签 can only be typed by hand. |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#docx-editor) | Common | Partial | In the Changes panel on the right, click ✓ to accept the insertion "请各部门提前十分钟到场" and × to reject the deletion "两天"; pending tracked changes go 21 → 19 and "两天" is restored as body text.; Export check: Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions ['两天']; tracked changes remaining: 0; no tracked-change marks remain in the export, and the other tracked changes were accepted together or lost. |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#docx-editor) | Common | Partial | The number “(1)” is ordinary text, and selecting the digit and changing it to 3 succeeds; the equation itself is a single object (after double-clicking the selection shows no text and the font box shows Cambria Math), it has no equation editing entry point, and the display equation content cannot be changed (the menu has no Insert → Equation); Export check: Equation content changes: none; numbers ['1', '2']→['3', '2'] |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#docx-editor) | Common | Partial | Typing in the plain-text control succeeds; the drop-down list succeeds by choosing “选项三” through the “▾” beside the control; the date control succeeds by choosing the 20th through the calendar button; clicking the unchecked check box makes it checked; Export check: Reflected 3/4: text, drop-down item, date; export defect: check box content is empty. |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#docx-editor) | Ordinary | Preserved only | There is no character border entry, so a character border cannot be added or removed; typing next to it is possible |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md#docx-editor) | Ordinary | Preserved only | There is no hidden text format entry and no switch to show hidden text, so hiding cannot be set or cancelled; typing next to it is possible |
| [C01-11 All caps and small caps](https://quirekit.github.io/docx-bench/en/probes/C01-11/index.md#docx-editor) | Ordinary | Preserved only | There is no all caps / small caps entry, and the Word shortcut ⌘⇧K does not work either (small-caps); typing next to it is possible |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#docx-editor) | Ordinary | Unavailable | The shadow, outline, engrave and emboss effects themselves are not displayed, and there is no text effects entry |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#docx-editor) | Ordinary | Preserved only | There is no drop cap entry (neither the Format menu, Insert menu nor right-click menu has one), so it cannot be changed to in margin or the number of lines dropped modified; typing next to it is possible |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#docx-editor) | Ordinary | Preserved only | The style list has only paragraph styles (Normal, Heading 1, Heading 2, Probe Title, Probe Check, derived heading, inheritance level 1, inheritance level 2, inheritance level 3, no-base style) and no character styles, so a character style cannot be applied to text and a character style's color cannot be changed |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#docx-editor) | Ordinary | Preserved only | The table items in the table right-click menu and “More” are only insert/delete rows and columns, merge/split, and borders and shading, with no table style options (banded rows, last column) |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#docx-editor) | Ordinary | Preserved only | There is no entry to set the character after the number (tab/space); the paragraph dialog can change tab stops but does not cover the separator after the number; typing next to it is possible |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#docx-editor) | Ordinary | Preserved only | There is no page border entry (neither Page Setup, the Format menu nor the Insert menu has one) |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#docx-editor) | Ordinary | Unavailable | Line numbers are not displayed, and Page Setup has no line number option either |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#docx-editor) | Ordinary | Preserved only | Page Setup has no “Vertical alignment”, so centered cannot be changed to top |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#docx-editor) | Ordinary | Unavailable | The page background color itself is not displayed, and there is no page color entry |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#docx-editor) | Ordinary | Preserved only | The table items in the right-click menu and "More" have no row properties, so "Allow row to break across pages" cannot be toggled. |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#docx-editor) | Ordinary | Preserved only | Dragging the handle at the top-left of the table ("Select entire table") to try to move the floating table gives a displacement relative to the page of 0,0; the handle can only select the whole table, and there is no other entry for moving or positioning (no table properties) |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#docx-editor) | Ordinary | Preserved only | After selecting the floating text box, the “More” menu has no picture/shape properties and no position dialog, so the positioning base and offset cannot be changed |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#docx-editor) | Ordinary | Preserved only | Selected the picture and opened “More → Image properties”; the four crop items are grayed out and unavailable (crop items unavailable); there is no entry for rotation angle or horizontal flip |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#docx-editor) | Ordinary | Preserved only | The curve can be selected (scale handles), but neither "More" nor the right-click menu has line color or arrow style settings. |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#docx-editor) | Ordinary | Preserved only | The group object can be selected as a whole, but there is no ungroup/group entry point, so one object in it cannot be moved on its own |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#docx-editor) | Ordinary | Unavailable | The SmartArt area has only an empty placeholder box; neither nodes nor text are shown, and node text cannot be changed or nodes added (the SmartArt in the probe has not yet been made in Word, and the Word reference page is also empty; see Display, "Pending review") |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#docx-editor) | Ordinary | Preserved only | The chart panel has only type, title, legend, data labels, axis and gridline switches, axis titles and data, with no axis minimum/maximum setting, so the axis range cannot be changed. |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#docx-editor) | Ordinary | Preserved only | Right-clicking the date field result has no "Update Field", and the File menu has no document properties entry, so the date cannot be refreshed and properties cannot be changed and then updated in the property field; typing next to it works (not in the menu: File → Properties). |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md#docx-editor) | Ordinary | Preserved only | After changing "材料" to 1500 and selecting the total and pressing F9, the SUM field result is still 2350; right-click also has no "Update Field", so the calculated field cannot be updated. |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#docx-editor) | Ordinary | Damaged | Pressing Alt+F9 shows field codes (MERGEFIELD occurrences 1 → 6), but after changing "金额" to "总额" in the code and pressing Alt+F9 again, the whole merge field becomes plain text "总额", and that MERGEFIELD disappears from the export |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#docx-editor) | Ordinary | Preserved only | There is no "Mark Index Entry" or "Update Index" entry (neither Insert, References nor the right-click menu has them), so an index entry cannot be added nor the index updated; typing next to it is possible (not in the menu: Insert → Index) |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#docx-editor) | Ordinary | Unavailable | The enclosed characters are not shown at all (empty after "缩小文字型："); the text in the enclosure and the enclosure shape cannot be changed, and there is no entry for enclosed characters; typing next to it works. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#docx-editor) | Ordinary | Unavailable | Horizontal in vertical does not take effect and is shown as ordinary horizontal text; changing “05” to “06” works, but there is no horizontal-in-vertical entry point and the feature itself is not displayed |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#docx-editor) | Ordinary | Unavailable | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown. Text can be typed and changed, but there is no entry for combine characters, so the brackets cannot be changed. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#docx-editor) | Ordinary | Unavailable | The content of the combined characters is not shown (empty after "合并字符（…）："); the text of the combined characters cannot be changed and there is no entry for combined characters; typing next to it works. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#docx-editor) | Ordinary | Preserved only | In the vertical text box, click the text and double-click the text, then type "（加）"; the text lands in the anchor paragraph outside the text box and nothing can be typed inside the box (the text in the box is rotated 90 degrees as a whole, with Chinese characters lying sideways). After selecting the text box, neither "More" nor the right-click menu has a text direction entry, so vertical cannot be changed to horizontal. |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#docx-editor) | Ordinary | Preserved only | There is no "+" add button beside the last row and no dedicated entry for repeating sections; "Insert row below" in the table right-click menu is grayed out (message: the table target is no longer valid), so a new repeating item cannot be added |
| [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md#docx-editor) | Ordinary | Preserved only | The embedded object is shown as a preview image and cannot be selected as an object with a single click (the "More" menu has no picture items); dragging cannot move it; there is no entry for double-clicking to edit the workbook (the probe carries only a preview image and is itself not editable). |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md#docx-editor) | Ordinary | Partial | Only a single strikethrough toggle; there is no entry for double strikethrough. Turning off strikethrough with the toolbar strikethrough button succeeds. |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md#docx-editor) | Ordinary | Partial | The theme color is changed to Accent 2 through Theme Colors in the font color; the font list has no "+Headings/+Body" theme font items, so only a specific font can be chosen |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#docx-editor) | Ordinary | Partial | WordArt text can be changed (typing succeeds) and the toolbar font color can change the text color, but the gradient, outline, shadow and warp themselves are not displayed, and there is no WordArt fill/effects entry |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#docx-editor) | Ordinary | Partial | Typing "（改）" in the continued footnote succeeds; but the three short footnotes and the beginning of the long footnote on this page are not shown, only the continued paragraph on the next page is editable, and the short separator on the first page cannot be checked. |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#docx-editor) | Ordinary | Partial | Clicking the legacy unchecked check box makes it checked; clicking or double-clicking the drop-down form field "乙方案" only selects the whole field, no options pop up, and no other item can be chosen |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#docx-editor) | Rare | Unavailable | The drawing canvas shows only an “Unsupported drawing canvas” placeholder box, and the shapes in it cannot be displayed or selected |
| [C15-05 Embedded fonts](https://quirekit.github.io/docx-bench/en/probes/C15-05/index.md#docx-editor) | Rare | Partial | Typing "新字" after the sample text succeeds (font Source Han Serif SC); the probe does not yet have a real embedded font made in Word, so whether the new characters display with the embedded font cannot be verified. |

### Screenshots of editing deductions

*C01-03 Underline type · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

*C01-06 Character spacing and scale · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

*C01-09 Emphasis mark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

*C02-06 Paragraph borders and shading · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

*C02-09 Asian typography · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

*C02-10 Outline level · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

*C04-02 Chinese numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

*C04-04 Continue numbering and restart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

*C04-06 Bullets · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

*C05-03 Section break types · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

*C05-04 Columns · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

*C05-05 Document grid · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

*C05-09 Text watermark and picture watermark · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

*C06-04 Page number format and restart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

*C07-10 Table alignment and indent · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

*C08-12 VML legacy shapes · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

*C10-02 Caption · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

*C13-01 Inline equation · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

*C13-03 Fraction, radical, superscript/subscript · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

*C13-06 Legacy equation object · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

*C01-02 Font size and Chinese size names · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

*C01-07 Highlight and character shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

*C02-01 Alignment · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

*C04-03 Heading numbering linked to heading styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-after.webp)

*C07-02 Repeat header rows across pages · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

*C07-05 Diagonal header · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

*C07-06 Cell margins, vertical alignment and text direction · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

*C08-01 In-line pictures · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-after.webp)

*C08-08 Text box and linked text boxes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

*C09-02 Line chart and combo chart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

*C10-04 Hyperlinks and bookmarks · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

*C12-01 Insertion and deletion tracked changes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

*C13-02 Display equations and equation numbers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

*C15-01 Content controls · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

*C01-08 Character border · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-08-after.webp)

*C01-10 Hidden text · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-after.webp)

*C01-11 All caps and small caps · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-after.webp)

*C01-12 Text effects · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-after.webp)

*C02-08 Drop cap and in margin · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-after.webp)

*C03-03 Character styles and linked styles · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-03-after.webp)

*C03-04 Table styles and conditional formatting · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-after.webp)

*C04-07 Tab and space after the number · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-after.webp)

*C05-06 Page border · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-after.webp)

*C05-07 Line numbers · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-after.webp)

*C05-08 Page vertical alignment · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-after.webp)

*C05-10 Page background color · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-after.webp)

*C07-03 Rows breaking across pages and not breaking · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-after.webp)

*C07-08 Floating tables and text wrapping · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-after.webp)

*C08-03 Positioning base · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-after.webp)

*C08-04 Crop, rotate and flip · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-after.webp)

*C08-06 Freeform curve and arrow · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-after.webp)

*C08-07 Group object · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-07-after.webp)

*C08-09 SmartArt · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-after.webp)

*C09-04 Scatter chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-after.webp)

*C10-05 Date and document property fields · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-after.webp)

*C10-06 Calculation fields and IF fields · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-after.webp)

*C10-07 Mail merge field · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-after.webp)

*C10-08 Index · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-after.webp)

*C14-02 Enclosed characters · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-after.webp)

*C14-03 Horizontal in vertical · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-after.webp)

*C14-04 Combine characters (two lines in one) · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-after.webp)

*C14-05 Combine characters (merged characters) · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-05-after.webp)

*C14-06 Vertical text · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-after.webp)

*C15-02 Repeating section content control · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-after.webp)

*C15-04 Embedded Excel object · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-after.webp)

*C01-04 Strikethrough and double strikethrough · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-after.webp)

*C01-13 Theme fonts and theme colors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-after.webp)

*C08-10 WordArt · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-after.webp)

*C11-04 Footnote separator and continuation separator · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-after.webp)

*C15-03 Legacy form fields · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-03-after.webp)

*C08-11 Drawing canvas · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-after.webp)

*C15-05 Embedded fonts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-after.webp)

## Round trip deductions (0 below full marks, 117 full marks)

No deductions.

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-docx-editor/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-docx-editor/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-docx-editor/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-docx-editor/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-docx-editor/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-docx-editor/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-docx-editor/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-docx-editor/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
