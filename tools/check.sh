#!/bin/bash
# 用法: bash check.sh parts/02_prelim.tex
set -u
R=$(cd "$(dirname "$0")/.." && pwd)
f="${1:?usage: bash check.sh parts/XX.tex}"
cd "$R" || exit 1
base=$(basename "$f" .tex)
mkdir -p /tmp/chk
cat > /tmp/chk/check_$base.tex <<EOF
\documentclass[11pt,UTF8,fontset=fandol,scheme=chinese]{ctexart}
\input{preamble-zh}
\begin{document}
\input{$f}
\end{document}
EOF
err=0
for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/chk /tmp/chk/check_$base.tex > /tmp/chk/$base.log 2>&1 || err=1
done
if [ "$err" -ne 0 ]; then
  echo "FAIL compile: $f"
  grep -n -A6 "^!" /tmp/chk/$base.log | head -60
  exit 1
fi
echo "OK compile: $f"
grep -E "Overfull \\hbox|Underfull \\hbox" /tmp/chk/$base.log | head -5
