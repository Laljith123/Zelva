# Garbo Part 3 (1944 -> Normandy 1984): score + sound for every scene, all synthesized; voices.py lays the Cartesia voices on top
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from timeline import END, TITLE
os.environ['DUR'] = f'{END:.2f}'
from sndlib import *
TT = TITLE[0]; DIP = 27.75
def walkbass(t0, t1, notes, g=0.2, beat=0.36):
    for k, tt in enumerate(np.arange(t0, t1 - 0.1, beat)): pluck(notes[k % len(notes)], tt, 0.35, g, -0.15)
# ================================================================== music
# K two medals: a pompous little fanfare, then a grand British one
brass(0.3, 1.6, [45, 49, 52], 0.3); timp(0.3, 0.35, 45)
strings(0.3, 12.7, [45, 52, 57], 0.3, 1100, 0.6, 0.6)
for m, tt in ((76, 5.9), (79, 6.4), (81, 6.9)): mbox(m, tt, 0.2, 0.2)                     # 'How kind.'
brass(7.6, 2.2, [50, 54, 57], 0.35); brass(10.0, 2.6, [45, 49, 52, 57], 0.45); timp(10.0, 0.45, 45)
# S the London fog: cold, a heartbeat
strings(12.8, 17.9, [38, 44, 50], 0.4, 600, 0.6, 0.4)
for tt in np.arange(13.0, 17.9, 0.75): timp(tt, 0.18, 33)
strings(15.2, 17.9, [74, 75], 0.08, 2600, 1.0, 0.3)
# Q Venezuela: a warm guitar waltz; the dip; the same tune slower and older
waltz(18.1, DIP - 0.1, 120, [[57, 61, 64], [54, 57, 61], [50, 54, 57], [52, 56, 59]], 0.11,
      [(0, 76, 1), (1, 73, 1), (2, 69, 2), (4, 71, 1), (5, 73, 1), (6, 74, 2), (8, 73, 3)])
strings(18.1, DIP, [45, 52, 57], 0.22, 1300, 1.0, 0.4)
for m, tt in ((69, 23.8), (76, 24.4)): mbox(m, tt, 0.2, 0.2)                              # his own obituary
waltz(28.5, 32.1, 96, [[57, 61, 64], [54, 57, 61]], 0.09, [(0, 76, 2), (2, 73, 1), (3, 69, 3)])
strings(28.4, 32.1, [45, 52, 57, 61], 0.25, 1100, 0.6, 0.4)
# N New Orleans: a lazy jazzy walk, then the surprise
walkbass(32.3, 40.9, [45, 49, 52, 54, 55, 54, 52, 49], 0.18, 0.42)
for k, tt in enumerate(np.arange(32.5, 40.8, 0.84)):
    for m in ([57, 61, 64, 67], [62, 66, 69, 72])[(k // 2) % 2]: piano(m, tt, 0.6, 0.05, 0.25)
strings(41.1, 44.4, [45, 51], 0.3, 700, 0.2, 0.2); timp(41.2, 0.3, 40)                    # 'supposed to be dead'
for m, tt in ((76, 44.7), (81, 45.4), (85, 46.1)): mbox(m, tt, 0.22, 0.2)                   # 'I was.'
# Z Normandy: the theme, broad and kind at last
strings(47.1, TT, [45, 52, 57, 61], 0.4, 1400, 1.2, 0.6)
strings(49.0, TT, [69, 73, 76], 0.14, 2200, 2.0, 0.6)
mel = [(76, 0), (73, 1), (69, 2), (71, 3), (73, 4), (74, 5), (76, 6), (78, 8), (76, 9), (73, 10), (69, 12)]
for m, b in mel: piano(m, 49.3 + b * 0.75, 1.6, 0.14, -0.1)
timp(TT, 0.5, 33); brass(TT, 2.8, [45, 49, 52, 57], 0.45); strings(TT, END, [33, 45, 52, 57, 61], 0.45, 1000, 0.01, 1.5)
for m, tt in ((81, TT + 0.3), (85, TT + 0.8), (88, TT + 1.4)): mbox(m, tt, 0.18, 0.25)
# ================================================================== sound
x = lpf(noise(12.8), 500) * env(int(12.8 * SR), 0.5, 0.5); put(sfx, 0.0, x, 0.03)
for tt in np.arange(0.4, 12.6, 1.0): tick(tt, 0.04)
rustle(0.5, 0.5, 0.05); chink(4.4, 0.05)
for k in range(3): step(8.0 + k * 0.4, 0.12, 0.2)
click(9.95, 0.15); clap(10.3, 12.6, 0.05)
# S fog
x = lpf(noise(5.2), 400) * env(int(5.2 * SR), 0.5, 0.5); put(sfx, 12.8, x, 0.08)
for k, tt in enumerate(np.arange(12.95, 17.6, 0.46)): step(tt, 0.16, -0.3 + k * 0.06); drip(tt + 0.2)
put(sfx, 16.0, lpf(noise(1.0), 900) * np.exp(-tk_(1.0) * 4), 0.05, 0.7)                   # something moves over there
# Q shop
birds(18.0, DIP, 0.025); birds(28.4, 32.2, 0.025)
x = lpf(noise(14.2), 350) * (0.7 + 0.3 * np.sin(2 * np.pi * 2.6 * tk_(14.2))) * env(int(14.2 * SR), 0.5, 0.5); put(sfx, 18.0, x, 0.04)   # the ceiling fan
rustle(18.3, 0.8, 0.08); rustle(21.5, 0.6, 0.07); rustle(25.0, 0.4, 0.05)
whoosh(DIP - 0.3, 0.6, 0.2)
thud(28.6, 0.06); rustle(29.3, 0.6, 0.05)
# N New Orleans
crowd(32.2, 47.1, 0.05); birds(32.2, 47.1, 0.015)
for t0 in (33.0, 39.5): put(sfx, t0, np.sin(2 * np.pi * 1180 * tk_(0.9)) * np.exp(-tk_(0.9) * 5), 0.025, -0.6)   # a streetcar bell
rumble(32.4, 36.0, 0.03, 160)
for k, tt in enumerate(np.arange(33.8, 38.0, 0.47)): step(tt, 0.13, -0.5 + k * 0.1)
rustle(41.0, 0.4, 0.06)
# Z Normandy
x = lpf(noise(END - 47.1), 800) * env(int((END - 47.1) * SR), 1.0, 1.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * tk_(END - 47.1))); put(sfx, 47.1, x, 0.12)   # surf
x = lpf(noise(END - 47.1), 300) * env(int((END - 47.1) * SR), 1.0, 1.0); put(sfx, 47.1, x, 0.06)                                                         # wind
for tt in (48.5, 52.4, 56.8, 60.1): splash(tt, 0.08)
for tt in (49.6, 51.1, 55.3, 58.0): screech(tt, 0.5, 0.012, 2100)                        # gulls
for k, tt in enumerate(np.arange(47.8, 53.6, 0.52)): step(tt, 0.06, 0.0)                 # soft steps in the sand
boom(TT, 0.25)
# the dip into black, and a gentle fade at the end
d0, d1 = int((DIP - 0.05) * SR), int((DIP + 0.6) * SR); g = np.ones(N); g[d0:d1] = 0.35; mus *= g[:, None]; sfx *= g[:, None]
fade = np.ones(N); fade[int((END - 1.2) * SR):] = np.linspace(1, 0, N - int((END - 1.2) * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write(f'{A}/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write(f'{A}/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written', END)
