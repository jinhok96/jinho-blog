"""microsoft-copilot-memory 본문 그래픽 3장 + 도움말 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- copilot-memory-what-it-keeps.webp: Copilot이 기억하는 4가지와 스위치를 끄면 생기는 일
- copilot-memory-deletion-clock.webp: 끄거나 지운 뒤 언제 실제로 지워지나 (7일·30일·삭제할 때까지)
- copilot-memory-old-vs-new-app.webp: 옛 Copilot 앱 vs 2026-08-18 새 앱의 메모리 동작
- ms-*.webp / learn-*.webp: screens/*.png(Microsoft 도움말 캡처, capture.cjs)를 잘라 WebP로
근거는 factcheck.md 표 (Microsoft Support 개인 계정 privacy-controls·activity-history, 업무 계정 memory·personalize·chat history,
Microsoft Learn copilot-personalization-memory, 옛 앱 privacy-controls·privacy FAQ)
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


# 1) Copilot이 기억하는 4가지와 스위치를 끄면 생기는 일
fig, ax = canvas()
cs.header(fig, 'What Microsoft Copilot keeps about you', 'Four kinds of memory under Settings > Personalization, and what turning each one off does')
ax.text(0.045, 0.79, 'Memory', transform=ax.transAxes, fontsize=12.3, color=cs.MUTED, fontweight='semibold', va='center')
ax.text(0.40, 0.79, 'Turn the switch off', transform=ax.transAxes, fontsize=12.3, color=cs.MUTED, fontweight='semibold', va='center')
ax.text(0.70, 0.79, 'To actually remove it', transform=ax.transAxes, fontsize=12.3, color=cs.MUTED, fontweight='semibold', va='center')
rows = [
    ('Saved memories', 'Facts Copilot saves or you ask it to keep',
     'Not used, nothing new saved', 'Kept', 'Manage > Delete, or', 'Delete all memories'),
    ('Chat history', 'Details Copilot infers from past chats',
     'Inferences deleted after 30 days', 'Deleted', 'Turn it off, or delete', 'every chat with that detail'),
    ('Custom instructions', 'What you typed in Edit instructions',
     'Not applied', 'Kept', 'Edit instructions;', 'the switch alone keeps the text'),
    ('Work insights', 'Work or school accounts: email, Teams, meetings',
     'Deleted after 30 days', 'Deleted', 'Turn off Chat history', '& work insights'),
]
for i, (name, what, off, fate, rm1, rm2) in enumerate(rows):
    y = 0.665 - i * 0.135
    box(ax, 0.03, y - 0.058, 0.94, 0.116, cs.SURFACE if i % 2 == 0 else cs.BACKGROUND, cs.BORDER, lw=1)
    ax.text(0.045, y + 0.022, name, transform=ax.transAxes, fontsize=14.5, fontweight='bold', color=cs.FOREGROUND, va='center')
    ax.text(0.045, y - 0.024, what, transform=ax.transAxes, fontsize=11.5, color=cs.MUTED, va='center', linespacing=1.15)
    kept = fate == 'Kept'
    w, h = 0.085, 0.048
    box(ax, 0.40, y + 0.022 - h / 2, w, h, cs.BACKGROUND if kept else cs.ACCENT, cs.MUTED if kept else cs.ACCENT, lw=1.5, r=0.01)
    ax.text(0.40 + w / 2, y + 0.022, fate, transform=ax.transAxes, fontsize=12, ha='center', va='center',
            color=cs.FOREGROUND if kept else cs.BACKGROUND, fontweight='semibold')
    ax.text(0.40, y - 0.028, off, transform=ax.transAxes, fontsize=11.5, color=cs.FOREGROUND, va='center', linespacing=1.15)
    ax.text(0.70, y + 0.016, rm1, transform=ax.transAxes, fontsize=12.3, color=cs.FOREGROUND, va='center', fontweight='semibold')
    ax.text(0.70, y - 0.022, rm2, transform=ax.transAxes, fontsize=12.3, color=cs.FOREGROUND, va='center', fontweight='semibold')
cs.footer(
    fig,
    'Sources: Microsoft Support "Personalize what Microsoft Copilot remembers", "Manage Copilot Memory", "How Microsoft Copilot Chat history works";',
    'Microsoft Learn "Manage Copilot personalization and memory". Read December 10-11, 2026. We read the documentation; we did not sign in to Copilot.',
)
cs.save(fig, OUT / 'copilot-memory-what-it-keeps.webp')


# 2) 언제 실제로 지워지나
fig, ax = canvas()
cs.header(fig, 'When Copilot memory is actually gone', 'What Microsoft documents after each action, from the moment you act')
x0, x1 = 0.27, 0.95
# 축: 0일 ~ 30일 이상
ticks = [(0, 'Day 0'), (7, 'Day 7'), (30, 'Day 30'), (38, 'Later')]


def dx(d):
    return x0 + (x1 - x0) * d / 38


ax.plot([x0, x1], [0.77, 0.77], transform=ax.transAxes, color=cs.BORDER, lw=2)
for d, t in ticks:
    ax.plot([dx(d), dx(d)], [0.755, 0.785], transform=ax.transAxes, color=cs.MUTED, lw=1.5)
    ax.text(dx(d), 0.81, t, transform=ax.transAxes, fontsize=12, ha='center', va='center', color=cs.MUTED, fontweight='semibold')
lanes = [
    ('Turn off Chat history', 0, 30, 'Turning it back on before day 30 restores them', 'Inferences deleted', True),
    ('Delete every chat that\nmentioned a detail', 0, 7, 'Traces leave chat-history details within 7 days', 'Gone from details', True),
    ('Turn off Saved memories', 0, 38, 'Saved memories stay until you delete them', 'Still saved', False),
    ('Delete one chat', 0, 38, 'Saved memories made from that chat stay', 'Still saved', False),
    ('Work account: admin\nretention policy', 0, 38, 'Purview retention policies don\'t apply to memory', 'Still saved', False),
]
for i, (label, a, b, note, end, removes) in enumerate(lanes):
    y = 0.675 - i * 0.118
    ax.text(0.03, y, label, transform=ax.transAxes, fontsize=13, fontweight='bold', color=cs.FOREGROUND, va='center', linespacing=1.1)
    box(ax, dx(a), y - 0.022, dx(b) - dx(a), 0.044, cs.SURFACE, cs.BORDER, lw=1, r=0.01)
    short = b < 30
    ax.text(dx(b) + 0.022 if short else dx(a) + 0.01, y, note, transform=ax.transAxes, fontsize=11.6, color=cs.FOREGROUND, va='center')
    if removes:
        ax.plot([dx(b)], [y], 'o', transform=ax.transAxes, ms=13, color=cs.ACCENT, zorder=3)
        ax.text(dx(b) + 0.012, y + 0.045, end, transform=ax.transAxes, fontsize=11.5, color=cs.ACCENT, va='center', fontweight='semibold',
                ha='left' if b < 30 else 'right')
    else:
        ax.text(x1, y + 0.045, end, transform=ax.transAxes, fontsize=11.5, color=cs.MUTED, va='center', ha='right', fontweight='semibold')
cs.footer(
    fig,
    'Sources: Microsoft Learn "Manage Copilot personalization and memory" (updated Nov 3, 2026); Microsoft Support "How Microsoft Copilot Chat history works"',
    'and "Personalize what Microsoft Copilot remembers". Read December 10-11, 2026. Bars are not to scale after day 30.',
)
cs.save(fig, OUT / 'copilot-memory-deletion-clock.webp')


# 3) 옛 앱 vs 새 앱
fig, ax = canvas()
cs.header(fig, 'Copilot memory in the older app and the new app', 'Personal Microsoft accounts. Microsoft released the new Copilot app on August 18, 2026')
cols = [(0.30, 'Older Copilot app'), (0.645, 'New Copilot app (August 2026)')]
for x, t in cols:
    ax.text(x, 0.79, t, transform=ax.transAxes, fontsize=13.5, fontweight='bold', va='center',
            color=cs.ACCENT if 'New' in t else cs.MUTED)
rows = [
    ('Memory switch', 'Memory > Personalization and memory', 'Settings > Personalization > Saved memories'),
    ('Turning it off', 'Copilot forgets its memories', 'Saved memories are kept until you delete them'),
    ('Delete everything', 'Memory > Delete all Memory', 'Manage > Delete all memories'),
    ('Training on chats', 'Separate opt-out switches', 'Not used to train foundation models'),
    ('Ads', 'Chat history can tailor ads', 'Allow ads personalization switch;\npersonalized ads may use saved memories'),
]
for i, (name, old, new) in enumerate(rows):
    y = 0.68 - i * 0.112
    box(ax, 0.03, y - 0.048, 0.94, 0.096, cs.SURFACE if i % 2 == 0 else cs.BACKGROUND, cs.BORDER, lw=1)
    ax.text(0.045, y, name, transform=ax.transAxes, fontsize=13.5, fontweight='bold', color=cs.FOREGROUND, va='center')
    ax.text(0.30, y, old, transform=ax.transAxes, fontsize=12.2, color=cs.MUTED, va='center', linespacing=1.15)
    ax.text(0.645, y, new, transform=ax.transAxes, fontsize=12.2, color=cs.FOREGROUND, va='center', fontweight='semibold', linespacing=1.15)
ax.text(0.03, 0.14, 'Microsoft says people who used the older app should sign in to the new one by December 31, 2026 to keep eligible chats and content.',
        transform=ax.transAxes, fontsize=12, color=cs.FOREGROUND, va='center')
cs.footer(
    fig,
    'Sources: Microsoft Support "Microsoft Copilot privacy controls" and "Privacy FAQ for Microsoft Copilot" (older app); "Microsoft Copilot for individuals:',
    'your privacy controls and choices" and "your activity history" (new app). Read December 10-11, 2026.',
)
cs.save(fig, OUT / 'copilot-memory-old-vs-new-app.webp')


# 4) 도움말 캡처: 아래쪽 다음 절을 잘라 가로 1200으로
crops = {
    'ms-privacy-controls-memory.png': ('ms-copilot-saved-memories-steps.webp', 1480),
    'ms-fully-delete.png': ('ms-copilot-fully-delete-two-steps.webp', 1250),
    'learn-memory-retention.png': ('learn-copilot-memory-retention.webp', 1610),
}
for src, (dst, bottom) in crops.items():
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im = im.crop((0, 0, im.width, min(bottom, im.height)))
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(OUT / dst, 'WEBP', quality=88)
    print(OUT / dst, im.size)
