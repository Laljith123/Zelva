# Garbo Part 2 (London 1942 -> D-Day 1944): spy score + sound for every scene, all synthesized; voices.py lays the Cartesia voices on top
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from timeline import END, TITLE
os.environ['DUR'] = f'{END:.2f}'
from sndlib import *
TT = TITLE[0]
def walkbass(t0, t1, notes, g=0.2, beat=0.36):
    for k, tt in enumerate(np.arange(t0, t1 - 0.1, beat)): pluck(notes[k % len(notes)], tt, 0.35, g, -0.15)
def morse(t0, t1, g=0.03, fr=760, seed=3):
    r = np.random.default_rng(seed); t = t0
    while t < t1:
        d = 0.06 if r.random() < 0.6 else 0.18; tk = tk_(d); put(sfx, t, np.sin(2 * np.pi * fr * tk) * env(len(tk), 0.004, 0.006), g, 0.3); t += d + (0.06 if r.random() < 0.75 else 0.22)
# ================================================================== music
# K MI5: this time a yes. The spy theme, now warm and cheeky
strings(0.0, 13.2, [45, 52, 57, 60], 0.3, 1200, 0.8, 0.6)
walkbass(0.3, 13.0, [45, 48, 52, 55, 57, 55, 52, 48], 0.17)
for m, tt in ((69, 4.8), (72, 5.4), (76, 6.0), (81, 7.0)): mbox(m, tt, 0.2, 0.2)
brass(9.9, 1.4, [57, 61, 64], 0.35); timp(9.9, 0.35, 45)                                 # 'Garbo.'
# H the ghost army: playful pizzicato march; a mock-sad turn for the obituary
waltz(13.3, 21.4, 140, [[57, 60, 64], [52, 55, 59], [53, 57, 60], [52, 56, 59]], 0.1,
      [(0, 76, 1), (1, 74, 1), (2, 72, 1), (3, 71, 1), (4, 72, 2), (6, 69, 2), (8, 76, 1), (9, 77, 1), (10, 79, 2)])
strings(13.3, 31.2, [45, 52, 57], 0.22, 1000, 1.0, 0.8)
timp(21.6, 0.3, 40)
for m, tt in ((69, 23.8), (68, 24.6), (65, 25.4), (64, 26.4)): piano(m, tt, 1.4, 0.16, 0.1)   # a fake funeral
for m, tt in ((76, 29.25), (79, 29.6), (84, 29.95)): mbox(m, tt, 0.22, 0.25)                 # Berlin pays the widow
# B Berlin 1944: heavy
brass(31.4, 2.4, [38, 41, 44], 0.45); timp(31.4, 0.5, 33); strings(31.4, 38.4, [26, 38, 45], 0.5, 600, 0.3, 0.5)
roll(34.2, 35.1, 0.06, 33); timp(35.1, 0.4, 33); brass(36.2, 1.8, [41, 44, 47], 0.3)
# R the radio night: a ticking ostinato, the 3 a.m. warning, five hours of silence, then the masterpiece
for k, tt in enumerate(np.arange(38.6, 45.3, 0.3)): pluck([45, 52, 57, 52][k % 4], tt, 0.3, 0.12, 0.1)
strings(38.6, 45.4, [45, 48, 52], 0.28, 900, 0.6, 0.4)
timp(45.4, 0.45, 45); strings(45.4, 51.7, [45, 51], 0.3, 700, 0.3, 0.3)                     # the tritone: no one answers
for tt in np.arange(46.0, 51.4, 1.0): pluck(81, tt, 0.25, 0.06, 0.3)
brass(51.8, 0.9, [45, 48, 51], 0.4); timp(51.8, 0.45, 40)                                    # 'I warned you!'
strings(54.0, 61.5, [45, 52, 57, 60], 0.3, 1400, 1.0, 0.3)
walkbass(54.2, 61.4, [45, 52, 50, 48, 47, 48, 50, 52], 0.17, 0.32)
for m, tt in ((76, 55.1), (79, 56.4), (81, 57.4), (84, 59.9)): mbox(m, tt, 0.2, -0.2)
# A Calais: vast, still, waiting
strings(61.6, 68.5, [33, 40, 45, 52], 0.45, 700, 0.8, 0.6); strings(62.5, 68.5, [76, 77], 0.08, 2600, 2.0, 0.6)
timp(61.8, 0.35, 33); timp(65.0, 0.3, 33)
# R ending: a message from Berlin. Sting
strings(68.6, TT, [45, 51], 0.3, 600, 0.3, 0.2)
roll(71.0, 72.7, 0.07, 33)
timp(TT, 0.6, 33); brass(TT, 2.4, [45, 48, 51], 0.45); strings(TT, END, [33, 45, 51, 57], 0.45, 900, 0.01, 1.2)
for m, tt in ((81, TT + 0.3), (80, TT + 0.7), (75, TT + 1.3)): mbox(m, tt, 0.2, 0.25)
# ================================================================== sound
# K
x = lpf(noise(13.2), 500) * env(int(13.2 * SR), 0.5, 0.5); put(sfx, 0.0, x, 0.03)
for tt in np.arange(0.4, 13.0, 1.0): tick(tt, 0.04)
rustle(0.6, 0.6, 0.06); rustle(3.8, 0.5, 0.06); step(10.9, 0.1); rustle(10.95, 0.5, 0.05)
# H
x = lpf(noise(18.1), 500) * env(int(18.1 * SR), 0.5, 0.5); put(sfx, 13.2, x, 0.03)
for tt in (13.6, 15.1, 16.9, 18.6): tap(tt, 0.06)                                          # pins into cork
for tt in np.arange(14.0, 21.0, 0.13): click(tt + rng.uniform(0, 0.05), 0.015)            # typewriters in the corner
rustle(21.6, 0.4, 0.1); rustle(23.6, 1.0, 0.12); rustle(26.2, 0.5, 0.06)
# B
for tt in np.arange(31.5, 38.4, 1.0): tick(tt, 0.05)
rumble(31.3, 38.5, 0.04, 100)
for tt in (34.4, 34.9): put(sfx, tt, np.sin(2 * np.pi * 440 * tk_(0.35)) * env(int(0.35 * SR), 0.005, 0.03) * (1 + np.sin(2 * np.pi * 25 * tk_(0.35))), 0.05, 0.4)   # the phone rings
click(35.1, 0.15); thud(35.15, 0.05)
# R
x = hpf(lpf(noise(END - 38.5), 4500), 1200) * env(int((END - 38.5) * SR), 0.5, 0.5); put(sfx, 38.5, x, 0.012)   # radio hiss
morse(38.6, 45.3, 0.035); morse(45.6, 47.4, 0.035, seed=5)
for tt in np.arange(45.5, 51.4, 1.0): tick(tt, 0.07)
ding(51.2, 0.12)                                                                            # 8 o'clock
thud(51.85, 0.15)                                                                           # fist on the desk
for tt in np.arange(54.8, 57.6, 0.14): put(sfx, tt, hpf(noise(0.08), 3500) * np.exp(-tk_(0.08) * 50), 0.025, 0.15)   # pencil
morse(57.9, 61.4, 0.035, seed=9)
# A Calais
x = lpf(noise(7.0), 700) * env(int(7.0 * SR), 0.8, 0.8) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.15 * tk_(7.0))); put(sfx, 61.6, x, 0.12)   # surf
x = lpf(noise(7.0), 300) * env(int(7.0 * SR), 0.5, 0.5); put(sfx, 61.6, x, 0.08)                                                      # wind
for tt in (62.6, 65.4): splash(tt, 0.1)
x = tone(110, 7.0) * 0.4 + tone(220, 7.0) * 0.2; put(sfx, 61.6, x * env(len(x), 0.5, 0.5), 0.01)                                      # the searchlight's hum
for k in range(3): step(63.0 + k * 0.6, 0.05, -0.3)
# R ending: the incoming message
morse(68.9, 71.6, 0.05, 880, seed=12)
boom(TT, 0.3)
fade = np.ones(N); fade[int((END - 0.9) * SR):] = np.linspace(1, 0, N - int((END - 0.9) * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write(f'{A}/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write(f'{A}/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written', END)
