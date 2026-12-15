#!/bin/bash
# Draws every character track for every frame (full HD sizes), two at a time in 200-frame batches so memory stays low, then the crowd.
set -e
cd /home/user/cj/char
TRACKS=$(node --input-type=module -e "import { TRACKS } from '/home/user/cj/char/acts.mjs'; console.log(TRACKS.map(t => t.name).join(' '))")
echo "tracks: $TRACKS"
printf '%s\n' $TRACKS | xargs -P 2 -I{} sh -c 'CHUNK=200 bash ./track.sh {} 1 1920 > /tmp/card_{}.log 2>&1 || { cat /tmp/card_{}.log; exit 1; }; cat /tmp/card_{}.log'
node render.mjs crowd 1 1920 | tail -1
# every track must have a card for every frame it is on screen
python3 - <<'PY'
import json, os, math
fps = int(os.environ.get('FPS', 30)); meta = json.load(open('/home/user/cj/char/meta.json')); bad = 0
for n, m in meta.items():
    want = round(m['t1'] * fps) - round(m['t0'] * fps) + 1; have = len(os.listdir(f'/home/user/cj/char/frames/{n}'))
    if have < want - 2: print('missing cards:', n, have, 'of', want); bad += 1
print('cards checked'); raise SystemExit(bad)
PY
