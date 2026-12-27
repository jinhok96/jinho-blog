"""snapchat-my-selfie 본문 그래픽 2장 + 도움말·약관 캡처 4장 변환

실행: python3 -I charts.py <출력 폴더>
- who-can-use-my-selfie.webp: My Selfie를 누가 무엇에 쓰고 어떤 설정이 막나
- after-you-delete-my-selfie.webp: 지울 수 있다고 적힌 것 / 문서가 답하지 않는 것
- *-help.webp·my-selfie-terms-license.webp: screens/*.png(capture.cjs, 2배)를 잘라 WebP로
근거는 factcheck.md 표 (사본 2026-12-27 UTC)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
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
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


# 1) 누가 쓰나
fig, ax = canvas()
cs.header(fig, 'Who can use your My Selfie on Snapchat',
          "From Snapchat Support and Snap's My Selfie Terms, as of December 27, 2026. Blue: a setting limits it. Gray: none described")
rows = [
    ('You', 'Make AI Snaps and other AI images of yourself', 'Clear Selfie', 'Settings > My Selfie', True),
    ('Friends', 'Make AI images with you in them, and share them', 'Who Can Generate > Only Me', 'Settings > My App > My Selfie', True),
    ('Snap', 'Show you generated images of yourself in Snap Feed', 'AI Snaps toggle, or Clear Selfie', 'Menu path for the toggle not given', True),
    ('Ads you see', 'Include your AI likeness, visible only to you', 'See My Selfie in Ads: off', 'Settings > My App > My Selfie', True),
    ('AI development', "Improve Snap's machine learning models", 'No setting described', 'The opt-out covers public posts only', False),
]
for x, s in ((0.06, 'Who'), (0.215, 'What they can do'), (0.64, 'What limits it')):
    t(ax, x, 0.79, s, fontsize=11.5, color=cs.MUTED, fontweight='semibold')
y = 0.71
for who, does, control, where, on in rows:
    h = 0.11
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if on else cs.MUTED)
    t(ax, 0.06, y, who, fontsize=14, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.215, y, does, fontsize=12.6, color=cs.FOREGROUND)
    t(ax, 0.64, y + 0.02, control, fontsize=13, fontweight='semibold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, 0.64, y - 0.024, where, fontsize=11.3, color=cs.MUTED)
    y -= 0.127
cs.footer(fig, "Sources: Snapchat Support 'What is My Selfie?', 'What is Snap Feed?', 'Generative AI on Snapchat';",
          'Snap, My Selfie Terms, section 2 (effective April 29, 2024)')
cs.save(fig, OUT / 'who-can-use-my-selfie.webp')

# 2) 지운 뒤
fig, ax = canvas()
cs.header(fig, 'After you clear My Selfie on Snapchat',
          "What Snapchat's pages say you can remove, and what they leave open, as of December 27, 2026")
cols = [
    ('What you can remove', cs.ACCENT, [
        ('Your selfies', 'Clear Selfie, called Delete Selfie on another page'),
        ('Friends making new images of you', 'Who Can Generate with My Selfie > Only Me'),
        ('Your likeness in ads you see', 'See My Selfie in Ads: off'),
        ('An old Cameos selfie', 'Clear Data > My Cameo Selfie'),
    ]),
    ('What the pages leave open', cs.MUTED, [
        ('AI Snaps you already made', 'Saved in Memories; removal not mentioned'),
        ('Images friends made or shared', 'No way to pull them back described'),
        ('AI models already improved with it', 'No opt-out for My Selfie described'),
        ('How long deletion takes', 'No time limit given for My Selfie'),
    ]),
]
x = 0.03
for head, color, items in cols:
    on = color == cs.ACCENT
    box(ax, x, 0.245, 0.46, 0.575, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    t(ax, x + 0.02, 0.775, head, fontsize=15.5, fontweight='bold', color=cs.ACCENT if on else cs.FOREGROUND)
    yy = 0.69
    for a, b in items:
        dot(ax, x + 0.027, yy, 5, color)
        t(ax, x + 0.042, yy, a, fontsize=13.2, fontweight='semibold', color=cs.FOREGROUND)
        t(ax, x + 0.042, yy - 0.043, b, fontsize=11.6, color=cs.MUTED)
        yy -= 0.115
    x += 0.48
box(ax, 0.03, 0.13, 0.94, 0.085, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.05, 0.1725, 'The license to generated images of you is "irrevocable and perpetual," and that section survives if the terms end.',
  fontsize=12.6, fontweight='semibold', color=cs.FOREGROUND)
cs.footer(fig, "Sources: Snapchat Support 'What is My Selfie?', 'How do I change or clear My Selfie?', 'How do I delete my data on Snapchat?',",
          "'What are AI Snaps in Memories…?', 'Generative AI on Snapchat'; Snap, My Selfie Terms, sections 2 and 7")
cs.save(fig, OUT / 'after-you-delete-my-selfie.webp')

# 3) 캡처 → WebP. (왼, 위, 오른, 아래) 자르기는 앞 절의 잘린 줄을 빼는 용도
S = HERE / 'screens'
for src, name, crop in [
    ('my-selfie-what-is.png', 'what-is-my-selfie-help.webp', (0, 40, None, None)),
    ('my-selfie-choices.png', 'my-selfie-friends-ads-settings-help.webp', (0, 1385, None, None)),
    ('terms-section-2.png', 'my-selfie-terms-license.webp', (470, 44, 1930, None)),
    ('camera-retention.png', 'face-data-retention-help.webp', None),
]:
    im = Image.open(S / src).convert('RGB')
    if crop:
        im = im.crop((crop[0], crop[1], crop[2] or im.width, crop[3] or im.height))
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)
