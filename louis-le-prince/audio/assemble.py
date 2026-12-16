# assembly: render/A + render/B frames -> MP4 with audio/mix.wav, captions optional
# usage: assemble.py preview OUTFILE            odd frames only (low-res preview), 720x1280 with captions
#        assemble.py hd OUTDIR NAME             every frame: NAME.mp4 + NAME-no-captions.mp4 (1080x1920) and -phone copies (720x1280)
# The look (contrast, saturation, sharpening, film grain, vignette) and the captions are drawn here in Python,
# so ffmpeg only encodes plain frames. ffmpeg 8 on GitHub's runners crashed (SIGSEGV) running the old filter chain.
import json, subprocess, os, re, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
FPS = int(os.environ.get('FPS', 30)); F = lambda s: round(s * FPS) + 1
G = '/home/user/cj'; words = json.load(open(f'{G}/audio/words.json'))
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W, H, PW, PH = 1080, 1920, 720, 1280
seq = f'{G}/seq'; os.makedirs(seq, exist_ok=True); [os.remove(p) for p in glob.glob(f'{seq}/*')]
k = 0
STEP = 2 if sys.argv[1] == 'preview' else 1
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from timeline import END
SEG = [('S', 1, 250), ('G', 251, 1080), ('T', 1081, 1400), ('P', 1401, 1770), ('E', 1771, 2100), ('C', 2101, 2590), ('P', 2651, 2926)]
BLACK = f'{G}/render/black.png'
if not os.path.exists(BLACK): Image.new('RGB', (W, H)).save(BLACK)
for f in range(1, F(END) + 1, STEP):
    sc = next((n for n, a, b in SEG if a <= f <= b), None)
    p = f'{G}/render/{sc}/f_{f:04d}.png' if sc else BLACK
    if not os.path.exists(p): sys.exit(f'missing {p}')
    os.symlink(p, f'{seq}/s_{k:04d}.png'); k += 1
NFR = k
MERGE = []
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
CAPS = []
for a, b, s in chunks:
    s = s.upper().replace('...', '…')
    hl = (255, 255, 0) if re.search(r'MOVIES|NEVER|EMPTY|FIRST|EDISON|CREDIT|SHOT|DEAD|TRAIN', s) else (255, 255, 255)
    CAPS.append((a, b - 0.02, s, hl))

# vignette (ffmpeg vignette=PI/5: cos(angle * r / r_max)^4 on luma) and a fixed grain seed per frame
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.hypot(xx - W / 2 + 0.5, yy - H / 2 + 0.5) / np.hypot(W / 2, H / 2)
VIG = (np.cos(np.pi / 5 * r) ** 4).astype(np.float32)
_fonts = {}
def font(sz):
    if sz not in _fonts: _fonts[sz] = ImageFont.truetype(FONT, sz)
    return _fonts[sz]

def ramp(t, a, b, fi=0.15, fo=0.15):
    if t < a or t > b: return 0.0
    return min(1.0, (t - a) / fi if fi else 1.0, (b - t) / fo if fo else 1.0)
FILM = (13.72, 16.55)                 # through Le Prince's lens: his 1888 film, sepia, flicker, scratches, dust
DARK = [(27.35, 28.0, 0.6, 0.0), (28.0, 28.3, 0.0, 0.3), (51.8, 53.0, 0.0, 0.0), (53.0, 53.35, 0.0, 0.35), (57.55, END, 0.35, 0.0)]   # fades to black
WHITE = [(4.76, 5.0, 0.24, 0.0)]                                                     # the white flash from Dijon into the garden
def film(im, t, i, k):
    a = np.asarray(im, np.float32); y = a.mean(axis=2) * (0.9 + 0.12 * np.random.default_rng(i * 7).random())     # flicker
    sep = np.dstack([y * 1.07 + 12, y * 0.9 + 6, y * 0.68]).clip(0, 255)
    rr = np.random.default_rng(int(t * 18))   # 18 frames a second, like his camera
    for _ in range(rr.integers(1, 4)):
        x = rr.integers(0, W); sep[:, max(0, x - 1):x + 2] = sep[:, max(0, x - 1):x + 2] * 0.55 + 140 * 0.45   # scratches
    for _ in range(rr.integers(4, 12)):
        x, yy0 = rr.integers(0, W), rr.integers(0, H); r_ = rr.integers(2, 7); sep[max(0, yy0 - r_):yy0 + r_, max(0, x - r_):x + r_] *= 0.3   # dust
    gate = (np.cos(np.pi / 2.6 * r) ** 6)[..., None]                                                  # dark round gate
    sep = sep * gate
    out = a * (1 - k) + sep * k
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))
TITLE = (57.9, END)
def title(im, t):
    k = ramp(t, *TITLE, fi=0.35, fo=0.0)
    if k <= 0: return im
    d = ImageDraw.Draw(im, 'RGBA'); al = int(255 * k)
    for s_, sz, yc, col in (('LOUIS LE PRINCE', 92, 0.45, (240, 228, 200)), ('Vanished 16 September 1890', 46, 0.52, (200, 190, 170)), ('Never found.', 46, 0.565, (200, 190, 170))):
        fnt = font(sz); x0, y0, x1, y1 = d.textbbox((0, 0), s_, font=fnt)
        d.text(((W - (x1 - x0)) / 2 - x0, H * yc - (y1 - y0) / 2 - y0), s_, font=fnt, fill=(*col, al))
    return im

def grade(i):
    im = Image.open(f'{seq}/s_{i:04d}.png').convert('RGB')
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    t = i * STEP / FPS
    kf = ramp(t, *FILM)
    if kf > 0: im = film(im, t, i, kf)
    ycc = np.asarray(im.convert('YCbCr'), np.float32)
    y = ycc[..., 0]
    blur = np.asarray(Image.fromarray(np.clip(y, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)
    y = (y - 128) * 1.06 + 128                     # contrast 1.06
    y = y + 0.6 * (y - ((blur - 128) * 1.06 + 128))  # unsharp 5x5, amount 0.6
    y = y * VIG                                     # vignette
    y = y + np.random.default_rng(i).uniform(-2, 2, y.shape).astype(np.float32)  # light film grain, changes every frame
    c = (ycc[..., 1:] - 128) * 1.08 + 128           # saturation 1.08
    out = np.dstack([y, c]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(out, 'YCbCr').convert('RGB')
    dk = max([ramp(t, a, b, fi, fo) for a, b, fi, fo in DARK] + [0.0])
    if dk > 0: im = Image.fromarray((np.asarray(im, np.float32) * (1 - dk)).astype(np.uint8))
    wk = max([ramp(t, a, b, fi, fo) for a, b, fi, fo in WHITE] + [0.0])
    if wk > 0: a = np.asarray(im, np.float32); im = Image.fromarray((a + (226 - a) * wk ** 1.5).clip(0, 255).astype(np.uint8))
    return title(im, t)

def caption(im, t):
    for a, b, s, col in CAPS:
        if a <= t <= b:
            sz = int(round(62 + 150 * (t - a))) if t - a < 0.08 else 74
            im = im.copy(); d = ImageDraw.Draw(im, 'RGBA'); fnt = font(sz)
            x0, y0, x1, y1 = d.textbbox((0, 0), s, font=fnt)
            x = (W - (x1 - x0)) / 2 - x0; y = H * 0.70 - (y1 - y0) / 2 - y0
            d.text((x, y + 5), s, font=fnt, fill=(0, 0, 0, 128), stroke_width=9, stroke_fill=(0, 0, 0, 128))
            d.text((x, y), s, font=fnt, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
    return im

def frame(i):
    t = i * STEP / FPS
    base = grade(i); cap = caption(base, t)
    small = lambda im: im.resize((PW, PH), Image.LANCZOS).tobytes()
    if STEP == 2: return [small(cap)]
    return [cap.tobytes(), base.tobytes(), small(cap), small(base)]

def encoder(out, phone, plain=False):
    w, h = (PW, PH) if phone else (W, H)
    q = ['-crf', '21', '-maxrate', '3000k', '-bufsize', '6000k', '-preset', 'slow', '-b:a', '160k'] if phone else ['-crf', '19', '-maxrate', '14M', '-bufsize', '28M', '-preset', 'medium', '-b:a', '192k']
    if plain: q = ['-crf', '21' if phone else '19', '-b:a', '160k']   # second try: plainest x264 settings
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-framerate', str(FPS), '-i', '-',
           '-i', f'{G}/audio/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', *q, '-movflags', '+faststart', '-shortest', out]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)

def make(outs, plain):
    encs = [encoder(o, ph, plain) for o, ph, _ in outs]; alive = [True] * len(encs)
    BATCH = 16
    with Pool(max(1, (os.cpu_count() or 2) - 1)) as pool:
        for lo in range(0, NFR, BATCH):
            for res in pool.map(frame, range(lo, min(NFR, lo + BATCH))):
                for _ in range(STEP):
                    for j, (o, ph, slot) in enumerate(outs):
                        if not alive[j]: continue
                        try: encs[j].stdin.write(res[slot])
                        except BrokenPipeError: alive[j] = False; print('ffmpeg stopped early for', o)
            if lo % 400 == 0: print('frame', lo, flush=True)
    failed = []
    for j, ((o, ph, slot), e) in enumerate(zip(outs, encs)):
        try: e.stdin.close()
        except BrokenPipeError: pass
        rc = e.wait()
        if rc or not alive[j] or not os.path.exists(o): print('ffmpeg failed for', o, 'code', rc); failed.append((o, ph, slot))
        else: print('wrote', o, os.path.getsize(o) // 100000 / 10, 'MB')
    return failed

print(len(chunks), 'captions,', NFR, 'frames')
if sys.argv[1] == 'preview': outs = [(sys.argv[2], True, 0)]
else:
    d, n = sys.argv[2], sys.argv[3]; os.makedirs(d, exist_ok=True)
    outs = [(f'{d}/{n}.mp4', False, 0), (f'{d}/{n}-no-captions.mp4', False, 1), (f'{d}/{n}-phone.mp4', True, 2), (f'{d}/{n}-no-captions-phone.mp4', True, 3)]
failed = make(outs, False)
if failed: print('trying again with plain encoder settings'); failed = make(failed, True)
sys.exit(1 if failed else 0)
