# lay the Cartesia voices on the bed: EQ + gentle compression per line, duck the bed under them, -14 LUFS
import subprocess, sys
sys.path.insert(0, '/home/user/cj/audio'); from timeline import T, END
V = '/home/user/cj/vo'
inp = ['-i', '/home/user/cj/audio/bed.wav']; parts = []; labs = []
for i, (lid, t0) in enumerate(T.items(), 1):
    inp += ['-i', f'{V}/{lid}.wav']; ms = int(round(t0 * 1000))
    parts.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,"
                 f"acompressor=threshold=0.12:ratio=3:attack=5:release=120:makeup=1.4,loudnorm=I=-16:TP=-2:LRA=7,aresample=44100,adelay={ms}:all=1[v{i}]")
    labs.append(f'[v{i}]')
g = ';'.join(parts) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:duration=longest:normalize=0,apad,asplit=2[vox][key];' + \
    '[0:a]volume=-7dB[bq];[bq][key]sidechaincompress=threshold=0.02:ratio=7:attack=15:release=300:makeup=1[bd];' + \
    '[bd][vox]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100,alimiter=limit=0.84:level=false[a]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-filter_complex', g, '-map', '[a]', '-t', f'{END:.2f}', '/home/user/cj/audio/mix.wav'], check=True)
print('mix written')
