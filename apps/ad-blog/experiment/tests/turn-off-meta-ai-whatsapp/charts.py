"""turn-off-meta-ai-whatsapp 본문 그래픽 2장 + WhatsApp 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- meta-ai-whatsapp-what-meta-can-read.webp: Meta AI를 쓰는 방식별로 Meta가 읽을 수 있는 것과 그 뒤 쓰임
- meta-ai-whatsapp-controls.webp: WhatsApp 설정·명령별로 멈추는 Meta AI 기능과 끄는 스위치가 없는 것
- help-*.webp(캡처): screens/*.png(capture.cjs, Android 탭 2배)를 잘라 WebP로
근거는 factcheck.md 표 (WhatsApp Help Center 문서, Meta Privacy Center·Newsroom, 2026-12-15 UTC 사본)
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


# 1) Meta AI를 쓰는 방식별로 Meta가 읽을 수 있는 것
fig, ax = canvas()
cs.header(fig, 'What Meta can read when Meta AI is used in WhatsApp',
          'Highlighted rows are the ones where Meta receives your messages and may use them to improve its AI')
cols = [(0.045, 'What happens in WhatsApp'), (0.40, 'What Meta can read'), (0.73, 'What happens next')]
for x, name in cols:
    t(ax, x, 0.80, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Your other chats', 'no one shares them with Meta AI', 'Nothing. They stay', 'end-to-end encrypted',
     'Not used to train', "Meta's AI", False),
    ('Chat with Meta AI', '@Meta AI mentions, forwards', 'Your prompts, the messages', 'you share, and feedback',
     'May be used to improve', 'AI quality', True),
    ('Meta AI added to a group', 'as a regular member', 'New messages sent in the', 'group after it was added',
     'May be used to improve', 'AI quality', True),
    ('A business uses Meta AI', 'to answer customers', 'The chats with that business', 'WhatsApp says it tells you',
     'Not counted as end-to-end', 'encrypted chats', True),
    ('Private Processing features', 'summaries, writing help, Incognito', 'Nothing. Meta and WhatsApp', "can't read or access them",
     'Not stored after the', 'session ends', False),
]
for i, (n1, n2, a1, a2, k1, k2, accent) in enumerate(rows):
    y = 0.695 - i * 0.118
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.019, n1, fontsize=13.2, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, n2, fontsize=11.6, color=cs.MUTED)
    for x, a, b in [(0.40, a1, a2), (0.73, k1, k2)]:
        t(ax, x, y + 0.019, a, fontsize=12.0, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.0, color=cs.FOREGROUND)
cs.footer(fig, "Sources: WhatsApp Help Center 'About Meta AI', 'How to add or remove Meta AI as a group member', 'About Private Processing',",
          "'Privacy and security for business messages'; Meta Privacy Center 'How Meta uses information for generative AI models'. Dec 15, 2026.")
cs.save(fig, OUT / 'meta-ai-whatsapp-what-meta-can-read.webp')


# 2) 설정·명령별로 멈추는 것과 스위치가 없는 것
fig, ax = canvas()
cs.header(fig, 'Which WhatsApp control stops which part of Meta AI',
          "WhatsApp's Help Center lists no setting that removes the Meta AI button or Ask Meta AI in search")
panels = [
    (0.03, 0.30, 'Settings switches', cs.ACCENT, [
        ('Private Processing features', 'summaries, writing help. Off by default'),
        ('Web search', 'Meta AI web lookups. On by default'),
        ('Private Processing reports', 'on-device log. Off by default'),
    ]),
    (0.35, 0.30, 'Per chat or group', cs.FOREGROUND, [
        ('Restricted chat', 'no Meta AI features in that chat'),
        ('Remove from group', 'admins take Meta AI out'),
        ('/reset-ai, /reset-all-ais', "delete Meta AI's copy"),
        ('Delete chat', 'removes it from your phone only'),
    ]),
    (0.67, 0.30, 'No off switch', cs.MUTED, [
        ('Meta AI button', 'the circle on the Chats tab'),
        ('Ask Meta AI', 'suggestions in the search bar'),
        ('Meta AI contact', 'in Forward and New group lists'),
        ('Business AI replies', 'set by the business, not you'),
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
cs.footer(fig, "Sources: WhatsApp Help Center 'How to turn Private Processing features on or off', 'How to turn Meta AI web search on or off',",
          "'About restricted chat', 'How to delete your chats with Meta AI', 'How to download your Private Processing report'. Dec 15, 2026.")
cs.save(fig, OUT / 'meta-ai-whatsapp-controls.webp')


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


# 'Turn Private Processing features on or off' (Android 탭): 설정 화면 그림 + 3단계
stack('private-processing-setting.png', [(0, 1224)], 'help-private-processing-setting.webp')
# 'About restricted chat' (Android 탭): 1:1 채팅·그룹 켜고 끄기 단계, 아래 'Note:' 전까지
stack('restricted-chat-steps.png', [(0, 880)], 'help-restricted-chat-steps.webp')
# 'How to delete your chats with Meta AI' (Android 탭): /reset-ai·/reset-all-ais 단계, 아래 'Note:' 전까지
stack('reset-ai-commands.png', [(0, 1100)], 'help-reset-ai-commands.webp')
