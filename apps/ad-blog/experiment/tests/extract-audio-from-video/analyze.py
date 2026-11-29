#!/usr/bin/env python3
"""영상에서 뽑은 소리 파일이 '원본 소리 그대로인지' 재는 측정 보조 스크립트.

/tmp/charts/bin/python -I analyze.py LABEL OUT REF [RESULTS]

- 형식: 컨테이너·코덱·비트레이트·샘플레이트·채널·길이 (ffprobe)
- 같은 패킷: OUT과 REF의 첫 소리 트랙을 다시 인코딩하지 않고(-c copy) 패킷 MD5를 차례로 비교
  → 원본 압축 데이터를 그대로 옮겼는지(복사) 다시 압축했는지
- 같은 소리: 둘 다 44.1 kHz 32비트 실수 PCM으로 디코딩해 샘플이 모두 같은지
- 다시 압축했으면: 앞뒤 어긋남(교차 상관으로 찾은 지연, ms), 맞춘 뒤 신호 대 잡음비(SNR, dB),
  16 kHz 위 에너지(원본 대비 dB)·고역 차단 주파수, 길이 차이(ms), 통합 음량(LUFS) 차이
- 태그: 촬영 시각·위치(MP4 ©xyz, QuickTime Apple 태그)·제조사가 소리 파일에 남는지
결과는 RESULTS(기본 results.jsonl)에 한 줄씩 덧붙임
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy import signal

SR = 44100
DATE_KEYS = ('creation_time', 'com.apple.quicktime.creationdate', 'date', 'TDRC', 'TDEN', 'TYER')
LOC_KEYS = ('location', 'location-eng', 'com.apple.quicktime.location.ISO6709')
MAKE_KEYS = ('com.apple.quicktime.make',)


def run(args, text=True):
    return subprocess.run(args, capture_output=True, check=True, text=text).stdout


def probe(path):
    return json.loads(run(['ffprobe', '-v', 'error', '-show_entries',
                           'format=format_name,duration,size,bit_rate,start_time:format_tags:'
                           'stream=index,codec_type,codec_name,profile,sample_rate,channels,channel_layout,'
                           'bit_rate,duration,start_time,nb_frames:stream_tags', '-of', 'json', str(path)]))


def packets(path):
    out = run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-c', 'copy', '-f', 'framemd5', '-'])
    return [ln.rsplit(',', 1)[1].strip() for ln in out.splitlines() if ln and not ln.startswith('#')]


def pcm(path):
    raw = run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a:0', '-ac', '2', '-ar', str(SR),
               '-f', 'f32le', '-'], text=False)
    return np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(np.float64)


def loudness(path):
    err = subprocess.run(['ffmpeg', '-nostats', '-i', str(path), '-map', '0:a:0', '-af', 'ebur128', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', err)
    return float(m[-1]) if m else None


def lag_samples(ref, out, max_lag=SR // 2):
    a = ref[: SR * 10].mean(axis=1)
    b = out[: SR * 10 + max_lag].mean(axis=1)
    c = signal.correlate(b, a, mode='full', method='fft')
    lags = signal.correlation_lags(len(b), len(a), mode='full')
    keep = np.abs(lags) <= max_lag
    return int(lags[keep][np.argmax(c[keep])])


def spectrum(x):
    f, p = signal.welch(x.mean(axis=1), fs=SR, nperseg=8192)
    return f, p


def cutoff(f, p, floor_db=-90):
    db = 10 * np.log10(p + 1e-30)
    above = np.where(db > floor_db)[0]
    return float(f[above[-1]]) if len(above) else None


def tags(pr):
    t = dict(pr.get('format', {}).get('tags', {}) or {})
    for s in pr.get('streams', []):
        for k, v in (s.get('tags', {}) or {}).items():
            t.setdefault('stream:' + k, v)
    return t


def has(t, keys):
    return [k for k in t if k.split(':')[-1] in keys]


def main():
    label, out, ref = sys.argv[1:4]
    results = Path(sys.argv[4]) if len(sys.argv) > 4 else Path('results.jsonl')
    po, pr = probe(out), probe(ref)
    ao = next(s for s in po['streams'] if s['codec_type'] == 'audio')
    ar = next(s for s in pr['streams'] if s['codec_type'] == 'audio')
    row = {
        'label': label, 'file': Path(out).name, 'ref': Path(ref).name,
        'bytes': int(po['format']['size']), 'md5': hashlib.md5(Path(out).read_bytes()).hexdigest(),
        'format': po['format']['format_name'], 'codec': ao['codec_name'], 'profile': ao.get('profile'),
        'sample_rate': int(ao['sample_rate']), 'channels': ao['channels'],
        'bit_rate': int(ao['bit_rate']) if ao.get('bit_rate') else None,
        'format_bit_rate': int(po['format']['bit_rate']) if po['format'].get('bit_rate') else None,
        'duration': float(po['format'].get('duration') or ao.get('duration') or 0),
        'video_streams': sum(1 for s in po['streams'] if s['codec_type'] == 'video'),
    }
    pk_o, pk_r = packets(out), packets(ref)
    same = sum(1 for x, y in zip(pk_o, pk_r) if x == y)
    row.update(packets_out=len(pk_o), packets_ref=len(pk_r), packets_same=same,
               packets_same_set=len(set(pk_o) & set(pk_r)))
    xo, xr = pcm(out), pcm(ref)
    row['pcm_identical'] = bool(xo.shape == xr.shape and np.array_equal(xo, xr))
    row['length_diff_ms'] = round((len(xo) - len(xr)) / SR * 1000, 2)
    lag = lag_samples(xr, xo)
    row['lag_ms'] = round(lag / SR * 1000, 2)
    if lag >= 0:
        a, b = xr, xo[lag:]
    else:
        a, b = xr[-lag:], xo
    n = min(len(a), len(b))
    a, b = a[:n], b[:n]
    noise = np.sum((a - b) ** 2)
    row['snr_db'] = None if noise == 0 else round(10 * np.log10(np.sum(a ** 2) / noise), 2)
    fr, pr_ = spectrum(xr)
    fo, po_ = spectrum(xo)
    hi = fr >= 16000
    row['hf16k_rel_db'] = round(10 * np.log10(po_[hi].sum() / pr_[hi].sum()), 2)
    row['cutoff_hz'] = cutoff(fo, po_)
    row['cutoff_ref_hz'] = cutoff(fr, pr_)
    lo, lr = loudness(out), loudness(ref)
    row['lufs'] = lo
    row['lufs_diff'] = None if lo is None or lr is None else round(lo - lr, 2)
    t = tags(po)
    row['tags'] = t
    row['date_tags'] = has(t, DATE_KEYS)
    row['location_tags'] = has(t, LOC_KEYS)
    row['make_tags'] = has(t, MAKE_KEYS)
    with results.open('a') as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + '\n')
    brief = {k: row[k] for k in ('label', 'bytes', 'format', 'codec', 'bit_rate', 'sample_rate', 'channels',
                                 'duration', 'packets_same', 'packets_ref', 'pcm_identical', 'lag_ms',
                                 'length_diff_ms', 'snr_db', 'hf16k_rel_db', 'cutoff_hz', 'lufs_diff',
                                 'date_tags', 'location_tags', 'make_tags')}
    print(json.dumps(brief, ensure_ascii=False))


if __name__ == '__main__':
    main()
