"""Google 도움말을 curl 원문 HTML에서 본문만 텍스트로 저장 (Chromium이 google.com/sorry로 막힐 때)
실행: python3 -I curl_help.py <url> <out.txt>
접힌 단락(zippy)도 HTML에 있으므로 그대로 포함됨."""
import html, re, subprocess, sys
from datetime import datetime, timezone
from html.parser import HTMLParser

url, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(['curl', '-s', '--compressed', '-A', 'curl/8', url], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
title = re.search(r'<h1>([^<]*)</h1>', raw)
start = raw.find('class="article-content-container"')
if start < 0:
    sys.exit('본문 없음')
body = raw[start:]
end = body.find('class="article-survey')
body = body[: end if end > 0 else len(body)]

class P(HTMLParser):
    BLOCK = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'tr', 'div', 'br', 'section', 'td', 'th'}
    def __init__(self):
        super().__init__(); self.parts = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag in self.BLOCK: self.parts.append('\n')
        if tag == 'td': self.parts.append('\t')
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
        if tag in self.BLOCK: self.parts.append('\n')
    def handle_data(self, d):
        if not self.skip: self.parts.append(d)

p = P(); p.feed(body[body.find('>') + 1:])
text = re.sub(r'[ \t]*\n[ \t\n]*', '\n', html.unescape(''.join(p.parts))).strip()
head = (title.group(1) if title else '') + '\n' + url + '\n\n'
with open(out, 'w') as f:
    f.write(f'# 가져온 시각: {datetime.now(timezone.utc).isoformat()}\n# 원본: {url}\n' + head + text + '\n')
print(out, len(text))
