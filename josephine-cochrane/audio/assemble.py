# assembly: render/A + render/B frames -> 30 fps MP4 with audio/mix.wav, captions optional
# usage: assemble.py preview OUTFILE            odd frames only (low-res preview), 720x1280 with captions
#        assemble.py hd OUTDIR NAME             every frame: NAME.mp4 + NAME-no-captions.mp4 (1080x1920) and -phone copies (720x1280)
import json, subprocess, os, re, sys, glob
FPS = int(os.environ.get('FPS', 30)); F = lambda s: round(s * FPS) + 1
G = '/home/user/cj'; words = json.load(open(f'{G}/audio/words.json'))
seq = f'{G}/seq'; os.makedirs(seq, exist_ok=True); [os.remove(p) for p in glob.glob(f'{seq}/*')]
k = 0
STEP = 2 if sys.argv[1] == 'preview' else 1
for f in range(1, F(58.08) + 1, STEP):
    sc = 'A' if f <= F(41.84) else 'B'; p = f'{G}/render/{sc}/f_{f:04d}.png'
    if not os.path.exists(p): sys.exit(f'missing {p}')
    os.symlink(p, f'{seq}/s_{k:04d}.png'); k += 1
MERGE = [(('Eighteen', 'eighty-six:'), '1886:'), (('eighteen', 'ninety-three'), '1893'), (('fifteen', 'hundred', 'dollars...'), '$1,500…'),
         (('fifteen', 'hundred', 'dollars…'), '$1,500…'), (('Missus', 'Cochran!'), 'Mrs. Cochrane!')]
chunks = []
for lid, ws in words.items():
    end = ws[-1][1]; ws = ws[:-1]; i = 0; out = []
    while i < len(ws):
        for src, dst in MERGE:
            if tuple(w for w, _ in ws[i:i + len(src)]) == src: out.append([dst, ws[i][1]]); i += len(src); break
        else: out.append(ws[i]); i += 1
    cur = []; cs = 0
    for i, (w, ts) in enumerate(out):
        if cur and len(' '.join(cur + [w])) > 16: chunks.append((cs, ts, ' '.join(cur))); cur = []
        if not cur: cs = ts
        cur.append(w)
        if len(cur) >= 3 or w[-1] in '.,?!:…' or i == len(out) - 1:
            e = out[i + 1][1] if i + 1 < len(out) else end + 0.15
            chunks.append((cs, e, ' '.join(cur))); cur = []
os.makedirs(f'{G}/cap', exist_ok=True); cap = []
for i, (a, b, s) in enumerate(chunks):
    s = s.upper().replace('...', '…'); p = f'{G}/cap/c{i:03d}.txt'; open(p, 'w').write(s.replace('%', '%%'))
    hl = 'yellow' if re.search(r'DISHWASHER|CHIP|MACHINE|PATENT|1886|1893|KITCHENAID|PRIZE|MYSELF|WELCOME', s) else 'white'
    fs = f"if(lt(t-{a:.3f},0.08),62+150*(t-{a:.3f}),74)"
    cap.append(f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:textfile={p}:fontsize='{fs}':fontcolor={hl}:borderw=9:bordercolor=black:shadowx=0:shadowy=5:shadowcolor=black@0.5:x=(w-text_w)/2:y=h*0.70-text_h/2:enable='between(t,{a:.2f},{b - 0.02:.2f})'")
def run(out, captions, phone):
    filt = ([f'fps={FPS}'] if STEP == 2 else []) + ['scale=1080:1920:flags=lanczos', 'eq=contrast=1.06:saturation=1.08', 'unsharp=5:5:0.6', 'noise=alls=2:allf=t', 'vignette=PI/5']
    if captions: filt += cap
    if phone: filt.append('scale=720:1280:flags=lanczos')
    fp = f'{G}/filt_{os.path.basename(out)}.txt'; open(fp, 'w').write(','.join(filt))
    q = ['-crf', '21', '-maxrate', '3000k', '-bufsize', '6000k', '-preset', 'slow', '-b:a', '160k'] if phone else ['-crf', '19', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'medium', '-b:a', '192k']
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-framerate', str(FPS / STEP), '-i', f'{seq}/s_%04d.png', '-i', f'{G}/audio/mix.wav', '-filter_complex', ','.join(filt),
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', *q, '-movflags', '+faststart', '-shortest', out]
    subprocess.run(cmd, check=True); print('wrote', out, os.path.getsize(out) // 100000 / 10, 'MB')
print(len(chunks), 'captions')
if sys.argv[1] == 'preview': run(sys.argv[2], True, True)
else:
    d, n = sys.argv[2], sys.argv[3]; os.makedirs(d, exist_ok=True)
    run(f'{d}/{n}.mp4', True, False); run(f'{d}/{n}-no-captions.mp4', False, False)
    run(f'{d}/{n}-phone.mp4', True, True); run(f'{d}/{n}-no-captions-phone.mp4', False, True)
