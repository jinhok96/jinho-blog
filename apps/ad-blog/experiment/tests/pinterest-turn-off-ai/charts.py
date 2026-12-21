"""pinterest-turn-off-ai 본문 그래픽 3장 + 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- pinterest-ai-settings-map.webp: Pinterest AI 관련 설정별로 무엇을 바꾸고 무엇을 못 바꾸나
- pinterest-ai-controls-timeline.webp: 라벨·조절기·범주·Assistant·보호자 설정 날짜 (뉴스룸 4편)
- pinterest-ai-label-to-filter.webp: Pin이 AI로 표시되는 길과 줄이기 신호가 닿는 범위
- pinterest-*-help.webp: screens/*.png(capture.cjs, 2배)를 잘라 WebP로. 강조 상자는 캡처 때 accent로 그림
근거는 factcheck.md 표 (사본 2026-12-21 UTC)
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


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


def arrow(ax, x0, y0, x1, y1, color=None):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), xycoords='axes fraction',
                arrowprops=dict(arrowstyle='-|>', color=color or cs.MUTED, lw=1.8, mutation_scale=16))


# 1) 설정 지도
fig, ax = canvas()
cs.header(fig, 'What each Pinterest AI setting changes',
          "From Pinterest's help pages and Newsroom, as of December 21, 2026. Blue: a setting you can change. Gray: no switch")
rows = [
    ('AI content tab', 'Refine your recommendations', 'Fewer AI image Pins in the topics you turn off', 'Not none, and ads stay the same', True),
    ('See fewer AI Pins', 'The … menu on a Pin in your feed', 'Tells Pinterest to recommend less of that category', 'Only on Pins in supported topics', True),
    ('Canvas training box', 'Settings > Privacy and data', 'Your saves and uploads stop improving Canvas', 'The box names only Canvas', True),
    ('Parental controls', 'Parental Controls page, passcode', "Turns down AI content in a teen's recommendations", 'Teen accounts only (under 18)', True),
    ('Pinterest Assistant', 'iPhone beta, US, 18+', 'No setting to hide it', 'Answers use your past activity', False),
    ('Ads and AI labels', "An ad's … details, a Pin's close-up", 'No filter, no way to hide labels', 'Creators can appeal a wrong label', False),
]
t(ax, 0.05, 0.775, 'Setting', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.245, 0.775, 'Where', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.515, 0.775, 'What it does', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
y = 0.715
for name, where, does, limit, on in rows:
    h = 0.088
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if on else cs.MUTED)
    t(ax, 0.06, y, name, fontsize=13.5, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.245, y, where, fontsize=12, color=cs.FOREGROUND)
    t(ax, 0.515, y + 0.017, does, fontsize=12.2, fontweight='semibold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, 0.515, y - 0.019, limit, fontsize=11.2, color=cs.MUTED)
    y -= 0.103
cs.footer(fig, "Sources: Pinterest Help 'Refine your recommendations', 'See fewer AI Pins', 'Manage GenAI settings', 'Gen AI labels',",
          "'Pinterest Assistant' and 'Manage a parental passcode'; Pinterest Newsroom, November 23, 2026")
cs.save(fig, OUT / 'pinterest-ai-settings-map.webp')

# 2) 타임라인
fig, ax = canvas()
cs.header(fig, "How Pinterest's AI controls arrived",
          'Dates from Pinterest Newsroom posts. The filter started with a list of topics and grew in December 2025')
events = [
    ('Apr 30, 2025', 'AI modified labels', ['Label on image Pins', 'in close-up, from', 'metadata and', 'classifiers', 'Appeals for creators']),
    ('Oct 16, 2025', 'See fewer AI Pins', ['AI content tab and', 'the … menu', 'Architecture, art,', 'beauty, fashion,', 'home decor and more']),
    ('Oct 30, 2025', 'Pinterest Assistant', ['AI shopping and', 'ideas assistant', 'Beta, US users 18+', 'iPhone only on the', 'help page']),
    ('Dec 12, 2025', 'Food and drink', ['Added to the', 'AI content filter', '"will continue to', 'roll out to more', 'categories"']),
    ('Nov 23, 2026', 'Parental controls', ['"AI-generated content"', 'setting for teens', 'Locked by the', 'parental passcode', '']),
]
ax.add_artist(plt.Line2D([0.08, 0.92], [0.70, 0.70], color=cs.BORDER, lw=3, transform=ax.transAxes))
xs = [0.03, 0.222, 0.414, 0.606, 0.798]
for i, (date, head, lines) in enumerate(events):
    x = xs[i]
    last = i == len(events) - 1
    dot(ax, x + 0.085, 0.70, 11, cs.ACCENT if last else cs.MUTED)
    t(ax, x + 0.085, 0.765, date, fontsize=13, fontweight='bold', color=cs.ACCENT if last else cs.FOREGROUND, ha='center')
    box(ax, x, 0.16, 0.172, 0.48, cs.SURFACE, edge=cs.ACCENT if last else cs.BORDER, lw=1.8 if last else 1.2)
    t(ax, x + 0.012, 0.595, head, fontsize=12.8, fontweight='bold', color=cs.FOREGROUND)
    for j, line in enumerate(lines):
        t(ax, x + 0.012, 0.525 - j * 0.06, line, fontsize=11.5, color=cs.MUTED)
cs.footer(fig, 'Sources: Pinterest Newsroom posts of April 30, 2025, October 16, 2025 (updated December 12, 2025), October 30, 2025',
          "and November 23, 2026; Pinterest Help 'Pinterest Assistant'")
cs.save(fig, OUT / 'pinterest-ai-controls-timeline.webp')

# 3) 라벨 → 줄이기 흐름
fig, ax = canvas()
cs.header(fig, 'How a Pin gets marked as AI, and what "see fewer" reaches',
          "From Pinterest Help 'Gen AI labels' and 'See fewer AI Pins', and Pinterest's October 16, 2025 announcement")
srcs = [('IPTC metadata', 'Photo info written', 'into the image file'),
        ("Pinterest's classifiers", 'Detect AI images even', 'without obvious markers'),
        ("The uploader's label", 'The creator says AI', 'made or edited it')]
for i, (a, b, c) in enumerate(srcs):
    y = 0.70 - i * 0.175
    box(ax, 0.03, y - 0.065, 0.25, 0.13, cs.SURFACE, edge=cs.BORDER, lw=1.2)
    t(ax, 0.045, y + 0.028, a, fontsize=13, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.045, y - 0.012, b, fontsize=11.3, color=cs.MUTED)
    t(ax, 0.045, y - 0.042, c, fontsize=11.3, color=cs.MUTED)
    arrow(ax, 0.285, y, 0.34, 0.525)
box(ax, 0.345, 0.43, 0.2, 0.19, cs.SURFACE, edge=cs.ACCENT, lw=2)
t(ax, 0.36, 0.575, 'AI modified', fontsize=15, fontweight='bold', color=cs.ACCENT)
t(ax, 0.36, 0.525, 'label in close-up,', fontsize=11.5, color=cs.FOREGROUND)
t(ax, 0.36, 0.49, 'bottom left', fontsize=11.5, color=cs.FOREGROUND)
t(ax, 0.36, 0.455, 'Not on promoted Pins', fontsize=11, color=cs.MUTED)
arrow(ax, 0.55, 0.525, 0.6, 0.525, cs.ACCENT)
box(ax, 0.605, 0.43, 0.175, 0.19, cs.SURFACE, edge=cs.ACCENT, lw=2)
t(ax, 0.618, 0.575, 'See fewer', fontsize=15, fontweight='bold', color=cs.ACCENT)
t(ax, 0.618, 0.525, 'AI content tab', fontsize=11.5, color=cs.FOREGROUND)
t(ax, 0.618, 0.49, 'or … on a Pin', fontsize=11.5, color=cs.FOREGROUND)
t(ax, 0.618, 0.455, 'Supported topics', fontsize=11, color=cs.MUTED)
arrow(ax, 0.785, 0.525, 0.815, 0.525, cs.ACCENT)
box(ax, 0.82, 0.43, 0.15, 0.19, cs.ACCENT, edge=cs.ACCENT, lw=2)
t(ax, 0.833, 0.575, 'Fewer AI', fontsize=15, fontweight='bold', color=cs.BACKGROUND)
t(ax, 0.833, 0.53, 'image Pins', fontsize=12.5, color=cs.BACKGROUND)
t(ax, 0.833, 0.475, 'Not none', fontsize=12.5, fontweight='bold', color=cs.BACKGROUND)
box(ax, 0.345, 0.17, 0.625, 0.17, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.36, 0.295, 'Ads take a different path', fontsize=13.5, fontweight='bold', color=cs.FOREGROUND)
t(ax, 0.36, 0.247, "The AI note sits in the ad's … details. It depends on what the advertiser declared and,", fontsize=11.5, color=cs.MUTED)
t(ax, 0.36, 0.207, '"in some cases," what Pinterest detects. Recommendation settings "won\'t affect the ads."', fontsize=11.5, color=cs.MUTED)
cs.footer(fig, "Sources: Pinterest Help 'Gen AI labels', 'See fewer AI Pins' and 'Refine your recommendations';",
          'Pinterest Newsroom, April 30, 2025 and October 16, 2025. Pinterest says "these systems aren\'t perfect"')
cs.save(fig, OUT / 'pinterest-ai-label-to-filter.webp')

# 4) 캡처 → WebP (2배, Pinterest 로고가 있는 머리글 없음). 강조 상자는 capture.cjs가 accent로 그림
im = Image.open(HERE / 'screens/refine-recommendations-ai-content-web.png').convert('RGB')
im.save(OUT / 'pinterest-refine-recommendations-ai-content-help.webp', 'WEBP', quality=88)
print(OUT / 'pinterest-refine-recommendations-ai-content-help.webp', im.size)

im = Image.open(HERE / 'screens/gen-ai-labels-on-pins.png').convert('RGB')
im.save(OUT / 'pinterest-gen-ai-labels-help.webp', 'WEBP', quality=88)
print(OUT / 'pinterest-gen-ai-labels-help.webp', im.size)

im = Image.open(HERE / 'screens/manage-genai-settings-web.png').convert('RGB')
im = im.crop((0, 1120, im.width, im.height))  # 'Manage GenAI settings' 제목부터 단계 끝까지
im.save(OUT / 'pinterest-canvas-training-setting-help.webp', 'WEBP', quality=88)
print(OUT / 'pinterest-canvas-training-setting-help.webp', im.size)
