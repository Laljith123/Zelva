#!/usr/bin/env python3
"""Fits the Cartesia lines into the story timing and writes what the rest of the build reads.

usage: fit.py MP3_DIR
Writes (under /home/user/gm3): vo/<id>.wav (trimmed, sped up where needed), timeline.json (start, id, end),
words.json (caption word times), mouth.json (mouth opening per frame, drives the lip-sync), plan.json.
"""
import json, os, subprocess, sys, numpy as np, soundfile as sf

G = os.environ.get('GM_ROOT', '/home/user/gm3'); SR = 44100; FPS = 30
GAP, EARLY, MAXT, LAST = 0.15, 0.4, 1.2, 58.3
doc = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lines.json')))
os.makedirs(f'{G}/vo', exist_ok=True)

def load(path, tempo=1.0):
    af = ['aformat=sample_rates=44100:channel_layouts=mono'] + ([f'atempo={tempo:.4f}'] if tempo > 1.001 else [])
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af', ','.join(af), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()

def speech_span(a):
    h = SR // 100; r = np.array([np.sqrt(np.mean(a[i:i + h] ** 2)) for i in range(0, len(a) - h, h)])
    on = np.where(r > 0.03 * r.max())[0]
    return max(0, on[0] * h - SR // 50), min(len(a), (on[-1] + 1) * h + SR // 20)

lines = sorted(doc['lines'], key=lambda l: l['start']); raw = {}
for l in lines:
    a = load(os.path.join(sys.argv[1], l['id'] + '.mp3')); i0, i1 = speech_span(a)
    raw[l['id']] = (i0 / SR, (i1 - i0) / SR)

plan, prev_end = [], 0.0
for i, l in enumerate(lines):
    lead, sp = raw[l['id']]
    nxt = lines[i + 1]['start'] if i + 1 < len(lines) else LAST + GAP
    start, tempo = max(l['start'], prev_end + GAP), 1.0
    if start + sp > nxt - GAP:                              # too long: start a little earlier, then speed up a little
        start = max(l['start'] - EARLY, prev_end + GAP)
        tempo = min(MAXT if i + 1 < len(lines) else 1.35, max(1.0, sp / max(0.3, nxt - GAP - start)))
    end = start + sp / tempo; prev_end = end
    plan.append(dict(id=l['id'], story_start=l['start'], start=round(start, 3), lead=round(lead, 3), speech=round(sp, 3), tempo=round(tempo, 3), end=round(end, 3)))

tl = {'fps': FPS, 'dur': doc['duration'], 'lines': []}; W, M = {}, {}
for p in plan:
    l = next(x for x in lines if x['id'] == p['id'])
    a = load(os.path.join(sys.argv[1], p['id'] + '.mp3'), p['tempo'])
    a = a[int(p['lead'] / p['tempo'] * SR): int((p['lead'] + p['speech']) / p['tempo'] * SR)]
    n = min(len(a), int(0.01 * SR)); a[-n:] *= np.linspace(1, 0, n)
    sf.write(f'{G}/vo/{p["id"]}.wav', a, SR)
    t0, t1 = p['start'], p['start'] + len(a) / SR; tl['lines'].append([t0, p['id'], round(t1, 3)])
    words = l['text'].split(); w = np.array([len(x.strip('.,!?')) + 1.5 + (3 if x[-1] in '.,!?' else 0) for x in words], float)
    cum = np.concatenate([[0], np.cumsum(w)]) / w.sum() * (t1 - t0)
    W[p['id']] = [(x, round(t0 + cum[k], 2)) for k, x in enumerate(words)]
    hop = SR // FPS; env = [float(np.sqrt(np.mean(a[k:k + hop] ** 2))) for k in range(0, len(a), hop)]
    M[p['id']] = dict(t0=t0, env=[round(e / max(env), 3) for e in env])
    print(f"{p['id']:5s} story {p['story_start']:6.2f}  start {p['start']:6.2f}  end {p['end']:6.2f}  speed x{p['tempo']:.2f}")
json.dump(tl, open(f'{G}/timeline.json', 'w'), indent=1); json.dump(W, open(f'{G}/words.json', 'w'))
json.dump(M, open(f'{G}/mouth.json', 'w')); json.dump(plan, open(f'{G}/plan.json', 'w'), indent=1)
for a, b in zip(plan, plan[1:]): assert b['start'] >= a['end'] + 0.1, ('overlap', a['id'], b['id'])
assert plan[-1]['end'] <= doc['duration'] - 0.1, 'the last line runs past the end of the video'
print('fitted', len(plan), 'lines, no overlaps')
