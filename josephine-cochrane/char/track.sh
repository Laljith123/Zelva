#!/bin/bash
# Draws one character track in chunks of $CHUNK frames (default 400), one process per chunk, so memory stays low.
# usage: track.sh NAME STEP RES
set -e
cd "$(dirname "$0")"
LAST=$(node -e "const F=+(process.env.FPS??30);console.log(Math.round(58.08*F)+1)")
C=${CHUNK:-400}
for ((lo=1; lo<=LAST; lo+=C)); do
  out=$(FR_LO=$lo FR_HI=$((lo+C-1)) node render.mjs "$1" "$2" "$3")   # a crash stops the script (set -e)
  echo "$out" | grep -v " frames 0$" || true
done
