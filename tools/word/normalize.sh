#!/bin/zsh
# 用 Microsoft Word 重新保存 DOCX 并导出参考 PDF：normalize.sh <raw.docx> <out.docx> <out.pdf>
# Word 处于沙盒中，只在它已有权限的容器目录里读写；其他会话也在驱动 Word，所以只按文件名引用本脚本打开的文档。
set -euo pipefail
here=${0:A:h}
raw=${1:A}; out_docx=${2:A}; out_pdf=${3:A}
stage=~/Library/Containers/com.microsoft.Word/Data/Documents
mkdir -p $stage
name=docxbench$RANDOM$RANDOM

word() {
  osascript $here/word.applescript "$1" "$2" "$3" >/dev/null
}

cp $raw $stage/$name.in.docx
word $stage/$name.in.docx $stage/$name.docx docx
word $stage/$name.docx $stage/$name.pdf pdf
mv $stage/$name.docx $out_docx
mv $stage/$name.pdf $out_pdf
rm -f $stage/$name.in.docx
