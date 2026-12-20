"""자동 더빙 도움말(15569972) 사본의 'Supported languages' 표를 읽어 원래 언어·더빙 언어 쌍을 셈.
실행: python3 -I count_languages.py [사본=source-yt-15569972-auto-dubbing.txt]
표는 렌더링 본문에서 '원래 언어 줄 → 빈 줄·탭 → 더빙 언어 줄' 순서. 별표(*)는 expressive speech."""
import re
import sys
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name('source-yt-15569972-auto-dubbing.txt'))
lines = [l.strip() for l in src.read_text().splitlines()]
start = lines.index('Language(s) available for automatic dubbing') + 1
end = next(i for i in range(start, len(lines)) if lines[i].startswith('Note: Languages marked'))
cells = [l for l in lines[start:end] if l and l != '\t']
pairs = {}
for orig, targets in zip(cells[0::2], cells[1::2]):
    pairs[orig] = [t.strip() for t in re.split(r',| or ', targets) if t.strip()]
into_en = [o for o, ts in pairs.items() if any(t.rstrip('*') == 'English' for t in ts)]
into_en_expr = [o for o, ts in pairs.items() if 'English*' in ts]
from_en = pairs.get('English', [])
expr_targets = sorted({t.rstrip('*') for ts in pairs.values() for t in ts if t.endswith('*')})
all_langs = sorted(set(pairs) | {t.rstrip('*') for ts in pairs.values() for t in ts})
print('원래 언어 행 수:', len(pairs))
print('영어로 더빙되는 원래 언어:', len(into_en), into_en)
print('  그중 영어 더빙이 expressive speech(*):', len(into_en_expr), into_en_expr)
print('영어 원본 → 더빙 언어 수:', len(from_en), from_en)
print('  그중 expressive(*):', [t for t in from_en if t.endswith('*')])
print('영어가 아닌 언어끼리:', {o: [t for t in ts if t.rstrip('*') != 'English'] for o, ts in pairs.items() if o != 'English' and any(t.rstrip('*') != 'English' for t in ts)})
print('expressive speech가 붙는 더빙 언어:', len(expr_targets), expr_targets)
print('표에 나오는 언어 전체(Chinese·Chinese (Traditional) 따로):', len(all_langs))
