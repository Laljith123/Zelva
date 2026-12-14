#!/bin/bash
# Draws every character track as PNG cards (with mouths from mouth.json), three tracks at a time.
set -e
cd /home/user/gm3/char
TRACKS=$(node --input-type=module -e "import { TRACKS } from '/home/user/gm3/char/clips3.mjs'; console.log(TRACKS.map(t => t.name).join(' '))")
echo "tracks: $TRACKS"
printf '%s\n' $TRACKS | xargs -P 3 -I{} sh -c 'node render3.mjs {} 1 > /tmp/card_{}.log 2>&1 || { cat /tmp/card_{}.log; exit 1; }; echo "drew {}: $(ls frames/{} | wc -l) cards"'
