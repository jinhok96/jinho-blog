"""turn-off-claude-memory 본문 그래픽 3장 + 도움말 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- claude-memory-controls-compared.webp: 메모리 관련 스위치·채팅 방식별로 기억을 쓰는지·더하는지·기록에 남는지·나중에 검색되는지
- claude-memory-what-gets-deleted.webp: 일시정지·초기화·채팅 삭제·주제 삭제·조직 끄기가 저장된 기억에 주는 효과
- claude-memory-timeline.webp: Claude 메모리 변천 (2025-09 ~ 2026-10)
- claude-help-*.webp: screens/*.png(Claude 도움말 캡처, capture.cjs)를 잘라 WebP로
근거는 factcheck.md 표 (Claude Help Center 11817273·12260368, Privacy Center 10023548, claude.com 변경 기록 2건, 2025-09-11 발표)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402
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


def pill(ax, x, y, text, on):
    """예/아니요 칸: 예 = accent 채움, 아니요 = 테두리만"""
    w, h = 0.112, 0.05
    box(ax, x - w / 2, y - h / 2, w, h, cs.ACCENT if on else cs.BACKGROUND, cs.ACCENT if on else cs.MUTED, lw=1.5, r=0.01)
    ax.text(x, y, text, transform=ax.transAxes, fontsize=12, ha='center', va='center',
            color=cs.BACKGROUND if on else cs.FOREGROUND, fontweight='semibold')


# 1) 스위치·채팅 방식별 비교
fig, ax = canvas()
cs.header(fig, 'What each Claude memory control actually stops', 'Free, Pro, Max and Ultra plans with the current memory, per Anthropic\'s help pages')
cols = ['Uses what Claude\nremembers', 'Adds to\nmemory', 'Chat stays in\nyour history', 'Past-chat search\ncan find it later']
cx = [0.47, 0.6, 0.73, 0.875]
for x, c in zip(cx, cols):
    ax.text(x, 0.775, c, transform=ax.transAxes, fontsize=12.3, ha='center', va='center', color=cs.MUTED, fontweight='semibold', linespacing=1.15)
rows = [
    ('Regular chat, memory on', 'Default', ['Yes', 'Yes', 'Yes', 'Yes']),
    ('Pause memory', 'Settings > Your Claude', ['No', 'No', 'Yes', 'Yes*']),
    ('Reset memory', 'Deletes everything saved', ['No', 'No', 'Yes', 'Yes*']),
    ('Memory off for one chat', '"+" menu before 1st message', ['No', 'No', 'Yes', 'Yes']),
    ('Incognito chat', 'Ghost icon', ['No', 'No', 'No', 'No']),
]
for i, (name, where, vals) in enumerate(rows):
    y = 0.665 - i * 0.105
    box(ax, 0.03, y - 0.045, 0.94, 0.09, cs.SURFACE if i % 2 == 0 else cs.BACKGROUND, cs.BORDER, lw=1)
    ax.text(0.045, y + 0.015, name, transform=ax.transAxes, fontsize=14, fontweight='bold', color=cs.FOREGROUND, va='center')
    ax.text(0.045, y - 0.022, where, transform=ax.transAxes, fontsize=11.8, color=cs.MUTED, va='center')
    for x, v in zip(cx, vals):
        pill(ax, x, y, v, v.startswith('Yes'))
ax.text(0.03, 0.115, '* Unless you also turn off "Search and reference chats", a separate switch (paid plans). A chat with memory off can\'t search your past chats itself.',
        transform=ax.transAxes, fontsize=11.8, color=cs.FOREGROUND, va='center')
cs.footer(
    fig,
    'Sources: Claude Help Center "Use Claude\'s chat search and memory to build on previous context" and "Use incognito chats", read December 7, 2026.',
    'Reset also deletes project memories and can\'t be undone. We read the documentation; we did not use a Claude account.',
)
cs.save(fig, OUT / 'claude-memory-controls-compared.webp')


# 2) 저장된 기억에 무슨 일이 생기나
fig, ax = canvas()
cs.header(fig, 'What happens to what Claude already remembers', 'Five actions people take, and what Anthropic says each one does to saved memory')
acts = [
    ('Pause memory', 'Saved memory is kept but not used, and nothing new is added.', 'Lines set aside by Claude\'s background tidy-up are usually deleted within a week', True),
    ('Reset memory', 'Every memory is deleted, including project memories.', 'Can\'t be undone. Turning memory back on starts from scratch', True),
    ('Delete one topic', 'That entry is removed from the Topics list in Settings.', 'Done in Settings, which Anthropic describes while memory is on', True),
    ('Delete a chat', 'Memory saved from that chat is NOT removed.', 'The chat leaves your history at once and Anthropic\'s storage within 30 days', False),
    ('Organization turns memory off', 'Entries are kept, and come back if an owner turns it on again.', 'Team and Enterprise. Members can\'t view or delete entries meanwhile', False),
]
for i, (act, what, note, removes) in enumerate(acts):
    y = 0.715 - i * 0.12
    box(ax, 0.03, y - 0.045, 0.25, 0.09, cs.ACCENT if removes else cs.SURFACE, cs.ACCENT if removes else cs.BORDER, lw=1.5)
    ax.text(0.155, y, act, transform=ax.transAxes, fontsize=13.5, fontweight='bold', ha='center', va='center',
            color=cs.BACKGROUND if removes else cs.FOREGROUND)
    ax.text(0.30, y + 0.018, what, transform=ax.transAxes, fontsize=13.5, color=cs.FOREGROUND, va='center', fontweight='semibold')
    ax.text(0.30, y - 0.022, note, transform=ax.transAxes, fontsize=12, color=cs.MUTED, va='center')
cs.footer(
    fig,
    'Sources: Claude Help Center memory article (current memory and legacy sections) and Anthropic Privacy Center "How long do you store my data?",',
    'read December 7, 2026. With the older daily-summary memory, deleting a chat did remove it from memory.',
)
cs.save(fig, OUT / 'claude-memory-what-gets-deleted.webp')


# 3) 메모리 변천 타임라인
fig, ax = canvas()
cs.header(fig, 'How Claude memory changed', 'Dates from Anthropic\'s announcement and Claude changelog')
events = [
    ('Sep 11, 2025', 'Memory arrives for\nTeam and Enterprise', 'One memory summary.\nIncognito chat for\neveryone'),
    ('Oct 23, 2025', 'Pro and Max\nget memory', 'With project memory\nand the same\ncontrols as teams'),
    ('Jul 10, 2026', 'Separate entries,\nnot a daily summary', 'Claude updates them\nwhile you talk'),
    ('Aug 25, 2026', 'Shared with Cowork,\nlisted as Topics', 'Sensitive topics\nstay out unless\nyou opt in'),
    ('Oct 31, 2026', 'Most new team accounts\nstart with memory on', 'Older organizations\nstay off until each\nmember turns it on'),
]
ax.plot([0.06, 0.94], [0.56, 0.56], transform=ax.transAxes, color=cs.BORDER, lw=3, solid_capstyle='round')
for i, (date, title, body) in enumerate(events):
    x = 0.1 + i * 0.2
    last = i == len(events) - 1
    ax.plot([x], [0.56], 'o', transform=ax.transAxes, ms=15, color=cs.ACCENT if i >= 2 else cs.MUTED, zorder=3)
    ax.text(x, 0.66, date, transform=ax.transAxes, fontsize=13.5, fontweight='bold', ha='center', va='center',
            color=cs.ACCENT if i >= 2 else cs.FOREGROUND)
    box(ax, x - 0.088, 0.17, 0.176, 0.33, cs.SURFACE, cs.ACCENT if last else cs.BORDER, lw=1.8 if last else 1.2)
    ax.text(x, 0.46, title, transform=ax.transAxes, fontsize=12.6, fontweight='bold', ha='center', va='top', color=cs.FOREGROUND, linespacing=1.2)
    ax.text(x, 0.335, body, transform=ax.transAxes, fontsize=11.6, ha='center', va='top', color=cs.MUTED, linespacing=1.3)
ax.text(0.06, 0.74, 'Earlier: one summary written once a day', transform=ax.transAxes, fontsize=12, color=cs.MUTED, va='center')
ax.text(0.94, 0.74, 'Now: on by default for individual plans', transform=ax.transAxes, fontsize=12, color=cs.ACCENT, va='center', ha='right', fontweight='semibold')
cs.footer(
    fig,
    'Sources: Anthropic, "Bringing memory to Claude" (Sep 11, 2025, updated Oct 23, 2025); claude.com/changelog entries of Jul 10 and Aug 25, 2026;',
    'Claude Help Center memory article (Team and Enterprise defaults). Read December 7, 2026.',
)
cs.save(fig, OUT / 'claude-memory-timeline.webp')


# 4) 도움말 캡처: 아래 빈 부분을 잘라 가로 1200으로
crops = {
    'help-turn-memory-on-off.png': ('claude-help-pause-or-reset.webp', 1030),
    'help-single-chat.png': ('claude-help-memory-off-one-chat.webp', 1150),
    'help-incognito.png': ('claude-help-incognito-chat.webp', 800),
}
for src, (dst, bottom) in crops.items():
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im = im.crop((0, 0, im.width, min(bottom, im.height)))
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(OUT / dst, 'WEBP', quality=88)
    print(OUT / dst, im.size)
