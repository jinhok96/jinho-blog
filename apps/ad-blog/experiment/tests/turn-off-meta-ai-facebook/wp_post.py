"""about.fb.com 뉴스룸 글을 WordPress 공개 API로 받아 본문 텍스트를 저장 (turn-off-meta-ai-whatsapp/wp_post.py와 같은 방식).
실행: python3 -I wp_post.py <글 주소> <out.txt>
"""
import html, json, re, subprocess, sys, datetime

url, out = sys.argv[1], sys.argv[2]
slug = url.rstrip('/').split('/')[-1]
api = f'https://about.fb.com/wp-json/wp/v2/posts?slug={slug}'
raw = subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0', api], capture_output=True, text=True).stdout
posts = json.loads(raw)
p = posts[0]
body = p['content']['rendered']
body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', body, flags=re.S)
body = re.sub(r'</(p|h[1-6]|li|div|figcaption)>', '\n', body)
body = re.sub(r'<br\s*/?>', '\n', body)
text = html.unescape(re.sub(r'<[^>]+>', '', body))
text = re.sub(r'\n\s*\n+', '\n', text).strip()
title = html.unescape(re.sub(r'<[^>]+>', '', p['title']['rendered']))
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
with open(out, 'w') as f:
    f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n{title}\n{p["link"]}\n게시: {p["date"]} · 수정: {p["modified"]}\n\n{text}\n')
print(out, title, p['date'], len(text))
