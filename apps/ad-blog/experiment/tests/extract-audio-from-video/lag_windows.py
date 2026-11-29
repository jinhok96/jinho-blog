#!/usr/bin/env python3
"""구간(2초)마다 원본과 결과의 지연(ms)을 교차 상관으로 재서 어긋남이 일정한지(앞이 잘림) 중간에 바뀌는지 봄.
/tmp/charts/bin/python -I lag_windows.py OUT REF"""
import sys, subprocess
import numpy as np
from scipy import signal
SR = 44100
def pcm(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype='<f4').astype(np.float64)
o, r = pcm(sys.argv[1]), pcm(sys.argv[2])
W, M = 2 * SR, SR // 5
out = []
for s in range(M, len(r) - W - M, W):
    a = r[s:s + W]
    b = o[max(0, s - M): s + W + M]
    c = signal.correlate(b, a, mode='valid', method='fft')
    lag = int(np.argmax(c)) - (s - max(0, s - M))
    seg = o[s + lag: s + lag + W]
    corr = float(np.corrcoef(a, seg)[0, 1]) if len(seg) == W else None
    out.append((round(s / SR, 1), round(lag / SR * 1000, 2), round(corr, 4) if corr else None))
print(out)
