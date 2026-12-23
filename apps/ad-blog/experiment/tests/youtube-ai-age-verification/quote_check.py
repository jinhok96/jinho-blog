"""본문 큰따옴표 인용문이 이번 세션 사본(source-*.txt)에 문자 그대로 있는지 대조
실행: python3 -I quote_check.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
mdx = (HERE.parents[2] / 'content/posts/youtube-ai-age-verification.mdx').read_text()
body = mdx.split('---', 2)[2]
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"'))
srcs = {p.name: norm(p.read_text()) for p in sorted(HERE.glob('source-*.txt'))}
quotes = re.findall(r'"([^"]{12,})"', body)
bad = 0
for q in quotes:
    qn = norm(q).rstrip(',.')
    hits = [n for n, s in srcs.items() if qn.lower() in s.lower()]  # 문장 첫 글자 대소문자 차이는 같은 인용으로 봄
    print(('OK  ' if hits else 'MISS'), qn[:90], '|', ', '.join(hits[:2]))
    bad += not hits
print(f'{len(quotes)} quotes, {bad} missing')
