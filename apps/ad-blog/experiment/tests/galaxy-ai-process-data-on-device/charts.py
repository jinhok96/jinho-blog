"""galaxy-ai-process-data-on-device 본문 그래픽 3장

실행: python3 -I charts.py <출력 폴더>
- on-device-vs-cloud-features.webp: 스위치를 켜면 계속 되는 기능 / 클라우드가 필요한 기능 / 스위치와 무관한 기능
- where-to-find-the-switch.webp: 기기·시기별 메뉴 경로 3가지
- where-galaxy-ai-requests-go.webp: 켜짐·꺼짐에 따라 요청이 가는 곳
근거는 factcheck.md 표 (Samsung US ANS10000753, Samsung Gulf FAQ, Samsung Newsroom 2024·2025, Google Cloud 2024, AT&T S26 Ultra, Android Authority 2024 시험)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def box(ax, x, y, w, h, face, edge=None, lw=1.5):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle='round,pad=0,rounding_size=0.012',
            facecolor=face, edgecolor=edge or face, lw=lw, transform=ax.transAxes,
        )
    )


def canvas():
    fig = plt.figure(figsize=cs.FIGSIZE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    return fig, ax


# 1) 기능 3묶음
fig, ax = canvas()
cs.header(fig, 'What still works with Process data only on device', 'Galaxy AI features Samsung lists as on-device vs cloud-based, plus Google services this switch can\'t keep local')
cols = [
    ('Keeps working on the phone', cs.ACCENT, [
        'Call assist live translation',
        'Interpreter',
        'Text translation',
        'Audio eraser',
        'Gallery edit suggestions',
        'Time and weather wallpapers',
    ]),
    ('Needs the cloud, stops or asks', cs.FOREGROUND, [
        'Generative edit in Gallery',
        'Summaries in Notes, Voice',
        '  Recorder and Samsung Internet',
        'Auto format in Samsung Notes',
        'Auto corrections',
    ]),
    ('Google services, own settings', cs.MUTED, [
        'Circle to Search, which',
        '  needs the internet',
        'The Gemini app',
        'History saved in your',
        '  Google account',
    ]),
]
x0, colw, gap = 0.03, 0.30, 0.02
for i, (title, color, items) in enumerate(cols):
    x = x0 + i * (colw + gap)
    box(ax, x, 0.13, colw, 0.68, cs.SURFACE, cs.BORDER)
    box(ax, x, 0.745, colw, 0.065, color)
    ax.text(x + 0.018, 0.777, title, transform=ax.transAxes, fontsize=14.5, fontweight='bold', color=cs.BACKGROUND, va='center')
    for j, item in enumerate(items):
        ax.text(x + 0.02, 0.69 - j * 0.085, item, transform=ax.transAxes, fontsize=14.5, color=cs.FOREGROUND, va='center')
cs.footer(
    fig,
    'Sources: Samsung US support ANS10000753 FAQ, Samsung Gulf support FAQ, Samsung Newsroom Sep 2025, Android Authority test Oct 2024.',
    'Third column: the switch covers "Galaxy AI\'s advanced intelligence features"; Google manages what its services save. Lists vary by model and One UI version.',
)
cs.save(fig, OUT / 'on-device-vs-cloud-features.webp')

# 2) 메뉴 경로
fig, ax = canvas()
cs.header(fig, 'Where to find Process data only on device', 'The same switch has lived under three menu paths, depending on the phone and its software')
rows = [
    ('Samsung US instructions, shown on a Galaxy S26 Ultra', ['Settings', 'Galaxy AI', 'Process data only on device'], cs.ACCENT),
    ('Some models, per Samsung US support', ['Settings', 'Advanced features', 'Galaxy AI or Awesome Intelligence'], cs.FOREGROUND),
    ('2024 phones on One UI 6.1, per Samsung Newsroom', ['Settings', 'Advanced features', 'Advanced intelligence'], cs.MUTED),
]
for i, (label, steps, color) in enumerate(rows):
    y = 0.66 - i * 0.2
    ax.text(0.03, y + 0.075, label, transform=ax.transAxes, fontsize=13.5, color=cs.MUTED)
    widths = [0.16, 0.25, 0.43]
    x = 0.03
    for k, (step, w) in enumerate(zip(steps, widths)):
        box(ax, x, y - 0.035, w, 0.08, cs.BACKGROUND if k < 2 else color, color, lw=2)
        ax.text(x + w / 2, y + 0.005, step, transform=ax.transAxes, fontsize=14.5, ha='center', va='center',
                fontweight='bold' if k == 2 else 'normal', color=cs.BACKGROUND if k == 2 else cs.FOREGROUND)
        if k < 2:
            ax.add_patch(FancyArrowPatch((x + w + 0.004, y + 0.005), (x + w + 0.026, y + 0.005), transform=ax.transAxes,
                                         arrowstyle='-|>', mutation_scale=16, color=cs.MUTED, lw=1.6))
        x += w + 0.03
cs.footer(
    fig,
    'Sources: AT&T Galaxy S26 Ultra help (Dec 2026), Samsung US support ANS10000753, Samsung Newsroom Knox Journals (May 2024).',
    'On older paths, open Advanced intelligence or Galaxy AI and look for the switch at the bottom of the list.',
)
cs.save(fig, OUT / 'where-to-find-the-switch.webp')

# 3) 요청이 가는 곳
fig, ax = canvas()
cs.header(fig, 'Where a Galaxy AI request goes', 'What changes when you turn Process data only on device on')
# 휴대폰
box(ax, 0.05, 0.25, 0.22, 0.5, cs.SURFACE, cs.BORDER, lw=2)
ax.text(0.16, 0.69, 'Your phone', transform=ax.transAxes, fontsize=17, fontweight='bold', ha='center')
ax.text(0.16, 0.6, 'On-device models', transform=ax.transAxes, fontsize=13.5, ha='center', color=cs.FOREGROUND)
ax.text(0.16, 0.54, 'Gemini Nano on S24 series', transform=ax.transAxes, fontsize=13.5, ha='center', color=cs.MUTED)
ax.text(0.16, 0.43, 'Translation, Interpreter,', transform=ax.transAxes, fontsize=13, ha='center', color=cs.MUTED)
ax.text(0.16, 0.38, 'Audio eraser', transform=ax.transAxes, fontsize=13, ha='center', color=cs.MUTED)
# 클라우드
box(ax, 0.62, 0.42, 0.34, 0.33, cs.SURFACE, cs.BORDER, lw=2)
ax.text(0.79, 0.69, 'Online processing', transform=ax.transAxes, fontsize=17, fontweight='bold', ha='center')
ax.text(0.79, 0.61, 'Remote servers; in 2024 Samsung', transform=ax.transAxes, fontsize=13, ha='center', color=cs.FOREGROUND)
ax.text(0.79, 0.565, 'and Google said Gemini Pro and', transform=ax.transAxes, fontsize=13, ha='center', color=cs.FOREGROUND)
ax.text(0.79, 0.52, 'Imagen 2 on Google Cloud power', transform=ax.transAxes, fontsize=13, ha='center', color=cs.FOREGROUND)
ax.text(0.79, 0.475, 'summaries and Generative edit', transform=ax.transAxes, fontsize=13, ha='center', color=cs.FOREGROUND)
# 화살표: 꺼짐(기본) → 클라우드
ax.add_patch(FancyArrowPatch((0.28, 0.6), (0.61, 0.6), transform=ax.transAxes, arrowstyle='-|>', mutation_scale=22, color=cs.ACCENT, lw=2.5))
ax.text(0.445, 0.635, 'Switch off (default)', transform=ax.transAxes, fontsize=13.5, ha='center', fontweight='bold', color=cs.ACCENT)
ax.text(0.445, 0.555, 'cloud features allowed', transform=ax.transAxes, fontsize=12.5, ha='center', color=cs.MUTED)
# 켜짐 → 막힘
ax.add_patch(FancyArrowPatch((0.28, 0.36), (0.5, 0.36), transform=ax.transAxes, arrowstyle='-[', mutation_scale=14, color=cs.FOREGROUND, lw=2.5))
ax.text(0.39, 0.395, 'Switch on', transform=ax.transAxes, fontsize=13.5, ha='center', fontweight='bold')
ax.text(0.53, 0.36, 'Cloud features stop or ask you to turn the switch off', transform=ax.transAxes, fontsize=13, va='center', color=cs.FOREGROUND)
ax.text(0.62, 0.3, 'Samsung: personal data is not stored long-term or', transform=ax.transAxes, fontsize=12.5, color=cs.MUTED)
ax.text(0.62, 0.255, 'used for AI training, either way (Sep 2025)', transform=ax.transAxes, fontsize=12.5, color=cs.MUTED)
cs.footer(
    fig,
    'Sources: Samsung Newsroom (Sep 2025), Samsung and Google Cloud announcement (Jan 2024), Samsung US support ANS10000753.',
    "Samsung's US privacy policy supplement separately allows using US residents' personal information to train AI models.",
)
cs.save(fig, OUT / 'where-galaxy-ai-requests-go.webp')
