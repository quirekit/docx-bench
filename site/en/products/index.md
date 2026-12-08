# Tested editors

> HTML: https://quirekit.github.io/docx-bench/en/products/ · zh-CN: https://quirekit.github.io/docx-bench/products/index.md · en: https://quirekit.github.io/docx-bench/en/products/index.md

Ordered by total score. Benchmark: mature office suites, used as reference lines. Peer: open-source and AI editors that appeared in this round. Lineage: products reusing a mature engine, only sampled to confirm they match that engine. Versions are those tested on 2026-12-05 to 2026-12-06.

| Editor | Group | Version tested | Who reads and writes DOCX | Tested via |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) | Benchmark | 12.1.29182 | Native | macOS desktop app |
| [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | Peer | main 0402ffd43f | In-house LitAST codec | Classic demo page |
| [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) | Benchmark | 2026-12 | Native | Kdocs web app |
| [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | Peer | 0.1.10 | Tiptap/ProseMirror editor + closed-source DOCX component | mroffice.ai |
| [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) | Benchmark | 26.8.3 | Import/export filters | macOS local app |
| [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | Peer | 0.20.1 | In-house Rust implementation | Desktop app from GitHub Releases |
| [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | Peer | 0.14.96 | Native OOXML, rewrites only changed parts | macOS local app |
| [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) | Lineage | 9.3.8 | ONLYOFFICE fork | Desktop Editors |
| [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) | Benchmark | Docs Community / Desktop 10.0.0 | Native OOXML | Docs Community Edition (docker) |
| [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) | Peer | 2.43.0 | In-browser read/write (Apache-2.0 core) | docx-editor.dev online editor |
| [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) | Peer | 1.0.163 | Command-line read/write, no editing UI | brew / npm command line |
| [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) | Peer | 1.6.3 | Pro packages + conversion backend | office.univer.ai |
| [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) | Peer | 4.4 | docx4js / mammoth conversion, export regenerated | next.jitword.com online demo |

Reference: Microsoft Word for Mac 16.115.2 on macOS 26.5.2. Yozo Office has no macOS desktop version and was not tested this round.

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
