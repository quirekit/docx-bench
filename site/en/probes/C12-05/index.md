# C12-05 Comments, replies and resolved

> HTML: https://quirekit.github.io/docx-bench/en/probes/C12-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md

C12 Review · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Reply to one comment and mark one comment as resolved.
- **Test file**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C12-05.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Partial | Partial |
| [QuireKit Classic](#classic) | Pending review | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Partial | Partial |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Pending review | Editable | Pending review | Pending review |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Pending review | — | Partial | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Pending review | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Unavailable | Lost | Lost |
| [JitWord](#jitword) | Pending review | Unavailable | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Judged in the interface: comments, replies and resolved (grayed out) are all shown in the comments sidebar; after the round trip comments lose the author abbreviation ([甲1] becomes [1])

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C12/p05.webp)

*Round trip: WPS Office (desktop)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (desktop)'s as-opened export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (desktop)'s edited export](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The new pages draw only the underlines at two comment anchors, the comment cards are not within the page, and the interface screenshot has only the first page, so replies and resolved status cannot be checked; after the round trip, the reply and resolved (faded) states are both preserved in Word

**Editing** (UI verdict: Editable): In the "Comments and Tracked Changes" panel, open a comment card, type a reply and send it, then use "Review → Mark as Resolved"; the thread gains a reply and is marked resolved.

**Export check** (Preserved): New replies 1; comments newly marked resolved 1

*QuireKit Classic display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C12/p05.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-05-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The two comments and the reply are shown in the comment pane, but a resolved thread looks the same as an unresolved one (Word dims it); round trip: the comment author initials are lost, and [甲1] becomes [1]

**Editing** (UI verdict: Editable): Type a reply in the comment card input and send it, then click the check mark on the card to mark it resolved; in export the reply hangs under the original comment (paraIdParent) and done=1.

**Export check** (Preserved): New replies 1; comments newly marked resolved 2

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)

*Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p05.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the UI and the PDF with margin comments (pages-markup): comments, replies and the resolved mark are shown in the margin comment pane

**Editing** (UI verdict: Partial): Comment right-click → Reply to Comment and resolved conversations work, and in export the replies hang under the first comment with the whole thread done=1; but the reply text is automatically given the quote "Reply to 审阅者丁 (2026/03/06, 16:30): …", and neither the author nor the content is that of the comment replied to.

**Export check** (Preserved): New replies 1; comments newly marked resolved 2

*LibreOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p05.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Pending review · Editing: Editable · Round trip · as opened: Pending review · Round trip · after editing: Pending review

**Display and round trip**: Judged in the interface; this round lacks interface screenshots (ui); the export menu for a document with tracked changes has two items, "Keep revision marks / Final version", and the script could not export, so the round trip remains to be rerun

**Editing** (UI verdict: Editable): Review → Comments opens the comments pane; type in the "Reply…" box under the first comment and click Reply, then place the cursor in the comment range and click "Resolve" on the ribbon; the pane shows "Reopen".

**Export check** (Preserved): New replies 1; comments newly marked resolved 2

*MROffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C12/p05.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: According to the PDF with margin comments (pages-markup): comments and replies are shown as a thread, but resolved comments are not grayed out, and the comment range highlight starts from the paragraph start (it should cover only the commented text)

**Editing** (UI verdict: Editable): Comment card → Reply, type a reply and Post, then click Resolve to mark the first comment as resolved; export contains the new reply and the first comment has done=1. The resolved state on the card is shown only by the button becoming "Reopen"; the card is not grayed out.

**Export check** (Preserved): New replies 1; comments newly marked resolved 1

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p05.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Interface: the first comment and its reply are shown as a thread in the comments sidebar; the second comment, which is resolved (including its reply), is hidden entirely, while Word shows it faded; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Reply to Comment replies inside the comment card; right-click → Resolve Comment marks the comment and its reply as resolved (the comment is hidden from the sidebar).

**Export check** (Preserved): New replies 1; comments newly marked resolved 2

*GenOffice display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C12/p05.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Pending review · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The converter PDF contains no tracked changes or comments, and they were not viewed in the interface; round trip: comment content and author are preserved, but reply relationships and resolved status are lost (all commentsExtended paraId values are written as 00000001), so replies become standalone comments and resolved comments are no longer grayed out

*Euro-Office display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C12/p05.webp)

*Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Web interface: the comment range is highlighted, but the page shows no comment boxes, and content, replies and resolved status require opening the comment sidebar; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Left comments panel: under the first comment, "Add reply", type a reply and submit; then click that comment's resolve button to mark it resolved; the comment that was already resolved is still shown as resolved.

**Export check** (Preserved): New replies 1; comments newly marked resolved 1

*ONLYOFFICE display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p05.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Pending review · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export keeps 6 comments, 3 reply relations and 2 resolved states.

**Editing** (UI verdict: Editable): Open the first comment card, type a reply in the "Reply…" box and press Enter successfully, then click ✓ (Resolve) to mark it resolved, and the card becomes "Reopen"-able

**Export check** (Preserved): New replies 1; comments newly marked resolved 2

*docx-editor display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p05.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Comments are shown only as highlights and icons, content is visible only on hover, replies do not form threads, and the resolved state is not shown.

**Editing** (UI verdict: Editable): add --type comment parentId=32 replies to the first comment, and set comment done=true marks it as resolved

**Export check** (Preserved): New replies 1; comments newly marked resolved 1

*OfficeCLI display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C12/p05.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: In export, comment parts such as comments.xml and commentsExtended.xml and the comment ranges are all lost.

**Editing** (UI verdict: Unavailable): Comments show only the anchor underline and no comment card; the interface has no entry for replying, resolving or creating comments.

**Export check** (Not reflected): New replies 0; comments newly marked resolved 0

*Univer display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C12/p05.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p05.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Pending review · Editing: Unavailable · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Display to be checked in the interface; the exported comments.xml is empty, and the 4 comment ranges and references, reply relations and resolved status (commentsExtended.xml) are all lost

**Editing** (UI verdict: Unavailable): After import, the comments are left with only the body text highlight; the comment list shows 0 items, clicking the highlight does not show the comment content, and replying or marking resolved is impossible; export contains no comments at all.

**Export check** (Not reflected): New replies 0; comments newly marked resolved 0

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-after.webp)

[← C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md) · [C12-06 Multiple authors →](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
