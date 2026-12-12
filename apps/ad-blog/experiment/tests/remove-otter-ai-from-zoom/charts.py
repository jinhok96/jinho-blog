"""remove-otter-ai-from-zoom 본문 그래픽 2장 + Zoom 지원 문서 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- otter-notetaker-who-can-stop-it.webp: 참가자·호스트·Otter 주인·Zoom 관리자가 할 수 있는 것과 효과가 미치는 범위
- otter-notetaker-path-into-zoom.webp: Notetaker가 Zoom 회의에 들어와 노트를 공유하기까지 6단계와 단계별로 막는 스위치
- zoom-*.webp(캡처): screens/*.png(capture.cjs 2배)를 잘라 WebP로
근거는 factcheck.md 표 (Otter 도움말 12906714508823·14288936562199·13675989227543·4425393298327·
19504911385495·24981554316567·45163325141911·14952683922711, Zoom 지원 문서 KB0063640·KB0065566·KB0062865)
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


# 1) 누가 무엇을 할 수 있나
fig, ax = canvas()
cs.header(fig, 'Who can get an Otter Notetaker out of a Zoom meeting',
          'What each person can do, and how far it reaches. Whose Notetaker it is decides which fix lasts')
cols = [(0.045, 'You are'), (0.225, 'What you can do'), (0.52, 'Reaches'), (0.74, "Doesn't touch")]
for x, name in cols:
    t(ax, x, 0.785, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Anyone in', 'Type "stop otter" in the', 'Every Otter Notetaker in', 'Next meeting: it can come',
     'the meeting', 'meeting chat (no Otter account)', 'this meeting, right away', 'back if it is still set to join', False),
    ('The host or', 'Participants > Remove;', 'That Notetaker, for the rest', 'Notes it already took before',
     'a co-host', 'host can deny Allow Recording', 'of this meeting', 'you removed it', True),
    ('The Otter', 'Auto-join: Meetings I manually', 'Your future calendar events;', 'Other people\'s Notetakers',
     'account owner', 'select, or disconnect calendar', 'events you set one by one stay', 'in the same meeting', True),
    ('A Zoom', 'Turn off auto approve for', 'Meetings you or they host:', 'Otter desktop app recording,',
     'host or admin', 'external participants\' recording', 'Notetakers must ask first', 'which adds no participant', True),
]
for i, (who1, do1, reach1, keep1, who2, do2, reach2, keep2, accent) in enumerate(rows):
    y = 0.67 - i * 0.135
    box(ax, 0.03, y - 0.058, 0.94, 0.116, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.021, who1, fontsize=13.5, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.023, who2, fontsize=13.5, fontweight='bold', color=color)
    for x, a, b in [(0.225, do1, do2), (0.52, reach1, reach2), (0.74, keep1, keep2)]:
        t(ax, x, y + 0.021, a, fontsize=12.2, color=cs.FOREGROUND)
        t(ax, x, y - 0.023, b, fontsize=12.2, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Otter help 'Remove Otter Notetaker from your meeting', 'Stop Otter Notetaker from automatically joining",
          "your meetings', 'Set up Otter Notetaker to join your Zoom meeting'; Zoom Support KB0065566, KB0063640. Checked Dec 12, 2026.")
cs.save(fig, OUT / 'otter-notetaker-who-can-stop-it.webp')


# 2) Notetaker가 Zoom 회의에 들어오는 6단계와 막는 스위치
fig, ax = canvas()
cs.header(fig, 'How an Otter Notetaker gets into your Zoom meeting',
          'Six steps, as Otter and Zoom describe them. Each one has a switch that stops it, and a different person holds it')
steps = [
    ('1', 'Calendar sync', 'Owner links a Google', 'or Microsoft calendar', 'Owner: disconnect', 'the calendar'),
    ('2', 'Auto-join rule', "'Video link' rule", 'joins all of them', 'Owner: Meetings I', 'manually select'),
    ('3', 'Joins as a guest', "Shows as '[Name]'s", "Notetaker (Otter.ai)'", 'Host: waiting room,', 'or require sign-in'),
    ('4', 'Asks to record', 'Uses Zoom computer', 'recording permission', 'Host: deny Allow', 'Recording (it leaves)'),
    ('5', 'Records, posts link', 'Live transcript link', 'in the meeting chat', 'Anyone: type', '"stop otter" in chat'),
    ('6', 'Shares the notes', "Default can be 'All", "event guests' by email", "Owner: Don't share,", 'per event too'),
]
xs = [0.03 + i * 0.1575 for i in range(6)]
w = 0.143
for i, (n, name, a, b, s1, s2) in enumerate(steps):
    x = xs[i]
    box(ax, x, 0.43, w, 0.33, cs.SURFACE)
    t(ax, x + 0.012, 0.715, n, fontsize=15, fontweight='bold', color=cs.MUTED)
    t(ax, x + 0.012, 0.655, name, fontsize=12.6, fontweight='bold')
    t(ax, x + 0.012, 0.565, a, fontsize=10.8, color=cs.FOREGROUND)
    t(ax, x + 0.012, 0.525, b, fontsize=10.8, color=cs.FOREGROUND)
    # 막는 스위치
    box(ax, x, 0.17, w, 0.20, cs.BACKGROUND, edge=cs.ACCENT, lw=1.6)
    t(ax, x + 0.012, 0.325, 'Stop it here', fontsize=10.8, color=cs.ACCENT, fontweight='bold')
    t(ax, x + 0.012, 0.265, s1, fontsize=11.2)
    t(ax, x + 0.012, 0.225, s2, fontsize=11.2)
    ax.add_patch(FancyArrowPatch((x + w / 2, 0.425), (x + w / 2, 0.375), transform=ax.transAxes,
                                 arrowstyle='-|>', mutation_scale=13, color=cs.ACCENT, lw=1.5))
    if i < 5:
        ax.add_patch(FancyArrowPatch((x + w + 0.002, 0.595), (xs[i + 1] - 0.002, 0.595), transform=ax.transAxes,
                                     arrowstyle='-|>', mutation_scale=13, color=cs.BORDER, lw=1.6))
t(ax, 0.03, 0.115, "If the host connected Zoom to Otter and auto approve is on, step 4 has no prompt: anyone's Notetaker records, even before the host joins.",
  fontsize=12.2, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Otter help 'Otter Notetaker Overview', 'Manage your Otter Notetaker settings', 'Notetaker is not joining",
          "my Zoom meeting', 'Set up Otter Notetaker to join your Zoom meeting', 'Turn off automatic sharing'; Zoom KB0063640. Checked Dec 12, 2026.")
cs.save(fig, OUT / 'otter-notetaker-path-into-zoom.webp')


# 3) 캡처 변환 (2배 캡처, 위·아래를 잘라 다른 절·피드백 상자를 뺌)
def to_webp(src, name, top=0, bottom=None, max_w=1400):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im = im.crop((0, top, im.size[0], bottom or im.size[1]))
    if im.size[0] > max_w:
        im = im.resize((max_w, round(im.size[1] * max_w / im.size[0])), Image.LANCZOS)
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)


to_webp('zoom-participant-remove.png', 'zoom-support-remove-participant.webp', top=40, bottom=1530)
to_webp('zoom-recording-request-settings.png', 'zoom-support-recording-request-settings.webp', bottom=1470)
to_webp('zoom-marketplace-remove-app.png', 'zoom-support-remove-marketplace-app.webp', bottom=1150)
