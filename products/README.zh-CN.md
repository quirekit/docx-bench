# 产品清单与测试入口

核查日期 2026-12-05。版本以实际测评时 `results/<日期>/environment.json` 记录的为准。

| 产品 | 层次 | 测试入口 | DOCX 读写由谁完成 | 文件去向 | 版本 |
| --- | --- | --- | --- | --- | --- |
| Microsoft Word | 参考 | Mac 本地版 | 原生 | 本地 | 16.115.2 |
| WPS | 标杆 | Mac 桌面版；WPS 网页版（需登录） | 原生；在线版待实测 | 本地 / 金山云 | 12.1.29182 |
| ONLYOFFICE | 标杆 | Desktop Editors；Docs 社区版 docker | 原生 OOXML | 本地 | 10.0.0 |
| LibreOffice | 标杆 | Mac 本地版 | 导入导出过滤器 | 本地 | 26.8.3 |
| 永中 Office | 标杆 | 无 macOS 桌面版，仅 iPad 移动版；在线试用待核实 | — | 优云 | — |
| WordCraft（ArtCraft） | 同类 | GitHub Releases dmg | 自研 Rust 实现 | 本地 | 0.20.1 |
| GenOffice | 同类 | Mac 本地版 | 原生 OOXML，只重写改动的部分 | 本地（测前关闭使用统计） | 0.14.96 |
| MROffice / MRNote | 同类 | 桌面版 dmg；mroffice.ai | 编辑器为 Tiptap/ProseMirror；DOCX 读写靠未开源的免费组件 | 待实测 | 0.1.10 |
| JitWord | 同类 | next.jitword.com 在线 demo | SDK 导入经 docx4js / mammoth 转换，导出重新生成 | 上传对方服务器 | 4.4 |
| Univer | 同类 | office.univer.ai；或自建转换后端 | 开源核心无 DOCX；需 Pro 包 + 转换后端，免费层每月 10 次无水印导出 | 在线版上云 | 1.6.3 |
| OfficeCLI | 同类 | brew / npm | 命令行读写，无编辑界面；局部编辑用 `set` 命令 | 本地 | 1.0.163 |
| docx-editor（eigenpal） | 同类 | docx-editor.dev/editor；npm | 浏览器端原生读写（只用 Apache-2.0 核心） | 浏览器本地 | 2.43.0 |
| QuireKit Classic | 同类 | 本地 Classic 演示页 | 自研 LitAST 编解码 | 浏览器本地 | 测评时的提交 |
| ElyOffice | 溯源 | GitHub Releases pkg | LibreOfficeKit（打补丁的 LibreOffice 26.2） | 本地 | 0.1.18 |
| Euro-Office | 溯源 | Desktop Editors（仅 Apple 芯片）；docker | ONLYOFFICE 分支 | 本地 | 9.3.8 |

## 未纳入

| 产品 | 原因 |
| --- | --- |
| SuperDoc | DOCX 引擎许可不允许用于验证或基准测试 |

## 待核实

- WPS 网页版、Univer 在线版、JitWord 在线 demo 是否需要注册；WPS 网页版导入 DOCX 后是否保留原格式。
- MROffice 桌面组件转换 DOCX 是否在本地完成。
- ElyOffice 许可证（仓库显示 MIT，发布报道为 AGPL）。
- 微软服务协议、WPS 国内版协议、金山文档用户协议（WPS 网页版）原文中是否有限制公开测评的条款。

## 来源

- WordCraft：https://github.com/storytold/wordcraft
- ElyOffice：https://github.com/ELY-Open-Source/ElyOffice
- GenOffice：https://github.com/genspark-ai/genoffice
- MROffice：https://github.com/XinaTian/MROffice （`packages/docs/README.md`）；https://github.com/mrnote-ai/MRNote
- JitWord：https://github.com/jitOffice/jitword-sdk ；https://jitword.com
- OfficeCLI：https://github.com/iOfficeAI/OfficeCLI
- Univer：https://docs.univer.ai/guides/docs/features/import-export ；https://univer.ai/pricing/
- Euro-Office：https://github.com/Euro-Office/DocumentServer
- ONLYOFFICE：https://github.com/ONLYOFFICE/DocumentServer
- docx-editor：https://github.com/eigenpal/docx-editor
- SuperDoc 引擎许可：https://github.com/superdoc/docx-editor/blob/main/apps/docs/content/docs/resources/docx-engine-license.mdx
