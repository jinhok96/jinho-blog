"""turn-off-ai-in-youtube 본문 그래픽 2장 + 도움말 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- youtube-ai-switch-map.webp: YouTube 시청자 쪽 AI 기능을 설정 있음 / 끄는 스위치 없음으로 나눈 지도
  (YouTube·YouTube Music 도움말 16개 + YouTube 블로그 2편, 2026-12-19 UTC 사본)
- youtube-ask-conversation-data.webp: Ask YouTube(시청 중·검색)·Ask Music의 이용 조건·읽는 정보·보관·사람 검토·광고
  (도움말 14110396·16943763·youtubemusic 17090260)
- youtube-preferred-language-help-steps.webp / youtube-summaries-comment-topics-cant-turn-off.webp /
  youtube-super-resolution-help-note.webp: screens/*.png(capture.cjs·capture-faq.cjs, 2배)를 WebP로. 주석 상자만 accent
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


# 1) 설정 있음 / 스위치 없음 지도 (시청자 기준)
fig, ax = canvas()
cs.header(fig, 'YouTube AI features for viewers, and which ones you can change',
          "Sorted from YouTube's and YouTube Music's own help pages, as of December 19, 2026")
has_setting = [
    ('AI dubbing (auto-dubbed audio)', 'Preferred languages, or Settings > Audio track'),
    ('Translated titles and descriptions', 'Preferred languages (YouTube also uses other signals)'),
    ('Super resolution upscaling', 'Settings > Quality > the original resolution'),
    ('Experiments you joined', 'youtube.com/new > Turn off (while you have Premium)'),
    ('History behind recommendations', 'Pause or delete watch and search history'),
]
no_switch = [
    ('AI video summaries', 'YouTube: "you can\u2019t turn off"'),
    ('AI comment topics', 'YouTube: "you can\u2019t turn off"'),
    ('Ask YouTube while you watch', 'Runs only when you click Ask'),
    ('Ask YouTube in search', 'Your chats are listed in My Activity'),
    ('Ask Music in YouTube Music', 'Premium members, mobile app only'),
    ('AI age estimation', 'Verify your age if it guesses wrong'),
    ('AI-generated videos in your feed', 'Not interested, Don\u2019t recommend channel'),
]
for x, title, items, accent in [(0.03, 'You can change a setting', has_setting, True),
                                 (0.51, 'No off switch in YouTube\u2019s help pages', no_switch, False)]:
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
cs.footer(fig, 'Sources: YouTube Help and YouTube Music Help (18 articles), YouTube Official Blog posts of July 29 and October 29, 2025.',
          'Availability varies by country, language and account')
cs.save(fig, OUT / 'youtube-ai-switch-map.webp')

# 2) Ask YouTube 2종 + Ask Music: 무엇을 읽고 무엇이 남나
fig, ax = canvas()
cs.header(fig, 'What happens to what you ask YouTube\u2019s AI',
          'Three chat features, three different rules for what they read and how long your chats are kept')
labels = ['Who gets it', 'What it reads', 'Kept with your account', 'Human review', 'Used for ads']
panels = [
    (0.03, 'Ask YouTube while you watch', True, [
        ('Signed-in users 13+,', 'on select videos'),
        ('The video you\u2019re watching,', 'plus YouTube and the web'),
        ('Deleted automatically', 'after 45 days'),
        ('Reviewed chats kept apart', 'from your account, up to 3 years'),
        ('No', ''),
    ]),
    (0.355, 'Ask YouTube in search', False, [
        ('English display language, 16', 'countries and regions incl. the US'),
        ('YouTube videos and', 'real-time web information'),
        ('Saved in My Activity, where', 'you can review and delete it'),
        ('Reviewed chats kept apart', 'from your account, up to 3 years'),
        ('No', ''),
    ]),
    (0.68, 'Ask Music', False, [
        ('Premium and Music Premium,', 'mobile app only'),
        ('Your listening and watch history,', "what's playing, Google Search"),
        ('Follows your YouTube', 'search history setting'),
        ('Reviewed chats may be kept', 'apart for up to 3 years'),
        ('No ads in Ask Music', ''),
    ]),
]
for x, title, accent, rows in panels:
    w = 0.295
    box(ax, x, 0.17, w, 0.645, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    t(ax, x + 0.015, 0.77, title, fontsize=13.5, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    y = 0.69
    for label, (l1, l2) in zip(labels, rows):
        t(ax, x + 0.015, y + 0.022, label, fontsize=10.5, fontweight='semibold', color=cs.MUTED)
        t(ax, x + 0.015, y - 0.012, l1, fontsize=11.6, color=cs.FOREGROUND)
        if l2:
            t(ax, x + 0.015, y - 0.045, l2, fontsize=11.6, color=cs.FOREGROUND)
        y -= 0.112
cs.footer(fig, "Sources: YouTube Help 'Use Ask YouTube while you watch' and 'Ask YouTube' search, YouTube Music Help 'Ask Music',",
          'opened December 19, 2026. Reviewers see chats only after they are disconnected from your Google Account')
cs.save(fig, OUT / 'youtube-ask-conversation-data.webp')


# 3) 캡처 → WebP (2배 캡처, YouTube 로고 없음). 강조 상자만 accent
def accent_rect(im, box_xyxy, width=5):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box_xyxy, radius=12, outline=cs.ACCENT, width=width)


im = Image.open(HERE / 'screens/cap-preferred-language.png').convert('RGB')
accent_rect(im, (30, 550, 830, 660))  # 3. Playback & Performance + 4. Language 줄
im.save(OUT / 'youtube-preferred-language-help-steps.webp', 'WEBP', quality=88)

# '끌 수 없음' 답 2개를 세로로 묶음 (요약 캡처는 다음 질문 줄 전까지)
a = Image.open(HERE / 'screens/cap-summaries-no.png').convert('RGB')
a = a.crop((0, 0, a.width, 268))
b = Image.open(HERE / 'screens/cap-comment-topics-no.png').convert('RGB')
b = b.crop((0, 0, b.width, 400))
gap = 36
w = max(a.width, b.width)
im = Image.new('RGB', (w, a.height + gap + b.height), '#FFFFFF')
im.paste(a, (0, 0))
im.paste(b, (0, a.height + gap))
accent_rect(im, (36, 128, w - 8, 250))
accent_rect(im, (36, a.height + gap + 128, w - 8, a.height + gap + 200))
im.save(OUT / 'youtube-summaries-comment-topics-cant-turn-off.webp', 'WEBP', quality=88)

im = Image.open(HERE / 'screens/cap-super-resolution.png').convert('RGB')
accent_rect(im, (40, 476, im.width - 40, 632))
im.save(OUT / 'youtube-super-resolution-help-note.webp', 'WEBP', quality=88)
