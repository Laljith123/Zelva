# Louis Le Prince full short (0..59.6 s): mystery score + sound for every scene, all synthesized; voices.py lays the Cartesia narration on top
import os; os.environ['DUR'] = '59.6'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sndlib import *
SLAM, LID, TUNNEL, STEAM, DOOR, FL1, FL2, GONE, SHOT, OUT, TITLE = 4.38, 21.25, 26.95, 28.0, 30.15, 40.25, 41.82, 49.2, 51.8, 56.6, 57.9
Dm7 = [50, 53, 57, 60]
# ================================================================== music
# a low D minor drone under almost everything: it stops dead at the gunshot and comes back thin for the empty compartment
strings(0.0, 4.4, [38, 45, 50], 0.55, 700, 0.6, 0.2)
strings(0.0, 4.4, [62, 65, 69], 0.22, 1400, 1.2, 0.3)
for k, (m, tt) in enumerate(((74, 0.3), (77, 0.95), (76, 1.6), (72, 2.25), (74, 2.9), (69, 3.45))): mbox(m, tt, 0.3, 0.2 * np.sin(k))
for tt in np.arange(0.05, 4.3, 1 / 18): click(tt, 0.018)                                  # projector shutter, 18 frames a second
timp(SLAM, 0.6, 38); strings(SLAM, 5.4, [26, 38], 0.7, 400, 0.01, 0.5)
mbox(81, SLAM + 0.15, 0.22, 0.3); mbox(80, SLAM + 0.4, 0.16, -0.3)
# garden, 1888: warmer, a gentle waltz on the music box while the family walks in circles, then wistful
shimmer(5.0, 0.1)
strings(5.1, 13.6, [38, 45, 50], 0.35, 800, 1.0, 1.2)
strings(5.4, 13.6, [57, 62, 65], 0.16, 1500, 1.5, 1.0)
mel = [(74, 0), (77, 1), (81, 2), (79, 3), (77, 4.5), (76, 5), (74, 6), (73, 7.5), (74, 8), (77, 9), (76, 10.5), (74, 11)]
for m, b in mel: mbox(m, 5.6 + b * 0.62, 0.24, 0.15)
for k in range(6): pluck([38, 41, 45][k % 3], 13.72 + k * 0.47, 0.6, 0.12, -0.2)            # inside the old film: a tinny little waltz
for k in range(6):
    for m in ([50, 53, 57], [48, 52, 55])[k % 2]: pluck(m + 12, 13.72 + k * 0.47 + 0.16, 0.3, 0.05, 0.25); pluck(m + 12, 13.72 + k * 0.47 + 0.31, 0.3, 0.05, 0.25)
strings(16.5, 21.3, [38, 45, 50, 53], 0.4, 900, 0.8, 0.3)
for m, tt in ((69, 16.8), (72, 17.6), (74, 18.4), (77, 19.4), (76, 20.3)): mbox(m, tt, 0.22, -0.15)
timp(LID, 0.45, 38)
# the train: a driving low ostinato, tension climbing to the tunnel
for k, tt in enumerate(np.arange(21.65, 26.9, 0.42)): pluck([38, 38, 45, 41][k % 4], tt, 0.4, 0.22, -0.1)
strings(21.6, 27.0, [50, 53, 57], 0.3, 1100, 1.4, 0.05)
strings(24.0, 27.0, [62, 65, 68], 0.18, 1800, 2.5, 0.05)                                    # a sour note creeps in
timp(TUNNEL, 0.5, 38); strings(TUNNEL, 28.2, [26, 38], 0.5, 300, 0.01, 0.9)
# Paris: the empty seat. Low and hollow, one high note hanging
strings(28.1, 35.6, [38, 44, 50], 0.42, 600, 0.6, 0.8)                                       # D + G#: the tritone
for m, tt in ((86, 28.7), (85, 31.6)): mbox(m, tt, 0.16, 0.3)
roll(30.0, 31.6, 0.06, 38); timp(31.65, 0.5, 38)                                             # the door, then "his seat was empty"
for m, tt in ((74, 32.4), (72, 33.0), (69, 33.6), (68, 34.4)): mbox(m, tt, 0.2, -0.2)
# Edison: a bright, slightly too-cheerful waltz, then the credit fanfare that sours
waltz(35.5, 40.1, 150, [[50, 54, 57], [45, 49, 52], [50, 54, 57], [43, 47, 50]], 0.16,
      [(0, 74, 1), (1, 78, 1), (2, 81, 2), (4, 79, 1), (5, 78, 1), (6, 76, 2), (8, 74, 1), (9, 73, 2)])
brass(40.15, 1.5, [50, 54, 57], 0.6); brass(41.0, 1.0, [50, 53, 56], 0.55)                   # major, then a diminished turn
timp(40.15, 0.3, 38)
# court: strings swelling under Adolphe, then everything drops away when the room empties
strings(42.0, 49.3, [38, 45, 50], 0.4, 800, 0.4, 0.15)
strings(44.0, 49.3, [53, 57, 62, 65], 0.2, 1600, 2.5, 0.15)
roll(47.4, 49.15, 0.07, 38); timp(49.16, 0.55, 38)
strings(49.2, 51.75, [74, 75], 0.12, 2600, 0.8, 0.05)                                        # a thin, shrill pair of notes in the empty room
for m, tt in ((74, 49.6), (73, 50.4), (70, 51.2)): mbox(m, tt, 0.18, 0.2)
# the empty compartment: just the music box, then the sting under the title
strings(53.2, 58.0, [38, 45], 0.28, 500, 1.5, 0.6)
for k, (m, tt) in enumerate(((74, 53.5), (77, 54.15), (76, 54.8), (72, 55.45), (74, 56.1), (69, 56.9))): mbox(m, tt, 0.22, 0.2 * np.sin(k))
timp(TITLE, 0.6, 38); strings(TITLE, 59.6, [26, 38, 50], 0.6, 450, 0.01, 0.9); mbox(81, TITLE + 0.2, 0.18, 0.3); mbox(80, TITLE + 0.5, 0.14, -0.3)
# ================================================================== sound
# S Dijon station
crowd(0.0, 5.0, 0.22); rumble(0.0, 5.2, 0.08, 120); hiss(0.0, 5.0, 0.03)
clank(0.5, 0.08); whoosh(0.55, 0.75, 0.3, False)
for k in range(6): step(0.12 + k * 0.48, 0.2 if k > 1 else 0.08, 0.15)
for k in range(6): step(0.36 + k * 0.5, 0.13 if k > 1 else 0.06, 0.3)
step(3.72, 0.16); thud(3.92, 0.18); thud(4.08, 0.22); creak(4.2, 0.2, 0.05)
thud(SLAM, 0.9); clank(SLAM + 0.01, 0.35); click(SLAM + 0.06, 0.4); boom(SLAM, 0.35)
whoosh(4.6, 0.5, 0.3)                                                                          # into the white flash
# G garden
birds(5.0, 21.0, 0.03); rustle(5.3, 1.2, 0.05); rustle(9.0, 1.0, 0.04); rustle(17.5, 1.4, 0.04)
x = lpf(noise(16.2), 900) * env(int(16.2 * SR), 1.0, 0.6); put(sfx, 5.1, x, 0.03)              # a soft breeze
for k in range(16): step(6.2 + k * 0.52, 0.05, 0.3 * np.sin(k))                                # the family on the grass
ratchet(10.1, 13.7, 7, 11, 0.06)                                                                 # Louis cranks the camera
for tt in np.arange(13.72, 16.55, 1 / 12): click(tt, 0.05)                                       # the old film rattling through the gate
x = hpf(noise(2.83), 1500) * 0.5; put(sfx, 13.72, x * env(len(x), 0.05, 0.1), 0.015)          # film hiss
ratchet(16.55, 17.4, 11, 3, 0.05)
thud(LID, 0.8); clank(LID + 0.01, 0.25); click(LID + 0.07, 0.35)                                  # the case lid shuts
# T train
rumble(21.4, 27.1, 0.22, 140)
for tt in np.arange(21.55, 26.9, 0.42): thud(tt, 0.16); thud(tt + 0.09, 0.12)                     # wheels over the rail joints
hiss(21.6, 26.9, 0.02); creak(23.1, 0.6, 0.04); creak(25.2, 0.5, 0.035)
step(24.65, 0.1, 0.2); step(25.05, 0.12, 0.2)
whoosh(26.55, 0.45, 0.45); boom(TUNNEL, 0.5); rumble(TUNNEL, 28.0, 0.3, 200)                      # into the tunnel, then black
# P Paris, night
x = hpf(lpf(noise(2.5), 6000), 800) * np.exp(-tk_(2.5) * 1.6); put(sfx, STEAM, x, 0.3)            # a big burst of steam
hiss(28.0, 35.4, 0.025); crowd(28.0, 35.4, 0.06); rumble(28.0, 35.6, 0.05, 110)
whoosh(28.85, 0.55, 0.25, False)
for k in range(5): step(28.3 + k * 0.42, 0.13, -0.2)                                              # the porter walks up
tk = tk_(0.6); put(sfx, 32.2, np.sin(2 * np.pi * (2900 + 220 * np.sign(np.sin(2 * np.pi * 22 * tk))) * tk) * env(len(tk), 0.01, 0.1), 0.035, -0.6)   # a guard's whistle far off
click(29.95, 0.2); creak(DOOR, 1.1, 0.1)                                                           # the handle, the door swinging open
for k, tt in enumerate(np.arange(31.0, 35.4, 1.1)): creak(tt, 0.5, 0.05 * (1 - k * 0.15))         # the oil lamp creaks as it swings
# E Edison's lab
x = tone(60, 6.6) + 0.5 * tone(120, 6.6) + 0.25 * tone(180, 6.6); put(sfx, 35.4, x * env(len(x), 0.3, 0.4), 0.025)   # dynamo hum
ding(35.4, 0.08)                                                                                   # the bulb, ringing on from the lamp
crowd(35.6, 42.0, 0.08); ratchet(36.4, 38.3, 14, 14, 0.025)                                        # the kinetoscope whirring
flashpop(FL1, 0.4); flashpop(FL2, 0.45); clap(40.1, 41.9, 0.05)
whoosh(41.6, 0.4, 0.3)
# C courtroom
crowd(42.0, 49.2, 0.12); rumble(42.0, 49.2, 0.03, 100)
for k in range(5): step(42.6 + k * 0.36, 0.1, 0.1)                                                 # the lawyer crosses the floor
for k in range(3): tap(45.25 + k * 0.17, 0.3)                                                      # the judge's gavel: order
cough(44.6, 0.1, -0.5); clap(48.3, 48.9, 0.025)                                                    # murmurs after "two years before Edison"
x = lpf(noise(2.6), 400) * env(int(2.6 * SR), 0.4, 0.4); put(sfx, GONE, x, 0.05)                  # a cold, empty room tone
tick(49.6, 0.08); tick(50.6, 0.08); tick(51.6, 0.07)                                                # a clock ticking where the people were
# the gunshot in the black, then silence
tk = tk_(2.0); x = hpf(noise(2.0), 800) * np.exp(-tk * 30) * 1.5 + lpf(noise(2.0), 300) * np.exp(-tk * 3.5) * 1.2 + np.sin(2 * np.pi * 55 * tk) * np.exp(-tk * 6)
put(sfx, SHOT, x, 0.75); put(sfx, SHOT + 0.25, lpf(x, 1200), 0.18, 0.4); put(sfx, SHOT + 0.55, lpf(x, 700), 0.08, -0.4)   # shot + echoes
# P empty compartment
x = lpf(noise(6.6), 500) * env(int(6.6 * SR), 1.0, 1.2) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.3 * tk_(6.6))); put(sfx, 53.0, x, 0.07)   # wind outside
rumble(53.0, 59.6, 0.04, 90)
for tt in (53.6, 54.9, 56.2): creak(tt, 0.45, 0.03)                                                 # the lamp sways once more
for k in range(9): tq = tk_(0.07); put(sfx, OUT + k * 0.11 + rng.uniform(0, 0.05), hpf(noise(0.07), 1200) * np.exp(-tq * 40), 0.05 * (1 - k / 10))   # the flame sputters
tq = tk_(0.6); put(sfx, OUT + 1.0, hpf(noise(0.6), 2000) * np.exp(-tq * 8), 0.06)                  # and goes out
# ================================================================== silence after the shot, a gentle fade at the end
fade = np.ones(N); i0, i1 = int((SHOT - 0.02) * SR), int(53.0 * SR)
mus[i0:i1] *= 0.0
fade[int(59.0 * SR):] = np.linspace(1, 0, N - int(59.0 * SR)); mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write('/home/user/cj/audio/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write('/home/user/cj/audio/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written')
