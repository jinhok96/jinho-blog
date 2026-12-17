"""Trail of Bits 감사 보고서 'Summary of Findings' 표에서 심각도·상태별 개수를 셈
실행: python3 -I count_findings.py raw/tob-audit.txt
"""
import re, sys, collections
text = open(sys.argv[1], encoding='utf-8').read()
start = text.index('The table below summarizes the findings')
end = text.index('Detailed Findings', start)
rows = {}
sev_re = r'(High|Medium|Low|Informational)'
for line in text[start:end].splitlines():
    m = re.match(r'\s+(\d{1,2})\s{2,}(.+?)\s{2,}' + sev_re + r'\s+(High|Medium|Low|N/A)\s+(Resolved|Unresolved|Partially)', line)
    if m:
        rows[int(m.group(1))] = (m.group(2).strip(), m.group(3), m.group(5))
print('findings', len(rows))
print('severity', dict(collections.Counter(r[1] for r in rows.values())))
print('status', dict(collections.Counter(r[2] for r in rows.values())))
for sev in ['High']:
    print(sev, [(i, r[0], r[2]) for i, r in sorted(rows.items()) if r[1] == sev])
print('unresolved', [(i, r[0], r[1]) for i, r in sorted(rows.items()) if r[2] == 'Unresolved'])
print('partially', [(i, r[0], r[1]) for i, r in sorted(rows.items()) if r[2] == 'Partially'])
