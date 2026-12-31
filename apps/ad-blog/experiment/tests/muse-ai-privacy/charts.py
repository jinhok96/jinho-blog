"""muse-ai-privacy 본문 그래픽 2장 + Meta 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- muse-data-uses-and-settings.webp: Muse 데이터의 쓰임 4가지와 막는 설정·계속되는 것
- muse-interests-timeline.webp: Interests Connector 날짜 (출시 → 발표 → 방침 개정 → 광고 사용 가능일)
- *-help.webp: screens/*.png(capture.cjs, 2배)를 WebP로
근거는 factcheck.md 표 (사본 2026-12-31 UTC)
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
    kw.setdefault('color', cs.FOREGROUND)
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


# 1) 쓰임 4가지와 설정
fig, ax = canvas()
cs.header(fig, 'What Meta does with Muse data, and what stops it',
          "From Meta's US policy and help pages, as of December 31, 2026. Blue: a setting stops it. Gray: no simple switch")
rows = [
    ('Training AI models', 'Your chats, plus data from', 'connected apps and devices',
     'Help improve our AI models: off', 'Settings > Data controls. Covers past chats too', True),
    ('Interest summary', 'Shared with Facebook, Instagram', 'for content now, ads later',
     'Interests Connector: Disconnect', 'Settings > Connectors', True),
    ('Recommendations', 'Reels, communities and more on', 'your other Meta profiles',
     'Keep Muse in a separate Meta account', 'Disconnecting Interests does not stop this', False),
    ('Support and security', 'Meta can access data to support,', 'secure or operate Muse',
     'No switch in the standard version', 'A Confidential version is still being tested', False),
]
for x, s in ((0.06, 'Use'), (0.285, 'What it involves'), (0.6, 'What stops it')):
    t(ax, x, 0.79, s, fontsize=11.5, color=cs.MUTED, fontweight='semibold')
y = 0.695
for use, w1, w2, control, note, on in rows:
    h = 0.135
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if on else cs.MUTED)
    t(ax, 0.06, y, use, fontsize=13.4, fontweight='bold')
    t(ax, 0.285, y + 0.021, w1, fontsize=12.2)
    t(ax, 0.285, y - 0.022, w2, fontsize=12.2)
    t(ax, 0.6, y + 0.021, control, fontsize=12.6, fontweight='semibold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, 0.6, y - 0.023, note, fontsize=11.6, color=cs.MUTED)
    y -= 0.153
cs.footer(fig, 'Sources: Muse Privacy Policy (effective December 22, 2026); Muse Help Center;',
          'How We Built Safety Into Muse; iDrop News on the Confidential version')
cs.save(fig, OUT / 'muse-data-uses-and-settings.webp')

# 2) 날짜
fig, ax = canvas()
cs.header(fig, 'How Muse went from no ad sharing to the Interests Connector',
          'Dates from the Muse blog, privacy policy and help pages')
events = [
    ('Sep 8, 2026', 'Muse launches in the US', "Meta says Muse doesn't share conversations with its ad systems", cs.MUTED),
    ('Dec 18, 2026', 'Meta announces the Interests Connector', 'A summary of your interests, shared with Facebook and Instagram', cs.FOREGROUND),
    ('Dec 22, 2026', 'The updated privacy policy takes effect', 'New sign-ups are connected automatically. Older accounts can opt in', cs.ACCENT),
    ('Mar 31, 2027', 'Earliest date for ads', 'Until then the summary can shape content and suggestions, not ads', cs.ACCENT),
]
ax.plot([0.215, 0.215], [0.235, 0.745], transform=ax.transAxes, color=cs.BORDER, lw=2.5, zorder=0)
y = 0.745
for date, head, note, color in events:
    t(ax, 0.192, y, date, fontsize=14, fontweight='bold', ha='right', color=color)
    dot(ax, 0.215, y, 9, color)
    t(ax, 0.243, y + 0.022, head, fontsize=15, fontweight='bold')
    t(ax, 0.243, y - 0.03, note, fontsize=12.8, color=cs.MUTED)
    y -= 0.17
cs.footer(fig, 'Sources: How We Built Safety Into Muse; Introducing the Muse Interests Connector;',
          'Muse Privacy Policy; How to manage your Muse data')
cs.save(fig, OUT / 'muse-interests-timeline.webp')

# 3) 캡처 → WebP
S = HERE / 'screens'
for src, name in [
    ('training.png', 'muse-training-setting-help.webp'),
    ('interests.png', 'muse-interests-disconnect-help.webp'),
    ('accounts.png', 'muse-accounts-center-help.webp'),
]:
    im = Image.open(S / src).convert('RGB')
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)
