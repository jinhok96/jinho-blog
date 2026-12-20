#!/bin/bash
# YouTube 도움말 문서를 차례로 렌더링해 사본 저장: ./batch.sh name id [name id ...]
# 플랫폼 탭이 있으면 name-android(co=GENIE.Platform=Android)·name-ios·name-desktop도 따로 저장
cd "$(dirname "$0")"
while [ $# -gt 1 ]; do
  name=$1; id=$2; shift 2
  base="https://support.google.com/youtube/answer/$id?hl=en"
  node render.cjs "$base" "source-yt-$id-$name.txt" 2>&1 | tail -1
  sleep 2
done
