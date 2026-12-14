#!/usr/bin/env python3
"""Makes one Cartesia MP3 per line of voice/lines.json.

usage: cartesia.py OUT_DIR            (calls Cartesia; needs the CARTESIA_API_KEY environment variable)
       cartesia.py OUT_DIR --from DIR (test run: copies MP3s that were made earlier instead of calling Cartesia)
The key is read from the environment and never printed. Only the Python standard library is used.
"""
import json, os, shutil, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
doc = json.load(open(os.path.join(HERE, 'lines.json')))
src = sys.argv[sys.argv.index('--from') + 1] if '--from' in sys.argv else None
KEY = os.environ.get('CARTESIA_API_KEY', '').strip()
if not src and not KEY:
    sys.exit('The CARTESIA_API_KEY secret is missing. Add it under Settings > Secrets and variables > Actions with exactly that name.')

def tts(text, voice_id):
    body = {'model_id': doc['model_id'], 'transcript': text, 'voice': {'id': voice_id}, 'language': doc['language'],
            'output_format': {'container': 'mp3', 'sample_rate': 44100, 'bit_rate': 192000}}
    req = urllib.request.Request('https://api.cartesia.ai/tts/bytes', data=json.dumps(body).encode(), method='POST',
                                 headers={'Authorization': 'Bearer ' + KEY, 'Cartesia-Version': '2026-08-14', 'Content-Type': 'application/json'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r: return r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='replace')[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3: continue
            sys.exit(f'Cartesia said {e.code}: {msg}')
        except urllib.error.URLError:
            if attempt == 3: raise

for ln in doc['lines']:
    dst = os.path.join(out, ln['id'] + '.mp3')
    if src: shutil.copy(os.path.join(src, ln['id'] + '.mp3'), dst)
    else:
        audio = tts(ln['text'], doc['characters'][ln['character']]['voice_id'])   # fetch first, then write
        if not audio or len(audio) < 1000: sys.exit(f"Cartesia sent no audio for line {ln['id']}.")
        open(dst, 'wb').write(audio)
    print(f"{ln['id']:5s} {ln['character']:8s} {os.path.getsize(dst) // 1000:4d} kB  {ln['text']}", flush=True)
print('voices ready:', len(doc['lines']))
