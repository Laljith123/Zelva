# word start times for captions: spread each line's words over its loud parts (weight = letters), like the lip sync does
import json, numpy as np, soundfile as sf, sys
sys.path.insert(0, '/home/user/cj/audio'); from timeline import T
info = json.load(open('/home/user/cj/vo/info.json')); out = {}
for lid, t0 in T.items():
    a, sr = sf.read(f'/home/user/cj/vo/{lid}.wav'); hop = sr // 100
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)]); env /= env.max()
    voiced = (env > 0.06).astype(float); ce = np.cumsum(voiced); ce /= ce[-1]
    ws = info[lid]['text'].replace('...', '… ').split()
    w = np.array([max(2, len(x.strip('.,!?…'))) for x in ws], float); cw = np.concatenate([[0], np.cumsum(w)[:-1]]) / w.sum()
    out[lid] = [[x, round(t0 + int(np.searchsorted(ce, c + 1e-6)) / 100, 3)] for x, c in zip(ws, cw)]
    out[lid].append(['', round(t0 + len(a) / sr, 3)])
json.dump(out, open('/home/user/cj/audio/words.json', 'w'), indent=0); print(out['n6'][:6], out['j4'])
