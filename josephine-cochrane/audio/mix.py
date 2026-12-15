# Josephine Cochrane short: score + sound effects (all synthesized), then the Cartesia voices on top
import numpy as np, soundfile as sf, json
SR = 44100; D = 58.1; N = int(SR * D); rng = np.random.default_rng(11)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vo = np.zeros(N)
def env(n, a, r):
    e = np.ones(n); a = int(a * SR); r = int(r * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[n - r:] *= np.linspace(1, 0, r)
    return e
def put(buf, t, x, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[: N - i]
    if buf.ndim == 1: buf[i:i + len(x)] += x * gain
    else: buf[i:i + len(x), 0] += x * gain * (1 - pan); buf[i:i + len(x), 1] += x * gain * (1 + pan)
def onepole(x, a):
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def lpf(x, cut):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / cut) ** 4); return np.fft.irfft(X, len(x))
def hpf(x, cut):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (cut / np.maximum(f, 1)) ** 4); return np.fft.irfft(X, len(x))
def noise(d): return rng.standard_normal(int(d * SR))
def tone(fr, d, wave='sine'):
    t = np.arange(int(d * SR)) / SR
    if wave == 'saw': return 2 * ((t * fr) % 1) - 1
    if wave == 'tri': return 2 * np.abs(2 * ((t * fr) % 1) - 1) - 1
    return np.sin(2 * np.pi * fr * t)
def note(m): return 440 * 2 ** ((m - 69) / 12)
def tk_(d): return np.arange(int(d * SR)) / SR
# ---------------- sound effects
def whoosh(t, d, gain=0.35, up=True):
    x = noise(d); n = len(x); X = np.zeros(n)
    for j, seg in enumerate(np.array_split(np.arange(n), 24)):
        c = 300 + 3800 * ((j / 24) if up else (1 - j / 24)); X[seg] = lpf(x, c)[seg]
    put(sfx, t, X * np.sin(np.linspace(0, np.pi, n)) ** 2, gain, 0.4 if up else -0.4)
def boom(t, g=1.0):
    d = 3.5; tk = tk_(d)
    x = lpf(noise(d), 180) * np.exp(-tk * 1.4) * 3 + np.sin(2 * np.pi * (38 + 40 * np.exp(-tk * 6)) * tk) * np.exp(-tk * 2)
    x += hpf(noise(d), 2000) * np.exp(-tk * 6) * 0.5; put(sfx, t, x, 0.55 * g)
def thud(t, g=0.5): tk = tk_(0.4); put(sfx, t, (np.sin(2 * np.pi * 70 * tk) + lpf(noise(0.4), 300)) * np.exp(-tk * 14), g)
def step(t, g=0.18, pan=0): tk = tk_(0.12); put(sfx, t, lpf(noise(0.12), 900) * np.exp(-tk * 40), g, pan)
def cough(t, g=0.35, pan=0):
    for k in range(3):
        tk = tk_(0.16); x = lpf(noise(0.16), 1400) * np.exp(-tk * 18) * (1 + np.sin(2 * np.pi * 140 * tk)); put(sfx, t + k * 0.24, x, g * (1 - k * 0.2), pan)
def drip(t): tk = tk_(0.2); put(sfx, t, np.sin(2 * np.pi * (900 + 1200 * np.exp(-tk * 40)) * tk) * np.exp(-tk * 30), 0.05, rng.uniform(-0.6, 0.6))
def hiss(t0, t1, g): x = hpf(lpf(noise(t1 - t0), 5000), 1500) * env(int((t1 - t0) * SR), 0.4, 0.6); put(sfx, t0, x, g)
def rumble(t0, t1, g, cut=250): x = lpf(noise(t1 - t0), cut) * env(int((t1 - t0) * SR), 0.4, 0.6); put(sfx, t0, x, g)
def crowd(t0, t1, g):
    d = t1 - t0; x = np.zeros(int(d * SR))
    for k in range(10): x += lpf(noise(d), 700) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(0.3, 1.2) * np.arange(len(x)) / SR + k))
    put(sfx, t0, x * env(len(x), 0.5, 0.7) / 10, g)
def clap(t0, t1, g):
    for k in range(int((t1 - t0) * 45)):
        tt = t0 + rng.uniform(0, t1 - t0); tk = tk_(0.05); put(sfx, tt, hpf(noise(0.05), 900) * np.exp(-tk * 90), g, rng.uniform(-0.7, 0.7))
def bell(t, g=0.2):
    tk = tk_(2.5); x = sum(np.sin(2 * np.pi * f * tk) * a for f, a in ((880, 1), (1320, 0.5), (2210, 0.3))) * np.exp(-tk * 2.2); put(sfx, t, x, g)
def click(t, g=0.3): tk = tk_(0.05); put(sfx, t, hpf(noise(0.05), 2500) * np.exp(-tk * 120), g)
def ding(t, g=0.25): tk = tk_(1.2); put(sfx, t, (np.sin(2 * np.pi * 1568 * tk) + 0.4 * np.sin(2 * np.pi * 2350 * tk)) * np.exp(-tk * 4), g)
def flashpop(t, g=0.3):  # old magnesium flash: pop + fizz
    tk = tk_(0.5); put(sfx, t, (hpf(noise(0.5), 1200) * np.exp(-tk * 12) + lpf(noise(0.5), 400) * np.exp(-tk * 40) * 2), g, rng.uniform(-0.3, 0.3))
def screech(t, d, g=0.15, f0=2300):
    tk = tk_(d); fr = f0 + 220 * np.sin(2 * np.pi * 9 * tk) - 500 * tk / d
    x = np.sin(2 * np.pi * np.cumsum(fr) / SR) + 0.3 * hpf(noise(d), 3000); put(sfx, t, x * env(len(x), 0.03, 0.25), g)
def horn(t, d, fs, g=0.04, pan=0.4): x = sum(tone(f, d, 'saw') for f in fs) * env(int(d * SR), 0.01, 0.08); put(sfx, t, lpf(x, 2200), g, pan)
def shimmer(t, g=0.12):
    for i, f in enumerate((2093, 2637, 3136, 4186)): tk = tk_(1.5); put(sfx, t + i * 0.04, np.sin(2 * np.pi * f * tk) * np.exp(-tk * 3), g / 2)
def clank(t, g=0.3):
    tk = tk_(0.9); x = sum(np.sin(2 * np.pi * f * tk) * a for f, a in ((310, 1), (697, 0.6), (1181, 0.4))) * np.exp(-tk * 6) + lpf(noise(0.9), 500) * np.exp(-tk * 20)
    put(sfx, t, x, g)


# ---------------- instruments
def pluck(m, t, d=0.6, g=0.3, pan=0.0, bright=1.0):
    tk = tk_(d); f = note(m); x = sum(np.sin(2 * np.pi * f * k * tk) * (bright ** (k - 1)) / k for k in range(1, 6))
    put(mus, t, x * np.exp(-tk * 7) * env(len(tk), 0.004, 0.05), g * 0.25, pan)
def mbox(m, t, g=0.3, pan=0.0):
    tk = tk_(2.0); f = note(m); x = np.sin(2 * np.pi * f * tk) + 0.25 * np.sin(2 * np.pi * f * 3.01 * tk) * np.exp(-tk * 6)
    put(mus, t, x * np.exp(-tk * 2.2) * env(len(tk), 0.003, 0.2), g * 0.22, pan)
def piano(m, t, d=1.2, g=0.3, pan=0.0):
    tk = tk_(d); f = note(m); x = sum(np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * tk) * np.exp(-tk * (2 + k)) / k ** 1.3 for k in range(1, 7))
    put(mus, t, x * env(len(tk), 0.003, 0.15), g * 0.3, pan)
def brass(t, d, chord, g=0.3):
    x = np.zeros(int(d * SR))
    for m in chord:
        for det in (-0.15, 0.15): x += tone(note(m) * (1 + det / 100), d, 'saw')
    tk = tk_(d); x = lpf(x, 2600) * env(len(x), 0.06, 0.35) * (0.8 + 0.2 * np.exp(-tk * 3)); put(mus, t, x, g * 0.05)
def timp(t, g=0.4, m=41):
    tk = tk_(1.6); x = np.sin(2 * np.pi * note(m) * (1 + 0.06 * np.exp(-tk * 12)) * tk) * np.exp(-tk * 2.5) + lpf(noise(1.6), 200) * np.exp(-tk * 18) * 0.6
    put(mus, t, x, g)
def roll(t0, t1, g=0.12, m=41):
    for k in range(int((t1 - t0) * 16)): tt = t0 + k / 16; timp(tt, g * (0.4 + 0.6 * (tt - t0) / (t1 - t0)), m)
def strings(t0, t1, chord, g, cut=1600, a=0.6, r=0.8):
    d = t1 - t0; x = np.zeros(int(d * SR)); tk = tk_(d)
    for m in chord:
        for det in (-0.2, 0.0, 0.2): x += tone(note(m) * (1 + det / 100) * (1 + 0.002 * np.sin(2 * np.pi * 5.2 * tk)), d, 'saw')
    put(mus, t0, lpf(x, cut) * env(len(x), a, r), g * 0.03)
F_, Bb, C7, Dm, Gm, Am = [53, 57, 60], [46, 50, 53], [48, 52, 55, 58], [50, 53, 57], [43, 46, 50], [45, 48, 52]
def waltz(t0, t1, bpm, chords, g=0.3, melody=None):
    b = 60 / bpm; t = t0; i = 0
    while t < t1 - 0.05:
        c = chords[i % len(chords)]
        pluck(c[0] - 12, t, 0.7, g * 1.2, -0.2)
        for k in (1, 2):
            if t + k * b < t1: [pluck(m, t + k * b, 0.35, g * 0.55, 0.25) for m in c]
        t += 3 * b; i += 1
    if melody:
        for (bt, m, ln) in melody:
            if t0 + bt * b < t1: piano(m, t0 + bt * b, ln * b + 0.4, g * 1.1, 0.1)

# ---------------- music
# 0-4.27 sunny kitchen waltz, cut by the crash
waltz(0.0, 4.25, 132, [F_, C7, F_, Bb], 0.32, [(0, 72, 2), (2, 69, 1), (3, 70, 2), (5, 67, 1), (6, 72, 2), (8, 77, 1), (9, 76, 3)])
mbox(84, 4.25, 0.25)                                                                       # the "uh oh" ping as the plate falls
# 4.5-9.0 comic pizzicato under the argument and the apology
for k, m in enumerate((65, 64, 62, 60, 58)): pluck(m, 6.9 + k * 0.38, 0.5, 0.35, -0.1)
pluck(41, 8.8, 0.9, 0.4)
# 9.1-13.4 the waltz again, in minor, quieter (it keeps happening)
waltz(9.2, 13.4, 120, [Dm, Gm, C7, F_], 0.2)
# 13.5-17.3 she decides: strings swell, timpani roll, hit on the wipe
strings(13.5, 17.2, Dm, 0.5); strings(15.0, 17.3, Bb, 0.55, 2200); roll(15.6, 17.0, 0.14); timp(17.0, 0.55, 38)
# 17.4-23.6 the husband: slow music box in D minor
mel = [62, 65, 69, 67, 65, 64, 62, 60, 62, 65, 64, 62, 61, 62]
for k, m in enumerate(mel): mbox(m + 12, 17.6 + k * 0.42, 0.28, 0.15 * np.sin(k))
strings(17.5, 23.9, [38, 50, 53, 57], 0.35, 900, 1.2, 1.2)
strings(23.0, 24.2, [41, 53, 57, 60], 0.35, 1100, 0.3, 0.6)                                  # lift as she decides to sell her skills
# 23.8-31.0 workshop montage: busy pizzicato ostinato in F
b = 60 / 120; t = 23.8; pat = [53, 60, 57, 60, 55, 60, 58, 60]
while t < 30.9:
    for k, m in enumerate(pat):
        if t + k * b / 2 < 30.9: pluck(m + (0 if int((t - 23.8) / 4) % 2 == 0 else -2), t + k * b / 2, 0.3, 0.26, 0.3 if k % 2 else -0.3, 0.8)
    pluck(41 if int((t - 23.8) / 2) % 2 == 0 else 46, t, 0.8, 0.35); t += 4 * b
for tt in np.arange(23.8, 30.9, 1.0): click(tt + 0.5, 0.08)                                  # light snare-like ticks
# 31.0-33.8 "Turn it!": drum roll building
roll(31.6, 33.7, 0.16, 43); strings(31.1, 33.9, C7, 0.45, 2500, 0.4, 0.2)
# 33.8-41.0 the machine runs: chugging pulse, tension, then triumph
for k, tt in enumerate(np.arange(33.85, 40.2, 0.25)): pluck(41 if k % 4 < 2 else 48, tt, 0.25, 0.32, 0, 0.7)
strings(33.8, 38.4, [41, 48, 53, 57], 0.35, 1400)
for tt in (38.42, 39.05, 39.6): timp(tt, 0.45, 41)                                        # "Not... one... chip."
brass(40.55, 1.5, [53, 57, 60, 65], 0.55); strings(40.5, 41.9, [53, 57, 60, 65], 0.6, 3000, 0.1, 0.6); timp(40.55, 0.6, 41)
# 41.8-47.3 the 1893 World's Fair: fanfare and a distant band
brass(42.0, 0.35, [60, 64, 67], 0.5); brass(42.4, 0.35, [60, 64, 67], 0.5); brass(42.8, 1.6, [65, 69, 72], 0.6); timp(42.8, 0.5, 41)
brass(44.5, 2.0, [58, 62, 65, 70], 0.45); timp(44.5, 0.4, 46)
waltz(44.6, 47.3, 132, [F_, C7], 0.16)
# 47.5 the prize: shimmer and a big chord
brass(47.55, 2.2, [53, 57, 60, 65, 69], 0.6); timp(47.55, 0.6, 41)
# 48.9-58.1 bright waltz to the end, dips under her last line, final chord
waltz(49.9, 55.9, 138, [F_, Bb, C7, F_], 0.26, [(0, 72, 2), (2, 74, 1), (3, 76, 2), (5, 77, 1), (6, 79, 3), (9, 77, 2), (11, 76, 1), (12, 74, 3), (15, 72, 3)])
piano(65, 56.9, 1.4, 0.35); piano(69, 56.9, 1.4, 0.3)
brass(57.25, 0.85, [53, 57, 60, 65], 0.55); timp(57.25, 0.5, 41); piano(77, 57.25, 0.85, 0.4)

# continuous soft pad under everything, so music never drops out between the score's moments (kept low: narration comes first)
def pad(t0, t1, chords, g=0.16, step=2.0):
    t = t0; i = 0
    while t < t1 - 0.2:
        e = t1 if t1 - (t + step) < 0.8 else t + step; d = min(t1, e + 0.35) - t
        strings(t, t + d, [m + 12 for m in chords[i % len(chords)]], g, 900, min(0.45, d * 0.35), min(0.55, d * 0.35)); t = e; i += 1
pad(0.0, 4.2, [F_, Bb, F_, C7])
pad(4.7, 9.15, [Dm, Bb, Gm, C7], 0.13)
pad(9.15, 13.6, [Dm, Gm, C7, F_], 0.13)
pad(23.8, 31.1, [F_, Bb], 0.12)
pad(41.9, 49.9, [F_, Bb, C7, F_], 0.15)
pad(49.9, 57.3, [F_, Bb, C7, F_], 0.15)

# ---------------- sound effects
def scrub(t0, t1, g=0.08):
    for tt in np.arange(t0, t1, 0.32): tk = tk_(0.25); put(sfx, tt, hpf(lpf(noise(0.25), 3500), 600) * np.sin(np.linspace(0, np.pi, len(tk))), g, -0.3)
def slosh(t, g=0.12): tk = tk_(0.6); put(sfx, t, lpf(noise(0.6), 900) * np.exp(-tk * 6) * (1 + 0.5 * np.sin(2 * np.pi * 7 * tk)), g, -0.3)
def shatter(t, g=0.6):
    tk = tk_(1.4); put(sfx, t, (hpf(noise(1.4), 2500) * np.exp(-tk * 9) + lpf(noise(1.4), 600) * np.exp(-tk * 30) * 1.5), g)
    for k in range(26): f = rng.uniform(2500, 6500); tt = t + rng.uniform(0, 0.7); tq = tk_(0.25); put(sfx, tt, np.sin(2 * np.pi * f * tq) * np.exp(-tq * 30), 0.06, rng.uniform(-0.8, 0.8))
def chink(t, g=0.18): tk = tk_(0.5); put(sfx, t, (np.sin(2 * np.pi * 3400 * tk) + 0.6 * np.sin(2 * np.pi * 5100 * tk)) * np.exp(-tk * 18) + hpf(noise(0.5), 3000) * np.exp(-tk * 60), g)
def tick(t, g=0.05): tk = tk_(0.04); put(sfx, t, hpf(noise(0.04), 3000) * np.exp(-tk * 150), g, 0.5)
def rustle(t, d=0.6, g=0.1): x = hpf(noise(d), 2500) * env(int(d * SR), 0.05, 0.2) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 6 * tk_(d)))); put(sfx, t, x, g)
def tap(t, g=0.2): tk = tk_(0.2); put(sfx, t, (np.sin(2 * np.pi * 1900 * tk) * np.exp(-tk * 40) + lpf(noise(0.2), 1500) * np.exp(-tk * 50)), g, 0.2)
def squeak(t, d=0.35, g=0.05): screech(t, d, g, 1700)
def ratchet(t0, t1, r0, r1, g=0.12):
    t = t0
    while t < t1: click(t, g); t += 1 / (r0 + (r1 - r0) * (t - t0) / (t1 - t0))
def creak(t, d=0.7, g=0.06):
    tk = tk_(d); fr = 240 + 60 * np.sin(2 * np.pi * 1.3 * tk); x = np.sign(np.sin(2 * np.pi * np.cumsum(fr) / SR)) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 23 * tk)))
    put(sfx, t, lpf(x, 1800) * env(len(x), 0.08, 0.2), g)
def splash(t, g=0.12): tk = tk_(0.5); put(sfx, t, lpf(noise(0.5), 2500) * np.exp(-tk * 9), g, rng.uniform(-0.5, 0.5))
def birds(t0, t1, g=0.03):
    for tt in np.arange(t0, t1, 1.3):
        for k in range(3): tq = tk_(0.09); put(sfx, tt + rng.uniform(0, 0.6) + k * 0.11, np.sin(2 * np.pi * (3200 + 900 * np.sin(2 * np.pi * 14 * tq)) * tq) * env(len(tq), 0.01, 0.04), g, 0.6)
# kitchen: clock ticks, scrubbing, water, the slip, the crash
for tt in np.arange(0.1, 9.0, 1.0): tick(tt)
scrub(0.0, 3.6); slosh(0.6); slosh(2.2, 0.08)
whoosh(3.72, 0.55, 0.12, False); shatter(4.27, 0.7)
chink(6.62, 0.1)                                                                                # she lifts the chipped plate
chink(12.05, 0.16); chink(12.6, 0.08)                                                           # another chip at the dresser
for tt in np.arange(9.2, 17.0, 1.0): tick(tt, 0.035)
whoosh(16.75, 0.5, 0.18, True)                                                                  # the wall wipe
for tt in np.arange(17.3, 23.6, 1.0): tick(tt, 0.06)                                            # hall clock in the quiet
rustle(22.25, 0.7, 0.12); rustle(20.6, 0.9, 0.06)                                              # the letter, the bills
birds(24.5, 29.0)                                                                               # out through the yard
# shed: measuring, wire bending, hammering
for tt in (28.5, 28.7, 29.0): click(tt, 0.12)
for tt in (29.8, 30.25): squeak(tt)
for tt in (26.9, 27.2, 30.5, 30.75): tap(tt, 0.12)
# crank and machine
creak(32.9, 0.8, 0.07); ratchet(33.0, 40.6, 4, 11, 0.06)
rumble(33.6, 40.8, 0.12, 180); hiss(34.3, 40.7, 0.08)
for k in range(30): splash(34.4 + k * 0.21, 0.05)
hiss(40.3, 41.9, 0.22); whoosh(41.0, 1.0, 0.3, True)                                          # steam burst into the fair
# the fair: crowd, distant clatter, the ribbon, applause
crowd(41.8, 58.1, 0.35)
shimmer(47.5, 0.22); clap(47.75, 50.3, 0.12); crowd(47.6, 50.5, 0.25)
for tt in np.arange(45.0, 46.4, 0.27): click(tt, 0.03)                                         # far machinery
shimmer(56.88, 0.1); ding(56.9, 0.1)                                                            # the wink
# footsteps from the walks
WALKS = [(3.4, 4.55, 0.10), (4.75, 5.9, 0.10), (9.2, 11.6, 0.10), (13.45, 18.3, 0.10), (20.3, 21.9, 0.10), (23.7, 24.6, 0.09), (24.6, 26.8, 0.04),
         (26.8, 28.6, 0.10), (31.55, 32.6, 0.10), (45.9, 46.9, 0.07), (48.0, 49.2, 0.07), (48.15, 49.05, 0.07), (50.9, 51.7, 0.08)]
for a_, b_, g_ in WALKS:
    for tt in np.arange(a_ + 0.15, b_ - 0.05, 0.5): step(tt, g_, rng.uniform(-0.2, 0.2))

# ---------------- stems out (music, sound effects); voices.py mixes them under the voices with ffmpeg
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write('/home/user/cj/audio/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write('/home/user/cj/audio/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
bed = mus * 0.8 + sfx; bed = bed / max(1e-9, np.abs(bed).max()) * 0.8
sf.write('/home/user/cj/audio/bed.wav', bed.astype(np.float32), SR)
print('music + sfx stems written', round(len(bed) / SR, 2), 's')
