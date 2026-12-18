# lay the Cartesia voices on the music and sound effects. Narration comes first:
# each voice line gets EQ + gentle compression; the music sits low and dips further under every line;
# the effects dip a little less; the whole mix ends at -14 LUFS.
#   MUSIC_DB  music level before ducking (default -15 dB)
#   STEM=vox|music|sfx  write just that part (for checking levels), otherwise the full mix
import os; CJ = os.environ.get('CJ', '/home/user/cj')
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from timeline import T, END
A = os.path.dirname(os.path.abspath(__file__)); V = os.environ.get('VO', CJ + '/vo')
MUSIC_DB = float(os.environ.get('MUSIC_DB', '0')); SFX_DB = float(os.environ.get('SFX_DB', '-6')); STEM = os.environ.get('STEM', '')
inp = ['-i', f'{A}/music.wav', '-i', f'{A}/sfx.wav']; parts = []; labs = []
for i, (lid, t0) in enumerate(T.items(), 2):
    inp += ['-i', f'{V}/{lid}.wav']; ms = int(round(t0 * 1000))
    parts.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,"
                 f"acompressor=threshold=0.12:ratio=3:attack=5:release=120:makeup=1.4,loudnorm=I=-16:TP=-2:LRA=7,aresample=44100,adelay={ms}:all=1[v{i}]")
    labs.append(f'[v{i}]')
g = ';'.join(parts) + ';' + ''.join(labs) + f'amix=inputs={len(labs)}:duration=longest:normalize=0,apad,asplit=3[vox][k1][k2];' + \
    f'[0:a]volume={MUSIC_DB}dB,equalizer=f=2500:t=q:w=1.5:g=-3[mq];[mq][k1]sidechaincompress=threshold=0.05:ratio=4:attack=40:release=500:makeup=1[mus];' + \
    f'[1:a]volume={SFX_DB}dB[sq];[sq][k2]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=250:makeup=1[fx];'
if STEM:
    keep = {'vox': '[vox]', 'music': '[mus]', 'sfx': '[fx]'}[STEM]
    sink = ''.join(f'{l}anullsink;' for l in ('[vox]', '[mus]', '[fx]') if l != keep)
    g += sink + f'{keep}aresample=44100[a]'
else:
    g += '[mus][fx][vox]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100,alimiter=limit=0.84:level=false[a]'
out = os.environ.get('OUT', f'{A}/mix.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-filter_complex', g, '-map', '[a]', '-t', f'{END:.2f}', out], check=True)
print('mix written', out)
