#!/usr/bin/env python3
"""Make the Garrett Morgan voices with Cartesia, mix them over the music bed and put them on the silent HD video.

Run by .github/workflows/voices-release.yml. Needs the repository secret CARTESIA_API_KEY.
Only the Python standard library and ffmpeg are used. The key is read from the environment and never printed.
"""
import json, os, subprocess, sys, urllib.parse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'out'); MP3 = os.path.join(OUT, 'mp3'); os.makedirs(MP3, exist_ok=True)
API = 'https://api.cartesia.ai'; VERSION = '2026-08-14'
KEY = os.environ.get('CARTESIA_API_KEY', '').strip()
if not KEY:
    sys.exit('CARTESIA_API_KEY is empty. Add it under Settings > Secrets and variables > Actions with exactly that name.')

doc = json.load(open(os.path.join(HERE, 'lines.json')))
summary = []

def call(method, path, body=None, query=None):
    url = API + path + ('?' + urllib.parse.urlencode(query) if query else '')
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': 'Bearer ' + KEY, 'Cartesia-Version': VERSION, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: return r.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'Cartesia said {e.code} for {method} {path}: {e.read().decode(errors="replace")[:400]}')

# ---- pick a voice per character
used = set()
for name, c in doc['characters'].items():
    if c.get('voice_id'):
        used.add(c['voice_id']); summary.append(f'- {name}: voice id {c["voice_id"]} (set in lines.json)'); continue
    picked = None
    for q in ([c['search']] if c.get('search') else []) + [None]:
        query = {'limit': 50, 'language': doc.get('language', 'en')}
        if c.get('gender'): query['gender'] = c['gender']
        if q: query['q'] = q
        for v in json.loads(call('GET', '/voices', query=query)).get('data', []):
            if v.get('status', 'active') == 'active' and v['id'] not in used: picked = v; break
        if picked: break
    if not picked: sys.exit(f'No Cartesia voice found for {name}. Put a voice id in lines.json.')
    c['voice_id'] = picked['id']; used.add(picked['id'])
    summary.append(f'- {name}: {picked["name"]} ({picked["id"]})')

# ---- one MP3 per line
for ln in doc['lines']:
    body = {'model_id': doc.get('model_id', 'sonic-3.6'), 'transcript': ln['text'], 'voice': {'id': doc['characters'][ln['character']]['voice_id']},
            'language': doc.get('language', 'en'), 'output_format': {'container': 'mp3', 'sample_rate': 44100, 'bit_rate': 192000}}
    audio = call('POST', '/tts/bytes', body)
    if len(audio) < 1000: sys.exit(f"Cartesia sent no audio for line {ln['id']}.")
    with open(os.path.join(MP3, ln['id'] + '.mp3'), 'wb') as f: f.write(audio)
    ln['length'] = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                         os.path.join(MP3, ln['id'] + '.mp3')], capture_output=True, text=True).stdout.strip() or 0)
    print(f"{ln['id']:5s} {ln['character']:8s} {ln['length']:.2f}s (old voice {ln['kokoro_length']}s)  {ln['text']}", flush=True)

# ---- mix over the bed
FX = {'none': '', 'hood': 'highpass=f=180,lowpass=f=1700,aecho=0.8:0.6:4:0.45,',
      'megaphone': 'highpass=f=500,lowpass=f=2800,volume=2.5,alimiter=limit=0.5,',
      'echo': 'aecho=0.8:0.7:110|230|370:0.35|0.2|0.1,', 'room': 'aecho=0.8:0.5:70:0.25,'}
inputs = ['-i', os.path.join(HERE, 'bed.wav')]; parts = []; labels = ['[0:a]']
for i, ln in enumerate(doc['lines'], 1):
    inputs += ['-i', os.path.join(MP3, ln['id'] + '.mp3')]; ms = int(round(ln['start'] * 1000))
    parts.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,{FX.get(ln.get('effect', 'none'), '')}loudnorm=I=-16:TP=-2:LRA=7,aresample=44100,adelay={ms}:all=1[v{i}]")
    labels.append(f'[v{i}]')
graph = ';'.join(parts) + ';' + ''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]'
mix = os.path.join(OUT, 'mix.m4a')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', graph, '-map', '[a]', '-t', str(doc['duration']), '-c:a', 'aac', '-b:a', '192k', mix], check=True)
video = os.path.join(ROOT, 'videos', 'garrett-morgan', 'garrett-morgan-60s-v5-silent.mp4')
final = os.path.join(OUT, 'garrett-morgan-60s-v5-cartesia.mp4')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy',
                '-shortest', '-movflags', '+faststart', final], check=True)

# ---- warn where a new line runs into the next one
lines = sorted(doc['lines'], key=lambda l: l['start']); warn = []
for a, b in zip(lines, lines[1:]):
    if a['start'] + a['length'] > b['start'] + 0.1: warn.append(f"- {a['id']} ends {a['start'] + a['length'] - b['start']:.2f}s after {b['id']} starts")
summary = ['## Voices', *summary, '', '## Overlaps', *(warn or ['- none'])]
open(os.path.join(OUT, 'summary.md'), 'w').write('\n'.join(summary) + '\n')
json.dump(doc, open(os.path.join(OUT, 'lines-used.json'), 'w'), indent=1)
print('\n'.join(summary)); print('wrote', final)
