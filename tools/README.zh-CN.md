# 复测与脚本用法

## 探针生成

```bash
python3 tools/probes/build.py <输出目录> [C01 ...]      # 生成原始包
tools/word/normalize.sh <原始包> <输出.docx> <参考.pdf>  # Word 重新保存并导出参考 PDF
```

## 出图与复核

```bash
tools/render/run-all.sh results/<日期> [产品 ...]                # 本机产品与 Classic 渲染全部探针
FILES=documents/composite tools/render/run-all.sh results/<日期>/composite
python3 tools/word/reopen.py results/<日期>/<产品>            # 导出文件交回 Word 打开并出图
python3 tools/report/compare.py results/<日期> <文件名> <输出.png> 产品…  # 并排对比图
```

Classic 通过演示页的用户菜单导入与导出（`CLASSIC_URL`，默认 http://127.0.0.1:5173/），需要 QuireKit 仓库提供 Playwright。

待在 Word 中手工制作的探针：C08-09 SmartArt、C13-06 旧式公式对象（Equation 3.0）、C15-04 嵌入 Excel 对象、C15-05 嵌入字体。

参考 PDF 注意事项：Word 打印默认不输出页面背景色，C05-10 以 Word 屏幕显示为准；C10-05 日期时间域打开时会刷新，只核对格式。

