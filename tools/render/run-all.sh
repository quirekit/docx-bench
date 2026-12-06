#!/bin/zsh
# 用本机产品与 Classic 渲染文档：[FILES=<目录>] tools/render/run-all.sh <结果目录> [产品…]
set -u
here=${0:A:h}; root=${here:h:h}
out=${1:A}; shift
products=(${@})
# FILES 可指定一个目录，默认为全部探针
files=(${FILES:-$root/documents/probes/docx}/*.docx)
(( $#products )) || products=(libreoffice onlyoffice wps word classic)
for p in $products; do
  if [[ $p == classic ]]; then
    node $here/classic.mjs ${QUIREKIT_REPO:-$HOME/develop/ai/quirekit} $out/$p $files
  else
    python3 $here/local.py $p $out/$p $files
  fi
done
