# frame-to-frame check on the assembled sequence: black/white frames, brightness jumps, big pixel jumps between neighbours
import subprocess, sys, numpy as np
src = sys.argv[1]; W, H = 108, 192
p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', src, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True)
v = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
m = v.mean((1, 2)); d = np.abs(np.diff(v, axis=0)).mean((1, 2))
print('frames', len(v))
for i in range(len(v)):
    if m[i] < 6 or m[i] > 235: print('dark/white frame', i + 1, round(m[i], 1))
for i in range(1, len(d) - 1):
    # a spike: this step much bigger than both neighbours (a pop or one-frame glitch), not a cut that stays
    if d[i] > 18 and d[i] > 3 * d[i - 1] and d[i] > 3 * d[i + 1]: print('jump', i + 1, '->', i + 2, round(d[i], 1), round(d[i - 1], 1), round(d[i + 1], 1))
    if d[i] > 10 and d[i + 1] > 10 and np.abs(v[i] - v[i + 2]).mean() < 0.4 * d[i]: print('one-frame flicker at', i + 2, round(d[i], 1))
bad = sum(1 for i in range(len(v)) if m[i] < 2 or m[i] > 250)
if len(v) == 0 or bad: sys.exit(f'{bad} blank frames found' if bad else 'no frames read')
print('glitch check done')
