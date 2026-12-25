"""IPTC Digital Source Type 통제 어휘(cv.iptc.org)를 JSON으로 받아 용어·이름·정의를 사본으로 저장하고 개수를 셈.
실행: python3 -I iptc_vocab.py → source-iptc-digitalsourcetype.txt"""
import json, subprocess
from datetime import datetime, timezone
url = 'https://cv.iptc.org/newscodes/digitalsourcetype/?lang=en-GB&format=json'
data = json.loads(subprocess.run(['curl', '-sL', '--compressed', url], capture_output=True, check=True).stdout)
rows = []
for c in data['conceptSet']:
    term = c['uri'].rsplit('/', 1)[-1]
    rows.append((term, c.get('prefLabel', {}).get('en-GB', ''), c.get('definition', {}).get('en-GB', ''), c.get('retired', '') or c.get('modified', '')))
now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
with open('source-iptc-digitalsourcetype.txt', 'w') as f:
    f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n')
    f.write(f"{data['prefLabel']['en-GB']} — {data['definition']['en-GB']} (dateReleased {data.get('dateReleased')})\n")
    f.write(f'용어 {len(rows)}개 (conceptSet), 최상위 {len(data["hasTopConcept"])}개\n\n')
    for t, l, d, m in rows:
        f.write(f'{t}\t{l}\t{d}\t{m}\n')
print(len(rows), len(data['hasTopConcept']))
