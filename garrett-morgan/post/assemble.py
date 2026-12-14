#!/usr/bin/env python3
"""Puts the graded frames, the mixed audio and the captions together.

usage: assemble.py FRAMES_DIR MIX_WAV OUT_DIR NAME
Writes NAME.mp4 (1080x1920 with captions), NAME-no-captions.mp4, NAME-phone.mp4 and NAME-no-captions-phone.mp4 (720x1280).
"""
import json, os, re, subprocess, sys
G = '/home/user/gm3'
frames, mix, out, name = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
tl = json.load(open(f'{G}/timeline.json')); words = json.load(open(f'{G}/words.json')); N = round(tl['dur'] * tl['fps'])
missing = [f for f in range(1, N + 1) if not os.path.exists(f'{frames}/f_{f:04d}.jpg')]
if missing: sys.exit(f'{len(missing)} frames are missing, first {missing[:5]}')
chunks = []
for t0, k, t1 in tl['lines']:
    ws = words[k]; cur = []
    for i, (w, ts) in enumerate(ws):
        if cur and len(' '.join(cur + [w])) > 15: chunks.append((cs, ts, ' '.join(cur).upper())); cur = []
        if not cur: cs = ts
        cur.append(w)
        if len(cur) >= 3 or w[-1] in '.,?!' or i == len(ws) - 1:
            end = ws[i + 1][1] if i + 1 < len(ws) else t1 + 0.15
            chunks.append((cs, end, ' '.join(cur).upper())); cur = []
os.makedirs(f'{G}/cap', exist_ok=True); cap = []
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for i, (a, b, s) in enumerate(chunks):
    p = f'{G}/cap/c{i:03d}.txt'; open(p, 'w').write(s.replace('%', '%%'))
    hl = 'yellow' if re.search(r'YELLOW|AMBER|MORGAN|HOOD|STOP|GAS|AGAIN|BEHOLD', s) else 'white'
    fs = f"if(lt(t-{a:.3f},0.08),62+150*(t-{a:.3f}),74)"      # small pop-in
    cap.append(f"drawtext=fontfile={FONT}:textfile={p}:fontsize='{fs}':fontcolor={hl}:borderw=9:bordercolor=black:shadowx=0:shadowy=5:"
               f"shadowcolor=black@0.5:x=(w-text_w)/2:y=h*0.70-text_h/2:enable='between(t,{a:.2f},{b - 0.02:.2f})'")
base = ['unsharp=3:3:0.3', 'noise=alls=2:allf=t', 'vignette=PI/5']
def run(path, captions, phone):
    filt = base + (cap if captions else []) + (['scale=720:1280:flags=lanczos'] if phone else [])
    fp = f'{G}/filt_{os.path.basename(path)}.txt'; open(fp, 'w').write(','.join(filt))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(tl['fps']), '-i', f'{frames}/f_%04d.jpg', '-i', mix, '-frames:v', str(N),
           '-filter_complex_script', fp, '-c:v', 'libx264', '-pix_fmt', 'yuv420p']
    cmd += (['-crf', '23', '-maxrate', '2700k', '-bufsize', '5400k', '-preset', 'slow', '-c:a', 'aac', '-b:a', '128k'] if phone
            else ['-crf', '19', '-maxrate', '16M', '-bufsize', '32M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k'])
    subprocess.run(cmd + ['-movflags', '+faststart', '-shortest', path], check=True)
    print('wrote', path, os.path.getsize(path) // 1000000, 'MB', flush=True)
run(f'{out}/{name}.mp4', True, False); run(f'{out}/{name}-no-captions.mp4', False, False)
run(f'{out}/{name}-phone.mp4', True, True); run(f'{out}/{name}-no-captions-phone.mp4', False, True)
