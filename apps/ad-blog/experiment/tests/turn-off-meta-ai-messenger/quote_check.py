"""본문 큰따옴표 인용문이 이번 세션 사본(source-*.txt)에 문자 그대로 있는지 대조 (turn-off-meta-ai-facebook/quote_check.py 복사, 2026-12-25 세션 133)
실행: python3 -I quote_check.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
mdx = (HERE.parents[2] / 'content/posts/turn-off-meta-ai-messenger.mdx').read_text()
body = mdx.split('---', 2)[2]
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"'))
srcs = {p.name: norm(p.read_text()) for p in sorted(HERE.glob('source-*.txt'))}
quotes = [q for q in re.findall(r'"([^"\n]+)"', body) if len(q) >= 12]  # 짧은 따옴표('someone')도 짝으로 세어 짝이 밀리지 않게
bad = 0
for q in quotes:
    qn = norm(q).rstrip(',.')
    hits = [n for n, s in srcs.items() if qn in s or qn[:1].upper() + qn[1:] in s]
    print(('OK  ' if hits else 'MISS'), qn[:90], '|', ', '.join(hits[:2]))
    bad += not hits
print(f'{len(quotes)} quotes, {bad} missing')
