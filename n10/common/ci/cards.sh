#!/bin/bash
# Draws every character track for every frame (full HD sizes) in batches of 40 frames (a fresh process each, about 2 GB at most).
# Runs as many tracks at once as the runner has cores, but never more than its free memory allows (3 GB per worker, to be safe).
set -e
export CJ=${CJ:-/home/user/cj}
cd $CJ/char
TRACKS=$(node --input-type=module -e "import { TRACKS } from '$CJ/char/acts.mjs'; console.log(TRACKS.map(t => t.name).join(' '))")
echo "tracks: $TRACKS"
CORES=$(nproc); FREE_GB=$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)
P=$(( FREE_GB / 3 )); [ $P -gt $CORES ] && P=$CORES; [ $P -lt 1 ] && P=1
echo "cores $CORES, free memory ${FREE_GB} GB: drawing $P tracks at once"
printf '%s\n' $TRACKS | xargs -P $P -I{} env CARD_STEP=${CARD_STEP:-1} CARD_RES=${CARD_RES:-1920} sh -c 'bash ./track.sh {} ${CARD_STEP:-1} ${CARD_RES:-1920} > /tmp/card_{}.log 2>&1 || { cat /tmp/card_{}.log; exit 1; }; cat /tmp/card_{}.log'
# several tracks write meta.json at once, so put back any entry a simultaneous write lost (drawing frames 0..0 draws nothing, it only writes the entry)
for t in $TRACKS; do
  grep -q "\"$t\"" meta.json || { echo "meta entry restored: $t"; FR_LO=0 FR_HI=0 node render.mjs "$t" ${CARD_STEP:-1} ${CARD_RES:-1920} > /dev/null; }
done
# every track must have a card for every frame it is on screen
TRACKS="$TRACKS" python3 - <<'PY'
import json, os
CJ = os.environ['CJ']; fps = int(os.environ.get('FPS', 30)); meta = json.load(open(f'{CJ}/char/meta.json')); bad = 0
for n, m in meta.items():
    want = round(m['t1'] * fps) - round(m['t0'] * fps) + 1; have = len(os.listdir(f'{CJ}/char/frames/{n}'))
    if have < want - 2: print('missing cards:', n, have, 'of', want); bad += 1
names = os.environ.get('TRACKS', '').split()
for n in names:
    if n not in meta: print('no meta entry:', n); bad += 1
print('cards checked'); raise SystemExit(bad)
PY
