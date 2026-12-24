#!/bin/bash
# Messenger Help Center 문서를 기본·iPhone·Android·컴퓨터 탭으로 저장 (2026-12-25 KST 세션 133, turn-off-meta-ai-facebook/batch.sh에서 주소만 messenger-app으로)
# 형식: 이름 문서번호
while read -r name id; do
  [ -z "$name" ] && continue
  base="https://www.facebook.com/help/messenger-app/$id/"
  node render.cjs "$base" "source-msg-$name.txt" >/dev/null 2>&1
  if grep -q -E "iPhone|Android" "source-msg-$name.txt" && grep -q -E "App Help|Select a device" "source-msg-$name.txt"; then
    node render.cjs "$base?cms_platform=iphone-app" "source-msg-$name-iphone.txt" >/dev/null 2>&1
    node render.cjs "$base?cms_platform=android-app" "source-msg-$name-android.txt" >/dev/null 2>&1
    node render.cjs "$base?cms_platform=www" "source-msg-$name-computer.txt" >/dev/null 2>&1
  fi
  echo "$name $id $(wc -c < source-msg-$name.txt)"
done < "$1"
