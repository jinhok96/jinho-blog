"""Pinterest Business Community(Discourse) 글타래를 공개 JSON(/t/{id}.json)으로 받아 글쓴이·역할·날짜·본문을 사본으로 저장.
실행: python3 -I pbc_thread.py <글타래 번호> <out.txt>"""
import html, json, re, subprocess, sys
from datetime import datetime, timezone
tid, out = sys.argv[1], sys.argv[2]
url = f'https://community.pinterest.biz/t/{tid}.json'
d = json.loads(subprocess.run(['curl', '-s', url], capture_output=True, check=True).stdout)
now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
lines = [f'# 가져온 시각: {now}', f'# 원본: https://community.pinterest.biz/t/{d["slug"]}/{tid}', f'{d["title"]} (글 {d["posts_count"]}개, 시작 {d["created_at"][:10]})', '']
for p in d['post_stream']['posts']:
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', p['cooked']))).strip()
    role = '시스템(자동)' if p['username'] == 'system' else ('Pinterest 운영자(staff)' if p.get('staff') else '사용자')
    lines += [f'--- {p["username"]} · {role} · {p["created_at"][:10]}', t, '']
open(out, 'w').write('\n'.join(lines))
print(out, d['posts_count'])
