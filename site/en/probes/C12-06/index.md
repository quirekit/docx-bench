# C12-06 Multiple authors

> HTML: https://quirekit.github.io/docx-bench/en/probes/C12-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md

C12 Review · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Accept only one author's tracked changes.
- **Test file**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C12-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Partial | Partial |
| [QuireKit Classic](#classic) | Deviation | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Partial | Partial |
| [MROffice](#mroffice) | Deviation | Partial | Pending review | Pending review |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Pending review | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Missing | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Judged in the interface: tracked changes and comments are colored by author, and comment replies are shown as a thread; after the round trip some comments lose the author abbreviation

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C12/p06.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: According to the new pages: the tracked changes of all four authors are shown, and the bold on "实施日期另行通知" is shown, but the change colors are by type (insertion green, deletion red) rather than by author; of the two comments on "术语", only anchors are seen, and the cards are not within the page

**Editing** (UI verdict: Partial): The "Accept" menu has only "Accept all changes in the document" and no entry to filter or accept by author; the only way is to find reviewer A's changes one by one and accept them individually.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者甲'], partly reduced: none, untouched ['审阅者乙', '审阅者丙', '审阅者丁']

*QuireKit Classic display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The tracked changes and comments of all four authors are shown, but all tracked-change colors are red and are not distinguished by author. Round trip: some comment author initials are lost, and [丙3] becomes [3].

**Editing** (UI verdict: Editable): Review → Track Changes Options → Change Filter shows only Reviewer 丙; three changes are accepted one by one by clicking the check mark on the cards (no one-click accept of all of one author's changes); in export 丙's changes disappear and the other authors' are kept.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丁': 1}; cleared ['审阅者丙'], partly reduced: none, untouched ['审阅者甲', '审阅者乙', '审阅者丁']

*WPS Office (web) display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p06.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Partial · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: 12-07 补测 pages：四位作者的修订都显示，但颜色按类型而非按作者区分；“实施日期另行通知”加粗未显示，只有格式修订标记；导出需登录，往返待补跑

**Editing** (UI verdict: Partial): Review → Show Markup → Specific People can check only "Reviewer 甲", and then the "Accept" drop-down → Accept All Changes Shown accepts 甲's body insertions and deletions (including whole-paragraph insertion/deletion), while the changes of 乙 and 丙 are kept; but 甲's whole-row table insertion is not accepted, and in export that row's trPr still has 甲's w:ins.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者甲'], partly reduced: none, untouched ['审阅者乙', '审阅者丙', '审阅者丁']

*MROffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 界面：修订按作者区分颜色，两条批注按作者着色显示在页边；往返后中文与数字间距略有变化

**Editing** (UI verdict: Editable): Edit → Track Changes → Manage, on the filter page, after filtering by author “审阅者乙” and accepting all, only 乙’s deletion of “初步” is accepted and the other authors’ changes are kept

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者乙'], partly reduced: none, untouched ['审阅者甲', '审阅者丙', '审阅者丁']

*LibreOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p06.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 编辑器渲染：修订按作者区分颜色，但批注范围高亮从段首开始；渲染不画批注框，批注内容待在界面复核

**Editing** (UI verdict: Partial): Review → Show Markup has only "All Markup / No Markup", and the Accept menu has neither filtering by reviewer nor "Accept All Changes Shown"; the only way is to place the cursor in each of Reviewer 甲's insertions and Accept; export keeps the changes of the other three authors.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者甲'], partly reduced: none, untouched ['审阅者乙', '审阅者丙', '审阅者丁']

*WordCraft display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Interface: the tracked changes of the four authors are colored by author (the exact colors differ from Word), and formatting changes and two comments are shown in the comments sidebar; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): The Review → Accept drop-down lists the reviewers; choosing "Accept all changes by Reviewer 丁" accepts only 丁's formatting change (bold kept), while the insertions and deletions of 甲, 乙 and 丙 remain; export has all of 丁's tracked changes cleared; the show markup options can also filter by reviewer.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1}; cleared ['审阅者丁'], partly reduced: none, untouched ['审阅者甲', '审阅者乙', '审阅者丙']

*GenOffice display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: 界面：修订按作者区分颜色，格式修订以框标示；批注只显示范围高亮，页面无批注框（与 OnlyOffice 一致）

**Engine sample · edit**: Same as ONLYOFFICE: Collaboration → Accept offers only "Accept current change/Accept all changes", and the display mode has no filtering by reviewer, so one author's changes can only be accepted one by one

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C12/p06.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p06.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C12/edit/C12-06-before.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: tracked changes are colored by author; comments show only a range highlight, and the content requires opening the comment sidebar; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): Accept on the Collaboration tab has only "current change/all changes", and the display mode has no filtering by reviewer; the only way is to use Next to see the authors in the balloons one by one and manually accept reviewer A's "第一阶段" insertion, so changes of a single author cannot be accepted at once

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者甲'], partly reduced: none, untouched ['审阅者乙', '审阅者丙', '审阅者丁']

*ONLYOFFICE display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p06.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export keeps the tracked changes, comments and times of the four authors.

**Editing** (UI verdict: Editable): In the Changes panel, click an author tab to show only Reviewer 甲, then click "Accept all changes shown"; pending goes 14 → 10. After showing all authors again, 甲 has 0 cards left and 乙, 丙 and 丁 still have 11 cards.

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}; cleared ['审阅者甲'], partly reduced: none, untouched ['审阅者乙', '审阅者丙', '审阅者丁']

*docx-editor display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Tracked changes are colored by type rather than by author (the author appears only in the hover tip), and comments show only an icon

**Editing** (UI verdict: Editable): set '/revision[@author=审阅者丙]' revision.action=accept accepts only reviewer C's changes and keeps other authors' changes; after a move revision is accepted, a moveToRangeStart with no end marker is left behind

**Export check** (Preserved): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丁': 1}; cleared ['审阅者丙'], partly reduced: none, untouched ['审阅者甲', '审阅者乙', '审阅者丁']

*OfficeCLI display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C12/p06.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: 界面：多作者修订全部不标示（删除内容消失、插入成普通文字），只剩批注范围下划线

**Editing** (UI verdict: Unavailable): Tracked changes by multiple authors are not shown, with no distinction between authors and no entry for accepting or rejecting by author.

**Export check** (Partial): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {}; cleared ['审阅者甲', '审阅者乙', '审阅者丙', '审阅者丁'], partly reduced: none, untouched: none; the changes of more than one author were cleared (looks like accept all)

*Univer display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p06.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: 界面：修订按类型（插入绿、删除红）而非按作者着色，“实施日期另行通知”加粗显示但无格式修订标示；批注只有范围高亮

**Editing** (UI verdict: Partial): Tracked changes are not colored by author, the popup does not show the author, and Review has only accept all/reject all; the only way is to click through the change popups one by one, and after accepting reviewer A's insertion, reviewer B's and C's changes are still there in the export

**Export check** (Partial): Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1}; cleared ['审阅者甲', '审阅者丁'], partly reduced: none, untouched ['审阅者乙', '审阅者丙']; the changes of more than one author were cleared (looks like accept all)

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C12/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-after.webp)

[← C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md) · [C13-01 Inline equation →](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
