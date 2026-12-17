#!/bin/bash
# 두 단 PDF를 쪽마다 왼쪽 단 → 오른쪽 단 순서로 텍스트 추출 (pdftotext 영역 자르기)
# 실행: bash pdf_columns.sh in.pdf out.txt
in=$1; out=$2; n=$(pdfinfo "$in" | awk '/^Pages:/{print $2}')
: > "$out"
for p in $(seq 1 $n); do
  echo "===== page $p" >> "$out"
  pdftotext -f $p -l $p -x 0 -y 0 -W 306 -H 792 "$in" - >> "$out"
  pdftotext -f $p -l $p -x 306 -y 0 -W 306 -H 792 "$in" - >> "$out"
done
