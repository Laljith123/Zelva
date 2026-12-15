#!/bin/bash
# Draws every character track for every frame (full HD sizes), three at a time, then the crowd.
set -e
cd /home/user/cj/char
TRACKS=$(node --input-type=module -e "import { TRACKS } from '/home/user/cj/char/acts.mjs'; console.log(TRACKS.map(t => t.name).join(' '))")
echo "tracks: $TRACKS"
printf '%s\n' $TRACKS | xargs -P 3 -I{} sh -c 'node render.mjs {} 1 1920 > /tmp/card_{}.log 2>&1 || { cat /tmp/card_{}.log; exit 1; }; tail -1 /tmp/card_{}.log'
node render.mjs crowd 1 1920 | tail -1
