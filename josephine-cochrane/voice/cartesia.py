#!/usr/bin/env python3
"""Makes one Cartesia MP3 per line of lines.json, plus durations.json.

usage: cartesia.py OUT_DIR [LINE_ID ...]   (needs the CARTESIA_API_KEY environment variable)
With line ids, only those lines are made again. The key is read from the environment and never printed.
Only the Python standard library and ffprobe are used.
"""
import json, os, subprocess, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
only = set(sys.argv[2:])
doc = json.load(open(os.path.join(HERE, 'lines.json')))
KEY = os.environ.get('CARTESIA_API_KEY', '').strip()
if not KEY:
    sys.exit('The CARTESIA_API_KEY secret is missing. Add it under Settings > Secrets and variables > Actions with exactly that name.')

def post(body):
    req = urllib.request.Request('https://api.cartesia.ai/tts/bytes', data=json.dumps(body).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + KEY, 'Cartesia-Version': '2026-08-14', 'Content-Type': 'application/json'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: return 200, r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='replace')[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3: continue
            return e.code, msg
        except urllib.error.URLError:
            if attempt == 3: raise
    return 0, 'no answer'

def tts(ln):
    body = {'model_id': doc['model_id'], 'transcript': ln['text'], 'language': doc['language'],
            'voice': {'id': doc['characters'][ln['character']]['voice_id']},
            'output_format': {'container': 'mp3', 'sample_rate': 44100, 'bit_rate': 192000}}
    if ln.get('emotion') and ln['emotion'] != 'neutral':
        code, data = post(dict(body, generation_config={'emotion': ln['emotion']}))
        if code == 200: return data
        print(f"  ({ln['id']}: Cartesia did not take emotion '{ln['emotion']}' ({code}), making it plain)", flush=True)
    code, data = post(body)
    if code != 200: sys.exit(f"Cartesia said {code} for line {ln['id']}: {data}")
    return data

def dur(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True)
    return round(float(r.stdout.strip() or 0), 3)

for ln in doc['lines']:
    dst = os.path.join(out, ln['id'] + '.mp3')
    if only and ln['id'] not in only: continue
    audio = tts(ln)
    if not audio or len(audio) < 1000: sys.exit(f"Cartesia sent no audio for line {ln['id']}.")
    open(dst, 'wb').write(audio)
    print(f"{ln['id']:4s} {ln['character']:9s} {len(audio) // 1000:4d} kB  {ln['text']}", flush=True)

durs = {ln['id']: dur(os.path.join(out, ln['id'] + '.mp3')) for ln in doc['lines'] if os.path.exists(os.path.join(out, ln['id'] + '.mp3'))}
json.dump(durs, open(os.path.join(out, 'durations.json'), 'w'), indent=1)
print('voices ready:', len(durs), ' total speech:', round(sum(durs.values()), 1), 's')
