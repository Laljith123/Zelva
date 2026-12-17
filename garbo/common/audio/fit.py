"""Fit one part's voice lines to their fixed slots: SRC/<id>.mp3 or .wav -> CJ/vo/<id>.wav (mono 44.1 kHz, silence trimmed),
sped up gently (atempo, at most 1.3x) only when a line runs longer than its slot, so the animation timing never changes.
Writes CJ/vo/info.json {id: {spk, text, ph, dur, src}}.   usage: fit.py PART SRC_DIR"""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
CJ = os.environ.get('CJ', '/home/user/cj'); HERE = os.path.dirname(os.path.abspath(__file__))
part, src = int(sys.argv[1]), sys.argv[2]
doc = json.load(open(os.path.join(HERE, 'lines.json'))); chars = doc['characters']
os.makedirs(f'{CJ}/vo', exist_ok=True); info = {}
# a line may run into the quiet before the next line of its part (keeps speed-ups small)
starts = sorted(l['start'] for l in doc['lines'] if l['part'] == part)
for l in doc['lines']:
    if l['part'] != part: continue
    p = next((f'{src}/{l["id"]}{e}' for e in ('.mp3', '.wav') if os.path.exists(f'{src}/{l["id"]}{e}')), None)
    if not p: sys.exit(f'missing voice for {l["id"]} in {src}')
    tmp = f'{CJ}/vo/_{l["id"]}.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', p, '-ac', '1', '-ar', '44100', tmp], check=True)
    a, sr = sf.read(tmp); os.remove(tmp)
    env = np.abs(a); thr = max(0.01, env.max() * 0.02); idx = np.where(env > thr)[0]
    a = a[max(0, idx[0] - int(0.03 * sr)): idx[-1] + int(0.08 * sr)]
    dur = len(a) / sr; nxt = next((t for t in starts if t > l['start'] + 0.01), None)
    room = max(l['len'] - 0.05, (nxt - l['start'] - 0.15) if nxt else 0); out = f'{CJ}/vo/{l["id"]}.wav'
    if dur > room:
        k = min(1.3, dur / room); sf.write(tmp, a, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', f'atempo={k:.4f}', '-ar', '44100', out], check=True); os.remove(tmp)
        a, _ = sf.read(out); print(f'{l["id"]}: {dur:.2f}s in a {l["len"]:.2f}s slot, sped up x{k:.3f}' + ('  STILL LONG' if len(a) / sr > room + 0.05 else ''))
    else: sf.write(out, a, sr)
    info[l['id']] = dict(spk=chars[l['character']]['spk'], text=l['text'], ph=l['ph'], dur=round(len(a) / sr, 3), src=os.path.basename(p))
json.dump(info, open(f'{CJ}/vo/info.json', 'w'), indent=1); print('fitted', len(info), 'lines for part', part)
