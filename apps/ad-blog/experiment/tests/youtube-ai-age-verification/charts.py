"""youtube-ai-age-verification 본문 그래픽 3장 + 도움말 캡처 2장 변환

실행: python3 -I charts.py <출력 폴더>
- youtube-age-estimation-flow.webp: 신호(문서별) → 추정 모델 → 18세 미만이면 보호·알림 → 성인은 Google 계정에서 인증
  (YouTube 블로그 2025-07-29, Google 블로그 2025-07-30·캐나다 2026-09-14, 도움말 16422785·11061638·10071085)
- youtube-under-18-changes.webp: 18세 미만 판정 때 바뀌는 것 — YouTube 시청 8·채널 3·Google 전체 4
  (16422785, 11061638, Google 블로그 2025-07-30)
- google-age-verification-what-is-kept.webp: 신분증·카드·디지털 ID·셀카 — 내는 것·Google이 남긴다고 적은 것·기다림
  (10071085, 16422785·9891124, 두 블로그)
- youtube-age-estimation-help-intro.webp / google-id-age-verification-help.webp: screens/*.png(capture.cjs, 2배)를 WebP로.
  16422785 캡처는 가운데 삽입 영상 썸네일(YouTube 로고)을 잘라 냄. 강조 상자만 accent
근거는 factcheck.md 표
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402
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


def arrow(ax, x1, y1, x2, y2, color=None):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), transform=ax.transAxes, arrowstyle='-|>',
                                 mutation_scale=18, lw=2, color=color or cs.MUTED))


# 1) 추정 → 보호 → 인증 흐름
fig, ax = canvas()
cs.header(fig, 'How YouTube\u2019s AI age check works',
          'What Google\u2019s own pages say the model reads, and what happens after it decides')
# 왼쪽: 신호 (문서별)
box(ax, 0.03, 0.17, 0.33, 0.645, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.045, 0.775, 'Signals Google names', fontsize=13.5, fontweight='bold', color=cs.FOREGROUND)
signals = [
    ('YouTube blog, July 2025', ['Types of videos you search for', 'Categories of videos you watch', 'How long you\u2019ve had the account']),
    ('Google Account Help', ['How long you\u2019ve had the account', 'Your account activity', 'Whether a payment method is saved']),
]
y = 0.715
for src, items in signals:
    t(ax, 0.045, y, src, fontsize=11, fontweight='semibold', color=cs.MUTED)
    y -= 0.045
    for it in items:
        t(ax, 0.055, y, '\u2022 ' + it, fontsize=11.6, color=cs.FOREGROUND)
        y -= 0.042
    y -= 0.03
t(ax, 0.045, 0.215, 'Google: no new data is collected', fontsize=10.8, color=cs.MUTED, style='italic')
# 가운데: 모델
arrow(ax, 0.365, 0.5, 0.41, 0.5)
box(ax, 0.415, 0.40, 0.19, 0.20, cs.ACCENT)
t(ax, 0.51, 0.535, 'Age estimation', fontsize=13.5, fontweight='bold', color=cs.BACKGROUND, ha='center')
t(ax, 0.51, 0.495, 'model', fontsize=13.5, fontweight='bold', color=cs.BACKGROUND, ha='center')
t(ax, 0.51, 0.44, 'over or under 18?', fontsize=11.2, color=cs.BACKGROUND, ha='center')
t(ax, 0.51, 0.35, 'Ignores the birthday', fontsize=10.8, color=cs.MUTED, ha='center')
t(ax, 0.51, 0.318, 'in your account', fontsize=10.8, color=cs.MUTED, ha='center')
# 오른쪽 위: 18 이상
arrow(ax, 0.61, 0.56, 0.655, 0.70)
box(ax, 0.66, 0.655, 0.31, 0.16, cs.SURFACE, edge=cs.BORDER, lw=1.2)
t(ax, 0.675, 0.775, 'Likely 18 or older', fontsize=12.8, fontweight='bold', color=cs.FOREGROUND)
t(ax, 0.675, 0.735, 'Nothing changes, and age-restricted', fontsize=11.2, color=cs.FOREGROUND)
t(ax, 0.675, 0.700, 'videos stay available', fontsize=11.2, color=cs.FOREGROUND)
# 오른쪽 아래: 18 미만
arrow(ax, 0.61, 0.44, 0.655, 0.40)
box(ax, 0.66, 0.17, 0.31, 0.455, cs.SURFACE, edge=cs.ACCENT, lw=2.2)
t(ax, 0.675, 0.585, 'Likely under 18', fontsize=12.8, fontweight='bold', color=cs.ACCENT)
for i, line in enumerate(['Teen protections switch on', 'Email and notices in Google apps']):
    t(ax, 0.675, 0.545 - i * 0.038, '\u2022 ' + line, fontsize=11.2, color=cs.FOREGROUND)
ax.plot([0.675, 0.955], [0.455, 0.455], transform=ax.transAxes, color=cs.BORDER, lw=1)
t(ax, 0.675, 0.42, 'An adult can verify in Google Account:', fontsize=11.2, fontweight='semibold', color=cs.FOREGROUND)
for i, (m, note) in enumerate([('Government ID', ''), ('Credit card', ''), ('Digital ID', 'Android, some regions'),
                                ('Selfie', 'named by YouTube; no steps')]):
    yy = 0.378 - i * 0.048
    t(ax, 0.685, yy, '\u2022 ' + m, fontsize=11.2, color=cs.FOREGROUND)
    if note:
        t(ax, 0.79, yy, note, fontsize=9.6, color=cs.MUTED)
cs.footer(fig, 'Sources: YouTube Official Blog, July 29, 2025; Google blog posts of July 30, 2025 (US) and September 14, 2026 (Canada);',
          'Google Account Help and YouTube Help pages opened December 23, 2026')
cs.save(fig, OUT / 'youtube-age-estimation-flow.webp')

# 2) 18세 미만 판정 때 바뀌는 것
fig, ax = canvas()
cs.header(fig, 'What changes when Google\u2019s model says you\u2019re under 18',
          'Applied automatically, whatever birthday your account shows, until an adult verifies their age')
panels = [
    (0.03, 'Watching YouTube', True, [
        'Age-restricted videos are blocked',
        'Break and bedtime reminders turn on',
        'Recommendations limit repeat views',
        'Search hides age-restricted results',
        'Privacy reminders when you comment',
        'Only non-personalized ads, no',
        '   gambling or alcohol ads',
        'Asked to choose an Autoplay setting',
        'No adding podcasts by RSS feed',
    ]),
    (0.355, 'Your YouTube channel', False, [
        'New uploads are set to private',
        '   (you can change each one)',
        'No earnings from gifts on',
        '   vertical livestreams',
        'Privacy reminders when you upload',
        '   or comment',
    ]),
    (0.68, 'Across Google', False, [
        'SafeSearch filter turns on',
        'No ad personalization on Search',
        '   or YouTube',
        'Timeline in Google Maps is off',
        'Adults-only apps blocked',
        '   on Google Play',
    ]),
]
for x, title, accent, rows in panels:
    w = 0.295
    box(ax, x, 0.17, w, 0.645, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    t(ax, x + 0.015, 0.77, title, fontsize=13.5, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    y = 0.71
    for line in rows:
        cont = line.startswith('   ')
        t(ax, x + (0.027 if cont else 0.015), y, line.strip() if cont else '\u2022 ' + line, fontsize=11.4, color=cs.FOREGROUND)
        y -= 0.058
t(ax, 0.68 + 0.015, 0.215, 'From Google\u2019s July 2025 post and', fontsize=10, color=cs.MUTED)
t(ax, 0.68 + 0.015, 0.19, 'Google Account Help', fontsize=10, color=cs.MUTED)
cs.footer(fig, "Sources: YouTube Help 'Understanding age estimation on YouTube', Google Account Help 'How Google helps provide",
          "an age-appropriate experience', Google blog, July 30, 2025. Opened December 23, 2026")
cs.save(fig, OUT / 'youtube-under-18-changes.webp')

# 3) 인증 방법별: 내는 것·남는 것·기다림
fig, ax = canvas()
cs.header(fig, 'What each age check hands to Google, and what Google says it keeps',
          'Not every method is offered for every account, device or country')
rows_label = ['What you give', 'What Google says it keeps', 'Waiting and limits']
cols = [
    (0.03, 'Government ID', True, [
        ['A photo of a driver\u2019s license,', 'passport or national ID'],
        ['ID deleted once your birth date', 'is verified; birth date saved to', 'your payments profile'],
        ['Manual review up to 4 days;', 'other methods paused meanwhile'],
    ]),
    (0.268, 'Credit card', False, [
        ['Card details for a', 'pending authorization'],
        ['Kept \u201cas necessary to meet', 'legal and regulatory', 'requirements\u201d'],
        ['Not a charge; the hold can', 'show for 1 to 14 business days'],
    ]),
    (0.506, 'Digital ID', False, [
        ['An ID saved in a digital', 'wallet on your phone'],
        ['Not described in', 'Google Account Help'],
        ['Android only, and not', 'in every region'],
    ]),
    (0.744, 'Selfie', False, [
        ['A photo of your face'],
        ['Not described in', 'Google Account Help'],
        ['Named by YouTube Help and', 'Google\u2019s blog; no steps in', 'Google\u2019s verification page'],
    ]),
]
for x, title, accent, cells in cols:
    w = 0.226
    box(ax, x, 0.17, w, 0.645, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    t(ax, x + 0.013, 0.775, title, fontsize=13.5, fontweight='bold', color=cs.ACCENT if accent else cs.FOREGROUND)
    y = 0.715
    for label, lines in zip(rows_label, cells):
        t(ax, x + 0.013, y, label, fontsize=10.3, fontweight='semibold', color=cs.MUTED)
        y -= 0.04
        for ln in lines:
            t(ax, x + 0.013, y, ln, fontsize=11, color=cs.FOREGROUND)
            y -= 0.036
        y -= 0.035
cs.footer(fig, "Sources: Google Account Help 'Access age-restricted content & features'; YouTube Help 'Understanding age estimation",
          "on YouTube'; Google blog posts of July 30, 2025 and September 14, 2026. Opened December 23, 2026")
cs.save(fig, OUT / 'google-age-verification-what-is-kept.webp')


# 4) 캡처 → WebP. 강조 상자만 accent
def accent_rect(im, box_xyxy, width=5):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box_xyxy, radius=12, outline=cs.ACCENT, width=width)


# 16422785: 제목(0~135) + 본문 두 문단과 인증 안내(800~끝). 가운데 삽입 영상 썸네일(YouTube 로고)은 뺌
src = Image.open(HERE / 'screens/cap-age-estimation-intro.png').convert('RGB')
top = src.crop((0, 0, src.width, 135))
body = src.crop((0, 800, src.width, src.height))
gap = 20
im = Image.new('RGB', (src.width, top.height + gap + body.height), '#FFFFFF')
im.paste(top, (0, 0))
im.paste(body, (0, top.height + gap))
off = top.height + gap - 800
accent_rect(im, (36, 960 + off - 8, src.width - 36, 1050 + off + 4))  # regardless of the birthdate 문장
accent_rect(im, (36, 1180 + off - 4, src.width - 36, 1310 + off + 4))  # 국가 목록
accent_rect(im, (40, 1350 + off, src.width - 40, 1505 + off))  # ID·카드·셀카 안내
im.save(OUT / 'youtube-age-estimation-help-intro.webp', 'WEBP', quality=88)

# 10071085 'How ID age verification works' 절
src = Image.open(HERE / 'screens/cap-id-how-it-works.png').convert('RGB')
im = src.crop((0, 50, src.width, 1150))
accent_rect(im, (70, 340 - 50 - 2, im.width - 30, 520 - 50))  # 삭제·결제 프로필
accent_rect(im, (70, 725 - 50, im.width - 30, 815 - 50))  # 검증 서비스 개선·사기 방지
im.save(OUT / 'google-id-age-verification-help.webp', 'WEBP', quality=88)
