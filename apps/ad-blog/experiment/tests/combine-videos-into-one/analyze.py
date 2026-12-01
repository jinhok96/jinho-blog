"""합친 영상 1개를 원본 클립들과 비교해 results.jsonl에 한 줄을 더함.

실행: /tmp/charts/bin/python -I analyze.py TOOL_LABEL OUT.mp4 REF1 REF2 [REF3 ...]

- 영상: 원본 클립을 차례로 디코딩한 프레임 MD5 목록(재생 화면 기준, ffmpeg 기본 자동 회전)과
  결과 파일 프레임 MD5를 비교 → 같은 프레임 수, 위치까지 같은 프레임 수, 빠지거나 겹친 프레임
- 해상도·코덱·fps·프레임 수·회전 표시 행렬·태그(촬영 시각·위치)
- 소리: 원본 클립마다 처음 2초 소리가 결과 파일 어디에서 시작하는지 교차 상관으로 찾고,
  그 클립의 영상 시작 시각(앞 클립 영상 길이 합)과의 차이(ms)를 이음매 어긋남으로 기록
  + 결과 소리를 원본 소리를 이어 붙인 것과 비교(같은 샘플 비율)
- 프레임은 흘려 읽어 메모리를 적게 씀(대표 이미지 생성과 같이 돌릴 때 메모리 한도, writing-guide)
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

SR = 44100
HERE = Path(__file__).resolve().parent


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def frame_md5s(path, with_pts=False):
    """재생 화면 기준(자동 회전) 디코딩 프레임 MD5 목록. yuv420p로 맞춤.
    with_pts면 (md5, 표시 시각 초) 목록 — 시각은 ffprobe best_effort_timestamp_time(파일 시간축 그대로, 반올림 없음)"""
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:v:0', '-pix_fmt', 'yuv420p',
                        '-f', 'framemd5', '-'], capture_output=True, text=True, check=True)
    md5s = [line.split(',')[-1].strip() for line in p.stdout.splitlines() if line.strip() and not line.startswith('#')]
    if not with_pts:
        return md5s
    q = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'frame=best_effort_timestamp_time', '-of', 'csv=p=0', str(path)], capture_output=True, text=True, check=True)
    ts = [float(x.strip().strip(',')) for x in q.stdout.splitlines() if x.strip().strip(',') not in ('', 'N/A')]
    return list(zip(md5s, ts + [None] * (len(md5s) - len(ts))))


def frame_size(path):
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'frame=width,height',
                        '-read_intervals', '%+#1', '-of', 'csv=p=0', str(path)], capture_output=True, text=True)
    return p.stdout.strip().splitlines()[0] if p.stdout.strip() else ''


def pcm(path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True, check=False)
    a = np.frombuffer(p.stdout, dtype=np.float32)
    return a.reshape(-1, 2).mean(axis=1) if a.size else np.zeros(0, dtype=np.float32)


def find_offset(hay, needle, expect, search=1.0):
    """needle(원본 클립 처음 2초)이 hay에서 시작하는 샘플 위치. expect 주변 ±search초에서 찾음."""
    lo = max(0, int((expect - search) * SR))
    hi = min(len(hay), int((expect + search) * SR) + len(needle))
    seg = hay[lo:hi]
    if len(seg) < len(needle) or not np.any(needle):
        return None, 0.0
    n = len(seg) + len(needle)
    nfft = 1 << (n - 1).bit_length()
    c = np.fft.irfft(np.fft.rfft(seg, nfft) * np.conj(np.fft.rfft(needle, nfft)), nfft)[:len(seg) - len(needle) + 1]
    k = int(np.argmax(c))
    w = seg[k:k + len(needle)]
    corr = float(np.dot(w, needle) / (np.linalg.norm(w) * np.linalg.norm(needle) + 1e-12))
    return lo + k, corr


def tags_of(info):
    t = dict(info.get('format', {}).get('tags', {}))
    keep = {k: v for k, v in t.items() if any(s in k.lower() for s in ('creation', 'location', 'make', 'date', 'encoder', 'comment', 'title'))}
    return keep


def stream_summary(info):
    out = []
    for s in info['streams']:
        d = {'type': s['codec_type'], 'codec': s.get('codec_name'), 'tag': s.get('codec_tag_string')}
        if s['codec_type'] == 'video':
            d.update(w=s.get('width'), h=s.get('height'), fps=s.get('r_frame_rate'), avg_fps=s.get('avg_frame_rate'),
                     frames=s.get('nb_frames'), bitrate=s.get('bit_rate'), profile=s.get('profile'))
            for sd in s.get('side_data_list', []) or []:
                if 'rotation' in sd:
                    d['rotation'] = sd['rotation']
                if 'displaymatrix' in sd:
                    d['displaymatrix'] = ' '.join(sd['displaymatrix'].split())
        if s['codec_type'] == 'audio':
            d.update(sr=s.get('sample_rate'), ch=s.get('channels'), bitrate=s.get('bit_rate'), frames=s.get('nb_frames'))
        d['duration'] = s.get('duration')
        out.append(d)
    return out


def main():
    label, out, *refs = sys.argv[1:]
    info = probe(out)
    row = {'tool': label, 'file': Path(out).name, 'bytes': Path(out).stat().st_size,
           'refs': [Path(r).name for r in refs], 'streams': stream_summary(info), 'tags': tags_of(info),
           'duration': info['format'].get('duration'), 'shown_size': frame_size(out)}

    # 영상 프레임 비교
    ref_lists = [frame_md5s(r) for r in refs]
    ref_seq = [m for lst in ref_lists for m in lst]
    out_pts = frame_md5s(out, with_pts=True)
    out_seq = [m for m, _ in out_pts]
    ref_set = {}
    for i, m in enumerate(ref_seq):
        ref_set.setdefault(m, []).append(i)
    same_pos = sum(1 for i, m in enumerate(out_seq) if i < len(ref_seq) and ref_seq[i] == m)
    in_ref = [ref_set.get(m, [None])[0] for m in out_seq]
    matched = sum(1 for x in in_ref if x is not None)
    used = sorted(set(x for x in in_ref if x is not None))
    missing = [i for i in range(len(ref_seq)) if i not in set(used)] if matched else []
    dups = len([x for x in in_ref if x is not None]) - len(used)
    bounds = np.cumsum([0] + [len(l) for l in ref_lists]).tolist()
    row['video'] = {'ref_frames': len(ref_seq), 'ref_per_clip': [len(l) for l in ref_lists], 'out_frames': len(out_seq),
                    'same_md5': matched, 'same_position': same_pos, 'duplicated': dups,
                    'missing_count': len(missing), 'missing_first': missing[:12],
                    'missing_by_clip': [sum(1 for m in missing if bounds[i] <= m < bounds[i + 1]) for i in range(len(refs))]}

    # 소리: 클립별 시작 위치와 그 클립 영상 시작의 차이
    out_a = pcm(out)
    ref_a = [pcm(r) for r in refs]
    vid_durs = []
    for r, lst in zip(refs, ref_lists):
        fps_s = next(s for s in probe(r)['streams'] if s['codec_type'] == 'video')['r_frame_rate']
        num, den = (int(x) for x in fps_s.split('/'))
        vid_durs.append(len(lst) * den / num)
    # 결과 소리의 시각 기준: 소리 트랙 첫 표시 시각(start_time). 영상 기준: 그 클립 첫 프레임이 결과에서 보이는 시각
    a_start = float(next((s.get('start_time') or 0) for s in info['streams'] if s['codec_type'] == 'audio'))
    first_out = {}
    for j, x in enumerate(in_ref):
        if x is not None and x not in first_out:
            first_out[x] = j
    seams = []
    t = 0.0
    for i, a in enumerate(ref_a):
        j = first_out.get(bounds[i])
        vstart = out_pts[j][1] if j is not None else (out_pts[0][1] + t if out_pts else t)
        needle = a[:2 * SR]
        pos, corr = find_offset(out_a, needle, vstart - a_start)
        astart = None if pos is None else pos / SR + a_start
        seams.append({'clip': i + 1, 'video_start_s': round(vstart, 5), 'video_from_md5': j is not None,
                      'audio_start_s': None if astart is None else round(astart, 5),
                      'offset_ms': None if astart is None else round((astart - vstart) * 1000, 2), 'corr': round(corr, 4)})
        t += vid_durs[i]
    cat = np.concatenate(ref_a) if ref_a else np.zeros(0)
    n = min(len(cat), len(out_a))
    exact = None
    if n:
        exact = float(np.mean(np.abs(cat[:n] - out_a[:n]) < 1e-6))
    row['audio'] = {'out_s': round(len(out_a) / SR, 4), 'ref_sum_s': round(len(cat) / SR, 4),
                    'video_sum_s': round(sum(vid_durs), 4), 'seams': seams, 'same_samples_ratio': exact}
    row['at'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
    with open(HERE / 'results.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(row, ensure_ascii=False) + '\n')
    print(json.dumps(row, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
