"""다시 인코딩한 결과의 화질: 원본 클립을 같은 순서로 이어 붙인 프레임과 PSNR·SSIM 비교 → quality.jsonl

실행: /tmp/charts/bin/python -I quality.py TOOL_LABEL OUT.mp4 REF1 REF2 [...]
- 결과 해상도가 원본과 다르면 결과를 원본 크기로 늘려(bicubic) 비교 (값은 참고용)
- 프레임 수가 다르면 앞에서부터 짝지은 만큼만 (analyze.py의 프레임 수와 함께 봄)
- PSNR: 화소 차이(dB, 높을수록 원본에 가까움). SSIM: 구조 유사도(1 = 같음)
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def size(path):
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'frame=width,height',
                        '-read_intervals', '%+#1', '-of', 'csv=p=0', str(path)], capture_output=True, text=True)
    w, h = p.stdout.strip().splitlines()[0].strip(',').split(',')[:2]
    return int(w), int(h)


def fps(path):
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                        '-of', 'csv=p=0', str(path)], capture_output=True, text=True)
    return p.stdout.strip().strip(',')


def main():
    label, out, *refs = sys.argv[1:]
    rw, rh = size(refs[0])
    ow, oh = size(out)
    n = len(refs)
    inputs = ['-i', out]
    for r in refs:
        inputs += ['-i', r]
    ref_chain = ''.join(f'[{i + 1}:v]setpts=PTS-STARTPTS,format=yuv420p[r{i}];' for i in range(n))
    ref_chain += ''.join(f'[r{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0,split[ra][rb];'
    scale = '' if (ow, oh) == (rw, rh) else f',scale={rw}:{rh}:flags=bicubic'
    crop = os.environ.get('CROP')  # 결과에 검은 띠가 있으면 그림 부분만 (w:h:x:y, cropdetect 값)
    if crop:
        scale = f',crop={crop},scale={rw}:{rh}:flags=bicubic'
    rf, of = fps(refs[0]), fps(out)
    if rf != of:  # 프레임 속도를 바꾼 결과(24 → 30 등)는 원본 시각의 프레임만 골라 비교
        scale = f',fps={rf}' + scale
    with tempfile.TemporaryDirectory() as td:
        stats = Path(td) / 'psnr.log'
        graph = (f'[0:v]setpts=PTS-STARTPTS,format=yuv420p{scale},split[oa][ob];' + ref_chain +
                 f'[oa][ra]psnr=stats_file={stats}[x];[ob][rb]ssim[y]')
        p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *inputs, '-filter_complex', graph,
                            '-map', '[x]', '-f', 'null', '-', '-map', '[y]', '-f', 'null', '-'],
                           capture_output=True, text=True)
        per = [float(m.group(1)) if m.group(1) != 'inf' else 99.0
               for m in re.finditer(r'psnr_avg:(\S+)', stats.read_text())] if stats.exists() else []
    psnr_all = re.search(r'PSNR .*? average:(\S+)', p.stderr)
    ssim_all = re.search(r'SSIM .*? All:(\S+)', p.stderr)
    row = {'tool': label, 'file': Path(out).name, 'out_size': [ow, oh], 'ref_size': [rw, rh], 'scaled': (ow, oh) != (rw, rh), 'crop': os.environ.get('CROP'), 'fps_out': of, 'fps_ref': rf,
           'frames_compared': len(per), 'psnr_avg': psnr_all.group(1) if psnr_all else None,
           'psnr_min': min(per) if per else None, 'ssim_all': ssim_all.group(1) if ssim_all else None,
           'at': datetime.now(timezone.utc).isoformat(timespec='seconds')}
    if not per:
        row['error'] = p.stderr[-800:]
    with open(HERE / 'quality.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    print(json.dumps(row, ensure_ascii=False))


if __name__ == '__main__':
    main()
