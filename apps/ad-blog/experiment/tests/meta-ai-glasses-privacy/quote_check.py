"""본문 큰따옴표 인용문이 이번 세션 사본(source-*.txt)에 문자 그대로 있는지 대조
실행: python3 -I quote_check.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
mdx = (HERE.parents[2] / 'content/posts/meta-ai-glasses-privacy.mdx').read_text()
body = mdx.split('---', 2)[2]
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"'))
srcs = {p.name: norm(p.read_text()) for p in sorted(HERE.glob('source-*.txt'))}
# 줄마다 따옴표를 차례로 짝지음 (짧은 인용을 먼저 빼면 짝이 밀림, 2026-12-29 세션 137)
quotes = [q for line in body.splitlines() for q in re.findall(r'"([^"]*)"', line) if len(q) >= 8]
bad = 0
for q in quotes:
    qn = norm(q).rstrip(',.')
    # 문장 첫 글자를 소문자로 바꿔 옮긴 인용도 같은 문장으로 봄
    hits = [n for n, s in srcs.items() if qn in s or qn[:1].upper() + qn[1:] in s]
    print(('OK  ' if hits else 'MISS'), qn[:90], '|', ', '.join(hits[:2]))
    bad += not hits
print(f'{len(quotes)} quotes, {bad} missing')
