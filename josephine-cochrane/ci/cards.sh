#!/bin/bash
# Draws every character track for every frame (full HD sizes), three at a time in batches of 40 frames (a fresh process each, about 2 GB at most), then the crowd.
set -e
cd /home/user/cj/char
TRACKS=$(node --input-type=module -e "import { TRACKS } from '/home/user/cj/char/acts.mjs'; console.log(TRACKS.map(t => t.name).join(' '))")
echo "tracks: $TRACKS"
printf '%s\n' $TRACKS | xargs -P 3 -I{} sh -c 'bash ./track.sh {} 1 1920 > /tmp/card_{}.log 2>&1 || { cat /tmp/card_{}.log; exit 1; }; cat /tmp/card_{}.log'
# crowd: 8 walking sources, also in fresh processes of 40 frames; the last batch links every crowd card to its source
read -r CLO CHI < <(node -e "const F=+(process.env.FPS??30);console.log(Math.round(41.4*F)-1, Math.round(58.5*F)+2)")
for ((lo=CLO; lo<=CHI; lo+=40)); do FR_LO=$lo FR_HI=$((lo+39)) node render.mjs crowd 1 1920 | tail -1; done
# every track must have a card for every frame it is on screen
python3 - <<'PY'
import json, os, math
fps = int(os.environ.get('FPS', 30)); meta = json.load(open('/home/user/cj/char/meta.json')); bad = 0
for n, m in meta.items():
    want = round(m['t1'] * fps) - round(m['t0'] * fps) + 1; have = len(os.listdir(f'/home/user/cj/char/frames/{n}'))
    if have < want - 2: print('missing cards:', n, have, 'of', want); bad += 1
print('cards checked'); raise SystemExit(bad)
PY
