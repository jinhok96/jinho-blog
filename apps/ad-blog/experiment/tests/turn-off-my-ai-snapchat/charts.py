"""turn-off-my-ai-snapchat 본문 그래픽 3장 + 도움말 캡처 4장 변환

실행: python3 -I charts.py <출력 폴더>
- my-ai-settings-map.webp: My AI 관련 설정별로 무엇을 바꾸고 무엇이 남나
- my-ai-which-chats-it-reads.webp: My AI가 읽는 채팅 (1:1·@myai·My AI가 든 그룹·친구 채팅)
- my-ai-data-path.webp: My AI에 보낸 내용이 어디에 쓰이고 언제 지워지나
- *-help.webp: screens/*.png(capture.cjs, 2배)를 WebP로. 강조 상자는 캡처 때 accent로 그림
근거는 factcheck.md 표 (사본 2026-12-22 UTC)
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
cs.header(fig, 'What each My AI setting on Snapchat changes',
          "From Snapchat Support pages, as of December 22, 2026. Blue: a setting you can change. Gray: no setting")
rows = [
    ('Unpin', 'Hold My AI > Chat and Notification Settings', 'My AI stops sitting at the top of Chat', 'The chat and everything in it stay', True),
    ('Clear from Chat Feed', 'Hold My AI > Chat and Notification Settings', 'Removes the conversation thread from Chat', 'Your data stays; a new message brings it back', True),
    ('Mute', 'Hold My AI > Notification Settings', 'Silences chats and calls for a time you pick', 'My AI stays in Chat and still works', True),
    ('Clear My AI Data', 'Settings > Privacy Controls (iPhone)', 'Deletes your 1:1 chat with My AI', 'Not group chats or Team Snapchat; up to 30 days', True),
    ('Location off', "Your phone's settings for Snapchat", "My AI can't use where you are", 'Ghost Mode alone does not do this', True),
    ('Disable My AI', 'Family Center, parent account', 'My AI stops replying to a teen', 'Teen accounts only', True),
    ('Ads in My AI', 'No setting', 'Sponsored links can appear in replies', 'Snapchat: "no way to opt out"', False),
]
t(ax, 0.05, 0.79, 'Setting', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.235, 0.79, 'Where', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.565, 0.79, 'What it does', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
y = 0.735
for name, where, does, limit, on in rows:
    h = 0.08
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if on else cs.MUTED)
    t(ax, 0.06, y, name, fontsize=13.2, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.235, y, where, fontsize=11.6, color=cs.FOREGROUND)
    t(ax, 0.565, y + 0.016, does, fontsize=12, fontweight='semibold', color=cs.ACCENT if on else cs.FOREGROUND)
    t(ax, 0.565, y - 0.018, limit, fontsize=11, color=cs.MUTED)
    y -= 0.092
cs.footer(fig, "Sources: Snapchat Support 'How do I unpin or remove My AI?', 'How do I mute notifications from My AI?', 'Does Snap save content",
          "shared with My AI?', 'How can I manage how my location data is shared with My AI?', 'How do I limit my teen's access to My AI?', 'What can My AI do?'")
cs.save(fig, OUT / 'my-ai-settings-map.webp')

# 2) My AI가 읽는 채팅
fig, ax = canvas()
cs.header(fig, 'Which of your Snapchat chats My AI can read',
          "Snapchat Support pages, as of December 22, 2026. Clear My AI Data does not reach group chats with My AI in them")
cols = [
    ('Your chat with My AI', 'Everything you send it', ['Messages, Snaps, Voice', 'Notes, Camera Roll photos', 'Kept until you delete them'], True),
    ('@myai in a friend chat', 'Only @myai messages', ['The messages that mention', 'it, plus its replies', 'Kept until you delete them'], True),
    ('A group with My AI in it', 'Every message in the group', ['Once you accept the pop-up;', 'it replies without @myai', 'Clear My AI Data skips them'], True),
    ('Chats and Snaps to friends', 'Nothing', ["Snapchat: My AI can't see", 'Snaps you send to friends', '-'], False),
]
x = 0.03
w = 0.225
for head, reads, lines, on in cols:
    box(ax, x, 0.25, w, 0.51, cs.SURFACE, edge=cs.ACCENT if on else cs.BORDER, lw=1.8 if on else 1.2)
    t(ax, x + 0.015, 0.715, head, fontsize=12.6, fontweight='bold', color=cs.FOREGROUND)
    t(ax, x + 0.015, 0.64, 'My AI reads', fontsize=11, color=cs.MUTED)
    t(ax, x + 0.015, 0.595, reads, fontsize=12.2, fontweight='bold', color=cs.ACCENT if on else cs.MUTED)
    ax.add_artist(plt.Line2D([x + 0.015, x + w - 0.015], [0.54, 0.54], color=cs.BORDER, lw=1, transform=ax.transAxes))
    for j, line in enumerate(lines):
        if line == '-':
            continue
        t(ax, x + 0.015, 0.48 - j * 0.07, line, fontsize=11.2,
          color=cs.FOREGROUND if j < 2 else cs.MUTED, fontweight='semibold' if j == 2 else 'normal')
    x += w + 0.013
cs.footer(fig, "Sources: Snapchat Support 'What happens if I mention My AI in a Chat?', 'How does My AI work in group chats?',",
          "'Does Snap save content shared with My AI?', 'What can My AI do?'")
cs.save(fig, OUT / 'my-ai-which-chats-it-reads.webp')

# 3) 데이터 경로
fig, ax = canvas()
cs.header(fig, 'What happens to what you send My AI',
          "Snap's Privacy by Product page and Snapchat Support, as of December 22, 2026")
steps = [
    ('You send it', ['Chats, Snaps, Voice Notes,', 'photos, and your location', 'if Snapchat has it']),
    ('Snap keeps it', ['"Retained until you', 'delete it," unlike chats', 'with friends']),
    ('My AI replies', ['Uses content from the', 'previous 24 hours', 'to answer you']),
    ('Snap also uses it', ['To improve products and', 'personalize your', 'experience, including ads']),
]
x = 0.03
w = 0.205
for i, (head, lines) in enumerate(steps):
    box(ax, x, 0.47, w, 0.28, cs.SURFACE, edge=cs.ACCENT if i in (1, 3) else cs.BORDER, lw=1.8 if i in (1, 3) else 1.2)
    t(ax, x + 0.015, 0.705, head, fontsize=14, fontweight='bold', color=cs.ACCENT if i in (1, 3) else cs.FOREGROUND)
    for j, line in enumerate(lines):
        t(ax, x + 0.015, 0.635 - j * 0.052, line, fontsize=11.8, color=cs.FOREGROUND)
    if i < len(steps) - 1:
        arrow(ax, x + w + 0.004, 0.61, x + w + 0.036, 0.61, cs.MUTED)
    x += w + 0.04
box(ax, 0.03, 0.17, 0.455, 0.23, cs.SURFACE, edge=cs.ACCENT, lw=1.8)
t(ax, 0.045, 0.355, 'When you delete it', fontsize=14, fontweight='bold', color=cs.ACCENT)
t(ax, 0.045, 0.297, 'One message: hold it and tap Delete, within 24 hours', fontsize=11.8, color=cs.FOREGROUND)
t(ax, 0.045, 0.252, 'Everything: Clear My AI Data in Settings', fontsize=11.8, color=cs.FOREGROUND)
t(ax, 0.045, 0.207, 'Snapchat says it can take up to 30 days to leave its servers', fontsize=11.8, color=cs.MUTED)
box(ax, 0.515, 0.17, 0.455, 0.23, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.53, 0.355, 'Not covered by Clear My AI Data', fontsize=14, fontweight='bold', color=cs.FOREGROUND)
t(ax, 0.53, 0.297, 'Messages in group chats that include My AI', fontsize=11.8, color=cs.FOREGROUND)
t(ax, 0.53, 0.252, 'Team Snapchat AI replies: Clear Conversations', fontsize=11.8, color=cs.FOREGROUND)
t(ax, 0.53, 0.207, 'Perplexity chats: Clear My Perplexity Data', fontsize=11.8, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Snap 'Privacy by Product' (My AI section); Snapchat Support 'Does Snap save content shared with My AI?',",
          "'How do I delete my data with My AI?', 'Staying Safe with My AI', 'What is Perplexity on Snapchat and how do I use it?'")
cs.save(fig, OUT / 'my-ai-data-path.webp')

# 4) 캡처 → WebP (2배, Snapchat 로고가 있는 머리글·검색창 없음). 강조 상자는 capture.cjs가 accent로 그림
for src, name in [
    ('unpin-or-remove-my-ai.png', 'my-ai-unpin-or-remove-help.webp'),
    ('snap-saves-my-ai-content.png', 'my-ai-content-retained-help.webp'),
    ('family-center-disable-my-ai.png', 'my-ai-family-center-help.webp'),
]:
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)

im = Image.open(HERE / 'screens/privacy-by-product-my-ai.png').convert('RGB')
im = im.crop((760, 40, 2240, im.height))  # 왼쪽 목차 선·잘린 'My AI' 제목을 빼고 본문 단만
im.save(OUT / 'my-ai-privacy-by-product.webp', 'WEBP', quality=88)
print(OUT / 'my-ai-privacy-by-product.webp', im.size)
