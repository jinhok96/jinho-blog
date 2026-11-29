"""영상에서 소리 뽑기 글 그래픽 5장 (1200×675 webp, ad-blog 디자인 시스템 라이트 모드).

수치는 results.jsonl(analyze.py)·lag_windows.py 출력, 화면은 screens/*.webp
(LosslessCut 3.70.0 · VLC 3.0.20 · Audacity 4.0.2 · Kid3 3.9.5 on Linux, ezgif·123apps·CloudConvert·FreeConvert in Chromium,
2026-11-29 UTC). 내용 출처는 factcheck.md.
실행: /tmp/charts/bin/python -I charts.py <출력 폴더>
"""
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


def place(fig, img, x_px, y_px_from_bottom, h_px):
    w_px = h_px * img.width / img.height
    ax = fig.add_axes([x_px / 1200, y_px_from_bottom / 675, w_px / 1200, h_px / 675])
    ax.imshow(img)
    ax.axis('off')
    ax.add_patch(Rectangle((0, 0), img.width - 1, img.height - 1, fill=False, edgecolor=cs.BORDER, lw=1.2, zorder=2))
    return ax, w_px


def mark(ax, x0, y0, x1, y1, lw=3):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=cs.ACCENT, lw=lw, zorder=3))


def results_table():
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'Three ways kept the exact original sound; four websites copied the location',
              'A 30-second MP4 and a 20-second iPhone-style MOV through 7 free tools and 9 settings, compared with the original')
    ax = fig.add_axes([0.03, 0.12, 0.94, 0.725])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    cols = [0.0, 0.34, 0.50, 0.66, 0.80]
    heads = ['Tool and setting', 'Sound', 'Output, 30 s clip', 'Timing', 'Location tag\nMP4 / iPhone MOV']
    for x, h in zip(cols, heads):
        ax.text(x + 0.01, 0.99, h, fontsize=11.5, color=cs.MUTED, va='top', linespacing=1.2)
    rows = [
        ('LosslessCut 3.70.0', 'Video track off, then Export', 'Identical', '.mp4, 0.74 MB', 'On time', 'Kept / removed', True),
        ('CloudConvert', 'MP4 to M4A, default options', 'Identical', '.m4a, 0.74 MB', 'On time', 'Kept / none', True),
        ('LosslessCut 3.70.0', 'Tracks > Extract this track as file', 'Identical', '.aac, 0.74 MB', '+23 ms at start', 'None / none', True),
        ('Audacity 4.0.2', 'Export, MP3 default (Standard)', 'Re-encoded', 'MP3 184 kbps*', 'On time', 'None / none', False),
        ('CloudConvert', 'MP4 to MP3, default options', 'Re-encoded', 'MP3 241 kbps*', 'On time', 'Kept / kept', False),
        ('ezgif', 'Video to MP3, 192 kbps default', 'Re-encoded', 'MP3 192 kbps', 'On time', 'Kept / kept', False),
        ('123apps, FreeConvert', 'MP3 default', 'Re-encoded', 'MP3 128 kbps', 'On time', 'Kept / kept', False),
        ('VLC 3.0.20', 'Convert / Save, Audio - MP3', 'Re-encoded', 'MP3 128 kbps', 'First 47 ms cut', 'None / none', False),
    ]
    y = 0.885
    rh = 0.108
    for tool, setting, sound, size, timing, loc, ok in rows:
        box(ax, 0.0, y - rh + 0.01, 1.0, rh - 0.016, cs.SURFACE if ok else cs.BACKGROUND, edge=cs.BORDER, lw=1, r=0.01)
        ax.text(0.015, y - 0.034, tool, fontsize=12.5, fontweight='bold', va='center', zorder=3)
        ax.text(0.015, y - 0.071, setting, fontsize=10.5, color=cs.MUTED, va='center', zorder=3)
        ax.text(cols[1] + 0.01, y - 0.052, sound, fontsize=12.5, fontweight='bold', va='center', zorder=3,
                color=cs.ACCENT if ok else cs.FOREGROUND)
        ax.text(cols[2] + 0.01, y - 0.052, size, fontsize=12, va='center', zorder=3)
        ax.text(cols[3] + 0.01, y - 0.052, timing, fontsize=12, va='center', zorder=3,
                color=cs.FOREGROUND if timing == 'On time' else cs.ACCENT, fontweight='normal' if timing == 'On time' else 'bold')
        bad = loc.endswith('kept') or loc.startswith('Kept / kept')
        ax.text(cols[4] + 0.01, y - 0.052, loc, fontsize=12, va='center', zorder=3,
                color=cs.ACCENT if loc == 'Kept / kept' else cs.FOREGROUND, fontweight='bold' if loc == 'Kept / kept' else 'normal')
        y -= rh
    cs.footer(fig,
              'Identical = every decoded sample matches the video\'s own AAC sound. *Variable bitrate, average. Original sound: AAC 196 kbps, 0.74 MB per 30 s.',
              'Location tag = the video\'s GPS coordinates saved inside the audio file. iPhone MOV also passed on its date and "Apple" tags. Tested Nov. 29, 2026.')
    cs.save(fig, f'{OUT}/extract-audio-tool-results.webp')


def losslesscut_screen():
    """LosslessCut 3.70.0 Tracks 창: 소리 트랙(aac mp4a) 오른쪽 버튼 → 'Extract this track as file'"""
    a = Image.open(SCREENS / 'lc-track-menu-landscape.webp').convert('RGB').crop((60, 300, 1366, 690))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'LosslessCut saves the sound track as its own file from the Tracks list',
              'Open Tracks at the top left, click the button at the end of the audio row, then "Extract this track as file"')
    h = 340
    ax1, w1 = place(fig, a, (1200 - h * a.width / a.height) / 2, 135, h)
    mark(ax1, 30, 192, 470, 222, lw=3)        # 2번 행: aac mp4a 196 kbps
    mark(ax1, 1166, 196, 1213, 228, lw=3.5)   # 행 끝 버튼
    mark(ax1, 1088, 302, 1294, 334, lw=3.5)   # Extract this track as file
    fig.text(0.5, 92 / 675, 'Result: an .aac file with exactly the same sound data as the video, saved next to it in seconds',
             fontsize=13, ha='center', color=cs.ACCENT, fontweight='bold')
    cs.footer(fig, 'The .aac file holds no tags, so the date and location stay behind. Decoded, it starts with 23 ms of encoder padding the video skips.',
              'Screenshot: LosslessCut 3.70.0 for Linux, November 29, 2026. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/losslesscut-extract-this-track.webp')


def vlc_screens():
    """VLC 3.0.20: Tools > Codec Information(소리 코덱 확인) + Convert / Save의 'Audio - MP3' 프로필"""
    a = Image.open(SCREENS / 'vlc-codec-info.webp').convert('RGB').crop((383, 210, 983, 760))
    b = Image.open(SCREENS / 'vlc-convert-audio-mp3.webp').convert('RGB')
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'Check the sound format first, then decide whether to convert',
              'VLC 3.0.20: Tools > Codec Information (left) and Media > Convert / Save with the Audio - MP3 profile (right)')
    h = 410
    ax1, w1 = place(fig, a, 60, 110, h)
    ax2, w2 = place(fig, b, 60 + w1 + 70, 110, h)
    mark(ax1, 58, 240, 280, 262, lw=3.5)    # Codec: MPEG AAC Audio (mp4a)
    mark(ax2, 155, 253, 404, 282, lw=3.5)   # Profile: Audio - MP3
    fig.text((60 + w1 / 2) / 1200, (110 + h + 10) / 675, '"MPEG AAC Audio" = can be saved as M4A as is', fontsize=13,
             fontweight='bold', ha='center', color=cs.ACCENT)
    fig.text((60 + w1 + 70 + w2 / 2) / 1200, (110 + h + 10) / 675, 'Audio - MP3: re-encodes at 128 kbps',
             fontsize=13, fontweight='bold', ha='center')
    fig.text((60 + w1 + 70 + w2 / 2) / 1200, 80 / 675, 'Our MP3 was missing the first 47 ms of sound',
             fontsize=12.5, ha='center')
    cs.footer(fig, 'Codec Information opens while the video is playing or paused. Stream 1 here is the sound track.',
              'Screenshots: VLC 3.0.20 for Linux, November 29, 2026. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/vlc-codec-and-mp3-profile.webp')


def audacity_screen():
    """Audacity 4.0.2 Export audio: MP3 Files · Preset · Standard, 170-210 kbps (기본값) + 측정 결과"""
    a = Image.open(SCREENS / 'aud4-export-mp3-default.webp').convert('RGB').crop((377, 150, 1013, 760))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'Audacity\'s default MP3 setting kept the full sound range',
              'Audacity 4.0.2: File > Import the video, then File > Export audio > Export to computer, Format: MP3 Files')
    h = 440
    ax1, w1 = place(fig, a, 60, 95, h)
    mark(ax1, 158, 219, 400, 253, lw=3.5)   # Format: MP3 Files
    mark(ax1, 158, 380, 400, 455, lw=3.5)   # Bit Rate Mode Preset + Quality Standard
    x = (60 + w1 + 60) / 1200
    items = [
        ('MP3, Standard preset (default)', 'Average 184 kbps, no cut above 16 kHz,\non time to the millisecond, no tags copied'),
        ('WAV (the dialog\'s first default)', '16-bit, 5.3 MB for 30 seconds:\nabout 7 times the original sound track'),
        ('Same result in two versions', 'Audacity 3.4.2 wrote a byte-identical MP3\nfrom the same video'),
    ]
    yy = 0.74
    for title, body in items:
        fig.text(x, yy, title, fontsize=15, fontweight='bold', color=cs.ACCENT if yy > 0.7 else cs.FOREGROUND)
        fig.text(x, yy - 0.045, body, fontsize=13, va='top', linespacing=1.35)
        yy -= 0.2
    cs.footer(fig, 'On Windows and Mac, Audacity needs the free FFmpeg library installed once before it can open video files.',
              'Screenshot: Audacity 4.0.2 AppImage for Linux, November 29, 2026. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/audacity-export-mp3-default.webp')


def kid3_screen():
    """Kid3 3.9.5로 ezgif MP3(iPhone식 MOV에서 뽑음)를 연 화면: com.apple.quicktime 날짜·위치·제조사 태그 + Remove"""
    a = Image.open(SCREENS / 'kid3-location-tag.webp').convert('RGB').crop((466, 60, 1366, 730))
    fig = plt.figure(figsize=cs.FIGSIZE)
    cs.header(fig, 'An online MP3 carried the video\'s recording date and GPS position',
              'The MP3 that ezgif made from our iPhone-style video, opened in the free tag editor Kid3')
    h = 450
    ax1, w1 = place(fig, a, 50, 90, h)
    mark(ax1, 19, 476, 794, 570, lw=3.5)    # com.apple.quicktime 3줄
    mark(ax1, 800, 288, 882, 312, lw=3.5)   # Remove
    x = (50 + w1 + 50) / 1200
    fig.text(x, 0.74, 'Hidden tags in the MP3', fontsize=15, fontweight='bold', color=cs.ACCENT)
    fig.text(x, 0.695, 'Recording date\n2026-06-14 11:30\n\nLocation\n+40.6892 −074.0445\n\nMaker\nApple', fontsize=13,
             va='top', linespacing=1.35)
    fig.text(x, 0.33, 'Remove + Save deleted them;\nthe sound stayed identical', fontsize=13, fontweight='bold', va='top',
             linespacing=1.35)
    cs.footer(fig, 'The MP3s from 123apps, FreeConvert and CloudConvert held the same three tags. Anyone you send the file to can read them in a tag editor.',
              'Screenshot: Kid3 3.9.5 for Linux, November 29, 2026. Test coordinates are the Statue of Liberty. Boxes added by ToolProof.')
    cs.save(fig, f'{OUT}/kid3-hidden-location-tag.webp')


if __name__ == '__main__':
    Path(OUT).mkdir(parents=True, exist_ok=True)
    results_table()
    losslesscut_screen()
    vlc_screens()
    audacity_screen()
    kid3_screen()
