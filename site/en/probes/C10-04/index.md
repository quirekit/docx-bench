# C10-04 Hyperlinks and bookmarks

> HTML: https://quirekit.github.io/docx-bench/en/probes/C10-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md

C10 Fields and references · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the hyperlink address, and add a bookmark and link to it
- **Test file**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C10-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [WordCraft](#wordcraft) | Correct | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C10/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Hyperlinks use the document theme hyperlink color, and bookmarks and internal links are correct

**Editing** (UI verdict: Editable): Cmd+K "Edit link" changes the external link address; "Insert → Bookmark" adds a bookmark, then "Insert link → Bookmark" links the text to it.

**Export check** (Preserved): New external address ['https://example.net/changed']; new bookmarks ['新书签'], of which linked ['新书签']

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C10/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: External, field-style and internal bookmark hyperlinks are all shown in link style. Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

**Editing** (UI verdict: Editable): Right-click "Hyperlink → Edit link" changes the address; right-click "Insert bookmark" creates a bookmark, and Cmd+K choosing "Bookmark" links to it; export has both HYPERLINK \l and the bookmark. The default bookmark name contains a full-width colon.

**Export check** (Preserved): New external address ['https://example.net/edited']; new bookmarks ['书签3：这里有一个NewMark1空'], of which linked ['书签3：这里有一个NewMark1空']

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: External, field-style and internal bookmark hyperlinks are all shown in link style.

**Editing** (UI verdict: Editable): With the cursor in the external link, the Insert → Insert link dialog changes the address to https://example.net/changed; selecting body text and using Insert → Bookmark → Insert bookmark adds "新书签", then selecting "外部超链接" and using Insert link → Place in this document links to it; the exported hyperlink and bookmark are correct (the bookmark name gets the prefix Mrbk_)

**Export check** (Preserved): New external address ['https://example.net/changed']; new bookmarks ['Mrbk_新书签'], of which linked ['Mrbk_新书签']

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C10/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: After the round trip, the internal link text "返回第 1 章" becomes "返回第 1 1".

**Editing** (UI verdict: Editable): Right-click → Edit Hyperlink changes the address to https://example.net/; Insert → Bookmark adds bench_new at the heading, and Hyperlink → Document → target bench_new creates an internal link.

**Export check** (Preserved): New external address ['https://example.net']; new bookmarks ['bench_new'], of which linked ['bench_new']

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p04.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Editing** (UI verdict: Partial): Insert → Bookmark can create bkx, and Insert hyperlink with "Place in This Document" can link to bkx; but the link dialog does not show the existing address, so changing an external link requires reselecting the text and setting the address again (ex.org), and after resetting, the link and the new link both lack hyperlink style

**Export check** (Preserved): New external address ['ex.org']; new bookmarks ['bkx'], of which linked ['bkx']

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Hyperlink color and underline and bookmark paragraphs match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Right-click → Edit Hyperlink changes the address; Insert → Bookmark creates the bookmark EditBookmark, and Insert → Link → This Document selects that bookmark to create an internal link.

**Export check** (Preserved): New external address ['https://example.net/edited']; new bookmarks ['EditBookmark'], of which linked ['EditBookmark']

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C10/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Round trip: the punctuation compression setting (compressPunctuation) is lost, and the line-break positions of the long paragraph change slightly (no degradation).

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C10/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click hyperlink → Link → Edit Link changes the address to https://example.net/; References → Bookmark adds "新书签"; then References → Link → Place in This Document links a piece of text to that bookmark.

**Export check** (Preserved): New external address ['https://example.net']; new bookmarks ['新书签'], of which linked ['新书签']

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Editing** (UI verdict: Partial): Right-click "Edit link" changes the address to https://example.net/changed; "Insert → Bookmark…" adds the bookmark "新书签". The link dialog has only display text and URL, with no "Place in This Document"; #新书签 can only be typed by hand.

**Export check** (Preserved): New external address ['https://example.net/changed']; new bookmarks ['新书签'], of which linked ['新书签']

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Line spacing is tight (not a check point)

**Editing** (UI verdict: Editable): set hyperlink url changes the external link address, add --type bookmark adds a bookmark, and add --type hyperlink anchor=the new bookmark links to it

**Export check** (Preserved): New external address ['https://example.net/new']; new bookmarks ['新增书签'], of which linked ['新增书签']

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C10/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The hyperlink color is slightly bluer, close to the theme color

**Editing** (UI verdict: Partial): The edit button popped up by clicking the hyperlink successfully changes the address to https://example.com/edited, but neither the Insert tab nor the right-click menu has a bookmark entry

**Export check** (Not reflected): New external address none; new bookmarks none, of which linked none

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C10/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The hyperlink text is shown in bold with a bold underline; after the round trip the external link is preserved, but the screen tip is lost, the bookmarks “示例书签” and “插入点书签” are lost, and the internal link target of the bookmark becomes a nonexistent “____”

**Editing** (UI verdict: Partial): Clicking the hyperlink → Edit can change the address, and the exported rels has the new address; the interface has no entry to insert a bookmark, so a new bookmark cannot be added and linked to

**Export check** (Partial): New external address ['https://example.com/docs-v2']; new bookmarks ['H_2209be21_1ea7_4859_8961_b1129e2b85'], of which linked none

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-after.webp)

[← C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md) · [C10-05 Date and document property fields →](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
