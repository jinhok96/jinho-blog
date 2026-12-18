#!/bin/bash
# Facebook Help Center 문서를 기본·iPhone·Android 탭으로 저장 (2026-12-19 KST 세션 127)
# 형식: 이름 문서번호
while read -r name id; do
  [ -z "$name" ] && continue
  node render.cjs "https://www.facebook.com/help/$id/" "source-fb-$name.txt" >/dev/null 2>&1
  if grep -q -E "iPhone App Help|Android App Help" "source-fb-$name.txt"; then
    node render.cjs "https://www.facebook.com/help/$id/?cms_platform=iphone-app" "source-fb-$name-iphone.txt" >/dev/null 2>&1
    node render.cjs "https://www.facebook.com/help/$id/?cms_platform=android-app" "source-fb-$name-android.txt" >/dev/null 2>&1
    if grep -q "Computer Help" "source-fb-$name.txt"; then
      node render.cjs "https://www.facebook.com/help/$id/?cms_platform=www" "source-fb-$name-computer.txt" >/dev/null 2>&1
    fi
  fi
  echo "$name $id $(wc -c < source-fb-$name.txt)"
done < "$1"
