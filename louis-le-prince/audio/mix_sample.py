# Louis Le Prince sample (0..5 s at Dijon station): mystery score + station sound, all synthesized; voices.py lays the narration on top
import os; os.environ['DUR'] = '5.0'
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sndlib import *
SLAM = 4.38
# ---------------- music: low D minor drone, a slow music box, a film projector ticking underneath (he invented the moving picture)
strings(0.0, 4.4, [38, 45, 50], 0.55, 700, 0.6, 0.2)
strings(0.0, 4.4, [62, 65, 69], 0.22, 1400, 1.2, 0.3)
for k, (m, tt) in enumerate(((74, 0.3), (77, 0.95), (76, 1.6), (72, 2.25), (74, 2.9), (69, 3.45))): mbox(m, tt, 0.3, 0.2 * np.sin(k))
for tt in np.arange(0.05, 4.3, 1 / 18): click(tt, 0.018)                         # projector shutter, 18 frames a second
timp(SLAM, 0.6, 38); strings(SLAM, 5.0, [26, 38], 0.7, 400, 0.01, 0.5)              # the sting when the door slams
mbox(81, SLAM + 0.15, 0.22, 0.3); mbox(80, SLAM + 0.4, 0.16, -0.3)                  # an uneasy last note, a semitone off
# ---------------- station sound
crowd(0.0, 5.0, 0.22); rumble(0.0, 5.0, 0.08, 120)
hiss(0.0, 5.0, 0.03)
clank(0.5, 0.08)                                                                    # the station clock's minute hand jumps
whoosh(0.55, 0.75, 0.3, False)                                                      # whip down to the platform
for k in range(6): tt = 0.12 + k * 0.48; step(tt, 0.2 if k > 1 else 0.08, 0.15)     # Louis
for k in range(6): tt = 0.36 + k * 0.5; step(tt, 0.13 if k > 1 else 0.06, 0.3)      # Albert
step(3.72, 0.16); thud(3.92, 0.18); thud(4.08, 0.22)                               # up the step, onto the wooden floor
creak(4.2, 0.2, 0.05)
thud(SLAM, 0.9); clank(SLAM + 0.01, 0.35); click(SLAM + 0.06, 0.4); boom(SLAM, 0.35)   # the door slams and latches
x = hpf(lpf(noise(5.0 - SLAM), 5000), 1500) * env(int((5.0 - SLAM) * SR), 0.05, 0.2); put(sfx, SLAM + 0.05, x, 0.18)
tk = tk_(0.5); put(sfx, 4.7, np.sin(2 * np.pi * (2900 + 220 * np.sign(np.sin(2 * np.pi * 22 * tk))) * tk) * env(len(tk), 0.01, 0.1), 0.05, -0.6)   # guard's whistle, far off
for k in range(3): tq = tk_(0.35); put(sfx, 1.9 + k * 0.6, lpf(np.sin(2 * np.pi * (380 + 40 * np.sin(2 * np.pi * 3 * tq)) * tq), 900) * env(len(tq), 0.05, 0.15), 0.025, -0.5)   # pigeons
fade = np.ones(N); fade[int(4.85 * SR):] = np.linspace(1, 0.7, N - int(4.85 * SR))
mus *= fade[:, None]; sfx *= fade[:, None]
pk = max(1e-9, np.abs(mus).max(), np.abs(sfx).max())
sf.write('/home/user/cj/audio/music.wav', (mus / pk * 0.8).astype(np.float32), SR)
sf.write('/home/user/cj/audio/sfx.wav', (sfx / pk * 0.8).astype(np.float32), SR)
print('stems written')
