#!/bin/bash
# The build scripts use fixed paths under /home/user/cj. Make them on the GitHub runner and copy the scripts, voices and portrait in.
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
sudo mkdir -p /home/user && sudo chown "$(id -u)":"$(id -g)" /home/user
mkdir -p /home/user/cj/{char/frames,blend,render,vo,audio,cap,test,seq}
cp "$HERE"/char/*.mjs "$HERE"/char/*.sh "$HERE"/char/package*.json "$HERE"/char/portrait.png /home/user/cj/char/
cp "$HERE"/blend/*.py /home/user/cj/blend/
cp "$HERE"/audio/*.py /home/user/cj/audio/
cp "$HERE"/vo/*.wav "$HERE"/vo/info.json /home/user/cj/vo/
echo "paths ready"
