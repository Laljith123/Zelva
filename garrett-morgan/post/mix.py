#!/usr/bin/env python3
"""Mixes the fitted voices over the music and sound-effects bed.

usage: mix.py BED_WAV OUT_WAV
Voices: cleaned up (low cut, a little presence), levelled, with the line's effect (hood, megaphone, echo, room).
Music and effects are turned down and duck further under every line. Final loudness about -14 LUFS for Shorts, peaks under -1.5 dB.
"""
import json, os, subprocess, sys
G = '/home/user/gm3'; HERE = os.path.dirname(os.path.abspath(__file__))
doc = json.load(open(os.path.join(HERE, '..', 'voice', 'lines.json'))); eff = {l['id']: l.get('effect', 'none') for l in doc['lines']}
tl = json.load(open(f'{G}/timeline.json'))
FX = {'none': '', 'hood': 'highpass=f=180,lowpass=f=2400,aecho=0.8:0.5:4:0.35,',
      'megaphone': 'highpass=f=450,lowpass=f=3200,volume=2,alimiter=limit=0.6,',
      'echo': 'aecho=0.8:0.6:110|230|370:0.25|0.14|0.07,', 'room': 'aecho=0.8:0.4:70:0.18,'}
inp = ['-i', sys.argv[1]]; parts, labs = [], []
for i, (t0, k, t1) in enumerate(tl['lines'], 1):
    inp += ['-i', f'{G}/vo/{k}.wav']
    parts.append(f'[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,highpass=f=85,equalizer=f=250:t=q:w=1:g=-2,'
                 f'equalizer=f=3200:t=q:w=1.2:g=4,acompressor=threshold=0.12:ratio=3:attack=5:release=120:makeup=1.5,{FX[eff[k]]}'
                 f'loudnorm=I=-15:TP=-2:LRA=6,aresample=44100,adelay={int(round(t0 * 1000))}:all=1[v{i}]')
    labs.append(f'[v{i}]')
g = ';'.join(parts) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:duration=longest:normalize=0,apad,asplit=2[vox][key];' \
    '[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=-8dB[bedq];[bedq][key]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300:makeup=1[bedd];' \
    '[bedd][vox]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100,alimiter=limit=0.84:level=false[a]'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', g, '-map', '[a]', '-t', str(tl['dur']), '-c:a', 'pcm_s16le', sys.argv[2]], check=True)
print('mixed', len(labs), 'lines over the bed ->', sys.argv[2])
