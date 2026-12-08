# 参评产品

> HTML: https://quirekit.github.io/docx-bench/products/ · zh-CN: https://quirekit.github.io/docx-bench/products/index.md · en: https://quirekit.github.io/docx-bench/en/products/index.md

按总分排列。层次：标杆是成熟办公软件，作为对照线；同类是这一轮新出现的开源与 AI 编辑器；溯源是复用成熟内核的产品，只抽样核对与原内核是否一致。 版本均为 2026-12-05 至 2026-12-06 测试时的版本。

| 产品 | 层次 | 测试版本 | DOCX 读写由谁完成 | 测试入口 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | 标杆 | 12.1.29182 | 原生 | macOS 桌面版 |
| [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | 同类 | main 0402ffd43f | 自研 LitAST 编解码 | Classic 演示页 |
| [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) | 标杆 | 2026-12 | 原生 | 金山文档网页版 |
| [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | 同类 | 0.1.10 | Tiptap/ProseMirror 编辑器 + 闭源 DOCX 组件 | mroffice.ai |
| [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) | 标杆 | 26.8.3 | 导入导出过滤器 | macOS 本地版 |
| [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) | 同类 | 0.20.1 | 自研 Rust 实现 | GitHub Releases 桌面版 |
| [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) | 同类 | 0.14.96 | 原生 OOXML，只重写改动部分 | macOS 本地版 |
| [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | 溯源 | 9.3.8 | ONLYOFFICE 分支 | Desktop Editors |
| [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) | 标杆 | Docs 社区版 / Desktop 10.0.0 | 原生 OOXML | Docs 社区版 docker |
| [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | 同类 | 2.43.0 | 浏览器端读写（Apache-2.0 核心） | docx-editor.dev 在线编辑器 |
| [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) | 同类 | 1.0.163 | 命令行读写，无编辑界面 | brew / npm 命令行 |
| [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) | 同类 | 1.6.3 | Pro 包 + 转换后端 | office.univer.ai |
| [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) | 同类 | 4.4 | docx4js / mammoth 转换，导出重新生成 | next.jitword.com 在线 demo |

参考：Microsoft Word for Mac 16.115.2，macOS 26.5.2。永中 Office 没有 macOS 桌面版，本轮未测。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
