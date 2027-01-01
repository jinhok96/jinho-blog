"""chatgpt-locked-chats 본문 그래픽 4장 (OpenAI 도움말·chatgpt.com은 자동 브라우저를 막아 화면 캡처 대신 직접 그림)

실행: python3 -I charts.py <출력 폴더>
- what-the-pin-hides-and-misses.webp: 잠그면 숨겨지는 곳 vs 그대로 닿는 곳
- memory-one-way-into-locked-chats.webp: 메모리가 흐르는 방향
- when-locked-chats-relock.webp: 기기별 다시 잠기는 때
- forget-change-reset-remove-pin.webp: PIN 잊음·변경·재설정·제거
근거는 factcheck.md 표 (사본 2027-01-01 UTC)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5, r=0.012, z=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes, zorder=z))


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


def t(ax, x, y, s, **kw):
    kw.setdefault('fontsize', 12.5)
    kw.setdefault('va', 'center')
    kw.setdefault('color', cs.FOREGROUND)
    kw.setdefault('zorder', 5)
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none', zorder=4))


def arrow(ax, a, b, color, ls='-', lw=3):
    ax.add_patch(FancyArrowPatch(a, b, transform=ax.transAxes, arrowstyle='-|>', mutation_scale=24,
                                 color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, zorder=3))


# 1) 숨겨지는 곳 vs 그대로 닿는 곳
fig, ax = canvas()
cs.header(fig, 'What the PIN hides and what it misses',
          "From OpenAI's help pages, as of January 1, 2027")
cols = [
    ('Hidden once you lock', cs.MUTED, 0.03, [
        ('Sidebar, pinned chats, recents', 'The title and the content are both removed'),
        ('Regular search', 'Results can take time to update'),
        ('Notifications and previews', "Listed on OpenAI's data controls page"),
        ('Files made or uploaded in the chat', 'Hidden from Library and Space too'),
    ]),
    ('Can still reach the chat', cs.ACCENT, 0.515, [
        ('Shared links', 'Older messages stay open until you delete the link'),
        ('Other devices already open', 'Titles can linger until the chat list refreshes'),
        ('OpenAI', 'Same storage time, no end-to-end encryption'),
        ('Your employer or school', 'Enterprise and Edu compliance logs'),
    ]),
]
for title, color, x, rows in cols:
    t(ax, x, 0.785, title, fontsize=15, fontweight='bold', color=color)
    y = 0.69
    for name, note in rows:
        on = color == cs.ACCENT
        box(ax, x, y - 0.06, 0.455, 0.12, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.6 if on else 1.2)
        dot(ax, x + 0.022, y, 6, color)
        t(ax, x + 0.042, y + 0.022, name, fontsize=13.5, fontweight='bold')
        t(ax, x + 0.042, y - 0.022, note, fontsize=12, color=cs.MUTED)
        y -= 0.143
cs.footer(fig, 'Sources: OpenAI Help Center (locked chats, data controls, shared links,',
          'Library files, Compliance Platform)')
cs.save(fig, OUT / 'what-the-pin-hides-and-misses.webp')

# 2) 메모리 방향
fig, ax = canvas()
cs.header(fig, 'Memory goes into locked chats, not back out',
          'How ChatGPT uses what it remembers while Memory is on, as of January 1, 2027')
box(ax, 0.05, 0.40, 0.27, 0.27, cs.SURFACE, edge=cs.BORDER, lw=1.6)
t(ax, 0.185, 0.585, 'Regular chats', fontsize=17, fontweight='bold', ha='center')
t(ax, 0.185, 0.525, 'and everything ChatGPT', fontsize=12.5, ha='center', color=cs.MUTED)
t(ax, 0.185, 0.485, 'already remembers', fontsize=12.5, ha='center', color=cs.MUTED)
box(ax, 0.66, 0.40, 0.29, 0.27, cs.SURFACE, edge=cs.ACCENT, lw=2)
t(ax, 0.805, 0.60, 'Locked chats', fontsize=17, fontweight='bold', ha='center', color=cs.ACCENT)
t(ax, 0.805, 0.535, 'New messages can be', fontsize=12.5, ha='center', color=cs.MUTED)
t(ax, 0.805, 0.495, 'remembered for your other', fontsize=12.5, ha='center', color=cs.MUTED)
t(ax, 0.805, 0.455, 'locked chats', fontsize=12.5, ha='center', color=cs.MUTED)
arrow(ax, (0.335, 0.60), (0.645, 0.60), cs.ACCENT)
t(ax, 0.49, 0.64, 'Can be used', fontsize=13.5, fontweight='bold', ha='center', color=cs.ACCENT)
arrow(ax, (0.645, 0.47), (0.335, 0.47), cs.MUTED, ls=(0, (4, 3)), lw=2.2)
box(ax, 0.415, 0.445, 0.15, 0.05, cs.BACKGROUND, z=4)
t(ax, 0.49, 0.47, 'Blocked', fontsize=13.5, fontweight='bold', ha='center', color=cs.MUTED)
box(ax, 0.05, 0.16, 0.90, 0.16, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.075, 0.275, 'Two things to know', fontsize=13.5, fontweight='bold')
dot(ax, 0.082, 0.235, 4, cs.ACCENT)
t(ax, 0.098, 0.235, 'Anything remembered before you lock the chat stays in regular Memory.', fontsize=12.8)
dot(ax, 0.082, 0.193, 4, cs.ACCENT)
t(ax, 0.098, 0.193, 'Selecting Unlock chat opens the blocked path for the whole conversation, locked messages included.', fontsize=12.8)
cs.footer(fig, 'Sources: OpenAI Help Center, Using locked chats in ChatGPT; Memory in ChatGPT')
cs.save(fig, OUT / 'memory-one-way-into-locked-chats.webp')

# 3) 다시 잠기는 때
fig, ax = canvas()
cs.header(fig, 'When a locked chat asks for your PIN again',
          "OpenAI's published rules by device, as of January 1, 2027")
xs = [0.05, 0.27, 0.66]
for x, h in zip(xs, ['Where you use ChatGPT', 'Access ends', 'Instead of the PIN']):
    t(ax, x, 0.785, h, fontsize=12.5, fontweight='semibold', color=cs.MUTED)
rows = [
    ('Website', ('When you refresh or close the tab,', 'or after time away from it'), ('PIN only', '')),
    ('Desktop app', ('After time away from the window', ''), ('PIN only', '')),
    ('iPhone', ('After 1 minute away from the chat', 'or 1 minute in the background'), ('Face ID or Touch ID,', 'if you turn it on')),
    ('Android', ('After 1 minute away from the chat', 'or 1 minute in the background'), ('Your phone’s unlock method,', 'if you turn it on')),
]
y = 0.69
for name, (a1, a2), (b1, b2) in rows:
    on = name in ('iPhone', 'Android')
    box(ax, 0.03, y - 0.06, 0.94, 0.12, cs.SURFACE, edge=cs.BORDER, lw=1.2)
    t(ax, xs[0], y, name, fontsize=14.5, fontweight='bold')
    for x, l1, l2, c in ((xs[1], a1, a2, cs.ACCENT if on else cs.FOREGROUND), (xs[2], b1, b2, cs.FOREGROUND)):
        fw = 'semibold' if x == xs[1] else 'normal'
        if l2:
            t(ax, x, y + 0.022, l1, fontsize=13, fontweight=fw, color=c)
            t(ax, x, y - 0.022, l2, fontsize=13, fontweight=fw, color=c)
        else:
            t(ax, x, y, l1, fontsize=13, fontweight=fw, color=c)
    y -= 0.136
t(ax, 0.05, 0.178, 'Lock now ends access right away on every device. OpenAI gives no number of minutes for computers.', fontsize=12.8, fontweight='semibold')
cs.footer(fig, 'Source: OpenAI Help Center, Using locked chats in ChatGPT')
cs.save(fig, OUT / 'when-locked-chats-relock.webp')

# 4) PIN 잊음·변경·재설정·제거
fig, ax = canvas()
cs.header(fig, 'What happens to your locked chats when the PIN changes',
          'As of January 1, 2027. Removing the PIN comes from an OpenAI staff reply, not the help page')
xs = [0.05, 0.31, 0.60]
for x, h in zip(xs, ['What you do', 'Your locked chats', 'What else to know']):
    t(ax, x, 0.785, h, fontsize=12.5, fontweight='semibold', color=cs.MUTED)
rows = [
    ('Forget the PIN', 'Stay locked', ('Support and workspace admins', "can't open them for you"), False),
    ('Change the PIN', 'Stay locked', ('You need the current PIN, even if', 'you normally use Face ID'), False),
    ('Reset the PIN', 'Permanently deleted', ('Protected files and memories kept', 'only in locked chats go too'), True),
    ('Unlock all, then reset', 'Back in regular history', ('Memory may use them again. Close', 'the window that asks for a new PIN'), False),
]
y = 0.685
for name, res, (l1, l2), on in rows:
    box(ax, 0.03, y - 0.062, 0.94, 0.124, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=2 if on else 1.2)
    t(ax, xs[0], y, name, fontsize=14.5, fontweight='bold')
    t(ax, xs[1], y, res, fontsize=14.5, fontweight='bold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, xs[2], y + 0.022, l1, fontsize=12.8)
    t(ax, xs[2], y - 0.022, l2, fontsize=12.8)
    y -= 0.145
cs.footer(fig, 'Sources: OpenAI Help Center, Using locked chats in ChatGPT;',
          'OpenAI Developer Community, staff reply, November 2, 2026')
cs.save(fig, OUT / 'forget-change-reset-remove-pin.webp')
