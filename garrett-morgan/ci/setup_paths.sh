#!/bin/bash
# The build scripts use fixed paths under /home/user/gm3. Make them on the GitHub runner and copy the scripts in.
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
sudo mkdir -p /home/user && sudo chown "$(id -u)":"$(id -g)" /home/user
mkdir -p /home/user/gm3/{char/frames,blend,render,vo,audio,cap}
cp "$HERE"/char/*.mjs "$HERE"/char/package*.json /home/user/gm3/char/
cp "$HERE"/blend/*.py /home/user/gm3/blend/
echo "paths ready"
