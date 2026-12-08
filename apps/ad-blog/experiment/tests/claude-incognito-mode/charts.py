"""claude-incognito-mode 본문 그래픽 3장 + 도움말 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- claude-incognito-off-vs-still-on.webp: 시크릿 채팅에서 꺼지는 것과 그대로인 것
- claude-incognito-after-you-close.webp: 시크릿 채팅을 닫은 뒤 Anthropic 쪽 보관 기간 (기본·Enterprise·플래그·피드백)
- claude-incognito-vs-private-window.webp: Claude 시크릿 vs 브라우저 비공개 창(Chrome Incognito)
- claude-help-*.webp·claude-privacy-*.webp: screens/*.png(capture.cjs 캡처)를 잘라 WebP로
근거는 factcheck.md 표 (Claude Help Center 12260368·11817273·16761823·18534325·17153992·9267400·15672559,
Privacy Center 10023580·10023548·7996866, Chrome Help 95464)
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


def t(ax, x, y, s, **kw):
    kw.setdefault('transform', ax.transAxes)
    kw.setdefault('va', 'center')
    kw.setdefault('color', cs.FOREGROUND)
    ax.text(x, y, s, **kw)


# 1) 꺼지는 것 vs 그대로인 것
fig, ax = canvas()
cs.header(fig, 'What Claude incognito mode turns off, and what it doesn\'t', 'One incognito chat, any plan, per Anthropic\'s help and privacy pages')
off = [
    ('Your chat history', 'The chat never appears in your list'),
    ('Memory', 'Claude neither reads nor adds to it'),
    ('Past-chat search', 'Other chats can\'t find this one later'),
    ('AI training', 'Not used, even with Help improve on'),
    ('Monthly recap', 'Left out of your recap\'s content'),
]
still = [
    ('Anthropic\'s copy', 'Kept 30 days, longer if flagged'),
    ('Your profile settings', 'Preferences and styles still apply'),
    ('Artifacts you make', 'Listed in your Artifacts tab'),
    ('Time spent', 'Counted in the recap\'s time chart'),
    ('Work account exports', 'Owners can export it (Team, Enterprise)'),
]
for col, (x0, title, items, on) in enumerate([
    (0.03, 'Turned off', off, True),
    (0.515, 'Still happens', still, False),
]):
    box(ax, x0, 0.135, 0.455, 0.67, cs.SURFACE, cs.BORDER, lw=1.2)
    box(ax, x0 + 0.02, 0.715, 0.17, 0.062, cs.ACCENT if on else cs.MUTED, r=0.01)
    t(ax, x0 + 0.105, 0.746, title, fontsize=14, fontweight='bold', ha='center', color=cs.BACKGROUND)
    for i, (name, note) in enumerate(items):
        y = 0.64 - i * 0.112
        ax.plot([x0 + 0.04], [y + 0.004], 'o', transform=ax.transAxes, ms=9, color=cs.ACCENT if on else cs.MUTED)
        t(ax, x0 + 0.06, y + 0.018, name, fontsize=14.5, fontweight='bold')
        t(ax, x0 + 0.06, y - 0.025, note, fontsize=12.3, color=cs.MUTED)
cs.footer(
    fig,
    'Sources: Claude Help Center "Use incognito chats," "See your monthly recap" and the account-move article (Artifacts tab); Anthropic Privacy Center',
    'training and retention pages. Read December 8, 2026. We read the documentation; we did not use a Claude account.',
)
cs.save(fig, OUT / 'claude-incognito-off-vs-still-on.webp')


# 2) 닫은 뒤 보관 기간
fig, ax = canvas()
cs.header(fig, 'What happens to an incognito chat after you close it', 'How long Anthropic says it keeps the conversation, by case')
rows = [
    ('Every incognito chat', 'Gone from your screen at once and can\'t be reopened; Anthropic keeps a copy', 'Up to 30 days', True),
    ('Enterprise with custom retention', 'Your organization\'s retention period applies instead', 'Set by your org', False),
    ('Flagged by safety systems', 'Inputs and outputs kept; trust and safety scores up to 7 years', 'Up to 2 years', False),
    ('You rate a reply with thumbs up/down', 'Anthropic\'s feedback rule keeps the whole conversation (incognito not addressed)', 'Up to 5 years', False),
]
for i, (case, note, label, main) in enumerate(rows):
    y = 0.68 - i * 0.135
    box(ax, 0.03, y - 0.055, 0.94, 0.11, cs.SURFACE if main else cs.BACKGROUND, cs.ACCENT if main else cs.BORDER, lw=1.6 if main else 1)
    t(ax, 0.05, y + 0.02, case, fontsize=14.5, fontweight='bold')
    t(ax, 0.05, y - 0.025, note, fontsize=12.2, color=cs.MUTED)
    box(ax, 0.775, y - 0.032, 0.175, 0.064, cs.ACCENT if main else cs.BACKGROUND, cs.ACCENT if main else cs.MUTED, lw=1.5, r=0.01)
    t(ax, 0.8625, y, label, fontsize=13.5, fontweight='bold', ha='center', color=cs.BACKGROUND if main else cs.FOREGROUND)
cs.footer(
    fig,
    'Sources: Claude Help Center "Use incognito chats"; Anthropic Privacy Center "How long do you store my data?", "How long do you store my',
    'organization\'s data?" and "Is my data used for model training?" Read December 8, 2026. Laws and disputes can extend any of these.',
)
cs.save(fig, OUT / 'claude-incognito-after-you-close.webp')


# 3) Claude 시크릿 vs 브라우저 비공개 창
fig, ax = canvas()
cs.header(fig, 'Claude incognito mode vs. a private browser window', 'They hide different things from different places')
cols = ['Claude incognito chat', 'Chrome Incognito window\n(signed in to Claude)']
cx = [0.5, 0.79]
for x, c in zip(cx, cols):
    t(ax, x, 0.775, c, fontsize=13, ha='center', color=cs.ACCENT if x == cx[0] else cs.MUTED, fontweight='bold', linespacing=1.15)
rows = [
    ('What it covers', 'One Claude conversation', 'Every site in that window'),
    ('Your Claude chat history', 'Not saved', 'Saved as usual'),
    ('Claude memory', 'Not read or added to', 'Works as usual'),
    ('AI training', 'Not used', 'Follows your Claude setting'),
    ('Copies kept elsewhere', 'Anthropic, 30 days', 'Sites still collect data'),
    ('After you close it', 'Chat can\'t be reopened', 'Cookies cleared, downloads stay'),
]
for i, (name, a, b) in enumerate(rows):
    y = 0.675 - i * 0.092
    box(ax, 0.03, y - 0.04, 0.94, 0.08, cs.SURFACE if i % 2 == 0 else cs.BACKGROUND, cs.BORDER, lw=1)
    t(ax, 0.045, y, name, fontsize=13.6, fontweight='bold')
    t(ax, cx[0], y, a, fontsize=13, ha='center', fontweight='semibold', color=cs.ACCENT)
    t(ax, cx[1], y, b, fontsize=13, ha='center', color=cs.FOREGROUND)
cs.footer(
    fig,
    'Sources: Claude Help Center "Use incognito chats"; Anthropic Privacy Center; Google Chrome Help "Browse in Incognito mode." Read December 8, 2026.',
    'The right column combines both companies\' documents; we did not sign in to Claude in a private window ourselves.',
)
cs.save(fig, OUT / 'claude-incognito-vs-private-window.webp')


# 4) 캡처: 아래 부분을 잘라 가로 1200으로
crops = {
    'help-what-are-incognito.png': ('claude-help-what-incognito-chats-are.webp', 1800),
    'privacy-training-incognito.png': ('claude-privacy-incognito-and-feedback.webp', 660),
    'help-team-enterprise.png': ('claude-help-incognito-team-enterprise.webp', 470),
}
for src, (dst, bottom) in crops.items():
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im = im.crop((0, 0, im.width, min(bottom, im.height)))
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    im.save(OUT / dst, 'WEBP', quality=88)
    print(OUT / dst, im.size)
