"""OpenAI 개발자 커뮤니티(Discourse) 글을 공개 JSON으로 받아 글쓴이 역할·날짜와 함께 저장 (사용자 보고 근거용)
실행: python3 -I community.py <topic_id> <out.txt> [최대 글 수]
"""
import datetime, html, json, re, subprocess, sys
tid, out = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
url = f'https://community.openai.com/t/{tid}.json'
raw = subprocess.run(['curl', '-sL', '--max-time', '60', '-A', 'Mozilla/5.0', url], capture_output=True, check=True).stdout
d = json.loads(raw)
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
rows = [f'# 가져온 시각: {now}', f'# 원본: https://community.openai.com/t/{d["slug"]}/{tid}', '# 방법: Discourse 공개 JSON', '', d['title'], f'posts {d["posts_count"]} · created {d["created_at"]} · last {d["last_posted_at"]} · closed {d.get("closed")}', '']
for p in d['post_stream']['posts'][:n]:
    body = re.sub(r'\n{2,}', '\n', html.unescape(re.sub(r'<[^>]+>', '', p['cooked']))).strip()
    role = ('staff' if p.get('staff') or p.get('admin') or p.get('moderator') else 'user') + f' ({p.get("user_title") or "-"})'
    rows += [f'[{p["post_number"]}] {role} · {p["created_at"]} · {p.get("primary_group_name") or "-"}', body, '']
open(out, 'w', encoding='utf-8').write('\n'.join(rows))
print(out, d['title'], d['posts_count'])
