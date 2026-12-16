"""turn-off-alexa-plus 본문 그래픽 2장 + Amazon 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- alexa-plus-where-to-turn-off.webp: Alexa+를 받은 방식별로 끄는 곳과 멈추는 시점
- alexa-plus-what-stays.webp: Alexa+를 끈 뒤 돌아오는 것·켜진 채 남는 것·저장된 채 남는 것
- help-*.webp(캡처): screens/*.png(capture-amz.cjs, 2배)를 잘라 WebP로
근거는 factcheck.md 표 (Amazon 고객센터 Alexa+ 도움말·Alexa 개인정보 FAQ·amazon.com/alexaplus·Amazon 뉴스룸, 2026-12-16 UTC 사본)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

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


# 1) Alexa+를 받은 방식별로 끄는 곳과 멈추는 시점
fig, ax = canvas()
cs.header(fig, 'Where to turn off Alexa+ depends on how you got it',
          'Highlighted rows have an off switch. The last two have none in Amazon\'s help pages')
cols = [(0.045, 'How you have Alexa+'), (0.375, 'Where to turn it off'), (0.70, 'When it stops')]
for x, name in cols:
    t(ax, x, 0.80, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Prime member', 'free with Prime', 'alexaplus.com, or say', '"Alexa, end Alexa+"',
     'Right away.', 'Prime itself stays', True),
    ('Alexa+ Standard', '$19.99 a month', 'Memberships & Subscriptions', '> Cancel My Subscription',
     'At the end of the', 'billing cycle', True),
    ('Household member', "on someone else's plan", 'Say "Alexa, end Alexa+"', 'on your Echo',
     "For you only. The account", "holder's plan stays", True),
    ('Free Alexa+ chat', 'Alexa app and Alexa.com', 'No off switch', "Amazon: can't be deactivated",
     'Stays available', 'to every account', False),
    ('Fire TV', 'upgraded since Aug 19, 2026', 'No steps in Amazon\'s help', 'for going back',
     'Upgraded automatically,', 'with or without Prime', False),
]
for i, (n1, n2, a1, a2, k1, k2, accent) in enumerate(rows):
    y = 0.695 - i * 0.118
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.MUTED
    t(ax, 0.045, y + 0.019, n1, fontsize=13.2, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, n2, fontsize=11.6, color=cs.MUTED)
    for x, a, b in [(0.375, a1, a2), (0.70, k1, k2)]:
        t(ax, x, y + 0.019, a, fontsize=12.0, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.0, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Amazon Help 'Cancel Your Alexa+ Subscription', 'About Alexa+'; amazon.com/alexaplus;",
          "Amazon News 'Alexa+ comes to Fire TV at no additional cost for all U.S. customers' (Aug 19, 2026). Checked Dec 16, 2026.")
cs.save(fig, OUT / 'alexa-plus-where-to-turn-off.webp')


# 2) 끈 뒤 돌아오는 것·켜진 채 남는 것·저장된 채 남는 것
fig, ax = canvas()
cs.header(fig, 'What turning off Alexa+ changes, and what it leaves behind',
          'Leaving Alexa+ switches your Echo back. It doesn\'t turn off Follow-Up Mode or delete anything')
panels = [
    (0.03, 0.30, 'Changes back', cs.ACCENT, [
        ('Echo speakers and displays', 'answer as the original Alexa'),
        ('Alexa+ Standard billing', 'ends after the current cycle'),
        ('Older Echo models', 'never had Alexa+, stay as is'),
    ]),
    (0.35, 0.30, 'Stays on', cs.FOREGROUND, [
        ('Follow-Up Mode', 'keeps listening after answers'),
        ('Free Alexa+ chat', 'Alexa app and Alexa.com'),
        ('Sponsored ads on Echo Show', "Amazon: can't be turned off"),
    ]),
    (0.67, 0.30, 'Stays saved', cs.MUTED, [
        ('Voice recordings, transcripts', 'until you delete them'),
        ('Remember This notes', 'others at your Echo may see'),
        ('Files you shared', 'until you delete them'),
        ('Voice ID', "removed if you pick Don't save"),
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
cs.footer(fig, "Sources: Amazon Help 'Cancel Your Alexa+ Subscription', 'Alexa and Alexa Device FAQs', 'Alexa, Echo Devices, and Your Privacy',",
          "'How Follow Up Mode Works on Alexa+', 'Manage Ads and Other Suggested Content', 'Delete Alexa Voice Recordings Automatically'. Dec 16, 2026.")
cs.save(fig, OUT / 'alexa-plus-what-stays.webp')


# 3) 캡처 변환 (2배 캡처를 잘라 붙이고 WebP로)
def stack(src, bands, name, masks=(), max_w=1200):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    d = ImageDraw.Draw(im)
    for m in masks:  # 앱 아이콘(로고)을 흰색으로 가림
        d.rectangle(m, fill=(255, 255, 255))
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


# 'Cancel Your Alexa+ Subscription': 제목부터 'For more help' 줄 전까지 (문서 전문)
stack('cancel-alexa-plus.png', [(0, 1105)], 'help-cancel-alexa-plus.webp')
# 'Turn Follow Up Mode On or Off': 'For more help' 전까지, 1단계 Alexa 앱 아이콘은 가림
stack('follow-up-mode-on-off.png', [(0, 1300)], 'help-follow-up-mode-on-off.webp', masks=[(362, 722, 420, 778)])
# 'Manage Ads and Other Suggested Content': 제목·부제 + 'Note:'부터 'Hide a Specific Ad' 절 끝까지 (동영상 썸네일 제외)
stack('echo-show-ads.png', [(0, 300), (940, 2440)], 'help-echo-show-ads.webp')
