# JitWord: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/jitword/ · zh-CN: https://quirekit.github.io/docx-bench/products/jitword/index.md · en: https://quirekit.github.io/docx-bench/en/products/jitword/index.md

Peer · ranked #13 by total score

- **Version tested**: 4.4 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: next.jitword.com online demo
- **DOCX read/write**: docx4js / mammoth conversion, export regenerated
- **Project**: [https://jitword.com/](https://jitword.com/)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) | **38.9** | 37.1 | 34.2 | 50.5 | 40.3 | 28.4 | 66.7 | 4.4 |

the Word view is one continuous unpaginated sheet, and pages, sections, headers and footers, charts and footnotes are not shown; export regenerates the file, losing every chart and footnote, and equation documents cannot be opened in Word because & is not escaped.

Results reflect only the version tested. Later updates to JitWord are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (88 below full marks, 31 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#jitword) | Common | Wrong | Expanded and condensed are correct; scale 200% is drawn as wider character spacing instead of wider glyphs, and with scale 50% the characters overlap into a clump; after the round trip the scale is normal in Word |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#jitword) | Common | Missing | Dot-type and comma-type emphasis marks are both not displayed; the export contains no emphasis marks |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#jitword) | Common | Wrong | None of the custom tab stops take effect and the text follows default tab stops: centered, right-aligned and decimal-aligned positions are wrong, and none of the right-aligned leaders (dots, hyphens, underscores, middle dots) are shown; tab stops are preserved after the round trip |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#jitword) | Common | Wrong | Three paragraphs with the same border are each framed and not merged, and the three shadings (gray, light blue) are not displayed; after the round trip the shading is lost and only the bottom border of the paragraph remains |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#jitword) | Common | Missing | The Word view does not paginate, so page break before, widow/orphan control, keep with next and keep lines together cannot be shown; the export loses page break before, keep with next and keep lines together, and the "keep lines together" paragraph is written as justified, so its lines are stretched apart in Word |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#jitword) | Common | Wrong | Punctuation compression does not take effect (consecutive punctuation at full width), the full stop does not hang at the line end, the kinsoku-off paragraph still applies kinsoku, and no space is added automatically between Asian and Latin text or between Chinese and digits; only basic line-start/line-end kinsoku is correct; after the round trip the overflow, kinsoku and auto-space settings of each paragraph are lost |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#jitword) | Common | Wrong | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the other overrides are correct; after the round trip it also becomes bold in Word |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#jitword) | Common | Wrong | The Symbol font dot is shown as a box (missing glyph), and the two picture bullets are also shown as boxes; Wingdings arrow, square, check mark and 宋体 ● are correct; after the round trip the Symbol dot is restored, and the picture bullets become ordinary dots |
| [C05-01 Mixed paper sizes and orientations](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md#jitword) | Common | Missing | The Word view is one continuous unpaginated sheet; the three paper sizes and orientations (A4 portrait, A4 landscape, B5) are not shown, and the three pages of content run together at the same width; the three paper sizes are kept in the round trip; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#jitword) | Common | Missing | Continuous paper is uniformly laid out with 2.54 cm margins, so this section’s 3.7/2.6/2.8 cm margins and 1 cm gutter are not displayed; the round trip preserves margins and gutter |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#jitword) | Common | Missing | Section breaks and page breaks cannot be seen on continuous paper, and the odd-page and even-page sections and their blank pages are not reflected; the round trip preserves the four sections and the blank page 6 |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#jitword) | Common | Missing | Two columns, unequal three columns, line between and column break within a column are all not shown, and everything is laid out as a single column; the columns are kept in the round trip |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#jitword) | Common | Missing | Neither the tilted text watermark "内部资料" nor the washed-out picture watermark is shown; both watermarks are kept in the round trip |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md#jitword) | Common | Missing | Only the first section header is shown at the top of the paper and the last section footer at the bottom; the odd/even headers, footers and page numbers of this section are not shown. Kept on round trip. |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#jitword) | Common | Missing | The headers and footers of sections 1 and 2 are both not displayed, so linking and unlinking cannot be shown; preserved in the round trip |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#jitword) | Common | Missing | The Roman numeral page numbers of the front matter and the “- 1 -” style page numbers are both not displayed; preserved in the round trip |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#jitword) | Common | Missing | A footer containing PAGE, NUMPAGES and SECTIONPAGES is not shown. Kept on round trip. |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#jitword) | Common | Missing | The in-line picture, 2×2 table and floating picture in the header are all not displayed; the round trip preserves object positions, but the left and right cell margins of the header table are lost and text sits against the edge |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md#jitword) | Common | Missing | Continuous paper does not paginate, so repeat header rows cannot be shown; the round trip preserves repeat header rows on continuation pages, but the two header text lines become bold |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#jitword) | Common | Missing | Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost in export. |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#jitword) | Common | Wrong | The square, tight and through pictures are all pushed to the left over the body text and the text does not wrap around them; the tight picture moves from the right side to the left, and the top-and-bottom picture is left-aligned instead of centered; behind text and in front of text are correct. After export, the tight picture moves to the left and the top-and-bottom picture is left-aligned. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#jitword) | Common | Wrong | The seven shapes are stacked in one column: gradient and diagonal-stripe pattern fills are not shown, the dashed triangle line is shown as solid, the right arrow becomes a rectangle with no shadow, the heart is missing, and the cloud becomes a solid gray rectangle; the same losses after export |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#jitword) | Common | Wrong | The floating text box is not displayed; linked text boxes do not flow on, the left box grows tall to hold all the text, and the right box is empty and placed below; the borderless text box is correct; after export the floating text box moves to the left, the text in the left box is truncated and the right box is empty |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#jitword) | Common | Missing | The rectangular text box, gradient ellipse, triangle, floating rounded rectangle and dashed arrow are all not displayed, and only the text box text remains; these shapes are lost after export |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#jitword) | Common | Missing | The Word view is one continuous unpaginated sheet (not a downgrade); the column chart and bar chart are not shown, leaving only the caption text; the exported DOCX contains no chart parts, and the charts are lost when opened in Word; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#jitword) | Common | Missing | The line chart and combo chart are both not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#jitword) | Common | Missing | Neither the pie nor the doughnut chart is displayed, leaving only the caption text; the export contains no charts, and the charts are lost in Word |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#jitword) | Common | Missing | The Word view is one continuous unpaginated sheet (not a downgrade); footnote reference marks in the body and footnotes at the page bottom are all not shown; in the export, footnote references and footnote content are all lost (footnotes.xml keeps only the separators); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#jitword) | Common | Missing | The long footnote and its reference mark are not displayed, so continuation and “(continued on next page)” cannot be shown; all footnotes are lost in the export |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#jitword) | Common | Missing | Section-end endnotes i, ii and the document-end endnote iii and their reference marks are all not displayed; the export contains no endnotes.xml, and all endnotes are lost |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#jitword) | Common | Wrong | The matrix is displayed as one line “[102 − 131420]”; the piecewise function is not split into rows and shows the alignment markers as literal “&amp;” and “&lt;”; the export cannot be opened because “&” is not escaped |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#jitword) | Common | Missing | The preview image x²+y²=r² of the legacy equation object is not displayed, and only the surrounding text remains (the probe is not yet a real OLE object); the export cannot be opened because "&" is not escaped |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#jitword) | Common | Wrong | The phonetic text is not placed above the characters but laid out on one line with the base text (such as "pīn拼yīn音"); after the round trip it is likewise expanded into inline text and the ruby structure is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading; the Word view is continuous unpaginated paper, so the slices do not correspond to real pages |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#jitword) | Common | Deviation | Double, dotted, wavy, dashed and red underlines are correct, but thick is drawn as a plain single line, dot-dash as dashed, and words only as a continuous line. After the round trip, all line styles become single and the red underline color is lost. |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#jitword) | Common | Deviation | Left, center, right, justified and single-line distributed are all correct; distributed alignment breaks English words into letters on the last line to stretch it letter by letter (Word works per word); the Word view does not paginate, and export loses page break before; in the edited export, "【已编辑】" appears only at the end of this probe's heading. |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md#jitword) | Common | Deviation | Single, 1.5 lines, 2.5 lines and exactly 28 pt are correct; at least 20 pt is shown as about 32 pt (Word 20 pt) |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#jitword) | Common | Deviation | Spacing before and after in points and in lines is correct, but “Don’t add space between paragraphs of the same style” has no effect, and three paragraphs of the same style are still 12 pt apart; the setting is lost after the round trip |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#jitword) | Common | Deviation | The format of the five levels of Chinese numbering is correct, but the numbers and text of level 2 (一) and level 4 (1) are about 12 to 22 pt further left than in Word |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#jitword) | Common | Deviation | "第1章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; but the whole line of Chinese in Heading 1 "第1章 概述" is not shown as bold (HeiTi at regular weight); the number digits are in a light weight (font substitution) |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#jitword) | Common | Deviation | Level 2 shows 1.1/1.2/2.1 and level 3 shows “一.1.1”, correct, but level 1 “第一部分” extends about 44 pt into the left margin; after the round trip level 3 becomes “1.1.1” |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#jitword) | Common | Deviation | Grid line spacing of about 29 pt matches Word, but the character grid does not take effect, and 28 characters per line are squeezed into about two thirds of the text-area width on the left; the text-area margins also do not follow this section’s settings; the grid is preserved in the round trip |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#jitword) | Common | Deviation | Continuous paper shows the first section’s “first page header” at the top, but does not paginate, so the “non-first-page header” of page 2 has nowhere to show; preserved in the round trip; in the edited export “【已编辑】” appears only at the end of the first paragraph heading, and the rest matches the as-opened export |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#jitword) | Common | Deviation | At the bottom of the page the last section’s footer and its single-line top border are shown, nearly 1 cm from the edge; but this section’s header and its dark blue double-line bottom border are not displayed (the top of the page shows the first section’s header); preserved in the round trip |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md#jitword) | Common | Deviation | Horizontal and vertical merges are correct, but in the five-equal-column table, column A displays about twice as wide as the other columns; after the round trip the merges and column widths are preserved (the export loses all page break before settings, so probes no longer start on a new page, and in Word it goes from 14 pages to 7); in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, and the rest matches the as-opened export |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#jitword) | Common | Deviation | Cell margins, row height and vertical alignment are correct, but the three cells with vertical text, rotate 90° and rotate 270° are shown horizontally; the export loses the text direction, and in Word the three cells become horizontal |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#jitword) | Common | Deviation | The A2/A3 conflict is shown as a blue single line instead of a red double line, and horizontal-stripe shading is shown as solid; in the export the red double line at the conflict is kept, but the 25% pattern shading and the horizontal stripes are lost and become solid |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#jitword) | Common | Deviation | The Word view is one continuous unpaginated sheet (not a downgrade); the table of contents shows multilevel indents, dotted leaders and page numbers, but the leaders end before the page numbers, page numbers are not right-aligned to the text area edge, entry line spacing is too large, and the text uses font substitution; after the round trip the TOC field is kept, but the indents of level 2 and 3 entries become smaller and the font size of level 1 entries becomes larger; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#jitword) | Common | Deviation | The hyperlink text is shown in bold with a bold underline; after the round trip the external link is preserved, but the screen tip is lost, the bookmarks “示例书签” and “插入点书签” are lost, and the internal link target of the bookmark becomes a nonexistent “____” |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#jitword) | Common | Deviation | 界面：新格式正确显示，但没有任何格式修订标示与修订竖线 |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#jitword) | Common | Deviation | 界面：修订按类型（插入绿、删除红）而非按作者着色，“实施日期另行通知”加粗显示但无格式修订标示；批注只有范围高亮 |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#jitword) | Common | Deviation | The Word view is one continuous unpaginated sheet (not a downgrade); inline fractions, radicals and subscripts are correct, but the linear fraction 1/4 and the skewed fraction 3/8 are both shown as stacked fractions; in word/document.xml of the exported DOCX the "&" in the equation text is not escaped, so the XML is invalid, and both the as-opened export and the edited export report errors and cannot be opened in Word |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#jitword) | Common | Deviation | Unnumbered display equations are centered correctly, but the two numbered equations are not centered, the number follows the equation instead of being right-aligned, and the fraction in equation (2) shrinks to inline size; the export cannot be opened because "&" is not escaped |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#jitword) | Common | Deviation | Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size and the line spacing of the three equations is squeezed; the export cannot be opened because “&” is not escaped |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#jitword) | Ordinary | Missing | Neither the single-line black box nor the red double-line box is shown; the export contains no character border |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#jitword) | Ordinary | Missing | Shadow, outline, engrave and emboss are all shown as ordinary text; the export contains none of these four effects |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#jitword) | Ordinary | Wrong | Drop cap and in margin are both drawn as a large letter on a line of its own, with the body below it instead of wrapping around; the export contains no drop cap frame, and in Word it is likewise shown as a separate large-letter paragraph |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#jitword) | Ordinary | Wrong | Only the header row's blue fill and rule are shown: the header row text is not white and bold; banded rows, banded columns, first column, last column and total row formatting are not shown, and cells are not centered. After the round trip, only the header row fill and borders are kept; the other conditional formatting is lost. |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#jitword) | Ordinary | Wrong | The default tab and no-separator groups are correct; in the group with the individual 42 pt tab stop the first-line text falls at 63 pt, and the “space after number” group is still displayed with a tab and hanging indent; after the round trip the custom 42 pt tab stop is lost and the first-line text falls at about 60 pt |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#jitword) | Ordinary | Missing | The page border is not displayed; the round trip preserves the double-line page border |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#jitword) | Ordinary | Missing | Line numbers are not displayed; line numbers are preserved in the round trip, but the “suppress line numbers” paragraph setting is lost, and the 3 lines of that paragraph are also counted in the numbering |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#jitword) | Ordinary | Missing | Continuous paper has no pages, so neither vertical centering nor bottom alignment is reflected; the round trip preserves the vertical alignment of both pages |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#jitword) | Ordinary | Missing | The light yellow page background is not shown on screen; w:background is lost in the exported file. |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#jitword) | Ordinary | Missing | Continuous paper does not paginate, so rows breaking across pages and not breaking cannot be shown; the export loses cantSplit, and row 2 is split across pages in Word |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#jitword) | Ordinary | Wrong | The two floating tables become ordinary tables on their own lines, the first moves from the right to the left, and the body text does not wrap; the export keeps the floating position and wrapping |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#jitword) | Ordinary | Wrong | None of the five text boxes is positioned by its reference: the box relative to the margin lands on the C08-02 body text, the four boxes relative to page, column, paragraph and character press on the later part of this probe and the content of C08-06 and C08-07, and the two-column section is shown as a single column; after export, the box relative to the bottom right of the margin moves to the top left corner of the page |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#jitword) | Ordinary | Wrong | Crop is correct, but the three pictures with horizontal flip, vertical flip and rotate 90° plus horizontal flip are not flipped, and the picture rotated 30° extends out of its cell and presses on the one above; after export the three flips are lost |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#jitword) | Ordinary | Wrong | The polyline polygon, straight arrow, elbow connector and green dashed curve display, but the red Bezier curve, orange left-right arrow and gray arc arrow are missing; these three objects are lost after export |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#jitword) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度 |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#jitword) | Ordinary | Wrong | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary colored bold text; the WordArt effects are lost after export |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#jitword) | Ordinary | Missing | The scatter chart is not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md#jitword) | Ordinary | Wrong | The nested IF field takes the inner field code as the result and shows "4 > 3 "条件成立" "条件不成立" 条件成立" (the code leaks into the result); the formula and the table sum results are correct. After the round trip the field code leaks in the same way, and the formula, SUM and AVERAGE fields are flattened into static text. |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#jitword) | Ordinary | Wrong | The IF field code in the salutation line leaks as “«收件人»«性别» = “女” “女士” “先生” 先生：” (Word shows “«收件人»先生：”); it leaks the same way after the round trip, and MERGEFIELD is frozen into static text |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#jitword) | Ordinary | Missing | The four footnotes, short separator and continuation separator are not shown; all footnotes are lost in export. |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#jitword) | Ordinary | Wrong | 界面：丙段在新旧两处都按普通文字显示、没有任何移动标记，读者看到的是重复段落；两处丙段字号也大于正文 |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#jitword) | Ordinary | Missing | The enclosed characters are not shown at all (empty after "缩小文字型/增大圈号型"); the enclosed characters are lost after the round trip. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#jitword) | Ordinary | Missing | The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; the export contains no eastAsianLayout, and horizontal in vertical is lost after the round trip |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#jitword) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown. After the round trip, combine characters is lost and becomes ordinary text. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#jitword) | Ordinary | Missing | The content of the combined characters is not shown ("示例单位" and "合并字符示例" disappear); the content is lost after the round trip. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#jitword) | Ordinary | Missing | Text box vertical text and whole-section vertical text are both displayed as horizontal; after the round trip the whole-section vertical text (tbRl) is preserved, and the text box vertical text (eaVert) is lost and becomes horizontal |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#jitword) | Ordinary | Missing | The check box form field (☒/☐) and the drop-down form field result "乙方案" are both not shown; export contains no form fields, and they are missing after the round trip as well. |
| [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md#jitword) | Ordinary | Missing | The probe does not yet contain a real embedded workbook, and the object preview image is also not displayed (only blank is left); the export contains no preview image, and it is lost after the round trip |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md#jitword) | Ordinary | Missing | Page content matches, but the interface does not treat it as read-only: the edit command wrote “【已编辑】” into the protected first paragraph heading; the export loses documentProtection, writeProtection and the exception regions; in the edited export “【已编辑】” appears only at the end of the first paragraph heading; the Word view is non-paginated continuous paper, and the slices do not correspond to real pages |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md#jitword) | Ordinary | Deviation | Double strikethrough is displayed as single strikethrough; after the round trip, double strikethrough becomes single strikethrough. |
| [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md#jitword) | Ordinary | Deviation | The two nested tables are correct, but the left column of the outer table with two equal-width columns is clearly too wide; kept in the round trip |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#jitword) | Ordinary | Deviation | The in-line group is correct, but the floating copy is left-aligned rather than horizontally centered, and the arrow tip presses into the body text below; after export the floating copy is still left-aligned. |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#jitword) | Ordinary | Deviation | Index entries, sorting and level-2 entries are correct, but there are no dot leaders and the page numbers follow the entries instead of being right-aligned; after the round trip the leaders and right alignment are restored in Word, but INDEX/XE fields are frozen into static text |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#jitword) | Ordinary | Deviation | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2"); the export loses the autoSpaceDE/DN off setting, and after the round trip the "turn off automatic spacing" line is also spaced |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#jitword) | Rare | Wrong | The RTL paragraph is shown left-aligned, the full stop is at the right end, and the order of the mixed line "Word 2016/120/2026" is wrong; the first column of the RTL table is at the far left; the export loses all bidi/rtl/bidiVisual, and after the round trip both paragraphs and tables become left to right; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph; the Word view is continuous unpaginated paper, so slices do not correspond to real pages |

### Screenshots of display deductions

*C01-06 Character spacing and scale · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C01-09 Emphasis mark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*C02-06 Paragraph borders and shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*C02-07 Pagination control · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C02/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C02/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C03-05 Direct formatting overriding styles · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*C05-01 Mixed paper sizes and orientations · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-02 Margins and gutter · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-03 Section break types · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-04 Columns · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)

*C05-09 Text watermark and picture watermark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*C06-02 Different odd and even · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-03 Link to previous section and unlink · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-04 Page number format and restart · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-05 Page X of Y · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-06 Pictures, tables and floating objects in headers · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*C07-02 Repeat header rows across pages · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C08-02 Wrapping style · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C08/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C08-12 VML legacy shapes · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C08/p06.webp)

*C09-01 Column chart and bar chart · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C09-02 Line chart and combo chart · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C09-03 Pie and doughnut charts · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C11-01 Footnote number format and per-page restart · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)

*C11-02 Long footnote continued across pages · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*C11-03 Endnote position · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*C13-04 Matrix and piecewise function · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-06 Legacy equation object · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C14-01 Phonetic guide · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C01-03 Underline type · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)

*C02-03 Line spacing · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*C02-04 Spacing before and after · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*C04-02 Chinese numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*C04-05 Legal-style numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*C05-05 Document grid · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C06-01 Different first page · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-07 Header border line and distance from the edge · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*C07-01 Horizontal and vertical merging · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*C10-01 Table of contents · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)

*C10-04 Hyperlinks and bookmarks · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C12/p02.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-02 Display equations and equation numbers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C01-08 Character border · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C01-12 Text effects · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*C02-08 Drop cap and in margin · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C03-04 Table styles and conditional formatting · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*C04-07 Tab and space after the number · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C04/p03.webp)

*C05-06 Page border · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-07 Line numbers · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-08 Page vertical alignment · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-10 Page background color · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*C07-03 Rows breaking across pages and not breaking · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)

*C07-08 Floating tables and text wrapping · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C08-04 Crop, rotate and flip · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*C08-06 Freeform curve and arrow · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C09-04 Scatter chart · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C10-06 Calculation fields and IF fields · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C10-07 Mail merge field · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C11-04 Footnote separator and continuation separator · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C11/p03.webp)

*C12-03 Moved tracked change · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-06 Vertical text · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C14/p02.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*C15-04 Embedded Excel object · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*C17-01 Restrict editing and read-only recommended · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

*C01-04 Strikethrough and double strikethrough · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C07-04 Nested tables · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C08-07 Group object · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C10-08 Index · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

## Editing deductions (63 below full marks, 11 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#jitword) | Common | Unavailable | Neither the imported dot-style nor the comma-style emphasis marks are shown; the underline and case drop-downs on "Home" and the ribbons have no entry for emphasis marks.; Export check: There is no way to add an emphasis mark or change its type |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#jitword) | Common | Unavailable | Custom tab stops do not take effect and leaders are not shown; there is no ruler, and neither the paragraph indent panel nor the right-click menu has a tab stop entry, so tab stops cannot be added or deleted; Export check: Added tab stops none; deleted tab stops none |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#jitword) | Common | Unavailable | Continuous view does not paginate, so page break before, widow/orphan control, keep with next and keep lines together cannot be shown; the paragraph indent and line spacing panels do not have these switches either; Export check: Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 0 places |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#jitword) | Common | Unavailable | The ribbon, the paragraph panel and right-click have no switch for punctuation compression or automatic spacing between Asian and Latin text; after import punctuation is not compressed and no spacing is added between Asian and Latin text, so the feature itself is not shown; Export check: Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted) |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#jitword) | Common | Preserved only | Style inheritance is displayed mostly correctly, and typing around it is possible; but Home has only a paragraph/heading level 1-6 node type dropdown and no entry to modify style definitions, so the font of an intermediate-level style cannot be changed; Export check: The effective font of every group of Heading 1 / inheritance levels is unchanged |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#jitword) | Common | Preserved only | Body text and default formatting display correctly; there is no entry to manage styles or modify the Normal style, so the Normal font size and spacing after cannot be changed; Export check: Normal style font size 21→21, spacing after none→none; the sample paragraph's actual font size is 21, spacing after None |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#jitword) | Common | Preserved only | "Numbering drop-down → Word numbering settings" has only start value, format, template, alignment, suffix and position, and no "legal-form numbering" switch, so it cannot be turned off (level 1 still extends into the left margin); Export check: Level 2 is still in legal form (isLgl) |
| [C05-01 Mixed paper sizes and orientations](https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md#jitword) | Common | Unavailable | Continuous single-page view: neither the landscape section nor the B5 section is displayed; Page Setup on the right has only one orientation and paper for the whole document and no sections, so the landscape section cannot be changed to portrait and the B5 section to A4 separately; Export check: The landscape section is now 16838×11906, and the B5 section is now 10318×14570, same as the original file |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#jitword) | Common | Unavailable | Continuous view does not show section breaks or page breaks; Insert has only divider/separator/columns and no section break entry, so a next-page break cannot be changed to continuous and an odd-page section break cannot be inserted |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#jitword) | Common | Unavailable | Two columns, three columns and the line between are all shown as a single column; "Insert → Columns" only inserts a new column layout block (undone) and cannot change the number of columns of this section, turn the line between on or off, or insert a column break; Export check: Columns 2→2, line between True→True, column breaks 1→1 |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#jitword) | Common | Preserved only | Grid line spacing is displayed correctly but the character grid does not take effect; the “Page Setup” panel on the right has only orientation, paper and margins and no document grid, so characters per line and lines per page cannot be changed; Export check: Converted to 28 characters per line and 22 lines per page, same as the original file |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#jitword) | Common | Unavailable | Both the imported text watermark and picture watermark are not shown; "Page Setup → Watermark Settings" has the watermark enabled as off, does not recognize the imported watermarks, and the watermark text cannot be changed nor the picture watermark deleted.; Export check: Text watermark ['内部资料']→['内部资料']; the picture page still has the picture watermark |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md#jitword) | Common | Unavailable | Continuous view shows only one header layer and one footer layer for the whole document (from the last section), neither the odd-page nor the even-page footer is displayed, and they cannot be changed separately; Export check: Odd-page footer not edited; even-page footer not edited. |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#jitword) | Common | Unavailable | Continuous view has only one header layer and one footer layer, headers and footers of sections 1 and 2 are both not displayed, and there is no “Link to previous” switch |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#jitword) | Common | Unavailable | Continuous view does not paginate and does not show page numbers; Insert has no page number entry, footer editing says “Page number fields cannot be edited”, and the page number format or start number cannot be changed; Export check: Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1] |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#jitword) | Common | Unavailable | The footer can only edit plain text (it says “Only text editing is supported, page number fields cannot be edited”), and Insert has no page number/page count fields either, so “第 X 页 共 Y 页” cannot be inserted; Export check: "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2 |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#jitword) | Common | Unavailable | The in-line picture, 2×2 table and floating picture in the header are all not displayed; double-clicking the header allows only text editing (“Only text editing is supported”); Export check: Floating picture position unchanged; table cell text unchanged |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#jitword) | Common | Unavailable | The header of this section and its double bottom border are not displayed; double-clicking the footer only enters a "text editing only" state, and there is no setting for header/footer border lines or distance from the edge; Export check: Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→567 |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#jitword) | Common | Unavailable | Neither diagonal line of the diagonal header is displayed, and the table floating toolbar and right-click menu have no diagonal line entry either; Export check: The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#jitword) | Common | Preserved only | Table alignment and indent are displayed correctly; neither the table floating toolbar, the block handle nor right-click has a table alignment or indent entry, and “Home → Text alignment” changes only cell text; Export check: Centered table jc center→center (row level none); left indent 840→840. |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#jitword) | Common | Unavailable | The VML rectangle, gradient ellipse, triangle, floating rounded rectangle and dashed arrow are all not shown; only the text box text remains, and it cannot be moved or have its fill color changed; Export check: These shapes are not in the export (originally 5); the shapes are lost. |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#jitword) | Common | Unavailable | The column chart and bar chart are both not displayed; only the description text remains, and the chart data or title cannot be changed; Export check: There is no chart part in the export (originally 2); the charts may have been converted to pictures or lost. |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#jitword) | Common | Unavailable | The line chart and combo chart are both not displayed; only the description text remains, and the series color or data markers cannot be changed; Export check: There is no chart part in the export (originally 2). |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#jitword) | Common | Unavailable | Neither the pie nor the doughnut chart is displayed, leaving only the caption text, and slice values or data labels cannot be changed; Export check: There is no chart part in the export (originally 2). |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#jitword) | Common | Preserved only | Captions are displayed correctly but are static text; Insert has only table of contents, quote (block quote) and similar, with no insert caption entry, so a new caption cannot be inserted with numbering continued; Export check: Captions 4→4, no new caption |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#jitword) | Common | Preserved only | The cross-reference is displayed correctly but as static text; the UI has no entry for inserting a cross-reference or updating fields; Export check: Reference fields 7→0; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0. |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#jitword) | Common | Unavailable | After import, footnote references and footnote content are all lost, and the interface (Insert, Review and other tabs) has no entry for inserting footnotes or setting the number format; export has no footnoteReference.; Export check: Footnote references 5→0; number format decimalEnclosedCircleChinese→decimalEnclosedCircleChinese |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#jitword) | Common | Unavailable | The long footnote and its reference mark are both not displayed, and there is no footnote entry, so footnote text cannot be changed; Export check: This probe has no footnote reference in the export. |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#jitword) | Common | Unavailable | Neither section-end nor document-end endnotes are displayed, and there is no entry to insert endnotes or set the endnote position; Export check: Endnote references 2→0; position sectEnd→docEnd; the position is not end of section. |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#jitword) | Common | Unavailable | Tracked formatting changes are displayed directly in the changed formatting, with no change mark, and clicking does not pop up an accept/reject mini window, so an individual formatting change cannot be accepted; Export check: Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export). |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#jitword) | Common | Unavailable | After import, the comments are left with only the body text highlight; the comment list shows 0 items, clicking the highlight does not show the comment content, and replying or marking resolved is impossible; export contains no comments at all.; Export check: New replies 0; comments newly marked resolved 0 |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#jitword) | Common | Unavailable | The preview image of the legacy equation object is not displayed, only the surrounding text remains, and it cannot be selected or moved; Export check: No legacy equation object can be found in the export (the preview image is lost). |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#jitword) | Common | Unavailable | After import, the phonetic guide is expanded into inline text (the phonetic text is not above the characters); there is no phonetic guide entry, and changing "zhǎng" to "cháng" and setting size 6 (六号) only edits ordinary text; the export has no ruby; Export check: There is no phonetic guide in the export (originally 11); the phonetic guides are lost. |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#jitword) | Common | Preserved only | The content controls are displayed correctly but have been flattened to ordinary text: clicking the check box, drop-down items and date does nothing, and only the plain text one can be typed in; the export contains no w:sdt; Export check: There is no content control (w:sdt) in the export; the controls were rewritten as plain text. |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#jitword) | Common | Partial | The "Home → Underline" drop-down can choose a wavy line and set red in the color palette, and the editor shows it correctly; but the exported DOCX falls back to a single line and loses the underline color; Export check: Still single, no color |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#jitword) | Common | Partial | "Home → Superscript/Subscript" can change m² to subscript (superscript must be cleared first), exported as vertAlign=subscript; there is no entry point for raising or lowering character position; Export check: Superscript 1→0, subscript 1→2; new text raised 3 pt: none |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#jitword) | Common | Partial | Selected the expanded-spacing paragraph and chose -1pt through “Home → Character spacing”, and selected the 200%-scale paragraph and chose 150% in the “Character scale” drop-down; the export spacing=-20 and w=150 are correct; but in the editor 150% is drawn by stretching the whole run, and characters overlap |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#jitword) | Common | Partial | Only one entry, "Home → Background Color": changing yellow highlight to green turns it into shading (export has w:shd rather than w:highlight); adding shading to text works normally.; Export check: The yellow line sample became green; text newly given character shading: none |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md#jitword) | Common | Partial | In the "Home → Paragraph indent" panel, first line is changed to 0, hanging to 2 em and left indent to 2 em, and the editor shows a hanging indent of 2 characters; but in the exported DOCX all indents of this paragraph are lost (no w:ind); Export check: The first-line indent paragraph was not changed to hanging; sample paragraphs with changed left indent: none |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#jitword) | Common | Partial | "Home → Spacing before/after → Custom" changes spacing before to 12 pt and after to 6 pt, and the editor shows it correctly; but the export writes both spacing before and after as 0; Export check: Spacing before before=0 beforeLines=None (240 expected, no line unit); spacing after after=0 afterLines=None (original 156/50) |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#jitword) | Common | Partial | "Home → Paragraph border" can change the red-bordered paragraph to dashed, blue, all borders, and the editor shows it correctly, but the export keeps only a dashed bottom border; paragraph shading is not shown and has no entry point; Export check: Border line style changed, color changed, shading color not changed |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#jitword) | Common | Partial | Imported outline-level paragraphs become heading nodes; changing the "outline level 2" paragraph to a level-1 heading with "Home → Paragraph Type" leaves its look unchanged and the "Outline" navigation on the left is promoted accordingly; but export writes it as the "Heading 1" style rather than as an outline level. |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#jitword) | Common | Partial | "Home → Clear" clears direct formatting but also clears the formatting that comes from styles: Heading 1 loses bold and the style font, the inheritance level 1 paragraph loses the KaiTi dark blue color but keeps centering, and it is not restored to the style's formatting; Export check: Only part of the direct formatting of "标题1+直接格式" is cleared |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#jitword) | Common | Partial | The "Home → paragraph type drop-down" can change a body paragraph to a level 2 heading (exported as Heading2), but in the editor this paragraph neither gets the "1.3" heading number nor changes to the heading look; Export check: This paragraph has heading level 2 and no numbering (a heading style is applied but there is no numbering) |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#jitword) | Common | Partial | The unordered list has no symbol library or picture bullet entry; the only workaround is to type ◆ by hand in the template box of "Numbering dropdown → Word numbering settings", and the export is the decimal format plus the text ◆ |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#jitword) | Common | Partial | The "Page Setup" dialog on the right can change the top/left margins (after changing to 3.0 cm the text area changes accordingly), but there is no gutter setting; and the exported DOCX still has the original margins, so the change was not kept.; Export check: Margins and gutter are both the same as the original file |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#jitword) | Common | Partial | Double-click the header to enter the "Header: text editing only" state; text appended to the first-page header is kept in the exported header after clicking Done. There is no "Different First Page" switch, so different first page cannot be turned off.; Export check: The first-page header text was changed; Different first page is still on |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#jitword) | Common | Partial | The table floating toolbar “Vertical alignment” can change the “top-aligned” cell to bottom, and the export has vAlign=bottom; there is no entry for cell margins and text direction (all three text directions are also displayed horizontally); Export check: Cells changed: margins 0, vertical alignment 1, text direction 3; reflected: vertical alignment, text direction; missing: margins. |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#jitword) | Common | Partial | Dragging the column border changes the column width (first column 2.12→3.7 cm, and the exported gridCol changes accordingly); the interface has no AutoFit to contents / AutoFit entry; Export check: Column widths [1200, 3000, 4826]→[2100, 3000, 4830]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#jitword) | Common | Partial | Cell borders offer line width, line style and border position, and the cell background color can be changed (exported shd 8CE99A); there is no border color option, and after choosing "All borders" the line width returns to the default 1px, and the exported border is 0.75 pt |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#jitword) | Common | Partial | After selecting cells 1-3 and 2-2, the table floating toolbar “Add column right” adjusts spans and gridBefore/After correctly; there is no entry to delete a single cell, and after export all column widths of the table are lost (every gridCol is 100); Export check: Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#jitword) | Common | Partial | The picture floating bar can change square to "block picture" (equivalent to top and bottom, the body text moves below the picture); a floating picture can be dragged to a new position, but the body text does not wrap around it and the picture covers the text, and export is wrapNone (tight/through wrapping was already lost).; Export check: The first picture wraps in line; pictures with changed position/size: [2, 3] (only XML offsets are compared, so the reflow effect cannot be judged) |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#jitword) | Common | Partial | Text can be typed after the existing text inside the rectangle shape and is kept on export; selecting the shape shows only handles, with no entry for fill color or line style.; Export check: Shapes 8→7; changed: text; missing: fill, line style. |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#jitword) | Common | Partial | Text can be typed in the linked text box and is kept on export; selecting the text box shows only handles, and the right-click menu has no border entry either, so the text box border cannot be changed.; Export check: Text boxes 4→4; text changes 1, border changes 0 |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#jitword) | Common | Partial | After setting a new paragraph as a level-2 heading, the TOC block's "Update Table" can add the new entry; but after the update all entries' page numbers become 1 (chapter 2 was originally on page 2), and the new heading has no 1.3 number either; the export is the same |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#jitword) | Common | Partial | Clicking the hyperlink → Edit can change the address, and the exported rels has the new address; the interface has no entry to insert a bookmark, so a new bookmark cannot be added and linked to; Export check: New external address ['https://example.com/docs-v2']; new bookmarks ['H_2209be21_1ea7_4859_8961_b1129e2b85'], of which linked none |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#jitword) | Common | Partial | Tracked changes are not colored by author, the popup does not show the author, and Review has only accept all/reject all; the only way is to click through the change popups one by one, and after accepting reviewer A's insertion, reviewer B's and C's changes are still there in the export; Export check: Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1}; cleared ['审阅者甲', '审阅者丁'], partly reduced: none, untouched ['审阅者乙', '审阅者丙']; the changes of more than one author were cleared (looks like accept all) |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#jitword) | Common | Partial | Double-clicking the equation opens the "LaTeX equation editor"; after the source E=mc^2 is changed to E=Mc^2 and inserted, display and exported OMML are correct; only the LaTeX source can be changed |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#jitword) | Common | Partial | In the LaTeX equation editor the display equation c² was changed to d², and the equation number (1) was edited directly to (3); export is correct; only the source can be edited, and the number is ordinary text |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#jitword) | Common | Partial | In the LaTeX equation editor the numerator x+1 was changed to x+2 and degree 4 added to the radical; display and export (m:deg=4) are correct; only the source can be edited |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#jitword) | Common | Partial | After import the matrix has lost its rows and columns; it can only be rewritten as a bmatrix in the LaTeX equation editor with one element changed, and the piecewise function rewritten as a three-row cases, which the editor displays correctly; on export it becomes “$$…$$” text and the equations are lost; Export check: There is no OMML equation in the export (originally 2). |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#jitword) | Common | Partial | In the LaTeX equation editor the integral upper limit 1 was changed to 2; display and exported OMML are correct; only the source can be edited |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md#jitword) | Ordinary | Partial | "Home → Strikethrough" has only single strikethrough and no double strikethrough entry (imported double strikethrough is also shown as a single line); removing strikethrough works |

### Screenshots of editing deductions

*C01-09 Emphasis mark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-after.webp)

*C02-05 Tab stops · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-after.webp)

*C02-07 Pagination control · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-after.webp)

*C02-09 Asian typography · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-after.webp)

*C03-01 Style inheritance chain · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-after.webp)

*C05-01 Mixed paper sizes and orientations · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-after.webp)

*C05-03 Section break types · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-after.webp)

*C05-04 Columns · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-after.webp)

*C05-05 Document grid · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-after.webp)

*C05-09 Text watermark and picture watermark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-after.webp)

*C06-02 Different odd and even · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-after.webp)

*C07-05 Diagonal header · Editing Unavailable (no entry point in the UI, so the display is shown instead)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C07-10 Table alignment and indent · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-after.webp)

*C08-12 VML legacy shapes · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-after.webp)

*C10-02 Caption · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-after.webp)

*C11-03 Endnote position · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-after.webp)

*C12-02 Tracked formatting changes · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-after.webp)

*C12-05 Comments, replies and resolved · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-after.webp)

*C13-06 Legacy equation object · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-after.webp)

*C15-01 Content controls · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-after.webp)

*C01-03 Underline type · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-after.webp)

*C02-02 Indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-after.webp)

*C02-04 Spacing before and after · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-after.webp)

*C02-06 Paragraph borders and shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-after.webp)

*C02-10 Outline level · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-after.webp)

*C04-03 Heading numbering linked to heading styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-after.webp)

*C04-06 Bullets · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-after.webp)

*C06-01 Different first page · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-after.webp)

*C07-06 Cell margins, vertical alignment and text direction · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-after.webp)

*C07-09 Border conflicts and cell shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-after.webp)

*C08-08 Text box and linked text boxes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-after.webp)

*C10-01 Table of contents · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-after.webp)

*C10-04 Hyperlinks and bookmarks · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-after.webp)

*C12-06 Multiple authors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-after.webp)

*C13-01 Inline equation · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-after.webp)

*C13-02 Display equations and equation numbers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-after.webp)

*C13-03 Fraction, radical, superscript/subscript · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-after.webp)

*C01-04 Strikethrough and double strikethrough · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-after.webp)

## Round trip deductions (77 below full marks, 42 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#jitword) | Common | Lost | Dot-type and comma-type emphasis marks are both not displayed; the export contains no emphasis marks |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#jitword) | Common | Lost | Three paragraphs with the same border are each framed and not merged, and the three shadings (gray, light blue) are not displayed; after the round trip the shading is lost and only the bottom border of the paragraph remains |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#jitword) | Common | Lost | The Word view does not paginate, so page break before, widow/orphan control, keep with next and keep lines together cannot be shown; the export loses page break before, keep with next and keep lines together, and the "keep lines together" paragraph is written as justified, so its lines are stretched apart in Word |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#jitword) | Common | Lost | Indent and bold are displayed correctly, and navigation levels cannot be checked from the page; the export loses the outline levels, so appearance in Word is unchanged but the paragraphs no longer appear in the Navigation pane |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#jitword) | Common | Lost | Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost in export. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#jitword) | Common | Lost | The seven shapes are stacked in one column: gradient and diagonal-stripe pattern fills are not shown, the dashed triangle line is shown as solid, the right arrow becomes a rectangle with no shadow, the heart is missing, and the cloud becomes a solid gray rectangle; the same losses after export |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#jitword) | Common | Lost | The rectangular text box, gradient ellipse, triangle, floating rounded rectangle and dashed arrow are all not displayed, and only the text box text remains; these shapes are lost after export |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#jitword) | Common | Lost | The Word view is one continuous unpaginated sheet (not a downgrade); the column chart and bar chart are not shown, leaving only the caption text; the exported DOCX contains no chart parts, and the charts are lost when opened in Word; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#jitword) | Common | Lost | The line chart and combo chart are both not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#jitword) | Common | Lost | Neither the pie nor the doughnut chart is displayed, leaving only the caption text; the export contains no charts, and the charts are lost in Word |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#jitword) | Common | Lost | The Word view is one continuous unpaginated sheet (not a downgrade); footnote reference marks in the body and footnotes at the page bottom are all not shown; in the export, footnote references and footnote content are all lost (footnotes.xml keeps only the separators); in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#jitword) | Common | Lost | The long footnote and its reference mark are not displayed, so continuation and “(continued on next page)” cannot be shown; all footnotes are lost in the export |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#jitword) | Common | Lost | Section-end endnotes i, ii and the document-end endnote iii and their reference marks are all not displayed; the export contains no endnotes.xml, and all endnotes are lost |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#jitword) | Common | Lost | 界面：新格式正确显示，但没有任何格式修订标示与修订竖线 |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#jitword) | Common | Lost | Display to be checked in the interface; the exported comments.xml is empty, and the 4 comment ranges and references, reply relations and resolved status (commentsExtended.xml) are all lost |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#jitword) | Common | Corrupted | The Word view is one continuous unpaginated sheet (not a downgrade); inline fractions, radicals and subscripts are correct, but the linear fraction 1/4 and the skewed fraction 3/8 are both shown as stacked fractions; in word/document.xml of the exported DOCX the "&" in the equation text is not escaped, so the XML is invalid, and both the as-opened export and the edited export report errors and cannot be opened in Word |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#jitword) | Common | Corrupted | Unnumbered display equations are centered correctly, but the two numbered equations are not centered, the number follows the equation instead of being right-aligned, and the fraction in equation (2) shrinks to inline size; the export cannot be opened because "&" is not escaped |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#jitword) | Common | Corrupted | Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size and the line spacing of the three equations is squeezed; the export cannot be opened because “&” is not escaped |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#jitword) | Common | Corrupted | The matrix is displayed as one line “[102 − 131420]”; the piecewise function is not split into rows and shows the alignment markers as literal “&amp;” and “&lt;”; the export cannot be opened because “&” is not escaped |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#jitword) | Common | Corrupted | Integral, summation, limit and double-integral structure and limits are correct (font substitution); the export cannot be opened because “&” is not escaped |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#jitword) | Common | Corrupted | The preview image x²+y²=r² of the legacy equation object is not displayed, and only the surrounding text remains (the probe is not yet a real OLE object); the export cannot be opened because "&" is not escaped |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#jitword) | Common | Lost | The phonetic text is not placed above the characters but laid out on one line with the base text (such as "pīn拼yīn音"); after the round trip it is likewise expanded into inline text and the ruby structure is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading; the Word view is continuous unpaginated paper, so the slices do not correspond to real pages |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#jitword) | Common | Lost | Display matches Word (the check box character is slightly smaller); the export flattens all content controls into plain text, so the appearance in Word is unchanged but the controls are lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading; the Word view is continuous unpaginated paper, so the slices do not correspond to real pages |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#jitword) | Common | Partial | Double, dotted, wavy, dashed and red underlines are correct, but thick is drawn as a plain single line, dot-dash as dashed, and words only as a continuous line. After the round trip, all line styles become single and the red underline color is lost. |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#jitword) | Common | Partial | Display is correct; after the round trip superscript/subscript is preserved, but the raised and lowered position of 3 pt is lost and returns to the baseline |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#jitword) | Common | Partial | Spacing before and after in points and in lines is correct, but “Don’t add space between paragraphs of the same style” has no effect, and three paragraphs of the same style are still 12 pt apart; the setting is lost after the round trip |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#jitword) | Common | Partial | Punctuation compression does not take effect (consecutive punctuation at full width), the full stop does not hang at the line end, the kinsoku-off paragraph still applies kinsoku, and no space is added automatically between Asian and Latin text or between Chinese and digits; only basic line-start/line-end kinsoku is correct; after the round trip the overflow, kinsoku and auto-space settings of each paragraph are lost |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#jitword) | Common | Partial | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the other overrides are correct; after the round trip it also becomes bold in Word |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#jitword) | Common | Partial | Level 2 shows 1.1/1.2/2.1 and level 3 shows “一.1.1”, correct, but level 1 “第一部分” extends about 44 pt into the left margin; after the round trip level 3 becomes “1.1.1” |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#jitword) | Common | Partial | The Symbol font dot is shown as a box (missing glyph), and the two picture bullets are also shown as boxes; Wingdings arrow, square, check mark and 宋体 ● are correct; after the round trip the Symbol dot is restored, and the picture bullets become ordinary dots |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#jitword) | Common | Partial | The in-line picture, 2×2 table and floating picture in the header are all not displayed; the round trip preserves object positions, but the left and right cell margins of the header table are lost and text sits against the edge |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md#jitword) | Common | Partial | Continuous paper does not paginate, so repeat header rows cannot be shown; the round trip preserves repeat header rows on continuation pages, but the two header text lines become bold |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#jitword) | Common | Partial | Cell margins, row height and vertical alignment are correct, but the three cells with vertical text, rotate 90° and rotate 270° are shown horizontally; the export loses the text direction, and in Word the three cells become horizontal |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#jitword) | Common | Partial | The A2/A3 conflict is shown as a blue single line instead of a red double line, and horizontal-stripe shading is shown as solid; in the export the red double line at the conflict is kept, but the 25% pattern shading and the horizontal stripes are lost and become solid |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#jitword) | Common | Partial | The square, tight and through pictures are all pushed to the left over the body text and the text does not wrap around them; the tight picture moves from the right side to the left, and the top-and-bottom picture is left-aligned instead of centered; behind text and in front of text are correct. After export, the tight picture moves to the left and the top-and-bottom picture is left-aligned. |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#jitword) | Common | Partial | The floating text box is not displayed; linked text boxes do not flow on, the left box grows tall to hold all the text, and the right box is empty and placed below; the borderless text box is correct; after export the floating text box moves to the left, the text in the left box is truncated and the right box is empty |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#jitword) | Common | Partial | The Word view is one continuous unpaginated sheet (not a downgrade); the table of contents shows multilevel indents, dotted leaders and page numbers, but the leaders end before the page numbers, page numbers are not right-aligned to the text area edge, entry line spacing is too large, and the text uses font substitution; after the round trip the TOC field is kept, but the indents of level 2 and 3 entries become smaller and the font size of level 1 entries becomes larger; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph, and the rest matches the as-opened export |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#jitword) | Common | Partial | Figure 1-1 and Tables 2-1 to 2-3 are numbered correctly. After the round trip it looks the same in Word, but the STYLEREF/SEQ caption fields are flattened into static text. |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#jitword) | Common | Partial | The referenced heading numbers, text, page numbers and captions are all correct (page numbers are the original cached values); after the round trip the display is consistent, but REF/PAGEREF fields are flattened into static text and the _Ref bookmarks are lost. |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#jitword) | Common | Partial | The hyperlink text is shown in bold with a bold underline; after the round trip the external link is preserved, but the screen tip is lost, the bookmarks “示例书签” and “插入点书签” are lost, and the internal link target of the bookmark becomes a nonexistent “____” |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#jitword) | Common | Partial | 界面：修订按类型（插入绿、删除红）而非按作者着色，“实施日期另行通知”加粗显示但无格式修订标示；批注只有范围高亮 |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#jitword) | Ordinary | Lost | Neither the single-line black box nor the red double-line box is shown; the export contains no character border |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md#jitword) | Ordinary | Lost | Display is correct; on export the hidden text content is deleted directly, so the appearance in Word is unchanged but the hidden text no longer exists |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#jitword) | Ordinary | Lost | Shadow, outline, engrave and emboss are all shown as ordinary text; the export contains none of these four effects |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#jitword) | Ordinary | Lost | Drop cap and in margin are both drawn as a large letter on a line of its own, with the body below it instead of wrapping around; the export contains no drop cap frame, and in Word it is likewise shown as a separate large-letter paragraph |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#jitword) | Ordinary | Lost | The light yellow page background is not shown on screen; w:background is lost in the exported file. |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#jitword) | Ordinary | Lost | Continuous paper does not paginate, so rows breaking across pages and not breaking cannot be shown; the export loses cantSplit, and row 2 is split across pages in Word |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#jitword) | Ordinary | Lost | The polyline polygon, straight arrow, elbow connector and green dashed curve display, but the red Bezier curve, orange left-right arrow and gray arc arrow are missing; these three objects are lost after export |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#jitword) | Ordinary | Lost | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary colored bold text; the WordArt effects are lost after export |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#jitword) | Ordinary | Lost | The scatter chart is not displayed; only the description text remains; the export contains no chart, and the chart is lost in Word |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md#jitword) | Ordinary | Lost | The nested IF field takes the inner field code as the result and shows "4 > 3 "条件成立" "条件不成立" 条件成立" (the code leaks into the result); the formula and the table sum results are correct. After the round trip the field code leaks in the same way, and the formula, SUM and AVERAGE fields are flattened into static text. |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#jitword) | Ordinary | Lost | The IF field code in the salutation line leaks as “«收件人»«性别» = “女” “女士” “先生” 先生：” (Word shows “«收件人»先生：”); it leaks the same way after the round trip, and MERGEFIELD is frozen into static text |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#jitword) | Ordinary | Lost | The four footnotes, short separator and continuation separator are not shown; all footnotes are lost in export. |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#jitword) | Ordinary | Lost | 界面：丙段在新旧两处都按普通文字显示、没有任何移动标记，读者看到的是重复段落；两处丙段字号也大于正文 |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#jitword) | Ordinary | Lost | The enclosed characters are not shown at all (empty after "缩小文字型/增大圈号型"); the enclosed characters are lost after the round trip. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#jitword) | Ordinary | Lost | The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; the export contains no eastAsianLayout, and horizontal in vertical is lost after the round trip |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#jitword) | Ordinary | Lost | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown. After the round trip, combine characters is lost and becomes ordinary text. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#jitword) | Ordinary | Lost | The content of the combined characters is not shown ("示例单位" and "合并字符示例" disappear); the content is lost after the round trip. |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#jitword) | Ordinary | Lost | Table content and bold header are correct; the export loses the repeating section content control, and the table becomes an ordinary table |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#jitword) | Ordinary | Lost | The check box form field (☒/☐) and the drop-down form field result "乙方案" are both not shown; export contains no form fields, and they are missing after the round trip as well. |
| [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md#jitword) | Ordinary | Lost | The probe does not yet contain a real embedded workbook, and the object preview image is also not displayed (only blank is left); the export contains no preview image, and it is lost after the round trip |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md#jitword) | Ordinary | Lost | Page content matches, but the interface does not treat it as read-only: the edit command wrote “【已编辑】” into the protected first paragraph heading; the export loses documentProtection, writeProtection and the exception regions; in the edited export “【已编辑】” appears only at the end of the first paragraph heading; the Word view is non-paginated continuous paper, and the slices do not correspond to real pages |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md#jitword) | Ordinary | Lost | Field results are displayed correctly; in the exported core properties only the author "Un-named" remains, while title, subject, keywords, category, company, manager and all custom properties are lost, the fields are flattened into plain text, and the values on the page are only cached results. |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md#jitword) | Ordinary | Partial | Double strikethrough is displayed as single strikethrough; after the round trip, double strikethrough becomes single strikethrough. |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#jitword) | Ordinary | Partial | Only the header row's blue fill and rule are shown: the header row text is not white and bold; banded rows, banded columns, first column, last column and total row formatting are not shown, and cells are not centered. After the round trip, only the header row fill and borders are kept; the other conditional formatting is lost. |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#jitword) | Ordinary | Partial | The default tab and no-separator groups are correct; in the group with the individual 42 pt tab stop the first-line text falls at 63 pt, and the “space after number” group is still displayed with a tab and hanging indent; after the round trip the custom 42 pt tab stop is lost and the first-line text falls at about 60 pt |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#jitword) | Ordinary | Partial | Line numbers are not displayed; line numbers are preserved in the round trip, but the “suppress line numbers” paragraph setting is lost, and the 3 lines of that paragraph are also counted in the numbering |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#jitword) | Ordinary | Partial | None of the five text boxes is positioned by its reference: the box relative to the margin lands on the C08-02 body text, the four boxes relative to page, column, paragraph and character press on the later part of this probe and the content of C08-06 and C08-07, and the two-column section is shown as a single column; after export, the box relative to the bottom right of the margin moves to the top left corner of the page |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#jitword) | Ordinary | Partial | Crop is correct, but the three pictures with horizontal flip, vertical flip and rotate 90° plus horizontal flip are not flipped, and the picture rotated 30° extends out of its cell and presses on the one above; after export the three flips are lost |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#jitword) | Ordinary | Partial | The in-line group is correct, but the floating copy is left-aligned rather than horizontally centered, and the arrow tip presses into the body text below; after export the floating copy is still left-aligned. |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#jitword) | Ordinary | Partial | Date, time format and property field results are correct; after the round trip the display is the same, but all fields are frozen into static text, and the time field no longer refreshes (stays at 21:45) |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#jitword) | Ordinary | Partial | Index entries, sorting and level-2 entries are correct, but there are no dot leaders and the page numbers follow the entries instead of being right-aligned; after the round trip the leaders and right alignment are restored in Word, but INDEX/XE fields are frozen into static text |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#jitword) | Ordinary | Partial | 界面：插入行绿色下划线、删除行红色删除线；无整行底色与修订竖线 |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#jitword) | Ordinary | Partial | Text box vertical text and whole-section vertical text are both displayed as horizontal; after the round trip the whole-section vertical text (tbRl) is preserved, and the text box vertical text (eaVert) is lost and becomes horizontal |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#jitword) | Ordinary | Partial | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2"); the export loses the autoSpaceDE/DN off setting, and after the round trip the "turn off automatic spacing" line is also spaced |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#jitword) | Ordinary | Partial | Theme colors, Georgia/Verdana and bold accent color are correct; the Chinese HeiTi/KaiTi are font substitution; the exported theme part is the same, but the theme font and theme color references in the body are changed to direct font and color values |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#jitword) | Rare | Lost | The RTL paragraph is shown left-aligned, the full stop is at the right end, and the order of the mixed line "Word 2016/120/2026" is wrong; the first column of the RTL table is at the far left; the export loses all bidi/rtl/bidiVisual, and after the round trip both paragraphs and tables become left to right; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph; the Word view is continuous unpaginated paper, so slices do not correspond to real pages |

### Screenshots of round trip deductions

*C01-09 Emphasis mark · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C02-06 Paragraph borders and shading · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*C02-07 Pagination control · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*C02-10 Outline level · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p08.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p08.webp)

*C07-05 Diagonal header · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*C08-05 Preset shapes with fill and line · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*C08-12 VML legacy shapes · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p07.webp)

*C09-01 Column chart and bar chart · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C09-02 Line chart and combo chart · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C09-03 Pie and doughnut charts · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C11-01 Footnote number format and per-page restart · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p01.webp)

*C11-02 Long footnote continued across pages · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p02.webp)

*C11-03 Endnote position · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*C12-02 Tracked formatting changes · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C12-05 Comments, replies and resolved · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C13-01 Inline equation · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C13-02 Display equations and equation numbers · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C13-03 Fraction, radical, superscript/subscript · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C13-04 Matrix and piecewise function · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C13-05 Integral, summation and limit · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C13-06 Legacy equation object · Round trip Corrupted: Word cannot open the exported file, so there is no page to show.*

*C14-01 Phonetic guide · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)

*C15-01 Content controls · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C01-03 Underline type · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C01-05 Superscript and subscript, raised and lowered position · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C02-04 Spacing before and after · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p02.webp)

*C02-09 Asian typography · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*C03-05 Direct formatting overriding styles · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*C04-05 Legal-style numbering · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C04-06 Bullets · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C06-06 Pictures, tables and floating objects in headers · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export/p13.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export-edited/p13.webp)

*C07-02 Repeat header rows across pages · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p01.webp)

*C07-06 Cell margins, vertical alignment and text direction · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*C07-09 Border conflicts and cell shading · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p06.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p06.webp)

*C08-02 Wrapping style · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p01.webp)

*C08-08 Text box and linked text boxes · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*C10-01 Table of contents · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-02 Caption · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-03 Cross-reference · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-04 Hyperlinks and bookmarks · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p02.webp)

*C12-06 Multiple authors · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C01-08 Character border · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C01-10 Hidden text · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C01-12 Text effects · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C02-08 Drop cap and in margin · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*C05-10 Page background color · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p17.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p17.webp)

*C07-03 Rows breaking across pages and not breaking · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p02.webp)

*C08-06 Freeform curve and arrow · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p04.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p04.webp)

*C08-10 WordArt · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p06.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p06.webp)

*C09-04 Scatter chart · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C10-06 Calculation fields and IF fields · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C10-07 Mail merge field · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C11-04 Footnote separator and continuation separator · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*C12-03 Moved tracked change · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C14-02 Enclosed characters · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-03 Horizontal in vertical · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-04 Combine characters (two lines in one) · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-05 Combine characters (merged characters) · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C15-02 Repeating section content control · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C15-03 Legacy form fields · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C15-04 Embedded Excel object · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C17-01 Restrict editing and read-only recommended · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C17-03 Document properties and custom properties · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C01-04 Strikethrough and double strikethrough · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C03-04 Table styles and conditional formatting · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*C04-07 Tab and space after the number · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C05-07 Line numbers · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p12.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p12.webp)

*C08-03 Positioning base · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p02.webp)

*C08-04 Crop, rotate and flip · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*C08-07 Group object · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*C10-05 Date and document property fields · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C10-08 Index · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p04.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p04.webp)

*C12-04 Table row insert and delete tracked changes · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C14-06 Vertical text · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

*C17-04 Theme · Round trip Partial · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C16-01 Right-to-left paragraphs and tables · Round trip Lost · Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-jitword/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-jitword/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-jitword/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-jitword/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-jitword/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-jitword/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-jitword/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-jitword/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-jitword/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-jitword/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/officecli-vs-jitword/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/univer-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
