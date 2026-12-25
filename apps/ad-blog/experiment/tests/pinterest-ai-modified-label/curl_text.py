"""Pinterest 도움말(Drupal)·정책 페이지를 curl로 받아 <article>(없으면 <main>) 본문을 텍스트로 저장.
Chromium으로 열면 help.pinterest.com 글이 홈(/en)으로 넘어가므로 원문 HTML에서 추출 (2026-12-22 세션 130).
실행: python3 -I curl_text.py <url> <out.txt> [--links links.txt]"""
import html, re, subprocess, sys
from datetime import datetime, timezone

url, out = sys.argv[1], sys.argv[2]
links_out = sys.argv[sys.argv.index('--links') + 1] if '--links' in sys.argv else None
raw = subprocess.run(['curl', '-sL', '--compressed', '-A', 'Mozilla/5.0 (X11; Linux x86_64)', url], capture_output=True, text=True).stdout
title = re.search(r'<title>([\s\S]*?)</title>', raw)
title = html.unescape(title.group(1).strip()) if title else ''
mod = re.search(r'"dateModified"\s*:\s*"([^"]+)"|article:modified_time" content="([^"]+)"', raw)
for tag in ('article', 'main'):
    i, j = raw.find('<' + tag), raw.rfind('</' + tag + '>')
    if i >= 0 and j > i:
        body = raw[i:j]
        break
else:
    body = raw
if links_out:
    links = re.findall(r'<a[^>]+href="([^"]+)"[^>]*>([\s\S]*?)</a>', body)
    links += re.findall(r'<pin-link[^>]+linkUrl="([^"]+)"[^>]*>([\s\S]*?)</pin-link>', body)
    with open(links_out, 'w') as f:
        for h, t in links:
            f.write(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip() + '\t' + html.unescape(h) + '\n')
t = re.sub(r'<(script|style|noscript)[\s\S]*?</\1>', '', body)
t = re.sub(r'<br\s*/?>', '\n', t)
t = re.sub(r'<li[^>]*>', '\n- ', t)
t = re.sub(r'</(p|li|h\d|div|tr|td|th|ul|ol|summary|details)>', '\n', t)
t = html.unescape(re.sub(r'<[^>]+>', '', t))
t = '\n'.join(l.strip() for l in t.splitlines())
t = re.sub(r'\n{2,}', '\n', t).strip()
now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
head = f'# 가져온 시각: {now}\n# 원본: {url}\n{title}\n'
if mod:
    head += f'(dateModified: {mod.group(1) or mod.group(2)})\n'
open(out, 'w').write(head + '\n' + t + '\n')
print(out, len(t))
