# One episode: the storm, the fall, the jungle walk. Music and sound, all synthesized; voices.py lays the voices on top
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from timeline import END, TITLE
os.environ['DUR'] = f'{END:.2f}'
from sndlib import *
TT = TITLE[0]
BOLTS = (3.55, 5.4); CABIN_FL = (8.2, 10.4, 13.15); STRIKE = 14.3; LAND = 18.2
# ================================================================== music
# the hook: a low pulse like a heartbeat under dark strings, tightening as she falls
strings(0.0, 6.9, [38, 45, 50], 0.4, 700, 0.05, 0.4)
for k, tt in enumerate(np.arange(0.15, 6.6, 0.55)): timp(tt, 0.22 + 0.02 * k, 38); timp(tt + 0.16, 0.12, 38)
strings(3.6, 6.8, [62, 63], 0.12, 2400, 1.5, 0.3)
# the cabin before the storm breaks: uneasy, quiet
strings(6.75, 14.1, [41, 48, 53, 56], 0.28, 900, 0.4, 0.3)
for k, tt in enumerate(np.arange(7.0, 14.0, 0.6)): pluck([53, 56, 55, 56][k % 4], tt, 0.4, 0.07, 0.2)
roll(12.9, 14.25, 0.08, 38)
# the strike and the fall: a big hit, then a rushing high string cluster
timp(STRIKE, 0.6, 33); brass(STRIKE, 1.8, [38, 41, 44], 0.42)
strings(STRIKE, LAND, [62, 63, 65, 68], 0.22, 3000, 0.2, 0.1)
strings(STRIKE, LAND, [26, 38], 0.4, 400, 0.1, 0.1)
for k, tt in enumerate(np.arange(15.0, 18.1, 0.3)): timp(tt, 0.18 + 0.02 * k, 40)
# the music stops dead at the landing; she wakes in silence
mus_cut = (LAND, 19.6)
strings(19.6, 27.0, [45, 52], 0.18, 600, 1.5, 0.8)
for m, tt in ((76, 20.2), (74, 22.4), (72, 24.0), (69, 25.6)): mbox(m, tt, 0.12, 0.2)
# her father's advice: warm piano, hope starts
strings(27.1, 33.5, [45, 52, 57, 60], 0.25, 1100, 1.0, 0.6)
for m, tt in ((69, 27.3), (72, 27.9), (76, 28.5), (74, 29.4), (72, 30.4), (76, 31.3), (79, 32.2)): piano(m, tt, 1.2, 0.22, 0.1)
# the walk: a steady walking pulse that builds day after day
strings(33.5, 39.9, [45, 52, 57, 64], 0.3, 1300, 0.5, 0.6)
for k, tt in enumerate(np.arange(33.6, 39.8, 0.38)): pluck([45, 52, 57, 52][k % 4], tt, 0.3, 0.12 + 0.05 * (tt - 33.6) / 6, -0.15)
for k, tt in enumerate(np.arange(36.6, 39.8, 0.38)): timp(tt, 0.1, 45)
for m, tt in ((81, 38.7), (84, 39.05), (88, 39.4)): mbox(m, tt, 0.2, 0.25)      # the hut
# saved: the whole thing opens up into a major chord, then the warm ending
brass(40.0, 2.4, [48, 52, 55], 0.36); timp(40.0, 0.45, 36)
strings(40.0, 43.5, [36, 48, 52, 55, 60], 0.38, 1500, 0.3, 0.8)
strings(43.4, END, [41, 48, 53, 57, 60, 65], 0.36, 1600, 0.8, 1.6)
for m, tt in ((72, 43.6), (74, 44.2), (77, 44.8), (76, 45.6), (72, 46.3)): piano(m, tt, 1.4, 0.22, 0.1)
timp(TT, 0.5, 29); brass(TT, 2.0, [41, 45, 48], 0.36)
for m, tt in ((84, TT + 0.3), (81, TT + 0.7), (77, TT + 1.2)): mbox(m, tt, 0.18, 0.25)
# ================================================================== sound
# the storm in the sky: roaring wind, rain, thunder after each bolt
x = lpf(noise(6.9), 700) * env(int(6.9 * SR), 0.3, 0.4) * (1 + 0.4 * np.sin(2 * np.pi * 0.7 * tk_(6.9))); put(sfx, 0.0, x, 0.16)
hiss(0.0, 6.9, 0.05)
for tb in BOLTS:
    put(sfx, tb, hpf(noise(0.25), 1500) * np.exp(-tk_(0.25) * 18), 0.45); boom(tb + 0.05, 0.55); rumble(tb + 0.2, tb + 1.8, 0.16, 140)
# the cabin: engine drone, rattles, rain on the windows, thunder after each flash
d = 14.3 - 6.75; tk = tk_(d)
put(sfx, 6.75, (lpf(noise(d), 220) * 0.8 + 0.25 * np.sin(2 * np.pi * 96 * tk)) * env(len(tk), 0.3, 0.05), 0.12)
hiss(6.75, 14.3, 0.03)
for tt in np.arange(7.2, 14.1, 0.23): click(tt + rng.uniform(0, 0.1), 0.03 + 0.03 * rng.random())   # overhead bins rattling
for tf in CABIN_FL: boom(tf + 0.12, 0.35); rumble(tf + 0.3, tf + 1.5, 0.1, 150); clank(tf + 0.2, 0.08)
# the strike: a crack, a blast, metal tearing
put(sfx, STRIKE - 0.05, hpf(noise(0.3), 1200) * np.exp(-tk_(0.3) * 12), 0.7); boom(STRIKE, 0.9); shatter(STRIKE + 0.1, 0.25)
screech(STRIKE + 0.2, 0.9, 0.12, 1700); clank(STRIKE + 0.5, 0.2)
# the fall: wind rushing faster, whooshes as she spins
d = LAND - STRIKE; x = lpf(noise(d), 1400) * env(int(d * SR), 0.1, 0.05) * np.linspace(0.6, 1.3, int(d * SR)); put(sfx, STRIKE, x, 0.22)
for tt in (15.0, 15.9, 16.7, 17.4): whoosh(tt, 0.7, 0.25)
# the landing: crashing through branches, then quiet
for k in range(8): put(sfx, LAND - 0.1 + k * 0.05, hpf(noise(0.12), 1500) * np.exp(-tk_(0.12) * 25), 0.25 - 0.02 * k, rng.uniform(-0.5, 0.5))
thud(LAND, 0.6); boom(LAND + 0.05, 0.25); rustle(LAND, 1.2, 0.25)
# the jungle: insects, birds, drips, the creek once she reaches it
J0 = 19.0; d = END - J0; tk = tk_(d)
put(sfx, J0, hpf(noise(d), 5500) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * tk))) * env(len(tk), 1.2, 1.0), 0.018)   # cicadas
birds(19.5, END - 0.6, 0.025)
for tt in np.arange(19.4, END - 1, 1.7): drip(tt + rng.uniform(0, 0.8))
x = lpf(noise(END - 28.5), 1100) * env(int((END - 28.5) * SR), 1.5, 1.0); put(sfx, 28.5, x, 0.05)       # the creek
for tt in (34.0, 36.2, 38.0): splash(tt, 0.06)
rustle(20.9, 0.5, 0.08); rustle(23.9, 0.7, 0.1)                       # she stirs, then stands
for t0, t1 in ((24.7, 26.0), (29.0, 31.4), (33.55, 39.3)):
    for k, tt in enumerate(np.arange(t0, t1, 0.42)): step(tt, 0.12, 0.2 * np.sin(k))
creak(39.6, 0.5, 0.05)                                                # she sits on the bench
for k, tt in enumerate(np.arange(40.0, 42.3, 0.4)): step(tt, 0.16, 0.4); step(tt + 0.2, 0.15, 0.5)   # the two men
boom(TT, 0.18)
# ================================================================== silence after the landing, gentle fade at the end
mus[int(mus_cut[0] * SR):int(mus_cut[1] * SR)] *= 0.0
fade = np.ones(N); fade[int((END - 0.9) * SR):] = np.linspace(1, 0, N - int((END - 0.9) * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write(f'{A}/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write(f'{A}/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written', END)
