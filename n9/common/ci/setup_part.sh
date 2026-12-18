#!/bin/bash
# Make a work folder for one part of the Garbo series: CJ=<dir> setup_part.sh PART
# Copies the shared scripts, then that part's own scenes, acting and score over them.
set -e
PART=$1; G=$(cd "$(dirname "$0")/../.." && pwd); CJ=${CJ:?set CJ}
# on a GitHub runner /home/user does not exist and only root may make it, so make it with sudo and hand it to the runner's user
if ! mkdir -p "$CJ" 2>/dev/null; then
  sudo mkdir -p "$CJ" && sudo chown -R "$(id -u)":"$(id -g)" "$(dirname "$CJ")" "$CJ"
fi
mkdir -p "$CJ"/{char/frames,blend,render,vo,audio,cap,test,seq}
cp "$G"/common/char/*.mjs "$G"/common/char/*.sh "$G"/common/char/package*.json "$CJ"/char/
cp "$G"/common/blend/*.py "$CJ"/blend/
cp "$G"/common/audio/*.py "$CJ"/audio/
cp "$G"/voice/lines.json "$CJ"/audio/
cp "$G"/${PDIR:-part$PART}/char/*.mjs "$CJ"/char/
cp "$G"/${PDIR:-part$PART}/blend/*.py "$CJ"/blend/
cp "$G"/${PDIR:-part$PART}/audio/*.py "$CJ"/audio/
[ -d "$G"/common/char/node_modules ] && [ ! -e "$CJ"/char/node_modules ] && ln -s "$G"/common/char/node_modules "$CJ"/char/node_modules || true
echo "part $PART ready in $CJ"
