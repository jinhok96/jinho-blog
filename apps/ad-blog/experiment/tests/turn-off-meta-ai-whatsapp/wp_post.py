"""about.fb.com(WordPress) 글을 공개 wp-json API로 받아 본문 글자만 저장 (Chromium 렌더링이 메뉴 클릭으로 다른 쪽으로 이동할 때).

실행: python3 -I wp_post.py <글 주소> <wp-json 글 번호> <out.txt>
"""
import datetime
import html
import json
import re
import subprocess
import sys

url, pid, out = sys.argv[1:4]
raw = subprocess.run(['curl', '-s', f'https://about.fb.com/wp-json/wp/v2/posts/{pid}'], capture_output=True, check=True).stdout
d = json.loads(raw)
body = d['content']['rendered']
body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', body, flags=re.S)
body = re.sub(r'</?(p|li|h[1-6]|ul|ol|div|br|tr)[^>]*>', '\n', body)
body = html.unescape(re.sub(r'<[^>]+>', '', body))
lines = [l.strip() for l in body.splitlines() if l.strip()]
title = html.unescape(d['title']['rendered'])
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
with open(out, 'w') as f:
    f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n# 방법: wp-json API (posts/{pid}), 게시일 {d["date"]}, 수정일 {d["modified"]}\n{title}\n\n' + '\n'.join(lines) + '\n')
print(out, title, d['date'], len(lines))
