"""turn-off-galaxy-ai 본문 그래픽 2장 + Samsung 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- where-to-turn-off-galaxy-ai.webp: Galaxy AI 각 부분을 끄는 곳(메뉴 경로) 8줄
- what-each-galaxy-ai-switch-does.webp: 스위치 종류 4가지 — 숨김(잠금 화면 Now brief)·정지(기능 스위치)·
  삭제(Personal data intelligence)·기기 안에서만(Process data only on device)
- samsung-*.webp: screens/*.png(capture.cjs, 2배 캡처)를 잘라 WebP로
근거는 factcheck.md 표 (Samsung US ANS10000753·ANS10010424·ANS10010355·ANS10000943·ANS10002367,
Samsung Colombia·Canada·Pakistan 도움말, Samsung Newsroom Canada 2025-07-07·US 2025-07-08)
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


# 1) 끄는 곳 지도
fig, ax = canvas()
cs.header(fig, 'Where to turn off each part of Galaxy AI', 'There is no single off switch. Menu paths from Samsung support pages, December 2026')
rows = [
    ('Galaxy AI features', 'Call assist, Writing assist, Note assist and more', 'Settings > Galaxy AI > the feature'),
    ('AI inside Samsung apps', 'Call screening, Camera, Gallery, Notes, Messages', "The app's own Settings"),
    ('Now brief on the lock screen', 'Hides it from the Now bar only', 'Settings > Lock screen and AOD > Now bar'),
    ('Personal data analysis', 'Now nudge suggestions and Now brief', 'Galaxy AI > Now nudge > Personal data intelligence'),
    ('Notification summaries', 'Prioritize and Summarize notifications', 'Settings > Galaxy AI > Notification highlights'),
    ('Writing assist keyboard icon', 'Stays after the feature is off', 'Keyboard More options > Add > Remove'),
    ('AI select, Creative studio', 'Edge panel shortcuts', 'Edge panel settings > deselect the panel'),
    ('Cloud processing', 'All Galaxy AI features at once', 'Settings > Galaxy AI > Process data only on device'),
]
top, step = 0.775, 0.083
for i, (name, note, path) in enumerate(rows):
    y = top - i * step
    if i:
        ax.plot([0.03, 0.97], [y + step / 2, y + step / 2], transform=ax.transAxes, color=cs.BORDER, lw=1)
    t(ax, 0.03, y + 0.014, name, fontsize=14, fontweight='bold')
    t(ax, 0.03, y - 0.02, note, fontsize=11.5, color=cs.MUTED)
    box(ax, 0.44, y - 0.027, 0.53, 0.054, cs.SURFACE, cs.BORDER, lw=1, r=0.01)
    t(ax, 0.455, y, path, fontsize=12.6, fontweight='semibold', color=cs.ACCENT if i in (0, 3, 7) else cs.FOREGROUND)
cs.footer(
    fig,
    'Older phones: Settings > Advanced features > Galaxy AI, Awesome Intelligence or Intelligent features. Restart afterward, Samsung says.',
    'Sources: Samsung US support pages (Galaxy AI, S26 AI, Now nudge, Writing assist, Edge panels), Samsung Colombia, Dec 9, 2026',
)
cs.save(fig, f'{OUT}/where-to-turn-off-galaxy-ai.webp')

# 2) 스위치 종류 4가지
fig, ax = canvas()
cs.header(fig, 'What each kind of Galaxy AI switch actually does', 'Hiding, stopping, deleting and keeping data on the phone are four different switches')
cards = [
    ('Hides', 'Now bar > Now brief', [
        'Takes Now brief off the',
        'lock screen',
        '',
        'Now brief still opens from',
        'Galaxy AI settings and the',
        'Edge panel',
    ], False),
    ('Stops one feature', 'Settings > Galaxy AI', [
        'That feature stops, after',
        'a restart',
        '',
        'Samsung says some AI is',
        'built into the system and',
        "can't be turned off",
    ], True),
    ('Deletes', 'Personal data intelligence', [
        'Personal Data Engine stops',
        'and its analyzed data is',
        'deleted, Samsung says',
        '',
        'Now brief needs this on.',
        "Typed-in details: not stated",
    ], True),
    ('Keeps it on the phone', 'Process data only on device', [
        'Cloud features stop or ask',
        'you to turn it off',
        '',
        'Translation, Interpreter and',
        'other on-device features',
        'keep working',
    ], False),
]
w, gap, x0 = 0.222, 0.0127, 0.03
for i, (title, where, lines, strong) in enumerate(cards):
    x = x0 + i * (w + gap)
    box(ax, x, 0.13, w, 0.68, cs.SURFACE, cs.BORDER, lw=1.2)
    box(ax, x + 0.015, 0.71, w - 0.03, 0.068, cs.ACCENT if strong else cs.MUTED, r=0.01)
    t(ax, x + w / 2, 0.744, title, fontsize=14, fontweight='bold', ha='center', color=cs.BACKGROUND)
    t(ax, x + 0.018, 0.66, where, fontsize=12, fontweight='semibold', color=cs.ACCENT if strong else cs.FOREGROUND)
    ax.plot([x + 0.018, x + w - 0.018], [0.625, 0.625], transform=ax.transAxes, color=cs.BORDER, lw=1)
    for j, line in enumerate(lines):
        t(ax, x + 0.018, 0.565 - j * 0.058, line, fontsize=12.6)
cs.footer(
    fig,
    'Personal data intelligence: Samsung Newsroom Canada, July 7, 2025, footnote 2, and Samsung Newsroom US, July 8, 2025, footnote 3.',
    'Other cards: Samsung US support and Samsung Colombia pages, read Dec 9, 2026. Not tried on a Galaxy phone.',
)
cs.save(fig, f'{OUT}/what-each-galaxy-ai-switch-does.webp')


# 3) 캡처 → WebP (가로 1000px로 줄임)
def shot(src, dst, crop=None, width=1000):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    if crop:
        im = im.crop(crop)
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(OUT / dst, 'WEBP', quality=86)
    print(OUT / dst, im.size)


shot('cap-disable.png', 'samsung-disable-galaxy-ai-features.webp')
shot('cap-writing.png', 'samsung-writing-assist-keyboard-icon.webp', crop=(0, 0, 1264, 2330))
shot('cap-pdi.png', 'samsung-personal-data-intelligence-note.webp', crop=(0, 700, 1408, 1925))
