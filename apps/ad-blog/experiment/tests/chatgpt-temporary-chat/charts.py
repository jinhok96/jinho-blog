"""chatgpt-temporary-chat 본문 그래픽 4장 (OpenAI 도움말은 자동 브라우저를 막아 화면 캡처 대신 직접 그림)

실행: python3 -I charts.py <출력 폴더>
- where-a-temporary-chat-goes.webp: 임시 채팅이 닿는 곳 6곳
- temporary-chat-personalization-choice.webp: Personalized vs Unpersonalized가 읽는 것
- temporary-chat-retention-timeline.webp: 임시 채팅 보관·기능 변화 날짜
- temporary-regular-locked-archived.webp: 네 가지 비교
근거는 factcheck.md 표 (사본 2026-12-29 UTC)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5, r=0.012):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes))


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


def t(ax, x, y, s, **kw):
    kw.setdefault('fontsize', 12.5)
    kw.setdefault('va', 'center')
    kw.setdefault('color', cs.FOREGROUND)
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


# 1) 임시 채팅이 닿는 곳
fig, ax = canvas()
cs.header(fig, 'Where a ChatGPT temporary chat ends up',
          "From OpenAI's help pages and US privacy policy, as of December 29, 2026")
cols = [
    ('Stays out of', cs.MUTED, 0.03, [
        ('Your chat history', "Can't be reopened after you leave it"),
        ("ChatGPT's Memory", 'Creates and updates nothing'),
        ('Model training', 'While the chat stays temporary'),
        ('Ads', 'None shown in temporary chats'),
    ]),
    ('Can still reach', cs.ACCENT, 0.515, [
        ("OpenAI's servers", 'Up to 30 days, longer for safety or legal reasons'),
        ('OpenAI reviewers', 'If flagged. No exemption is listed'),
        ('Web search partners', 'Rewritten queries and general location'),
        ('Your employer', 'Enterprise compliance tools, 30 days'),
    ]),
]
for title, color, x, rows in cols:
    t(ax, x, 0.785, title, fontsize=15, fontweight='bold', color=color)
    y = 0.69
    for name, note in rows:
        box(ax, x, y - 0.06, 0.455, 0.12, cs.SURFACE, edge=cs.ACCENT if color == cs.ACCENT else cs.BORDER, lw=1.6 if color == cs.ACCENT else 1.2)
        dot(ax, x + 0.022, y, 6, color)
        t(ax, x + 0.042, y + 0.022, name, fontsize=13.5, fontweight='bold')
        t(ax, x + 0.042, y - 0.022, note, fontsize=12, color=cs.MUTED)
        y -= 0.143
cs.footer(fig, 'Sources: OpenAI Help Center (temporary chat, consumer data, web search, ads);',
          'US Privacy Policy; Our commitment to community safety')
cs.save(fig, OUT / 'where-a-temporary-chat-goes.webp')

# 2) Personalized vs Unpersonalized
fig, ax = canvas()
cs.header(fig, 'What each temporary chat option can use',
          "You choose before the first message and can't switch later. As of December 29, 2026")
t(ax, 0.61, 0.785, 'Personalized', fontsize=14, fontweight='bold', ha='center', color=cs.ACCENT)
t(ax, 0.85, 0.785, 'Unpersonalized', fontsize=14, fontweight='bold', ha='center')
rows = [
    ('Your existing memories', 'Yes', 'No'),
    ('Custom instructions', 'Yes', 'No'),
    ('Plugins', 'Yes', 'No'),
    ('Messages in this chat, for web searches', 'Yes', 'Yes'),
    ('Your location, for web searches', 'Yes', 'Yes'),
    ('Limited safety context from earlier chats', 'Rare cases', 'Rare cases'),
    ('Creates or updates memories', 'No', 'No'),
]
y = 0.705
for i, (name, a, b) in enumerate(rows):
    if i % 2 == 0:
        box(ax, 0.03, y - 0.037, 0.94, 0.074, cs.SURFACE, r=0.008)
    t(ax, 0.05, y, name, fontsize=13.2, fontweight='semibold')
    for x, v in ((0.61, a), (0.85, b)):
        t(ax, x, y, v, fontsize=13.2, ha='center', fontweight='bold' if v != 'No' else 'normal',
          color=cs.MUTED if v == 'No' else cs.ACCENT)
    y -= 0.08
cs.footer(fig, 'Sources: OpenAI Help Center, Temporary chat in ChatGPT;',
          'ChatGPT search recommendation, ranking, and personalization')
cs.save(fig, OUT / 'temporary-chat-personalization-choice.webp')

# 3) 날짜
fig, ax = canvas()
cs.header(fig, 'How temporary chat and its 30-day rule have changed',
          'Dates from OpenAI announcements, release notes and help pages')
events = [
    ('Feb 13, 2024', "OpenAI's Memory announcement points to temporary chat", 'for conversations that skip history, memory and training', cs.MUTED),
    ('Jun 5, 2025', 'OpenAI says a court order makes it keep chats', 'Consumer chats, even deleted ones, held with no end date', cs.FOREGROUND),
    ('Sep 26, 2025', 'The obligation ends', 'Temporary chats go back to automatic deletion within 30 days', cs.FOREGROUND),
    ('Aug 27, 2026', 'Personalized chats and saving arrive', 'Temporary chats can use memories, and can become regular chats', cs.ACCENT),
    ('Oct 20, 2026', 'Locked chats start rolling out', 'A PIN for chats you want to keep. Temporary chats can’t be locked', cs.ACCENT),
    ('Dec 2026', 'Help page adds a label check and a search note', 'Wait for the label; location can affect Unpersonalized searches', cs.ACCENT),
]
ax.plot([0.205, 0.205], [0.165, 0.79], transform=ax.transAxes, color=cs.BORDER, lw=2.5, zorder=0)
y = 0.77
for date, head, note, color in events:
    t(ax, 0.185, y, date, fontsize=13, fontweight='bold', ha='right', color=color)
    dot(ax, 0.205, y, 8, color)
    t(ax, 0.23, y + 0.018, head, fontsize=13.5, fontweight='bold')
    t(ax, 0.23, y - 0.024, note, fontsize=12, color=cs.MUTED)
    y -= 0.114
cs.footer(fig, "Sources: OpenAI, Memory and new controls for ChatGPT; response to The New York Times' data demands;",
          'ChatGPT release notes; Temporary chat in ChatGPT')
cs.save(fig, OUT / 'temporary-chat-retention-timeline.webp')

# 4) 임시·일반·잠금·보관
fig, ax = canvas()
cs.header(fig, 'Temporary, regular, locked and archived chats compared',
          "OpenAI's rules for personal ChatGPT accounts, as of December 29, 2026")
xs = [0.18, 0.40, 0.625, 0.80]
for x, h in zip(xs, ['Where you find it', 'Memory', 'Model training', 'Kept by OpenAI']):
    t(ax, x, 0.785, h, fontsize=12, fontweight='semibold', color=cs.MUTED)
rows = [
    ('Temporary', ('Nowhere, once you', 'leave it unsaved'), ('Adds nothing. Reads only', 'if Personalized'), ('No', ''), ('Up to 30 days, longer', 'for safety, legal needs'), True),
    ('Regular', ('Chat history', 'and search'), ('Reads and adds,', 'if Memory is on'), ('Follows your', 'setting'), ('Until you delete it', ''), False),
    ('Locked', ('Projects > Locked', 'chats, with a PIN'), ('Reads regular Memory, adds', 'only for locked chats'), ('Follows your', 'setting'), ('Until you delete it', ''), False),
    ('Archived', ('Archived chats', 'and search'), ('Can still be a source', 'for Memory'), ('Follows your', 'setting'), ('Until you delete it', ''), False),
]
y = 0.685
for name, *cells, on in rows:
    box(ax, 0.03, y - 0.062, 0.94, 0.124, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    t(ax, 0.045, y, name, fontsize=14, fontweight='bold', color=cs.ACCENT if on else cs.FOREGROUND)
    for x, (l1, l2) in zip(xs, cells):
        if l2:
            t(ax, x, y + 0.021, l1, fontsize=12)
            t(ax, x, y - 0.022, l2, fontsize=12)
        else:
            t(ax, x, y, l1, fontsize=12, fontweight='bold' if on else 'normal')
    y -= 0.145
cs.footer(fig, 'Sources: OpenAI Help Center (temporary chat, locked chats, memory,',
          'deleting and archiving chats, chat and file retention, data controls)')
cs.save(fig, OUT / 'temporary-regular-locked-archived.webp')
