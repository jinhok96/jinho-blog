#!/bin/bash
# 사본 저장 (render.cjs). 실행: bash batch.sh < 목록(이름 주소)
cd "$(dirname "$0")"
while read -r name url; do [ -z "$name" ] && continue; node render.cjs "$url" "source-$name.txt" --links "links-$name.tsv" & while [ "$(jobs -rp | wc -l)" -ge 3 ]; do wait -n; done; done
wait
