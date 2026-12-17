# Garbo Part 1 (Madrid 1941 -> London 1942): spy score + sound for every scene, all synthesized; voices.py lays the Cartesia voices on top
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from timeline import END, TITLE
os.environ['DUR'] = f'{END:.2f}'
from sndlib import *
STAMPS = (10.95, 11.55, 12.15); KNOCK = (67.0, 67.3, 67.6); DOOR = 68.05; TT = TITLE[0]
# ================================================================== music: a sly A-minor spy theme, pizzicato bass, muted trumpet licks
def walkbass(t0, t1, notes, g=0.2, beat=0.36):
    for k, tt in enumerate(np.arange(t0, t1 - 0.1, beat)): pluck(notes[k % len(notes)], tt, 0.35, g, -0.15)
# M embassy: polite, stiff, a little comic
strings(0.0, 13.9, [45, 52, 57], 0.3, 900, 1.0, 0.6)
walkbass(0.4, 10.6, [45, 48, 52, 51, 50, 48, 47, 44])
for m, tt in ((69, 1.2), (72, 1.9), (71, 2.6), (69, 3.3), (68, 4.4), (69, 5.1), (76, 6.4), (74, 7.2), (72, 8.0), (71, 8.8)): mbox(m, tt, 0.18, 0.2)
for k, tt in enumerate(STAMPS): timp(tt, 0.35, 40 - k)           # each 'no' lands on a drum
strings(12.3, 13.9, [44, 50, 56], 0.25, 700, 0.3, 0.6)
# C cafe at night: a sly guitar-ish strum, the plan hatches
strings(13.9, 32.6, [45, 52, 57, 60], 0.28, 1000, 1.2, 0.8)
for k, tt in enumerate(np.arange(14.2, 32.4, 0.3)):
    ch = ([57, 60, 64], [56, 59, 64], [57, 60, 65], [55, 59, 62])[(k // 8) % 4]
    for j, m in enumerate(ch): pluck(m, tt + j * 0.012, 0.25, 0.05 if k % 2 else 0.08, 0.3)
walkbass(14.2, 32.4, [45, 45, 52, 45, 44, 44, 52, 44], 0.16, 0.6)
roll(19.3, 20.35, 0.06, 40); timp(20.4, 0.35, 40)                    # the long black coat walks in
for m, tt in ((76, 28.4), (79, 29.5), (84, 30.6)): mbox(m, tt, 0.22, -0.2)   # ink, codebook, money
# L Lisbon hotel: bright, mischievous; he invents his spies from a guidebook
strings(32.65, 50.2, [45, 52, 57], 0.25, 1300, 1.0, 0.8)
waltz(36.0, 49.8, 168, [[57, 60, 64], [52, 56, 59], [57, 60, 64], [50, 53, 57]], 0.12,
      [(0, 76, 1), (1, 77, 1), (2, 79, 2), (4, 77, 1), (5, 76, 1), (6, 74, 2), (8, 72, 1), (9, 74, 1), (10, 76, 2), (12, 69, 3)])
for m, tt in ((81, 46.0), (84, 46.4), (88, 46.8)): mbox(m, tt, 0.2, 0.3)      # he reads it back, delighted
# B Berlin: dark brass, they believe him
brass(50.3, 2.2, [45, 48, 51], 0.4); timp(50.3, 0.45, 33)
strings(50.3, 56.2, [33, 45, 48], 0.45, 600, 0.3, 0.5)
brass(53.2, 1.6, [44, 48, 51], 0.32); roll(55.0, 56.2, 0.06, 33)
# K MI5: the hunt; a ticking pulse that tightens to the knock
strings(56.25, TT, [45, 51, 57], 0.35, 800, 0.6, 0.3)
for k, tt in enumerate(np.arange(56.4, 66.8, 0.5)): pluck([45, 45, 46, 45][k % 4], tt, 0.3, 0.14 + 0.06 * (tt - 56.4) / 10, -0.1)
strings(61.0, 66.9, [69, 70], 0.1, 2500, 2.5, 0.1)
x = np.zeros(1)                                                          # the music stops dead for the knocks
strings(DOOR, TT, [33, 45], 0.35, 500, 0.05, 0.4)
timp(TT, 0.6, 33); brass(TT, 2.6, [45, 48, 52], 0.45); strings(TT, END, [33, 45, 57, 60], 0.45, 900, 0.01, 1.2)
for m, tt in ((81, TT + 0.3), (80, TT + 0.7), (76, TT + 1.3)): mbox(m, tt, 0.2, 0.25)
# ================================================================== sound
# M embassy
x = lpf(noise(13.9), 600) * env(int(13.9 * SR), 0.5, 0.5); put(sfx, 0.0, x, 0.03)   # room tone
for tt in np.arange(0.3, 13.6, 1.0): tick(tt, 0.04)
for k in range(5): tap(0.6 + k * 0.4, 0.04)                                          # the clerk's pen
creak(1.3, 0.8, 0.06); thud(2.0, 0.08)                                                # the door
for k, tt in enumerate(np.arange(1.45, 4.6, 0.45)): step(tt, 0.16, 0.2 - k * 0.05)
for tt in STAMPS: thud(tt, 0.55); click(tt + 0.01, 0.2); rustle(tt + 0.15, 0.3, 0.06)
for k, tt in enumerate(np.arange(10.7, 13.6, 0.45)): step(tt, 0.15, -0.1 + k * 0.05)
creak(13.0, 0.6, 0.05)
# C cafe
crowd(13.9, 32.6, 0.1); rumble(13.9, 32.6, 0.03, 120)
for tt in (15.2, 17.8, 22.0, 26.4, 31.0): chink(tt + rng.uniform(0, 0.3), 0.06)
for k, tt in enumerate(np.arange(15.0, 19.6, 0.42)): step(tt, 0.08, -0.4 + k * 0.07)  # the waiter
chink(17.9, 0.12)                                                                      # glass set down
for k, tt in enumerate(np.arange(20.4, 23.3, 0.48)): step(tt, 0.17, 0.5 - k * 0.08)  # Federico's heavy shoes
creak(23.4, 0.5, 0.05)
thud(28.35, 0.12); chink(28.4, 0.08); thud(29.45, 0.18); rustle(29.5, 0.4, 0.08); rustle(30.55, 0.8, 0.12)
# L Lisbon hotel
birds(32.65, 50.2, 0.02)
for t0 in (33.5, 44.0): put(sfx, t0, np.sin(2 * np.pi * 1180 * tk_(0.9)) * np.exp(-tk_(0.9) * 5), 0.03, -0.6)   # a tram bell outside
rumble(34.0, 37.5, 0.03, 160)
for k, tt in enumerate(np.arange(38.9, 40.7, 0.45)): step(tt, 0.12)
creak(40.8, 0.5, 0.05)
for tt in np.arange(41.2, 45.2, 0.14): put(sfx, tt, hpf(noise(0.08), 3500) * np.exp(-tk_(0.08) * 50), 0.03 + 0.02 * rng.random(), 0.15)   # pencil scratching
rustle(42.8, 0.5, 0.06); rustle(45.4, 0.7, 0.08)
# B Berlin
for tt in np.arange(50.3, 56.2, 1.0): tick(tt, 0.05)
for tt in np.arange(50.6, 52.2, 0.11): click(tt + rng.uniform(0, 0.04), 0.08)        # a typewriter in the next room
ding(52.25, 0.05); rustle(53.0, 0.6, 0.08); rumble(50.3, 56.2, 0.04, 100)
# K MI5
x = lpf(noise(END - 56.25), 500) * env(int((END - 56.25) * SR), 0.5, 0.5); put(sfx, 56.25, x, 0.03)
for tt in np.arange(56.5, 66.9, 0.5): tick(tt, 0.06)
for tt in (58.2, 58.4): put(sfx, tt, np.sin(2 * np.pi * 440 * tk_(0.18)) * env(int(0.18 * SR), 0.005, 0.02) * (1 + np.sin(2 * np.pi * 25 * tk_(0.18))), 0.04, 0.4)   # a phone
rustle(60.0, 0.6, 0.06); rustle(63.5, 0.5, 0.05)
for tt in KNOCK: thud(tt, 0.5); tap(tt, 0.15)
click(DOOR - 0.1, 0.2); creak(DOOR, 1.0, 0.12)
for k, tt in enumerate(np.arange(68.2, 69.5, 0.42)): step(tt, 0.16, 0.4 - k * 0.1)
boom(TT, 0.3)
# ================================================================== silence under the knocks, gentle fade at the end
mus[int((KNOCK[0] - 0.15) * SR):int(DOOR * SR)] *= 0.0
fade = np.ones(N); fade[int((END - 0.9) * SR):] = np.linspace(1, 0, N - int((END - 0.9) * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write(f'{A}/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write(f'{A}/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written', END)
