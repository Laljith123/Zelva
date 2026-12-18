# One episode, Paris 1925: the con. Music and sound, all synthesized; voices.py lays the voices on top.
# A cheeky caper: plucked walking bass, light strings and music-box twinkles, hits on every twist.
import os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from timeline import END, TITLE
os.environ['DUR'] = f'{END:.2f}'
from sndlib import *
TT = TITLE[0]
BEAT = 0.5
def walkbass(t0, t1, notes, g=0.16):
    for k, tt in enumerate(np.arange(t0, t1 - 0.05, BEAT)): pluck(notes[k % len(notes)], tt, 0.42, g, -0.1, 0.8)
def offbeat(t0, t1, chord, g=0.06):
    for tt in np.arange(t0 + BEAT / 2, t1 - 0.05, BEAT):
        for m in chord: pluck(m, tt, 0.2, g, 0.2, 1.2)
# ================================================================== music
# the hook: a hit, then the caper starts
timp(0.05, 0.5, 38); brass(0.05, 1.2, [50, 53, 57], 0.3)
walkbass(0.6, 13.6, [38, 45, 41, 45, 38, 45, 43, 44])
offbeat(0.6, 13.6, [62, 65, 69])
strings(0.6, 13.7, [50, 57, 62], 0.14, 1200, 0.6, 0.4)
for m, tt in ((81, 5.25), (84, 5.6), (79, 6.4)): mbox(m, tt, 0.18, 0.3)          # 'small problem... it isn't his'
for m, tt in ((74, 9.1), (73, 9.4), (72, 9.7), (71, 10.0)): pluck(m, tt, 0.3, 0.1, 0.3)   # the rusting tower: a sly drop
# the secret meeting: the caper gets tighter
walkbass(14.0, 23.3, [36, 43, 39, 43, 36, 43, 41, 42], 0.17)
offbeat(14.0, 23.3, [60, 63, 67], 0.055)
strings(14.0, 23.4, [48, 55, 60, 63], 0.16, 1300, 0.4, 0.3)
timp(19.85, 0.3, 36)                                                              # 'Gentlemen.'
strings(23.4, 27.6, [48, 51, 55], 0.12, 800, 0.3, 0.5)                             # 'not a word to anyone': the band holds its breath
for m, tt in ((84, 25.0), (86, 25.3), (88, 25.6)): mbox(m, tt, 0.16, -0.3)          # he wants it badly
timp(27.7, 0.35, 34); brass(27.7, 0.9, [44, 47, 50], 0.22)                         # 'Why all the secrecy?'
# the bribe
strings(29.4, 35.8, [45, 52, 56], 0.15, 900, 0.6, 0.3)
for k, tt in enumerate(np.arange(29.6, 35.8, 0.6)): pluck([45, 52, 51, 52][k % 4], tt, 0.4, 0.14, -0.1, 0.7)
brass(31.6, 1.2, [41, 44, 47], 0.3); timp(31.6, 0.4, 35)                           # 'He asks for a bribe.'
for m, tt in zip((57, 60, 64, 67, 69, 72, 76), np.arange(37.3, 38.9, 0.22)): pluck(m, tt, 0.35, 0.14, 0.2)   # that's what sells it
walkbass(37.3, 40.9, [45, 52, 49, 52], 0.17); offbeat(37.3, 40.9, [64, 69, 73], 0.06)
brass(39.0, 1.6, [57, 61, 64], 0.3)                                                # the dealer pays
# the getaway: faster
for k, tt in enumerate(np.arange(41.0, 44.5, 0.25)): pluck([50, 57, 53, 57][k % 4], tt, 0.22, 0.15, -0.1, 0.9)
strings(41.0, 44.5, [62, 66, 69], 0.14, 1800, 0.2, 0.3)
# the dealer, too embarrassed: a sad little fall
for m, tt in ((55, 44.8), (54, 45.4), (53, 46.0), (52, 46.6)): brass(tt, 0.55, [m, m - 12], 0.16)
strings(44.7, 47.5, [40, 47, 52], 0.1, 600, 0.4, 0.4)
# a month later: the caper is back, bigger, into the title
walkbass(47.8, TT, [38, 45, 41, 45, 38, 45, 43, 44], 0.18)
offbeat(47.8, TT, [62, 65, 69], 0.065)
strings(47.8, END, [50, 57, 62, 65], 0.2, 1600, 0.6, 1.4)
for m, tt in ((86, 51.8), (89, 52.1)): mbox(m, tt, 0.2, 0.3)                       # the wink
timp(TT, 0.55, 26); brass(TT, 2.2, [50, 53, 57, 62], 0.4)
for m, tt in ((86, TT + 0.4), (81, TT + 0.8), (74, TT + 1.3)): mbox(m, tt, 0.18, 0.25)
# ================================================================== sound
# the Champ de Mars: birds, a far murmur of the city, the cafe
birds(0.2, 13.8, 0.02); crowd(0.0, 13.9, 0.02)
chink(0.6, 0.06); tap(9.2, 0.1); tap(9.65, 0.09); rustle(9.1, 0.5, 0.05)
# the salon: a room tone, a clock, papers, chairs
rumble(13.9, 29.3, 0.02, 180)
for tt in np.arange(14.2, 29.2, 1.0): tick(tt, 0.025)
rustle(14.0, 0.6, 0.08); rustle(14.6, 0.4, 0.05); creak(17.4, 0.5, 0.03); creak(22.0, 0.4, 0.025)
rustle(25.0, 1.3, 0.04)                                                             # rubbing his hands
# the quiet corner
rumble(29.3, 41.0, 0.018, 180)
for tt in np.arange(29.6, 40.9, 1.0): tick(tt, 0.02)
whoosh(39.0, 0.6, 0.12); rustle(39.0, 0.7, 0.08); ding(39.8, 0.12)                # the cash slides across: ka-ching
# the night platform: steam, a whistle, the train pulling away
hiss(41.0, 44.6, 0.06); horn(41.15, 0.9, [523, 659, 784], 0.05, 0.3)
for k, tt in enumerate(np.arange(41.8, 44.6, max(0.18, 0.62 - 0.08 * 0))):
    put(sfx, tt, lpf(noise(0.25), 600) * np.exp(-tk_(0.25) * 10), 0.12 + 0.02 * k)   # chuffs
for tt in np.arange(42.2, 44.6, 0.42): clank(tt, 0.05)
# under the tower again: birds, the policeman's footsteps
birds(44.6, END - 0.5, 0.018); crowd(44.6, END, 0.015)
for k, tt in enumerate(np.arange(44.8, 47.6, 0.5)): step(tt, 0.1, 0.4)
for k, tt in enumerate(np.arange(47.8, 50.6, 0.48)): step(tt, 0.13, 0.15 * np.sin(k))   # he strolls back
rustle(50.9, 0.4, 0.06)                                                              # the letter comes out
boom(TT, 0.15)
# ================================================================== gentle fade at the end
fade = np.ones(N); fade[int((END - 0.9) * SR):] = np.linspace(1, 0, N - int((END - 0.9) * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write(f'{A}/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write(f'{A}/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written', END)
