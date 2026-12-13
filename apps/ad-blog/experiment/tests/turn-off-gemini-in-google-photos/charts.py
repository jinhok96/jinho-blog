"""turn-off-gemini-in-google-photos 본문 그래픽 2장 + Google 도움말 캡처 변환

실행: python3 -I charts.py <출력 폴더>
- google-photos-gemini-switches.webp: Gemini features in Photos 아래 스위치 5개가 끄는 것과 남기는 것
- google-photos-gemini-covers-vs-separate.webp: Gemini 기능이 필요한 것 vs 따로 설정하거나 끌 수 없는 AI·연결
- help-*.webp(캡처): screens/*.png(capture.cjs 2배)를 잘라 WebP로
근거는 factcheck.md 표 (Google Photos 도움말 15318661·15344015·15235862·6128850·16763021·15706520·
6128838·6153599·16496549, Gemini 도움말 13695044)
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


# 1) 스위치 5개
fig, ax = canvas()
cs.header(fig, 'The five switches under Gemini features in Photos',
          'Photos settings > Preferences > Gemini features in Photos (iPhone: Google Photos settings). Only the first turns Gemini off')
cols = [(0.045, 'Switch'), (0.33, 'Turning it off'), (0.66, "What it doesn't do")]
for x, name in cols:
    t(ax, x, 0.80, name, fontsize=12.3, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Use Gemini in Photos', 'Turns off Ask Photos and the other', 'Editor tools like Magic Eraser,',
     'master switch', 'Gemini-powered features in Photos', 'Face Groups, the Gemini app link', True),
    ('Search with Ask Photos', 'Classic keyword search becomes', 'Other Gemini-powered features,',
     'Ask Photos only', 'your default again', 'such as AI title suggestions', False),
    ('Remember List', 'Delete saved facts one at a time', "Google doesn't say turning Gemini",
     'facts you told Ask Photos', '(birthdays, who is who)', 'off clears this list', False),
    ('Allow us to access your', 'People at Google stop reviewing', 'Feedback you send still includes',
     'queries (Help us improve)', 'your questions (de-identified)', 'that chat and photo details', False),
    ('Your Ask Photos Activity', 'New feedback stops being saved', 'Past activity stays until you delete',
     'feedback history', 'to Photos Activity', 'it at myactivity.google.com', False),
]
for i, (n1, d1, k1, n2, d2, k2, accent) in enumerate(rows):
    y = 0.695 - i * 0.118
    box(ax, 0.03, y - 0.052, 0.94, 0.104, cs.SURFACE)
    color = cs.ACCENT if accent else cs.FOREGROUND
    t(ax, 0.045, y + 0.019, n1, fontsize=13.2, fontweight='bold', color=color)
    t(ax, 0.045, y - 0.021, n2, fontsize=11.6, color=cs.MUTED)
    for x, a, b in [(0.33, d1, d2), (0.66, k1, k2)]:
        t(ax, x, y + 0.019, a, fontsize=12.0, color=cs.FOREGROUND)
        t(ax, x, y - 0.021, b, fontsize=12.0, color=cs.FOREGROUND)
cs.footer(fig, "Sources: Google Photos Help 'Use Ask Photos to search, edit & get assistance' (Android and iPhone tabs),",
          "'Gemini features in Photos privacy hub', 'Search by people, things & places in your photos'. Checked Dec 13, 2026.")
cs.save(fig, OUT / 'google-photos-gemini-switches.webp')


# 2) Gemini 기능이 필요한 것 vs 따로인 것
fig, ax = canvas()
cs.header(fig, 'What the Gemini switch in Google Photos covers, and what it leaves alone',
          "Left: Google's help ties these to Gemini features in Photos. Right: separate settings, or no switch at all")
panels = [
    (0.03, 'Needs Gemini features in Photos', cs.ACCENT, [
        ('Ask Photos', 'search, chat about a photo'),
        ('Edit > Ask', 'describe an edit in words'),
        ('AI-powered title suggestions', 'listed in the privacy hub'),
        ('Personalized Remix templates', 'badged; Remix is in 12 countries'),
        ('Enhanced year-end Recap', 'Gemini only adds to it'),
    ]),
    (0.51, 'Separate from that switch', cs.MUTED, [
        ('Magic Eraser, Auto frame, AI Enhance', "editor tools; no Gemini setting"),
        ('Photo to video, other Remix templates', 'Create tab; daily limits'),
        ('Face Groups and face models', 'Privacy; off deletes them'),
        ('Estimated locations already added', 'off stops new ones only'),
        ('Google Photos linked to Gemini app', 'Gemini: Customize > Connectors'),
    ]),
]
for x0, title, color, items in panels:
    box(ax, x0, 0.135, 0.46, 0.665, cs.SURFACE)
    t(ax, x0 + 0.02, 0.755, title, fontsize=14.5, fontweight='bold', color=color)
    for j, (a, b) in enumerate(items):
        y = 0.665 - j * 0.112
        box(ax, x0 + 0.02, y - 0.046, 0.42, 0.092, cs.BACKGROUND)
        t(ax, x0 + 0.035, y + 0.016, a, fontsize=12.4, fontweight='semibold')
        t(ax, x0 + 0.035, y - 0.020, b, fontsize=11.4, color=cs.MUTED)
cs.footer(fig, "Sources: Google Photos Help 'Use Ask Photos', 'Gemini features in Photos privacy hub', 'Edit your photos', 'Use AI to create",
          "with Google Photos', 'Google Photos Recap', 'Face Groups', 'Estimate missing locations'; Gemini Apps Help 'Connected Apps'. Dec 13, 2026.")
cs.save(fig, OUT / 'google-photos-gemini-covers-vs-separate.webp')


# 3) 캡처 변환 (2배 캡처, 위·아래를 잘라 다른 절을 뺌)
def mask_app_icons(im, block=12, pad=10):
    """도움말 문장 속 Google Photos 앱 아이콘(노랑·빨강·초록 바람개비)을 흰 사각형으로 가림.
    링크·접기 단추의 파랑과 강조 배경의 연한 파랑은 건드리지 않음 (로고를 본문 이미지에 넣지 않는 규칙)"""
    px = im.load()
    w, h = im.size
    hit = set()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            yellow = r > 200 and g > 150 and b < 90
            red = r > 190 and g < 110 and b < 110
            green = g > 140 and r < 110 and b < 130
            if yellow or red or green:
                hit.add((x // block, y // block))
    seen, boxes = set(), []
    for cell in hit:
        if cell in seen:
            continue
        stack, cells = [cell], []
        seen.add(cell)
        while stack:
            cx, cy = stack.pop()
            cells.append((cx, cy))
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (cx + dx, cy + dy)
                    if n in hit and n not in seen:
                        seen.add(n)
                        stack.append(n)
        xs = [c[0] for c in cells]
        ys = [c[1] for c in cells]
        boxes.append((min(xs) * block - pad, min(ys) * block - pad, (max(xs) + 1) * block + pad, (max(ys) + 1) * block + pad))
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    for bx in boxes:
        d.rectangle(bx, fill=(255, 255, 255))
    print('아이콘 가림', len(boxes), boxes)
    return im


def to_webp(src, name, top=0, bottom=None, max_w=1400, mask=False):
    im = Image.open(HERE / 'screens' / src).convert('RGB')
    im = im.crop((0, top, im.size[0], bottom or im.size[1]))
    if mask:
        im = mask_app_icons(im)
    if im.size[0] > max_w:
        im = im.resize((max_w, round(im.size[1] * max_w / im.size[0])), Image.LANCZOS)
    im.save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)


to_webp('help-disable-ask-photos.png', 'help-stop-using-ask-photos.webp', top=52, bottom=1500, mask=True)
to_webp('help-privacy-kept-private.png', 'help-privacy-hub-kept-private.webp', bottom=380)
to_webp('help-what-data-collected.png', 'help-privacy-hub-data-collected.webp', bottom=715)
