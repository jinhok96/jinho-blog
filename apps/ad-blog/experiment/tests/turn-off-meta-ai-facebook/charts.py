"""turn-off-meta-ai-facebook 본문 그래픽 2장 + 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- facebook-meta-ai-switch-map.webp: Facebook의 Meta AI 기능을 스위치 있음 / 없음으로 나눈 지도 (도움말 24개, 2026-12-18 UTC 사본)
- camera-roll-suggestions-vs-cloud-processing.webp: 카메라 롤 제안(메타데이터) vs 클라우드 처리(업로드)
  (도움말 1020723939310416 + 뉴스룸 2025-10-17 + TechCrunch 2025-10-17)
- camera-roll-settings-help-steps.webp / ai-generated-titles-setting-help.webp / group-comment-summaries-help.webp:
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


# 1) 스위치 있음 / 없음 지도
fig, ax = canvas()
cs.header(fig, 'Where Meta AI shows up on Facebook, and which places have a switch',
          "Sorted from Meta's own Facebook Help Center articles, as of December 18, 2026")
has_switch = [
    ('Camera roll suggestions', 'Settings > Camera roll sharing suggestions'),
    ('Camera roll cloud processing', 'Same page, second switch (opt-in)'),
    ('AI titles on your public posts', 'Pages and profiles in professional mode'),
    ('Comment summaries on a Page', 'Page settings > Posts'),
    ('Comment summary on your own post', 'Remove it, one post at a time'),
    ('Meta AI dubbing on reels', 'Audio and language > Original audio'),
    ('AI images of you', 'Meta AI chat > AI info > Create image of me'),
    ("Your group's AI", 'Group admins: Manage > Disable'),
]
no_switch = [
    ('Ask Meta AI in search', 'Tap Search Facebook instead'),
    ('Ask Meta AI under posts', 'Only runs if you tap it'),
    ('Meta AI chat in Messenger', 'Reset it with /reset-ai, then delete'),
    ('AI titles on group posts', 'Public and private groups'),
    ('Comment summaries on group posts', 'Can show up in search engines'),
    ('AI titles and summaries on videos', 'Shown to some logged-out viewers'),
    ('AI chats shaping your feed and ads', 'Since December 16, 2025'),
    ('Training on posts and photos', 'Listed on Meta\u2019s generative AI page'),
]
for x, title, items, accent in [(0.03, 'Has a switch or a remove option', has_switch, True),
                                 (0.51, 'No switch in Meta\u2019s help pages', no_switch, False)]:
    w = 0.46
    color = cs.ACCENT if accent else cs.MUTED
    box(ax, x, 0.765, w, 0.06, color)
    t(ax, x + 0.015, 0.795, title, fontsize=14, fontweight='bold', color=cs.BACKGROUND)
    y = 0.712
    for name, how in items:
        box(ax, x, y - 0.034, w, 0.068, cs.SURFACE)
        t(ax, x + 0.015, y + 0.013, name, fontsize=12.2, fontweight='bold', color=cs.FOREGROUND)
        t(ax, x + 0.015, y - 0.017, how, fontsize=10.8, color=cs.MUTED)
        y -= 0.077
cs.footer(fig, 'Sources: Facebook Help Center (24 articles), Meta Privacy Center, Meta Newsroom October 1 and 17, 2025.',
          'Some settings are rolling out and may not appear on every account')
cs.save(fig, OUT / 'facebook-meta-ai-switch-map.webp')

# 2) 카메라 롤 제안 vs 클라우드 처리
fig, ax = canvas()
cs.header(fig, 'Two camera roll features on one Facebook settings page',
          'Suggestions read details stored with your photos; cloud processing uploads the photos themselves')
panels = [
    (0.03, 'Camera roll suggestions', False, [
        ('Reads', 'Photo details stored on your phone: when it was', 'taken, favorites, and type such as panorama'),
        ('Makes', 'Sharing suggestions while you browse', 'Facebook'),
        ('Switch', "Get camera roll suggestions when you're", 'browsing Facebook'),
        ('Covers', 'Every device where you use Facebook', ''),
    ]),
    (0.51, 'Camera roll cloud processing', True, [
        ('Sends', "Photos and videos to Meta's cloud", "on an ongoing basis (TechCrunch's report)"),
        ('Makes', 'AI collages, edits and other ready-to-share', 'ideas in Stories, Feed and Memories'),
        ('AI training', 'Not used to improve AI at Meta unless you', 'edit the media with its AI tools or share it'),
        ('Where', 'Opt-in, rolled out in the US and Canada', 'in October 2025'),
    ]),
]
for x, title, accent, rows in panels:
    w = 0.46
    box(ax, x, 0.17, w, 0.645, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    t(ax, x + 0.02, 0.765, title, fontsize=15, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    y = 0.68
    for label, l1, l2 in rows:
        t(ax, x + 0.02, y + 0.018, label, fontsize=11.5, fontweight='semibold', color=cs.MUTED)
        t(ax, x + 0.125, y + 0.018, l1, fontsize=12.2, color=cs.FOREGROUND)
        if l2:
            t(ax, x + 0.125, y - 0.025, l2, fontsize=12.2, color=cs.FOREGROUND)
        y -= 0.13
cs.footer(fig, "Sources: Facebook Help Center 'Enable or disable camera roll suggestions when browsing Facebook' (iPhone and Android, December 18, 2026);",
          'Meta Newsroom, October 17, 2025; TechCrunch, October 17, 2025. Your phone can also limit Facebook to selected photos')
cs.save(fig, OUT / 'camera-roll-suggestions-vs-cloud-processing.webp')


# 3) 캡처 → WebP (2배 캡처, 머리글 Facebook 로고 없음). 강조 상자만 accent
def accent_rect(im, box_xyxy, width=5):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box_xyxy, radius=12, outline=cs.ACCENT, width=width)


im = Image.open(HERE / 'screens/camera-roll-settings.png').convert('RGB')
accent_rect(im, (6, 328, im.width - 6, 540))
im.save(OUT / 'camera-roll-settings-help-steps.webp', 'WEBP', quality=88)

im = Image.open(HERE / 'screens/ai-generated-titles-setting.png').convert('RGB')
accent_rect(im, (6, 1136, im.width - 6, 1236))
im.save(OUT / 'ai-generated-titles-setting-help.webp', 'WEBP', quality=88)

im = Image.open(HERE / 'screens/group-comment-summaries.png').convert('RGB')
im = im.crop((0, 0, im.width, im.height - 18))  # 아래 'Note:' 줄 윗부분이 잘려 보이지 않게
accent_rect(im, (6, 662, im.width - 6, 760))
im.save(OUT / 'group-comment-summaries-help.webp', 'WEBP', quality=88)
print('done', sorted(p.name for p in OUT.iterdir()))
