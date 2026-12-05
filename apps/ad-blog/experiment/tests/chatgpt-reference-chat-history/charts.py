"""chatgpt-reference-chat-history 본문 그래픽 4장

실행: python3 -I charts.py <출력 폴더>
- memory-sources-and-switches.webp: Memory가 쓰는 출처와 그 출처를 끄는 스위치
- two-memory-settings-layouts.webp: 스위치가 따로 보이는 화면 vs Memory 하나만 보이는 화면
- what-turning-it-off-changes.webp: Reference chat history를 끄면 지워지는 것·남는 것
- reference-chat-history-timeline.webp: 2025-04 ~ 2026-08 바뀐 날짜
근거는 factcheck.md 표 (OpenAI Help Center 'Memory in ChatGPT'·'Projects in ChatGPT'·'Temporary chat'·'Data controls'·'Ads in ChatGPT'·릴리스 노트, OpenAI 블로그 'Memory and new controls for ChatGPT')
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle='round,pad=0,rounding_size=0.012',
            facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes,
        )
    )


def arrow(ax, x1, y1, x2, y2, color):
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2), transform=ax.transAxes,
            arrowstyle='-|>', mutation_scale=16, color=color, lw=1.8,
        )
    )


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


# 1) Memory 출처와 스위치
fig, ax = canvas()
cs.header(fig, 'What ChatGPT Memory can draw on, and which switch stops it', 'Sources OpenAI lists for Memory, depending on plan and region, with the control that covers each one')
rows = [
    ('Past chats', 'Reference chat history', True),
    ('Saved memories', 'Reference saved memories', False),
    ('Custom instructions', 'Custom instructions settings', False),
    ('Files saved in Library or Space', 'Delete the file', False),
    ('Connected apps, such as Gmail', 'Disconnect the app', False),
]
top = 0.72
for i, (src, ctrl, hi) in enumerate(rows):
    y = top - i * 0.115
    face = cs.ACCENT if hi else cs.SURFACE
    tcolor = cs.BACKGROUND if hi else cs.FOREGROUND
    box(ax, 0.05, y - 0.04, 0.36, 0.08, face, cs.ACCENT if hi else cs.BORDER)
    ax.text(0.07, y, src, transform=ax.transAxes, fontsize=15, fontweight='bold' if hi else 'semibold', color=tcolor, va='center')
    arrow(ax, 0.42, y, 0.53, y, cs.ACCENT if hi else cs.MUTED)
    box(ax, 0.54, y - 0.04, 0.30, 0.08, cs.BACKGROUND, cs.ACCENT if hi else cs.BORDER, lw=2 if hi else 1.5)
    ax.text(0.56, y, ctrl, transform=ax.transAxes, fontsize=14.5, color=cs.FOREGROUND, va='center', fontweight='semibold' if hi else 'normal')
# 바깥 Memory 스위치
box(ax, 0.865, 0.565, 0.115, 0.195, cs.SURFACE, cs.FOREGROUND)
ax.text(0.9225, 0.6625, 'Memory\nswitch\nturns off\nboth', transform=ax.transAxes, fontsize=13, color=cs.FOREGROUND, ha='center', va='center', fontweight='semibold', linespacing=1.3)
cs.footer(
    fig,
    'Source: OpenAI Help Center, "Memory in ChatGPT" (updated December 2026), read December 5, 2026.',
    'Turning off Reference saved memories also turns off Reference chat history. Temporary chats don\'t create or update memories.',
)
cs.save(fig, OUT / 'memory-sources-and-switches.webp')


# 2) 두 가지 설정 화면
fig, ax = canvas()
cs.header(fig, 'Two ways ChatGPT shows its Memory settings', 'Settings > Personalization > Memory. Which one you see depends on your account\'s memory experience')
panels = [
    ('Separate switches', cs.ACCENT, [
        ('Reference saved memories', 'On'),
        ('Reference chat history', 'On'),
        ('Manage memories', ''),
    ], [
        'You can keep saved memories and',
        'turn off past chats on their own.',
        'Turning off saved memories turns',
        'off chat history too.',
    ]),
    ('One Memory switch', cs.FOREGROUND, [
        ('Memory', 'On'),
        ('Memory summary', ''),
        ('Saved memories', ''),
    ], [
        'Past chats are one of the sources',
        'Memory uses. To stop using them,',
        'turn Memory off, or use a temporary',
        'chat or a project-only project.',
    ]),
]
for i, (title, color, items, notes) in enumerate(panels):
    x = 0.04 + i * 0.48
    w = 0.44
    box(ax, x, 0.12, w, 0.68, cs.SURFACE, cs.BORDER)
    box(ax, x, 0.735, w, 0.065, color)
    ax.text(x + 0.02, 0.767, title, transform=ax.transAxes, fontsize=16, fontweight='bold', color=cs.BACKGROUND, va='center')
    for j, (label, state) in enumerate(items):
        y = 0.655 - j * 0.085
        box(ax, x + 0.02, y - 0.033, w - 0.04, 0.066, cs.BACKGROUND, cs.BORDER)
        ax.text(x + 0.04, y, label, transform=ax.transAxes, fontsize=14.5, color=cs.FOREGROUND, va='center', fontweight='semibold')
        if state:
            # 둥근 스위치 모양
            sx = x + w - 0.1
            box(ax, sx, y - 0.018, 0.05, 0.036, cs.ACCENT)
            ax.plot([sx + 0.036], [y], marker='o', markersize=13, color=cs.BACKGROUND, transform=ax.transAxes)
        else:
            ax.text(x + w - 0.05, y, '>', transform=ax.transAxes, fontsize=15, color=cs.MUTED, va='center', ha='center')
    for k, line in enumerate(notes):
        ax.text(x + 0.025, 0.36 - k * 0.055, line, transform=ax.transAxes, fontsize=14, color=cs.FOREGROUND, va='center')
cs.footer(
    fig,
    'Sources: OpenAI Help Center "Memory in ChatGPT" and "Projects in ChatGPT", read December 5, 2026. Simplified drawing, not a screenshot.',
    'OpenAI says controls vary by plan, region, platform and workspace, and some may not be available to your account yet.',
)
cs.save(fig, OUT / 'two-memory-settings-layouts.webp')


# 3) 끄면 바뀌는 것
fig, ax = canvas()
cs.header(fig, 'What turning off Reference chat history changes', 'What OpenAI says happens to each kind of data when you switch it off')
items = [
    ('What ChatGPT learned from past chats', 'Scheduled for deletion within 30 days', True),
    ('The past chats themselves', 'Stay in your history until you delete them', False),
    ('Saved memories', 'Stay, and can still be used', False),
    ('Improve the model for everyone', 'Unchanged, it\'s a separate setting', False),
]
for i, (what, result, hi) in enumerate(items):
    y = 0.69 - i * 0.13
    box(ax, 0.05, y - 0.042, 0.9, 0.084, cs.SURFACE if not hi else cs.BACKGROUND, cs.ACCENT if hi else cs.BORDER, lw=2.2 if hi else 1.5)
    ax.text(0.075, y, what, transform=ax.transAxes, fontsize=15.5, color=cs.FOREGROUND, va='center', fontweight='bold')
    ax.text(0.53, y, result, transform=ax.transAxes, fontsize=15, color=cs.ACCENT if hi else cs.FOREGROUND, va='center', fontweight='semibold' if hi else 'normal')
cs.footer(
    fig,
    'Sources: OpenAI Help Center "Memory in ChatGPT" and "Data controls in ChatGPT", read December 5, 2026.',
    'Limited safety uses of past context in rare, high-risk situations continue whether Memory is on or off, OpenAI says.',
)
cs.save(fig, OUT / 'what-turning-it-off-changes.webp')


# 4) 타임라인
fig, ax = canvas()
cs.header(fig, 'How Reference chat history has changed', 'Dates from OpenAI\'s memory announcement and ChatGPT release notes')
events = [
    ('Apr 10, 2025', 'Memory starts\nreferencing all past\nchats (Plus, Pro)'),
    ('Jun 3, 2025', 'Free users get a\nlightweight, short-\nterm version'),
    ('Jan 15, 2026', 'Past chats used in\nan answer appear as\nsources (Plus, Pro)'),
    ('May 5, 2026', 'Memory sources\nfor every consumer\nplan'),
    ('Jun 4, 2026', 'Memory updates\nitself; legacy saved\nmemories optional'),
    ('Jun 12, 2026', '"Delete and turn\noff memory" on the\nsummary page'),
    ('Aug 27, 2026', 'Temporary chats\ncan be personalized\nor saved'),
]
x0, x1 = 0.07, 0.93
ly = 0.48
ax.plot([x0 - 0.02, x1 + 0.02], [ly, ly], transform=ax.transAxes, color=cs.BORDER, lw=3, solid_capstyle='round')
n = len(events)
for i, (date, label) in enumerate(events):
    x = x0 + i * (x1 - x0) / (n - 1)
    color = cs.ACCENT
    ax.plot([x], [ly], marker='o', markersize=15, color=color, transform=ax.transAxes)
    up = i % 2 == 0
    ax.text(x, ly + 0.06 if up else ly - 0.06, date, transform=ax.transAxes, fontsize=14, fontweight='bold', color=cs.FOREGROUND, ha='center', va='bottom' if up else 'top')
    ax.text(x, ly + 0.13 if up else ly - 0.13, label, transform=ax.transAxes, fontsize=12.5, color=cs.FOREGROUND, ha='center', va='bottom' if up else 'top', linespacing=1.3)
cs.footer(
    fig,
    'Sources: OpenAI, "Memory and new controls for ChatGPT" (updates of April 10 and June 3, 2025); ChatGPT release notes, read December 5, 2026.',
    'Many changes rolled out by plan and country over several weeks, so your account may have received them later.',
)
cs.save(fig, OUT / 'reference-chat-history-timeline.webp')
