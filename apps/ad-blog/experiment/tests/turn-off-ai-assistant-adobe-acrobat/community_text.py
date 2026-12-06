"""Adobe Community(community.adobe.com) 글을 curl로 받아 제목 아래 본문·답글 글자만 저장 (보조 출처, 사용자 보고).

실행: python3 -I community_text.py <url> <out.txt>
- 첫 <h1>부터 남기고 script·style·svg 제거, 머리말(# 가져온 시각·# 원본) 붙임
- 글 작성 시각은 페이지 JSON-LD의 dateCreated를 '# 글 작성' 줄로 남김
"""
import datetime
import html
import re
import subprocess
import sys

url, out = sys.argv[1], sys.argv[2]
t = subprocess.run(['curl', '-sL', '--max-time', '60', url], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
m = re.search(r'"dateCreated":"([^"]+)"', t)
created = m.group(1) if m else '?'
i = t.find('<h1')
s = t[i:] if i >= 0 else t
s = re.sub(r'<(script|style|svg)[^>]*>.*?</\1>', '', s, flags=re.S)
s = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>|</div>', '\n', s)
s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
s = re.sub(r'[ \t ]+', ' ', s)
s = re.sub(r'\n\s*\n+', '\n', s).strip()
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
with open(out, 'w', encoding='utf-8') as f:
    f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n# 방법: curl + HTML 글자 추출 (보조 출처: 사용자 게시판)\n# 글 작성: {created}\n\n{s[:60000]}\n')
print(out, len(s))
