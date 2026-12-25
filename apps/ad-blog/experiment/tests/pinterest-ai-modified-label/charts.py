"""pinterest-ai-modified-label 본문 그래픽 2장 + 캡처 3장 변환

실행: python3 -I charts.py <출력 폴더>
- pinterest-ai-modified-label-sources.webp: 파일의 IPTC Digital Source Type 값·Pinterest 분류기·올린 사람 표시가 모두 하나의 'AI modified' 라벨로
- pinterest-ai-modified-app-markers.webp: 휴대폰·앱 AI 편집이 남기는 표시 (Google Photos·Apple·Samsung 문서)
- pinterest-ai-modified-iptc-check.webp: IPTC Get Photo Metadata 결과 (시험 그림 compositeWithTrainedAlgorithmicMedia)
- pinterest-ai-modified-apple-check.webp: Apple 확인 페이지 'No metadata detected' (같은 시험 그림)
- pinterest-ai-modified-appeal-form.webp: 'Appeal a Gen AI label' 양식 첫 절 (로그인 없이)
근거는 factcheck.md 표 (사본 2026-12-25 UTC)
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
    ax.text(x, y, s, transform=ax.transAxes, **kw)


def dot(ax, x, y, r_px, color):
    ax.add_patch(Ellipse((x, y), 2 * r_px / 1200, 2 * r_px / 675, transform=ax.transAxes, facecolor=color, edgecolor='none'))


def arrow(ax, x0, y0, x1, y1, color=None):
    ax.annotate('', xy=(x1, y1), xytext=(x0, y0), xycoords='axes fraction',
                arrowprops=dict(arrowstyle='-|>', color=color or cs.MUTED, lw=1.8, mutation_scale=16))


# 1) 세 가지 근거 → 하나의 라벨
fig, ax = canvas()
cs.header(fig, 'Different signals, one "AI modified" label',
          "IPTC's Digital Source Type terms a file can carry, plus Pinterest's other two signals, as of December 25, 2026")
t(ax, 0.03, 0.79, 'In the file: IPTC Digital Source Type (20 terms)', fontsize=12, fontweight='semibold', color=cs.MUTED)
terms = [
    ('Created using Generative AI', 'trainedAlgorithmicMedia', True),
    ('Edited using Generative AI', 'compositeWithTrainedAlgorithmicMedia', True),
    ('Composite including generative AI elements', 'compositeSynthetic', True),
    ('Composite of elements (may or may not be AI)', 'composite', False),
    ('16 other terms: cameras, film scans, human edits', 'digitalCapture, negativeFilm, humanEdits, screenCapture ...', False),
]
y = 0.72
for name, code, ai in terms:
    box(ax, 0.03, y - 0.045, 0.43, 0.09, cs.SURFACE, edge=cs.ACCENT if ai else cs.BORDER, lw=1.8 if ai else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if ai else cs.MUTED)
    t(ax, 0.062, y + 0.016, name, fontsize=12.6, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.062, y - 0.02, code, fontsize=10.6, color=cs.MUTED)
    if ai:
        arrow(ax, 0.465, y, 0.5, 0.505, cs.ACCENT)
    y -= 0.105
mids = [("Pinterest's classifiers", 'Spot AI images even without', 'obvious markers', 0.73, False),
        ('IPTC metadata', 'Read from the file, following', 'the IPTC standard', 0.47, True),
        ("The uploader's own label", 'The owner says AI made or', 'changed the Pin', 0.21, False)]
for head, a, b, yy, main in mids:
    x0 = 0.505
    box(ax, x0, yy - 0.07, 0.2, 0.14, cs.SURFACE, edge=cs.ACCENT if main else cs.BORDER, lw=1.8 if main else 1.2)
    t(ax, x0 + 0.012, yy + 0.035, head, fontsize=12.6, fontweight='bold', color=cs.FOREGROUND)
    t(ax, x0 + 0.012, yy - 0.005, a, fontsize=10.8, color=cs.MUTED)
    t(ax, x0 + 0.012, yy - 0.038, b, fontsize=10.8, color=cs.MUTED)
    arrow(ax, x0 + 0.205, yy, 0.752, 0.47, cs.ACCENT)
box(ax, 0.755, 0.33, 0.215, 0.28, cs.SURFACE, edge=cs.ACCENT, lw=2.2)
t(ax, 0.77, 0.555, 'AI modified', fontsize=19, fontweight='bold', color=cs.ACCENT)
t(ax, 0.77, 0.497, 'One label for made and', fontsize=11.6, color=cs.FOREGROUND)
t(ax, 0.77, 0.462, 'edited images alike', fontsize=11.6, color=cs.FOREGROUND)
t(ax, 0.77, 0.415, 'Image Pins, close-up,', fontsize=11, color=cs.MUTED)
t(ax, 0.77, 0.383, 'bottom left. Ads differ', fontsize=11, color=cs.MUTED)
t(ax, 0.755, 0.27, "Pinterest doesn't list which", fontsize=10.8, color=cs.MUTED)
t(ax, 0.755, 0.238, 'IPTC terms trigger the label', fontsize=10.8, color=cs.MUTED)
cs.footer(fig, "Sources: IPTC NewsCodes Digital Source Type vocabulary (CC BY 4.0, released October 23, 2024); Pinterest Help 'Gen AI labels'",
          "and 'AI at Pinterest'; Pinterest Newsroom, April 30, 2025. Blue terms are the ones whose IPTC name says generative AI")
cs.save(fig, OUT / 'pinterest-ai-modified-label-sources.webp')

# 2) 앱별 AI 표시
fig, ax = canvas()
cs.header(fig, 'Which phone and app edits leave an AI marker in the file',
          "From each company's help pages, as of December 25, 2026. Pinterest says it reads IPTC metadata")
t(ax, 0.05, 0.785, 'App', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.215, 0.785, 'AI tools named', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
t(ax, 0.515, 0.785, 'What the edit adds', fontsize=11.5, color=cs.MUTED, fontweight='semibold')
rows = [
    ('Google Photos', 'Magic Editor, Magic Eraser,', 'Zoom Enhance', 'IPTC metadata: edited using generative AI', 'Content Credentials added when an AI edit is saved', True),
    ('Google Pixel', 'Best Take, Add Me', 'blended group photos', 'IPTC metadata for a composite of photos', 'Google calls these non-generative', False),
    ('Apple Photos', 'Clean Up, Extend, Spatial', 'Reframing, Image Playground', 'Hidden SynthID watermark (iOS 27.2+)', 'Signed metadata "in addition to IPTC" (27.3+)', True),
    ('Samsung Galaxy', 'Generative photo', 'editing', 'Visible AI watermark, bottom left', 'Galaxy S25: Content Credentials (C2PA)', True),
]
y = 0.69
for app, a1, a2, add1, add2, gen in rows:
    h = 0.118
    box(ax, 0.03, y - h / 2, 0.94, h, cs.SURFACE, edge=cs.ACCENT if gen else cs.BORDER, lw=1.8 if gen else 1.2)
    dot(ax, 0.047, y, 7, cs.ACCENT if gen else cs.MUTED)
    t(ax, 0.06, y, app, fontsize=13.5, fontweight='bold', color=cs.FOREGROUND)
    t(ax, 0.215, y + 0.018, a1, fontsize=12, color=cs.FOREGROUND)
    t(ax, 0.215, y - 0.02, a2, fontsize=12, color=cs.FOREGROUND)
    t(ax, 0.515, y + 0.018, add1, fontsize=12.2, fontweight='semibold', color=cs.ACCENT if gen else cs.FOREGROUND)
    t(ax, 0.515, y - 0.02, add2, fontsize=11.2, color=cs.MUTED)
    y -= 0.135
cs.footer(fig, "Sources: Google blog, October 24, 2024; Google Photos Help 15532903 and 16496549; Apple Support 149520 (December 14, 2026);",
          "Samsung Canada Generative photo editing help; Samsung US Newsroom. Pinterest's pages don't say whether it reads watermarks or C2PA")
cs.save(fig, OUT / 'pinterest-ai-modified-app-markers.webp')


def accent_box(draw, xy, w=6):
    draw.rounded_rectangle(xy, radius=10, outline=cs.ACCENT, width=w)


def to_webp(im, name, width=1200):
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.convert('RGB').save(OUT / name, 'WEBP', quality=88)
    print(OUT / name, im.size)


# 3) IPTC Get Photo Metadata 결과: 파일 이름 줄(로고 오른쪽부터) + 필드 표
im = Image.open(HERE / 'screens/getpmd-test-photo-ai-edited.png').convert('RGB')
line = im.crop((110, 140, 1280, 196))
table = im.crop((120, 885, 2060, 1240))
canvas_im = Image.new('RGB', (max(line.width, table.width) + 48, line.height + table.height + 72), cs.BACKGROUND)
canvas_im.paste(line, (24, 20))
canvas_im.paste(table, (24, 20 + line.height + 28))
d = ImageDraw.Draw(canvas_im)
# Digital Source Type 행 강조 (표 안 y 1155~1225 → 캔버스 좌표)
oy = 20 + line.height + 28 - 885
accent_box(d, (24 + 130 - 120 - 6, oy + 1158 - 6, 24 + 1940 - 120 + 6, oy + 1226 + 6))
to_webp(canvas_im, 'pinterest-ai-modified-iptc-check.webp')

# 4) Apple 확인 페이지 결과 (회색 결과 칸만, 머리글 로고 제외)
im = Image.open(HERE / 'screens/apple-viewer-test-photo-ai-edited.png').convert('RGB')
res = im.crop((180, 1180, 2220, 1810))
d = ImageDraw.Draw(res)
accent_box(d, (895, 45, 2010, 320))
to_webp(res, 'pinterest-ai-modified-apple-check.webp')

# 5) 이의 제기 양식 첫 절 + 접힌 두 절 제목 (Pinterest 로고 머리글 제외)
im = Image.open(HERE / 'screens/appeal-form-raw.png').convert('RGB')
top = im.crop((456, 550, 1944, 2400))
rest = im.crop((456, 2440, 1944, 3060))
form = Image.new('RGB', (top.width, top.height + rest.height), cs.BACKGROUND)
form.paste(top, (0, 0))
form.paste(rest, (0, top.height))
d = ImageDraw.Draw(form)
accent_box(d, (130, 1694 - 550 - 24, 860, 1694 - 550 + 24), w=5)  # "Non-user" 안내 줄
to_webp(form, 'pinterest-ai-modified-appeal-form.webp', width=760)
