"""Acrobat Chrome 확장 패키지(CRX)를 풀어 둔 폴더에서 설정 화면 구성(dist/preferences-config.json)과
영어 화면 문구(_locales/en/messages.json) 중 AI 관련 항목만 뽑아 기록. 확장은 실행하지 않음 (정적 파일 읽기).

실행: python3 -I extension_prefs.py <풀어 둔 폴더> > ext-acrobat-prefs.txt
(2026-12-07 세션: Chromium에서 확장을 실행하는 명령은 자동 권한 검사에 거부돼 우회하지 않음)
"""
import json
import sys

root = sys.argv[1]
man = json.load(open(f'{root}/manifest.json'))
cfg = json.load(open(f'{root}/dist/preferences-config.json'))
msg = json.load(open(f'{root}/_locales/en/messages.json'))
print(f"# 확장: {man['name']} {man['version']} (manifest v{man['manifest_version']}), 설정 구성 metadata.lastUpdated {cfg['metadata'].get('lastUpdated')}")
print('# 형식: 탭 > 절 > 항목 | 화면 이름 | 저장 키 | 기본값 | 보이는 조건(함수 이름)\n')


def walk(c, depth):
    vc = c.get('visibilityCondition')
    vis = (vc.get('function') or vc.get('type')) if isinstance(vc, dict) else ''
    tk, dk = c.get('titleKey'), c.get('descriptionKey')
    shown = msg.get(tk, {}).get('message') if tk else c.get('title')
    desc = msg.get(dk, {}).get('message') if dk else c.get('description')
    print('  ' * depth + f"- {c.get('type')} | {shown} | {c.get('storageKey')} | {c.get('defaultValue')} | {vis}")
    if desc:
        print('  ' * depth + f"    설명: {desc}")
    for ch in c.get('children') or []:
        walk(ch, depth + 1)


for t in cfg['tabs']:
    if t['label'] not in ('Generative AI', 'Privacy', 'Connected apps'):
        continue
    print(f"TAB {t['label']}")
    for s in t['sections']:
        print(f" SECTION {s.get('id')}")
        for c in s.get('controls', []):
            walk(c, 2)
print('\n# 영어 화면 문구 (_locales/en/messages.json)')
keys = ['enableGenAIFeaturesTitle', 'enableGenAIFeaturesDescription', 'preferenceTurnOnGenAIWebpagesTitle',
        'preferenceTurnOnGenAIWebpagesDescription', 'preferenceShowGenAIFabPillsTitle', 'preferenceShowContextualPromptTitle',
        'preferenceShowContextualPromptDescription', 'genAIFabPreferenceTitle', 'genAIFabPreferenceDescription',
        'hideFabForDomain', 'neverDisplayFab', 'domainPreferenceTitle', 'askAIAssistantContextMenu',
        'summarizeWebpageContextMenu', 'askAIAssistantSelectedContent', 'summarizeWebpageSelectedContent',
        'bypassGenAIWebpageEligibilityDescription']
for k in keys:
    print(f"{k} = {msg.get(k, {}).get('message')}")
sch = json.load(open(f'{root}/schema.json'))
print('\n# 관리자 정책 schema.json DisableGenAI =', json.dumps(sch['properties'].get('DisableGenAI')))
