"""meta-ai-glasses-privacy 본문 그래픽 2장 + 도움말·음성 고지 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- what-each-glasses-setting-covers.webp: 안경이 모으는 것 4가지가 어디로 가고 무엇이 막나
- how-long-meta-keeps-glasses-data.webp: 문서에 적힌 보관 기간
- *-help.webp·voice-notice-storage.webp: screens/*.png(capture.cjs, 2배)를 잘라 WebP로
근거는 factcheck.md 표 (사본 2026-12-28 UTC)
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


# 1) 어디로 가고 무엇이 막나
fig, ax = canvas()
cs.header(fig, 'What Meta AI glasses collect, and what limits it',
          "From Meta's US help and legal pages, as of December 28, 2026. Blue: a switch limits it. Gray: no switch in the US")
rows = [
    ('Photos and videos you take', 'Stay on the glasses until you import', 'them to your phone', 'Cloud media: off',
     'Stops 30-day copies on Meta servers', True),
    ('What Meta AI looks at', "Sent to Meta's cloud to answer you,", 'then stored while the switch is on', 'Store visual data from AI experiences: off',
     'Not stored or used for training from then on', True),
    ('What you say to Meta AI', 'Recording and transcript stored to', "improve Meta's products", 'No storage switch in the US',
     'Delete it in the Voice activity log', False),
    ('How you use the glasses', 'Additional Data goes to Meta', 'if you opted in', 'Share additional data: off',
     'Essential Data is still sent', True),
]
for x, s in ((0.06, 'What'), (0.325, 'Where it goes'), (0.62, 'What limits it')):
    t(ax, x, 0.79, s, fontsize=11.5, color=cs.MUTED, fontweight='semibold')
y = 0.695
for what, w1, w2, control, note, on in rows:
    h = 0.135
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if on else cs.MUTED)
    t(ax, 0.06, y, what, fontsize=13.2, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.325, y + 0.02, w1, fontsize=12.2, color=cs.FOREGROUND)
    t(ax, 0.325, y - 0.022, w2, fontsize=12.2, color=cs.FOREGROUND)
    t(ax, 0.62, y + 0.021, control, fontsize=12.2, fontweight='semibold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, 0.62, y - 0.023, note, fontsize=11.5, color=cs.MUTED)
    y -= 0.153
cs.footer(fig, "Sources: Meta AI Glasses Help (visual data, cloud media, voice activity log, Additional Data);",
          'AI Glasses Voice Privacy Notice (effective December 16, 2026)')
cs.save(fig, OUT / 'what-each-glasses-setting-covers.webp')

# 2) 보관 기간 (막대 길이 = 일수)
fig, ax = canvas()
cs.header(fig, 'How long Meta keeps data from AI glasses',
          "Limits written in Meta's US pages, as of December 28, 2026. Bar length shows days")
bars = [
    ('Live translation audio', 0, 'Deleted when you finish', cs.ACCENT),
    ('Cloud media copies', 30, '30 days', cs.ACCENT),
    ('Accidental voice recordings', 90, 'Within 90 days of being detected as a false wake', cs.ACCENT),
    ('Other voice recordings, transcripts', 365, 'Up to 1 year', cs.ACCENT),
]
x0, full = 0.335, 0.50
y = 0.735
for name, days, label, color in bars:
    t(ax, 0.03, y, name, fontsize=13, fontweight='semibold', color=cs.FOREGROUND)
    w = max(full * days / 365, 0.006)
    ax.add_patch(FancyBboxPatch((x0, y - 0.027), w, 0.054, boxstyle='round,pad=0,rounding_size=0.004',
                                facecolor=color, edgecolor='none', transform=ax.transAxes))
    t(ax, x0 + w + 0.012, y, label, fontsize=13, fontweight='semibold', color=cs.FOREGROUND)
    y -= 0.1
box(ax, 0.03, 0.15, 0.455, 0.19, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.05, 0.295, 'What Meta AI looks at, storage on', fontsize=13, fontweight='bold', color=cs.FOREGROUND)
t(ax, 0.05, 0.243, "No time limit on Meta's visual data page", fontsize=12.2, color=cs.FOREGROUND)
t(ax, 0.05, 0.198, 'People may review it', fontsize=12.2, color=cs.MUTED)
box(ax, 0.515, 0.15, 0.455, 0.19, cs.SURFACE, edge=cs.ACCENT, lw=1.8)
t(ax, 0.535, 0.295, 'What Meta AI looks at, storage off', fontsize=13, fontweight='bold', color=cs.ACCENT)
t(ax, 0.535, 0.243, 'Not stored after your request is answered', fontsize=12.2, color=cs.FOREGROUND)
t(ax, 0.535, 0.198, 'Text descriptions of the image are not covered', fontsize=12.2, color=cs.MUTED)
cs.footer(fig, 'Sources: AI Glasses Voice Privacy Notice; Supplemental Meta Platforms Technologies Privacy Policy;',
          "Meta AI Glasses Help pages on cloud media and visual data")
cs.save(fig, OUT / 'how-long-meta-keeps-glasses-data.webp')

# 3) 캡처 → WebP. (왼, 위, 오른, 아래) 자르기는 앞뒤 절의 잘린 줄과 빈 여백을 빼는 용도
S = HERE / 'screens'
for src, name, crop in [
    ('visual-steps.png', 'store-visual-data-setting-help.webp', (600, 24, 1800, None)),
    ('visual-limits.png', 'visual-data-setting-limits-help.webp', (600, 30, 1800, None)),
    ('voice-storage.png', 'voice-notice-storage.webp', (400, 20, 2000, None)),
]:
    im = Image.open(S / src).convert('RGB')
    im = im.crop((crop[0], crop[1], crop[2] or im.width, crop[3] or im.height))
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)
