"""turn-off-zoom-ai-companion 본문 그래픽 3장 + Zoom 문서 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- zoom-ai-who-can-turn-off.webp: 참가자·호스트·관리자·무료 계정이 끌 수 있는 곳과 남는 것
- zoom-ai-companion-name-map.webp: 옛 'AI Companion' 이름이 지금 Zoom 화면·문서에서 무엇으로 불리나
- zoom-meeting-summary-data-flow.webp: 회의 요약이 쓰는 데이터 → 모델 → 받는 사람, 무엇이 남고 지워지나
- zoom-*.webp(캡처): screens/*.png(capture.cjs 2배)를 잘라 WebP로
근거는 factcheck.md 표 (Zoom 지원 문서 KB0057623·KB0057861·KB0058013·KB0083850·KB0077463·KB0089183,
Zoom 블로그 2026-06-24, 개발자 변경 기록 2026-07-02, Technical Library 백서 3쪽)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5, r=0.012):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f'round,pad=0,rounding_size={r}',
            facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes,
        )
    )


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


def t(ax, x, y, s, **kw):
    kw.setdefault('fontsize', 12.5)
    kw.setdefault('va', 'center')
    ax.text(x, y, s, transform=ax.transAxes, **kw)


# 1) 누가 어디서 끌 수 있나
fig, ax = canvas()
cs.header(fig, 'Who can turn off Zoom AI, and where', 'The AI Companion features now sit under a tab called Zoom AI. Your role decides which switch you can reach')
cols = [(0.045, 'You are'), (0.225, 'Where to go'), (0.50, 'What it turns off'), (0.75, 'What it leaves alone')]
for x, name in cols:
    t(ax, x, 0.785, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('A participant', 'Zoom AI icon, top right', 'Nothing directly. You can ask', 'You can still mute, turn off',
     '', 'of the meeting window', 'the host to stop it', 'video, or leave', False),
    ('The host,', 'Zoom AI icon > Stop Zoom AI', 'Summary and questions from', 'Notes a participant already',
     'one meeting', '(or untick one feature)', 'now on; can delete assets', 'finished with My Notes', True),
    ('The host,', 'Web portal Settings >', 'Each feature you switch off', 'My Notes, which has its own',
     'every meeting', 'Zoom AI tab', 'there; gray ones are locked', 'Notes tab', True),
    ('An admin', 'Admin Center > Settings >', 'Everyone on the account or', 'Cloud recording transcripts,',
     '', 'Zoom AI, then the lock icon', 'a group; users see it gray', 'which have their own settings', True),
    ('A free Basic', 'Nothing to switch for', 'Meeting summary and questions', 'The AI chat panel, which free',
     'account', 'your own meetings', 'need a paid plan', 'accounts get in limited form', False),
]
for i, (who1, where1, does1, keeps1, who2, where2, does2, keeps2, accent) in enumerate(rows):
    y = 0.685 - i * 0.123
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.019, who1, fontsize=13.5, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, who2, fontsize=13.5, fontweight='bold', color=color)
    for x, a, b in [(0.225, where1, where2), (0.50, does1, does2), (0.75, keeps1, keeps2)]:
        t(ax, x, y + 0.019, a, fontsize=12.2, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.2, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Zoom Support 'Getting started with Zoom AI features', 'Using Meeting summary', 'Enabling or disabling My Notes',",
          "'Using the AI chat panel'; Zoom AI Whitepaper 'User Transparency and Notice' (checked Dec 11, 2026). Requirements: Pro plan or higher.")
cs.save(fig, OUT / 'zoom-ai-who-can-turn-off.webp')


# 2) 이름 지도: 옛 안내의 'AI Companion' → 지금 이름
fig, ax = canvas()
cs.header(fig, "Where 'AI Companion' went in Zoom", 'Zoom retired the AI Companion name in mid-2026. Older guides point to labels that no longer exist')
t(ax, 0.045, 0.785, 'Older guides say', fontsize=12.3, color=cs.MUTED, fontweight='semibold')
t(ax, 0.415, 0.785, 'Zoom says now', fontsize=12.3, color=cs.MUTED, fontweight='semibold')
t(ax, 0.745, 0.785, 'Source', fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('AI Companion (the brand)', 'Retired; features called Zoom AI', 'Zoom dev changelog, Jul 2, 2026'),
    ('AI Companion settings tab', 'Settings > Zoom AI', 'Zoom Support, Sep 1, 2026'),
    ('AI Companion in meetings', 'Zoom AI icon, Start / Stop Zoom AI', 'Zoom Support, Nov 23, 2026'),
    ('AI Companion features', 'Named by task: Meeting summary,', 'Zoom blog, Jun 24, 2026'),
    ('Custom AI Companion add-on', 'ZoomMate builds on it and needs', 'Zoom blog; Zoom Support'),
]
sub = {3: 'Meeting questions, Smart recording', 4: 'a ZoomMate license and AI Credits'}
for i, (old, new, src) in enumerate(rows):
    y = 0.685 - i * 0.123
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    t(ax, 0.045, y, old, fontsize=13.5, color=cs.MUTED, fontweight='semibold')
    ax.add_patch(FancyArrowPatch((0.335, y), (0.395, y), transform=ax.transAxes, arrowstyle='-|>', mutation_scale=16, color=cs.ACCENT, lw=2))
    if i in sub:
        t(ax, 0.415, y + 0.019, new, fontsize=13.5, fontweight='bold', color=cs.ACCENT)
        t(ax, 0.415, y - 0.021, sub[i], fontsize=13.5, fontweight='bold', color=cs.ACCENT)
    else:
        t(ax, 0.415, y, new, fontsize=13.5, fontweight='bold', color=cs.ACCENT)
    t(ax, 0.745, y, src, fontsize=11.5, color=cs.FOREGROUND)
cs.footer(fig, "Also: Zoom's AI whitepaper calls the features 'Zoom AI features in Zoom Workplace (previously named AI Companion)'.",
          'The web portal link in Zoom\'s help page still ends in tab=aicompanion. Checked Dec 11, 2026.')
cs.save(fig, OUT / 'zoom-ai-companion-name-map.webp')


# 3) 회의 요약 데이터 흐름
fig, ax = canvas()
cs.header(fig, 'What happens to your words when a meeting summary is on', 'Zoom Meeting summary, as described in Zoom Support and the Zoom AI Whitepaper')
colx = [(0.03, 0.27, 'What it reads'), (0.355, 0.29, 'Who processes it'), (0.705, 0.265, 'Who gets the result')]
for x, w, name in colx:
    t(ax, x + 0.012, 0.785, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
# 입력
ins = [('Speech-to-text of what', 'people say'), ('Text in shared screens', '(optional, by OCR)'), ('In-meeting chat', '(optional)')]
for i, (a, b) in enumerate(ins):
    y = 0.665 - i * 0.135
    box(ax, 0.03, y - 0.055, 0.27, 0.11, cs.SURFACE)
    t(ax, 0.045, y + 0.02, a, fontsize=13, fontweight='semibold')
    t(ax, 0.045, y - 0.022, b, fontsize=12, color=cs.MUTED)
# 처리
box(ax, 0.355, 0.355, 0.29, 0.365, cs.SURFACE, edge=cs.ACCENT, lw=2)
t(ax, 0.37, 0.675, "Zoom's own models, or", fontsize=13, fontweight='semibold')
t(ax, 0.37, 0.635, 'OpenAI and Anthropic', fontsize=13, fontweight='semibold')
t(ax, 0.37, 0.575, 'Third parties keep no customer', fontsize=12)
t(ax, 0.37, 0.538, 'content, except for trust and', fontsize=12)
t(ax, 0.37, 0.501, 'safety, and may not train on it', fontsize=12)
t(ax, 0.37, 0.445, 'Not used to train AI models', fontsize=12, fontweight='bold', color=cs.ACCENT)
t(ax, 0.37, 0.405, '(only opt-in: Contact Center, Virtual Agent)', fontsize=11.5, color=cs.MUTED)
for i in range(3):
    y = 0.665 - i * 0.135
    ax.add_patch(FancyArrowPatch((0.305, y), (0.35, 0.555), transform=ax.transAxes, arrowstyle='-|>', mutation_scale=14, color=cs.BORDER, lw=1.6))
# 출력
outs = [('The host, always', 'and the account owner'), ('Participants, if the host', 'shares it (email, Chat)'), ('Anyone who gets it', 'can save and share it')]
for i, (a, b) in enumerate(outs):
    y = 0.665 - i * 0.135
    box(ax, 0.705, y - 0.055, 0.265, 0.11, cs.SURFACE)
    t(ax, 0.72, y + 0.02, a, fontsize=13, fontweight='semibold')
    t(ax, 0.72, y - 0.022, b, fontsize=12, color=cs.MUTED)
    ax.add_patch(FancyArrowPatch((0.65, 0.555), (0.70, y), transform=ax.transAxes, arrowstyle='-|>', mutation_scale=14, color=cs.ACCENT, lw=1.6))
# 남는 것
box(ax, 0.03, 0.115, 0.94, 0.19, cs.SURFACE)
t(ax, 0.045, 0.265, 'What is kept afterward', fontsize=12.3, color=cs.MUTED, fontweight='semibold')
t(ax, 0.045, 0.215, "Summary: until the host deletes it (Profile > Summaries) or the account's retention period ends.", fontsize=12.2)
t(ax, 0.045, 0.175, 'Transcript: saved if the host ticks Generate transcript. If an admin turns off and locks Meeting transcript, the raw text is discarded.', fontsize=12.2)
t(ax, 0.045, 0.135, 'Email copy: sent through Twilio SendGrid, which keeps random samples of emails for 7 days for anti-fraud.', fontsize=12.2)
cs.footer(fig, "Sources: Zoom Support 'How Zoom AI features handle your data' (updated Dec 7, 2026) and 'Using Meeting summary' (Nov 23, 2026);",
          "Zoom AI Whitepaper 'Data Governance and Privacy'. Checked Dec 11, 2026.")
cs.save(fig, OUT / 'zoom-meeting-summary-data-flow.webp')


# 4) 캡처 변환 (2배 캡처, 필요하면 아래를 잘라 다음 소제목을 뺌)
def to_webp(src, name, bottom=None, max_w=1400):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    if bottom:
        im = im.crop((0, 0, im.size[0], bottom))
    if im.size[0] > max_w:
        im = im.resize((max_w, round(im.size[1] * max_w / im.size[0])), Image.LANCZOS)
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)


to_webp('zoom-ai-settings-steps.png', 'zoom-support-zoom-ai-tab-steps.webp')
to_webp('zoom-stop-ai-host.png', 'zoom-support-stop-zoom-ai-host.webp', bottom=900)
to_webp('zoom-ai-sparkle-indicator.png', 'zoom-whitepaper-zoom-ai-is-on.webp', max_w=1100)
to_webp('zoom-ai-data-use.png', 'zoom-support-how-ai-uses-data.webp', bottom=1415)
