"""turn-off-auto-dubbing-youtube 본문 그래픽 3장 + 도움말 캡처 2장 변환

실행: python3 -I charts.py <출력 폴더>
- youtube-audio-track-order.webp: YouTube가 시청자에게 어떤 오디오 트랙을 틀지 정하는 순서
  (도움말 13339776·13338784, 블로그 2024-12-10·2026-02-04·2026-05-15, 2026-12-20 UTC 사본)
- youtube-auto-dubbing-language-pairs.webp: 자동 더빙 도움말(15569972) 언어 표를 count_languages.py로 센 결과
- youtube-auto-dubbing-timeline.webp: 블로그 3편 + 도움말 표 기준 변화
- youtube-preferred-languages-android-help.webp / youtube-auto-dubbing-ineligible-help.webp:
  screens/*.png(capture.cjs, 2배)를 잘라 WebP로. 주석 상자만 accent
근거는 factcheck.md 표
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch  # noqa: E402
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


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


def arrow(ax, x0, y0, x1, y1, color=None):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), xycoords='axes fraction',
                arrowprops=dict(arrowstyle='-|>', color=color or cs.MUTED, lw=1.8, mutation_scale=16))


# 1) 어떤 오디오 트랙이 재생되나 (순서)
fig, ax = canvas()
cs.header(fig, 'How YouTube picks the audio track you hear',
          "From YouTube's help pages and official blog, as of December 20, 2026. There is no viewer switch that turns dubbing off")
steps = [
    ('1', "Is the video's original audio in one of your Preferred languages?",
     'Yes: you hear the original voice, and YouTube says it "will not be translated."', True),
    ('2', 'No preferred languages set yet?',
     'YouTube bases the default language on your watch history instead.', False),
    ('3', 'Does the video have a track in your language?',
     'Yes: an auto dub, or a dub the creator uploaded, plays by default in that language.', False),
    ('4', 'Picked a track yourself in Settings > Audio track?',
     'That video switches, and YouTube said in 2024 it remembers your choice for future videos.', False),
]
y = 0.74
for num, q, a, accent in steps:
    h = 0.125
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if accent else cs.BORDER, lw=2.2 if accent else 1.2)
    dot(ax, 0.065, y, 22, cs.ACCENT if accent else cs.MUTED)
    t(ax, 0.065, y, num, fontsize=15, fontweight='bold', color=cs.BACKGROUND, ha='center')
    t(ax, 0.11, y + 0.024, q, fontsize=14, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.11, y - 0.026, a, fontsize=12.2, color=cs.ACCENT if accent else cs.MUTED)
    if num != '4':
        arrow(ax, 0.065, y - h / 2 - 0.002, 0.065, y - h / 2 - 0.028)
    y -= 0.155
cs.footer(fig, "Sources: YouTube Help 'Watch videos in your preferred language' and 'Add Multi-language features to your videos';",
          'YouTube Official Blog posts of December 10, 2024, February 4, 2026 and May 15, 2026')
cs.save(fig, OUT / 'youtube-audio-track-order.webp')

# 2) 언어 쌍 (count_languages.py와 같은 파싱)
import importlib.util  # noqa: E402
import io  # noqa: E402
import contextlib  # noqa: E402

spec = importlib.util.spec_from_file_location('cl', HERE / 'count_languages.py')
cl = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(HERE / 'source-yt-15569972-auto-dubbing.txt')]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(cl)
into_en = cl.into_en
into_en_expr = set(cl.into_en_expr)
from_en = [x.rstrip('*') for x in cl.from_en]
from_en_expr = {x.rstrip('*') for x in cl.from_en if x.endswith('*')}

fig, ax = canvas()
cs.header(fig, 'Which languages YouTube auto dubs into English, and from English',
          "YouTube Help's language table, December 20, 2026. Blue bold: expressive speech can be used for that dub")


def lang_grid(x, y0, title, sub, langs, bold, cols, colw):
    t(ax, x, y0, title, fontsize=15, fontweight='bold', color=cs.FOREGROUND)
    t(ax, x, y0 - 0.045, sub, fontsize=11.5, color=cs.MUTED)
    rows = (len(langs) + cols - 1) // cols
    for i, name in enumerate(langs):
        c, r = divmod(i, rows)
        is_b = name in bold
        t(ax, x + c * colw, y0 - 0.105 - r * 0.046, name, fontsize=12,
          fontweight='bold' if is_b else 'normal', color=cs.ACCENT if is_b else cs.FOREGROUND)


box(ax, 0.03, 0.12, 0.555, 0.67, cs.SURFACE, edge=cs.BORDER, lw=1.2)
lang_grid(0.05, 0.745, f'{len(into_en)} original languages can be dubbed into English',
          f'{len(into_en_expr)} of them with expressive speech in the English dub', into_en, into_en_expr, 3, 0.175)
box(ax, 0.605, 0.12, 0.365, 0.67, cs.SURFACE, edge=cs.BORDER, lw=1.2)
lang_grid(0.625, 0.745, f'English videos: {len(from_en)} dub languages',
          f'{len(from_en_expr)} with expressive speech', from_en, from_en_expr, 2, 0.165)
cs.footer(fig, "Source: YouTube Help 'Use automatic dubbing', Supported languages table (Chinese and Chinese (Traditional) are separate rows).",
          'Other pairs: Hindi to Bengali, Korean to Indonesian, Portuguese to Spanish, Spanish to Arabic and Portuguese')
cs.save(fig, OUT / 'youtube-auto-dubbing-language-pairs.webp')

# 3) 타임라인
fig, ax = canvas()
cs.header(fig, 'How YouTube auto dubbing has changed since 2024',
          "Dates from YouTube's official blog; the last column is YouTube's help page as we read it")
events = [
    ('Dec 10, 2024', 'Launch', ['Partner Program channels', 'focused on knowledge', 'English into 8 languages,', 'and those 8 into English', '"auto-dubbed" label']),
    ('Feb 4, 2026', 'Everyone', ['Available to everyone', '27 languages', 'Expressive Speech in 8', 'New Preferred Language', 'setting; lip sync pilot']),
    ('May 15, 2026', 'Millions of channels', ['Over 6 million daily viewers', 'watching 10+ minutes of', 'auto dubs (December 2025)', 'Viewers pick original-audio', 'languages in settings']),
    ('Dec 20, 2026', "Help page today", [f'{len(into_en)} languages into English', f'English into {len(from_en)} languages', 'Lip sync and on-screen text', 'still experimental', '']),
]
ax.add_artist(plt.Line2D([0.08, 0.92], [0.70, 0.70], color=cs.BORDER, lw=3, transform=ax.transAxes))
xs = [0.03, 0.27, 0.51, 0.75]
for i, (x, (date, label, lines)) in enumerate(zip(xs, events)):
    last = i == len(events) - 1
    dot(ax, x + 0.11, 0.70, 11, cs.ACCENT if last else cs.MUTED)
    t(ax, x + 0.11, 0.765, date, fontsize=14, fontweight='bold', color=cs.ACCENT if last else cs.FOREGROUND, ha='center')
    box(ax, x, 0.15, 0.22, 0.49, cs.SURFACE, edge=cs.ACCENT if last else cs.BORDER, lw=2.0 if last else 1.2)
    t(ax, x + 0.015, 0.595, label, fontsize=13.5, fontweight='bold', color=cs.ACCENT if last else cs.FOREGROUND)
    for j, line in enumerate(lines):
        t(ax, x + 0.015, 0.53 - j * 0.07, line, fontsize=11.6, color=cs.FOREGROUND)
cs.footer(fig, 'Sources: YouTube Official Blog posts of December 10, 2024, February 4, 2026 and May 15, 2026;',
          "YouTube Help 'Use automatic dubbing', opened December 20, 2026")
cs.save(fig, OUT / 'youtube-auto-dubbing-timeline.webp')


# 4) 캡처 → WebP (2배 캡처, YouTube 로고 없음). 강조 상자만 accent
def accent_rect(im, box_xyxy, width=5):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box_xyxy, radius=12, outline=cs.ACCENT, width=width)


im = Image.open(HERE / 'screens/cap-preferred-language-android.png').convert('RGB')
im = im.crop((0, 0, im.width, 1390))
accent_rect(im, (32, 122, im.width - 30, 270))  # 기본 언어의 원래 오디오는 번역 안 함
accent_rect(im, (32, 545, 520, 660))  # 3. Languages, 4. Preferred languages
im.save(OUT / 'youtube-preferred-languages-android-help.webp', 'WEBP', quality=88)

im = Image.open(HERE / 'screens/cap-ineligible.png').convert('RGB')
im = im.crop((0, 36, im.width, 612))
im.save(OUT / 'youtube-auto-dubbing-ineligible-help.webp', 'WEBP', quality=88)
