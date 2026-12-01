"""영상 합치기 글 그래픽 6장 (1200×675 webp, ad-blog 디자인 시스템 라이트 모드).

수치는 results.jsonl(analyze.py)·quality.jsonl(quality.py)·web-runs.jsonl, 화면은 screens/*.webp
(LosslessCut 3.70.0 · VLC 3.0.20 on Linux, ezgif·123apps·Cloudinary·Rotato in Chromium, 2026-12-01 UTC).
내용 출처는 factcheck.md. 실행: /tmp/charts/bin/python -I charts.py <출력 폴더>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import chart_style as cs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
SCREENS = HERE / 'screens'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'img'


def box(ax, x, y, w, h, fill, edge=None, lw=0, r=0.012):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                facecolor=fill, edgecolor=edge or fill, lw=lw, zorder=1))


def place(fig, img, x_px, y_px_from_bottom, h_px, frame=True):
    w_px = h_px * img.width / img.height
    ax = fig.add_axes([x_px / 1200, y_px_from_bottom / 675, w_px / 1200, h_px / 675])
    ax.imshow(img)
    ax.axis('off')
    if frame:
        ax.add_patch(Rectangle((0, 0), img.width - 1, img.height - 1, fill=False, edgecolor=cs.BORDER, lw=1.2, zorder=2))
    return ax, w_px


def mark(ax, x0, y0, x1, y1, lw=3):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=cs.ACCENT, lw=lw, zorder=3))


def results_table():
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'One app kept every frame; one website kept full size',
              'Three clips from the same camera, and a horizontal plus a vertical clip, merged in 6 free tools')
    ax = fig.add_axes([0.03, 0.12, 0.94, 0.725])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    cols = [0.0, 0.29, 0.50, 0.66, 0.81]
    heads = ['Tool and setting', 'Picture', 'Size, frame rate', 'Sound at joins', 'Vertical clip mixed in']
    for x, h in zip(cols, heads):
        ax.text(x + 0.01, 0.99, h, fontsize=11.5, color=cs.MUTED, va='top')
    rows = [
        ('LosslessCut 3.70.0', 'Desktop app, Merge files', 'Identical, 960 of 960', '1920×800, 24 fps', '+23 ms per join', 'Picture missing', 'good'),
        ('ezgif', 'Website, Merge videos', 'Re-encoded, 43.4 dB', '1920×800, 24 fps', 'In sync', 'Upright, black bars', 'good'),
        ('123apps', 'Website, free 720p export', 'Re-encoded', '1728×720, 30 fps', 'In sync', 'Stretched', 'bad'),
        ('Rotato', 'Website, runs in browser', 'Re-encoded', '1280×720, 30 fps', 'In sync', 'Upright, black bars', 'bad'),
        ('Cloudinary', 'Website, default settings', 'Re-encoded, sides cut', '1280×720, 24 fps', 'In sync', 'Cropped to a strip', 'bad'),
        ('VLC 3.0.20', 'Convert / Save, 3 files', 'No merge: one file per clip', '', '', '', 'none'),
    ]
    y = 0.885
    rh = 0.143
    for tool, sub, pic, size, sound, vert, kind in rows:
        box(ax, 0.0, y - rh + 0.012, 1.0, rh - 0.02, cs.SURFACE if kind == 'good' else cs.BACKGROUND, edge=cs.BORDER, lw=1, r=0.01)
        ax.text(0.015, y - 0.045, tool, fontsize=13, fontweight='bold', va='center', zorder=3)
        ax.text(0.015, y - 0.093, sub, fontsize=10.5, color=cs.MUTED, va='center', zorder=3)
        mid = y - 0.068
        ax.text(cols[1] + 0.01, mid, pic, fontsize=12, va='center', zorder=3,
                color=cs.ACCENT if pic.startswith('Identical') else cs.FOREGROUND,
                fontweight='bold' if pic.startswith('Identical') or kind == 'none' else 'normal')
        full = size.startswith('1920')
        ax.text(cols[2] + 0.01, mid, size, fontsize=12, va='center', zorder=3,
                color=cs.ACCENT if full else cs.FOREGROUND, fontweight='bold' if full else 'normal')
        ax.text(cols[3] + 0.01, mid, sound, fontsize=12, va='center', zorder=3,
                fontweight='bold' if sound.startswith('+') else 'normal')
        ax.text(cols[4] + 0.01, mid, vert, fontsize=12, va='center', zorder=3,
                fontweight='normal' if vert.startswith('Upright') else 'bold')
        y -= rh
    cs.footer(fig,
              'Originals: H.264 1920×800 at 24 fps with AAC sound. 43.4 dB = PSNR against the original frames (above about 40 dB is hard to tell apart).',
              '+23 ms per join: the sound starts later at each new clip. Vertical clip: an iPhone-style HEVC .mov. Tested December 1, 2026.')
    cs.save(fig, f'{OUT}/combine-videos-tool-results.webp')


def losslesscut_screens():
    """LosslessCut 3.70.0 Merge/concatenate files 창: 같은 설정 3개(초록 체크) vs 가로+세로(주황 경고)"""
    a = Image.open(SCREENS / 'llc-merge-dialog.webp').convert('RGB').crop((204, 146, 1162, 781))
    b = Image.open(SCREENS / 'llc-mixed-dialog.webp').convert('RGB').crop((204, 150, 1162, 777))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'LosslessCut checks that the clips match before it joins them',
              'Open all the clips, click Merge/concatenate files above the file list, then Merge files')
    h = 330
    ax1, w1 = place(fig, a, 50, 150, h)
    ax2, w2 = place(fig, b, 50 + w1 + 60, 150, h)
    mark(ax1, 22, 195, 170, 280, lw=3)       # 초록 체크 3개
    mark(ax1, 786, 574, 933, 611, lw=3.5)    # Merge files
    mark(ax2, 22, 196, 190, 258, lw=3)       # portrait.mov 경고 아이콘
    mark(ax2, 22, 484, 870, 517, lw=3)       # mismatch 문구
    fig.text((50 + w1 / 2) / 1200, (150 + h + 12) / 675, 'Same camera settings: green checks', fontsize=13,
             fontweight='bold', ha='center', color=cs.ACCENT)
    fig.text((50 + w1 + 60 + w2 / 2) / 1200, (150 + h + 12) / 675, 'Vertical iPhone clip added: warning', fontsize=13,
             fontweight='bold', ha='center')
    fig.text((50 + w1 / 2) / 1200, 112 / 675, 'Result: all 960 frames identical, in seconds', fontsize=12.5, ha='center')
    fig.text((50 + w1 + 60 + w2 / 2) / 1200, 112 / 675, 'Merged anyway: the vertical clip had no picture', fontsize=12.5,
             ha='center')
    cs.footer(fig, 'The merged file keeps the original video and sound data. Dates and location are dropped unless you tick "Preserve original metadata".',
              'Screenshots: LosslessCut 3.70.0 for Linux, December 1, 2026. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/losslesscut-merge-files-check.webp')


def drift_chart():
    """LosslessCut 10개 합치기: 클립마다 소리 시작이 그 클립 첫 프레임보다 늦은 정도(ms)"""
    row = next(json.loads(l) for l in open(HERE / 'results.jsonl') if '10 clips' in l)
    offs = [s['offset_ms'] for s in row['audio']['seams']]
    fig, ax = cs.figure()
    fig.subplots_adjust(left=0.1, right=0.97, top=0.78, bottom=0.2)
    cs.style_axes(ax, grid_axis='y')
    cs.header(fig, 'Each lossless join pushed the sound about 23 ms later',
              'LosslessCut 3.70.0, 10 clips from the same camera merged without re-encoding: how late the sound starts in each clip')
    xs = list(range(1, len(offs) + 1))
    ax.set_xlim(0.4, len(offs) + 0.6)
    ax.set_ylim(0, 260)
    for x, v in zip(xs, offs):
        ax.bar(x, v, width=0.62, color=cs.ACCENT if x == len(offs) else cs.MUTED, zorder=3)
        ax.text(x, v + 6, f'{v:.0f}', ha='center', fontsize=12, fontweight='bold' if x == len(offs) else 'normal')
    ax.set_xticks(xs)
    ax.set_xticklabels([f'Clip {x}' for x in xs], fontsize=11.5)
    ax.set_ylabel('Sound late by (milliseconds)', fontsize=12, color=cs.MUTED)
    ax.tick_params(axis='y', labelsize=11, colors=cs.MUTED)
    cs.footer(fig, 'Every one of the 3,240 video frames was identical to the originals. Only the sound shifted: each clip\'s sound track is slightly longer than its picture.',
              'Measured December 1, 2026 by matching the first 2 seconds of each clip\'s sound with its first frame. 15- and 10-second test clips, AAC sound.')
    cs.save(fig, f'{OUT}/losslesscut-sound-drift-10-clips.webp')


def ezgif_order():
    """ezgif Merge videos: 1·2·3 순서로 올렸는데 1·3·2로 표시 → 끌어서 고침"""
    a = Image.open(SCREENS / 'ezgif-same-form.webp').convert('RGB').crop((400, 455, 812, 760))
    b = Image.open(SCREENS / 'ezgif-same3-reordered.webp').convert('RGB')
    # 고친 뒤 화면에서 같은 영역 (페이지 위치가 같음)
    b = b.crop((400, 455, 812, 760)) if b.height > 760 else b.crop((400, 455, 812, min(760, b.height)))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'ezgif changed our clip order after the upload',
              'We picked clip1, clip2, clip3 in that order. Check the thumbnails and drag them back before you click Merge videos!')
    h = 380
    ax1, w1 = place(fig, a, 70, 120, h)
    ax2, w2 = place(fig, b, 70 + w1 + 90, 120, h)
    mark(ax1, 140, 100, 400, 135, lw=3.5)   # clip3·clip2 이름
    fig.text((70 + w1 / 2) / 1200, (120 + h + 12) / 675, 'After upload: 1, 3, 2', fontsize=14, fontweight='bold',
             ha='center', color=cs.ACCENT)
    fig.text((70 + w1 + 90 + w2 / 2) / 1200, (120 + h + 12) / 675, 'After dragging: 1, 2, 3', fontsize=14,
             fontweight='bold', ha='center')
    fig.text((70 + w1 + 45) / 1200, (120 + h / 2) / 675, '→', fontsize=30, ha='center', va='center', color=cs.MUTED)
    cs.footer(fig, 'All three of our uploads came out as 1, 3, 2. Merged without fixing it, both the picture and the sound came out in the wrong order.',
              'Screenshots: ezgif.com Merge videos in Chromium, December 1, 2026. Box added by ToolProof.')
    cs.save(fig, f'{OUT}/ezgif-merge-clip-order.webp')


def vertical_grid():
    """가로 clip1 + 세로 portrait.mov를 합친 결과의 25초 재생 화면 (Chromium)"""
    panels = [
        ('portrait-frame-10.webp', 'The vertical clip on its own', 'reference'),
        ('play-llc-mixed-25.webp', 'LosslessCut: last frame frozen', 'bad'),
        ('play-ezgif-mixed-25.webp', 'ezgif: upright, black bars', 'good'),
        ('play-123-mixed-25.webp', '123apps: stretched', 'bad'),
        ('play-cld-mixed-25.webp', 'Cloudinary: cropped to a strip', 'bad'),
        ('play-rotato-mixed-25.webp', 'Rotato: upright, black bars', 'good'),
    ]
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'What happened to a vertical clip after a horizontal one',
              'The same moment, 10 seconds into the vertical iPhone-style clip, in each merged video as Chrome played it')
    cell_w, cell_h = 360, 196
    x0s = [42, 420, 798]
    y0s = [330, 98]
    for i, (f, label, kind) in enumerate(panels):
        im = Image.open(SCREENS / f).convert('RGB')
        x0, y0 = x0s[i % 3], y0s[i // 3]
        bg = fig.add_axes([x0 / 1200, y0 / 675, cell_w / 1200, cell_h / 675])
        bg.set_facecolor('black')
        bg.set_xticks([])
        bg.set_yticks([])
        for s in bg.spines.values():
            s.set_color(cs.BORDER)
        scale = min(cell_w / im.width, cell_h / im.height)
        w, h = im.width * scale, im.height * scale
        ax = fig.add_axes([(x0 + (cell_w - w) / 2) / 1200, (y0 + (cell_h - h) / 2) / 675, w / 1200, h / 675])
        ax.imshow(im)
        ax.axis('off')
        fig.text((x0 + 2) / 1200, (y0 + cell_h + 8) / 675, label, fontsize=12.5,
                 fontweight='bold', color=cs.ACCENT if kind == 'good' else cs.FOREGROUND)
    cs.footer(fig, 'LosslessCut warned that the clips did not match; the merged file kept only the first clip\'s picture and the vertical clip\'s sound.',
              'Chromium playback of each merged file, December 1, 2026. Test clip: a film scene saved the way iPhones store vertical video.')
    cs.save(fig, f'{OUT}/vertical-clip-after-merge.webp')


def vlc_screen():
    """VLC 3.0.20 Convert / Save에 파일 3개: Destination file 'Multiple Files Selected.' → 파일마다 따로 변환"""
    a = Image.open(SCREENS / 'vlc-convert-ready.webp').convert('RGB').crop((242, 28, 819, 513))
    b = Image.open(SCREENS / 'vlc-files-added.webp').convert('RGB').crop((277, 99, 803, 522))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'VLC converts each clip on its own instead of joining them',
              'VLC 3.0.20: Media > Convert / Save, Add three clips (left), then Convert / Save (right)')
    h = 400
    ax1, w1 = place(fig, b, 60, 110, h)
    ax2, w2 = place(fig, a, 60 + w1 + 50, 110, h)
    mark(ax1, 33, 103, 407, 156, lw=3)       # 클립 3개
    mark(ax2, 253, 376, 555, 403, lw=3.5)    # Destination file: Multiple Files Selected.
    mark(ax2, 20, 410, 245, 430, lw=3)       # Append '-converted'
    fig.text((60 + w1 + 50 + w2 / 2) / 1200, 78 / 675,
             'Output: clip1-converted.mp4, clip2-converted.mp4, clip3-converted.mp4',
             fontsize=13, fontweight='bold', ha='center', color=cs.ACCENT)
    cs.footer(fig, 'You can\'t type one file name for the result, so you get three re-encoded files, not one combined video.',
              'Screenshots: VLC 3.0.20 for Linux, December 1, 2026. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/vlc-convert-multiple-files.webp')


if __name__ == '__main__':
    Path(OUT).mkdir(parents=True, exist_ok=True)
    results_table()
    losslesscut_screens()
    drift_chart()
    ezgif_order()
    vertical_grid()
    vlc_screen()
