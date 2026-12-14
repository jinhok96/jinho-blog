"""turn-off-now-brief 본문 그래픽 2장 + Samsung 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- now-brief-where-it-shows.webp: Galaxy 기기에서 Now brief가 나오는 곳 5곳과 곳마다 끄는 곳
- now-brief-tv-wake-and-limits.webp: TV·모니터 Now brief를 깨우는 2가지, 보여 주는 것, 줄이는 설정
- help-*.webp(캡처): screens/*.png(capture.cjs·capture-section.cjs 2배)를 잘라 WebP로.
  TV 캡처의 1단계 그림(영화 포스터·스트리밍 로고, 저장한 screens/au-tv-enable.png에서도 330~990행을 흰색으로 지움)과
  US 캡처의 1단계 그림(앱 목록)은 잘라 냄
근거는 factcheck.md 표 (Samsung US ANS10004605·ANS10000753·ANS10000945·ANS10002367·ANS10013200·ANS10010355·
ANS10005259, Samsung CO·PK·CA·AU·UK 도움말, Samsung Newsroom US 2025-07)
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
    kw.setdefault('fontsize', 12.5)
    kw.setdefault('va', 'center')
    ax.text(x, y, s, transform=ax.transAxes, **kw)


# 1) Now brief가 나오는 곳과 곳마다 끄는 곳
fig, ax = canvas()
cs.header(fig, 'Where Now brief shows up, and where each one is turned off',
          "Each place has its own switch. On phones, Samsung says Now brief also needs Personal data intelligence turned on")
cols = [(0.045, 'Where it shows'), (0.36, 'Where to turn it off'), (0.72, 'What stays')]
for x, name in cols:
    t(ax, x, 0.80, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Lock screen', 'Galaxy phones and tablets', 'Settings > Lock screen and AOD >', 'Now bar > Now brief switch',
     'Widget, Edge panel and', 'Settings > Galaxy AI > Now brief', False),
    ('Home screen widget', 'if you added one', 'Touch and hold the widget,', 'then tap Remove',
     'Lock screen card, Edge panel', 'and the Now brief settings', False),
    ('Edge panel', 'swipe in from the side', 'Edge panel gear icon,', 'then deselect Now brief',
     'Other Edge panels, unless you', 'turn Edge panels off entirely', False),
    ('Galaxy Z Flip cover screen', 'swipe from the clock', "Samsung's Flip8 guides show", 'no switch to remove it',
     'Content to include picks', 'which cards it can show', False),
    ('Samsung TV or monitor', 'wakes while the screen is off', 'Settings > All Settings > Advanced', 'Features > Now brief (or Daily Board)',
     'Hi Bixby voice wake-up has', 'its own Bixby setting', True),
]
for i, (n1, n2, a1, a2, k1, k2, accent) in enumerate(rows):
    y = 0.695 - i * 0.118
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.019, n1, fontsize=13.2, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, n2, fontsize=11.6, color=cs.MUTED)
    for x, a, b in [(0.36, a1, a2), (0.72, k1, k2)]:
        t(ax, x, y + 0.019, a, fontsize=12.0, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.0, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Samsung US 'Set up the Now brief and Now bar', 'Add, customize, and use widgets', 'Add or remove Edge panels',",
          "'Use the Cover screen on your Galaxy Z Flip8'; Samsung Colombia, Australia and UK support pages. Checked Dec 14, 2026.")
cs.save(fig, OUT / 'now-brief-where-it-shows.webp')


# 2) TV·모니터 Now brief: 깨우는 것 · 보여 주는 것 · 줄이는 설정
fig, ax = canvas()
cs.header(fig, 'What wakes Now brief on a Samsung TV, and what it puts on screen',
          "From Samsung's Australia (Now brief) and UK (Daily Board) TV guides. Both triggers work while the TV looks off")
panels = [
    (0.03, 0.30, 'Wakes it', cs.ACCENT, [
        ('Enable with User Detection', 'someone is detected nearby'),
        ('Enable with Voice', '"Hi Bixby" or "Bixby"'),
        ('Setup prompt: Enable Now', 'offered at first TV setup'),
    ]),
    (0.35, 0.30, 'Shows', cs.FOREGROUND, [
        ('Memos', 'from SmartThings or by voice'),
        ('Home Insight', 'SmartThings device status'),
        ('Camera', 'live video from IoT cameras'),
        ('Weather, Samsung TV Plus', 'and wallpaper'),
    ]),
    (0.67, 0.30, 'Limits it (Edit > Settings)', cs.MUTED, [
        ('Inactive Schedule', 'no user detection at set times'),
        ('Night Mode', 'stays off in a dark room'),
        ('Timeout', 'how long the screen stays on'),
        ('Sensitivity', 'High, Medium or Low'),
    ]),
]
for x0, w, title, color, items in panels:
    box(ax, x0, 0.135, w, 0.665, cs.SURFACE)
    t(ax, x0 + 0.018, 0.755, title, fontsize=14.0, fontweight='bold', color=color)
    for j, (a, b) in enumerate(items):
        y = 0.665 - j * 0.122
        box(ax, x0 + 0.015, y - 0.05, w - 0.03, 0.1, cs.BACKGROUND)
        t(ax, x0 + 0.028, y + 0.018, a, fontsize=12.2, fontweight='semibold')
        t(ax, x0 + 0.028, y - 0.021, b, fontsize=11.2, color=cs.MUTED)
cs.footer(fig, "Sources: Samsung Australia 'Using the Now brief feature on your Samsung display' (updated Sep 29, 2026), Samsung UK 'How to",
          "use the Daily Board on your 2025 Samsung Smart TV', Samsung Canada 'How to use the Daily Board'. Checked Dec 14, 2026.")
cs.save(fig, OUT / 'now-brief-tv-wake-and-limits.webp')


# 3) 캡처 변환 (2배 캡처를 잘라 붙이고 WebP로)
def stack(src, bands, name, max_w=1400):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    parts = [im.crop((0, a, im.size[0], b)) for a, b in bands]
    h = sum(p.size[1] for p in parts)
    out = Image.new('RGB', (im.size[0], h), (255, 255, 255))
    y = 0
    for p in parts:
        out.paste(p, (0, y))
        y += p.size[1]
    if out.size[0] > max_w:
        out = out.resize((max_w, round(out.size[1] * max_w / out.size[0])), Image.LANCZOS)
    out.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, out.size)


# US 'Set up Now brief': 제목·1단계 글자 + 2~6단계 (1단계 앱 목록 그림은 뺌)
stack('us-now-brief-section.png', [(800, 1100), (1840, 3270)], 'help-us-set-up-now-brief.webp')
# AU TV '1. How to enable Now brief': 제목·1단계 글자 + 2~4단계와 두 옵션 (1단계 TV 홈 화면 그림은 뺌)
stack('au-tv-enable.png', [(0, 330), (990, 1730)], 'help-au-tv-enable-now-brief.webp')
# AU TV 'Customise your Now brief': 설정 목록까지
stack('au-tv-customise.png', [(50, 1340)], 'help-au-tv-customise-now-brief.webp')
