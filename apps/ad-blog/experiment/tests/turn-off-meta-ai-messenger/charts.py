"""turn-off-meta-ai-messenger 본문 그래픽 3장 + 도움말 캡처 2장 변환

실행: python3 -I charts.py <출력 폴더>
- messenger-meta-ai-controls-map.webp: Messenger에서 Meta AI가 나오는 곳과 끄는 방법 (도움말 22개, 2026-12-24 UTC 사본)
- allow-message-sharing-off-what-changes.webp: Allow message sharing을 끄면 막히는 것 / 그래도 되는 것 (2016594885417423)
- how-much-of-a-chat-meta-ai-gets.webp: Meta AI에 가는 메시지 양 (1093117295527969·671966618200379·1252371032471628·1423065121724324)
- message-permissions-help-steps.webp / custom-ai-characters-ending-notice.webp:
  screens/*.png(capture.cjs, 2배)를 WebP로. 주석 상자만 accent
근거는 factcheck.md 표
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


# 1) Meta AI가 나오는 곳과 끄는 방법
fig, ax = canvas()
cs.header(fig, 'Where Meta AI shows up in Messenger, and what you can do about it',
          "Sorted from Meta's Messenger Help Center articles, as of December 24, 2026")
per_chat = [
    ('Summarize with AI', 'Shares up to 50 recent messages'),
    ("Meta AI edits of someone else's photo", 'Asking Meta AI to change a photo in the chat'),
    ('@Meta AI in a group chat', 'Can share the past 30 days of messages'),
    ('Auto-save photos', 'Turned off along with sharing'),
]
other = [
    ('Meta AI button and search shortcut', 'No switch: leave them untapped'),
    ('Your own chat with Meta AI', 'Mute it, type /reset-ai, then delete it'),
    ('Write with Meta AI on drafts', 'No switch: runs only when you tap it'),
    ('AI images of you', 'AI info > Imagine yourself (deletes photos)'),
    ('Custom AI characters', 'End January 18, 2027: export first'),
    ('Businesses using AI from Meta', 'Ask in the chat to stop AI messages'),
]
panels = [
    (0.03, 'One switch per chat: Allow message sharing', 'Information > Message permissions (group admins only)', per_chat, True),
    (0.51, 'Everything else', 'Each place has its own option, or none', other, False),
]
for x, title, sub, items, accent in panels:
    w = 0.46
    color = cs.ACCENT if accent else cs.MUTED
    box(ax, x, 0.735, w, 0.09, color)
    t(ax, x + 0.015, 0.797, title, fontsize=13.5, fontweight='bold', color=cs.BACKGROUND)
    t(ax, x + 0.015, 0.758, sub, fontsize=10.8, color=cs.BACKGROUND)
    y = 0.672
    for name, how in items:
        box(ax, x, y - 0.034, w, 0.068, cs.SURFACE)
        t(ax, x + 0.015, y + 0.013, name, fontsize=12.2, fontweight='bold', color=cs.FOREGROUND)
        t(ax, x + 0.015, y - 0.017, how, fontsize=10.8, color=cs.MUTED)
        y -= 0.077
cs.footer(fig, 'Sources: Messenger Help Center (22 articles in iPhone, Android and computer versions), Meta Privacy Center.',
          'Meta says message sharing permissions and most Meta AI features are rolling out gradually')
cs.save(fig, OUT / 'messenger-meta-ai-controls-map.webp')

# 2) Allow message sharing을 끄면
fig, ax = canvas()
cs.header(fig, 'What changes when Allow message sharing is off in a Messenger chat',
          'The switch applies to everyone in the chat, and either person in a one-to-one chat can turn it back on')
cols = [
    (0.03, 'Stops in that chat', True, [
        ('Summarizing the chat with Meta AI', ''),
        ("Asking Meta AI to edit someone else's", 'photo'),
        ('Other AI features that share the', "chat's messages with Meta AI"),
        ('Auto-save photos', ''),
    ]),
    (0.51, 'Still possible', False, [
        ('Forwarding a message to someone else', ''),
        ('Reporting a message to Meta', ''),
        ('Forwarding a message to Meta AI', ''),
        ('Your own chat with Meta AI', '(the switch only covers this chat)'),
    ]),
]
for x, title, accent, rows in cols:
    w = 0.46
    box(ax, x, 0.25, w, 0.565, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    t(ax, x + 0.02, 0.765, title, fontsize=15, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    y = 0.675
    for l1, l2 in rows:
        t(ax, x + 0.022, y, '\u2022', fontsize=18, color=cs.ACCENT if accent else cs.MUTED)
        t(ax, x + 0.045, y, l1, fontsize=12.8, color=cs.FOREGROUND)
        if l2:
            t(ax, x + 0.045, y - 0.04, l2, fontsize=12.8, color=cs.FOREGROUND)
        y -= 0.11
t(ax, 0.03, 0.195, 'Who can change it: both people in a one-to-one chat; only admins in a group chat.', fontsize=12.5,
  fontweight='semibold', color=cs.FOREGROUND)
cs.footer(fig, "Source: Messenger Help Center 'How to manage message sharing permissions for a Messenger chat' (iPhone, Android and",
          'computer versions, December 24, 2026). Not available in some chat types, including Marketplace chats')
cs.save(fig, OUT / 'allow-message-sharing-off-what-changes.webp')

# 3) Meta AI에 가는 양
fig, ax = canvas()
cs.header(fig, 'How much of a Messenger chat reaches Meta AI',
          "Per use of an AI feature, according to Meta's Messenger help pages")
rows = [
    ('Summarize, write, edit photos and other AI features', 'Up to 50 recent messages at a time', True),
    ('@Meta AI mention in a group chat', 'Messages from the past 30 days', True),
    ('@Meta AI mention where 30-day sharing is not available', 'Only the message with the mention', False),
]
y = 0.665
for label, value, accent in rows:
    box(ax, 0.05, y - 0.05, 0.9, 0.105, cs.SURFACE)
    box(ax, 0.05, y - 0.05, 0.008, 0.105, cs.ACCENT if accent else cs.MUTED, r=0.003)
    t(ax, 0.075, y + 0.018, label, fontsize=12.2, color=cs.MUTED)
    t(ax, 0.075, y - 0.02, value, fontsize=15, fontweight='bold', color=cs.FOREGROUND)
    y -= 0.14
t(ax, 0.05, 0.215, 'In end-to-end encrypted chats, messages that mention @Meta AI and Meta AI\u2019s replies are not encrypted;',
  fontsize=12, color=cs.FOREGROUND)
t(ax, 0.05, 0.168, 'the rest of the chat stays encrypted. Summaries are visible only to the person who asked.', fontsize=12,
  color=cs.MUTED)
cs.footer(fig, "Sources: Messenger Help Center 'About sharing with Meta AI', 'How to chat with or use Meta AI', 'Summarize messages",
          "with Meta AI' and 'Ask Meta AI about an image' (December 24, 2026). 30-day sharing is not available in all countries")
cs.save(fig, OUT / 'how-much-of-a-chat-meta-ai-gets.webp')


# 4) 캡처 → WebP (2배 캡처, 머리글 로고 없음). 강조 상자만 accent
def accent_rect(im, box_xyxy, width=5):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box_xyxy, radius=12, outline=cs.ACCENT, width=width)


im = Image.open(HERE / 'screens/message-permissions-steps.png').convert('RGB')
accent_rect(im, (36, 795, im.width - 8, 1112))
im.save(OUT / 'message-permissions-help-steps.webp', 'WEBP', quality=88)

im = Image.open(HERE / 'screens/custom-ai-ending-notice.png').convert('RGB')
accent_rect(im, (8, 20, im.width - 8, 205))
im.save(OUT / 'custom-ai-characters-ending-notice.webp', 'WEBP', quality=88)
print('done', sorted(p.name for p in OUT.iterdir()))
