#!/usr/bin/env python3
"""Cold storage walkthrough: stabilize + grade + upscale the chosen shots, cut them to the ElevenLabs voiceover,
add lower-third labels, an end card, and the music bed.

usage: build.py SOURCE_VIDEO WORK_DIR OUT.mp4 [--music music.mp3]
Voice lines are WORK_DIR/vo/line01.mp3 .. line09.mp3.
"""
import json, os, subprocess, sys

SRC, WORK, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
MUSIC = sys.argv[sys.argv.index('--music') + 1] if '--music' in sys.argv else None
SEG_DIR = os.path.join(WORK, 'segs'); os.makedirs(SEG_DIR, exist_ok=True)
W, H, FPS = 1920, 1080, 30
XF = 0.35            # dissolve between shots
LEAD, GAP, TAIL, END = 1.0, 0.9, 1.2, 3.6

# shots (source seconds) for each voice line, in order; each line's slot is filled from these
SHOTS = [
    [(5.8, 12.0)],                              # 1 entry corridor
    [(142.0, 149.5)],                           # 2 the big processing hall opening up
    [(46.0, 51.9), (14.0, 18.2)],               # 3 frozen storage: pallet racking, then a frozen room
    [(34.0, 41.5)],                             # 4 container freezer rooms with twin evaporators
    [(104.0, 110.0)],                           # 5 green-floor chill rooms
    [(120.0, 121.6), (124.0, 131.2)],           # 6 blast chiller / blast freezer units and doors
    [(196.0, 201.6), (315.5, 320.0)],           # 7 processing area, strip curtains
    [(182.0, 186.0), (176.5, 181.0)],           # 8 staircase / mezzanine, evaporator wall
    [(340.0, 350.0)],                           # 9 wide blue-floor hall + end card
]
LABELS = {3: 'FROZEN STORAGE  ·  -18°C', 4: '4 CONTAINER FREEZERS', 5: 'CHILLERS  ·  0 TO 4°C',
          6: 'BLAST CHILLER  &  BLAST FREEZER', 7: 'PROCESSING AREA'}
GRADE = ('grayworld,eq=contrast=1.08:brightness=0.015:saturation=1.12,'
         'colortemperature=temperature=7200:mix=0.35')
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FONT_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))


lines = [os.path.join(WORK, 'vo', f'line{i:02d}.mp3') for i in range(1, 10)]
ld = [dur(p) for p in lines]
starts, t = [], LEAD
for d in ld:
    starts.append(t); t += d + GAP
TOTAL = starts[-1] + ld[-1] + TAIL + END

# visual slots: line 1 from 0, each slot ends where the next line starts; the last runs to the end
bounds = [0.0] + starts[1:] + [TOTAL]
pieces = []   # (src_start, length) in output order
for i, shots in enumerate(SHOTS):
    need = bounds[i + 1] - bounds[i]
    for (a, b) in shots:
        if need <= 0.01: break
        take = min(b - a, need)
        pieces.append((a, take)); need -= take
    if need > 0.01:   # stretch the last shot of this slot if the footage ran short
        a, l = pieces[-1]; pieces[-1] = (a, l + need)

# render each piece: padded extract -> vidstab (2 pass) -> grade -> 1080p, with XF overlap (except the last)
seg_files = []
for k, (a, l) in enumerate(pieces):
    L = l + (XF if k < len(pieces) - 1 else 0)
    pad0 = min(1.0, a)
    out = os.path.join(SEG_DIR, f's{k:02d}.mp4'); trf = os.path.join(SEG_DIR, f's{k:02d}.trf')
    seg_files.append(out)
    if os.path.exists(out) and '--fresh' not in sys.argv: continue
    common = ['-ss', f'{a - pad0:.3f}', '-t', f'{L + pad0 + 1.0:.3f}', '-i', SRC]
    run(['ffmpeg', '-loglevel', 'error', '-y', *common, '-vf', f'vidstabdetect=shakiness=6:accuracy=15:result={trf}', '-f', 'null', '-'])
    vf = (f'vidstabtransform=input={trf}:smoothing=18:zoom=3:optzoom=0:interpol=bicubic,'
          f'trim=start={pad0:.3f}:duration={L:.3f},setpts=PTS-STARTPTS,fps={FPS},'
          f'format=gbrpf32le,{GRADE},format=yuv420p,'
          f'scale={W}:{H}:flags=lanczos,unsharp=5:5:0.55:5:5:0')
    run(['ffmpeg', '-loglevel', 'error', '-y', *common, '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out])

# join with dissolves
inputs, fc, prev, acc = [], [], '0:v', 0.0
for f in seg_files: inputs += ['-i', f]
for k in range(1, len(seg_files)):
    acc += pieces[k - 1][1]
    lab = f'x{k}'
    fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={XF}:offset={acc:.3f}[{lab}]')
    prev = lab

# lower-third labels (fade in/out) on lines 3-7, and the end card
def label(text, t0, t1):
    a = f"if(lt(t,{t0}),0,if(lt(t,{t0}+0.4),(t-{t0})/0.4,if(lt(t,{t1}-0.4),1,if(lt(t,{t1}),({t1}-t)/0.4,0))))"
    return (f"drawbox=x=96:y=ih-210:w=8:h=74:color=white@1.0:t=fill:enable='between(t,{t0},{t1})',"
            f"drawtext=fontfile={FONT_B}:text='{text}':x=126:y=h-206:fontsize=52:fontcolor=white:alpha='{a}':"
            f"shadowcolor=black@0.45:shadowx=0:shadowy=3")
ov = []
for i, txt in LABELS.items():
    t0 = starts[i - 1] + 0.2; t1 = starts[i - 1] + ld[i - 1] + 0.5
    ov.append(label(txt.replace(':', r'\:'), t0, t1))
e0 = TOTAL - END
fade = f"min(1,max(0,(t-{e0})/0.6))"
ov.append(f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.55:t=fill:enable='gte(t,{e0})'")
ov.append(f"drawtext=fontfile={FONT_B}:text='COLD STORAGE.':x=(w-tw)/2:y=h/2-110:fontsize=96:fontcolor=white:alpha='{fade}'")
ov.append(f"drawtext=fontfile={FONT_M}:text='BUILT FOR SCALE.':x=(w-tw)/2:y=h/2+10:fontsize=64:fontcolor=white@0.92:alpha='{fade}'")
fc.append(f"[{prev}]{','.join(ov)},fade=t=in:st=0:d=0.6,fade=t=out:st={TOTAL - 0.8:.3f}:d=0.8[v]")

# audio: voice lines at their starts (light polish), music bed ducked under the voice
n = len(seg_files)
for p in lines: inputs += ['-i', p]
vo_labels = []
for i in range(9):
    ms = int(starts[i] * 1000)
    fc.append(f'[{n + i}:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120,adelay={ms}|{ms},apad=whole_dur={TOTAL:.3f}[vo{i}]')
    vo_labels.append(f'[vo{i}]')
fc.append(f"{''.join(vo_labels)}amix=inputs=9:normalize=0,atrim=0:{TOTAL:.3f}[voice]")
if MUSIC:
    inputs += ['-i', MUSIC]
    m = n + 9
    fc.append(f"[{m}:a]aresample=48000,atrim=0:{TOTAL:.3f},asetpts=PTS-STARTPTS,volume=0.32,"
              f"afade=t=out:st={TOTAL - 1.0:.3f}:d=1.0[mus]")
    fc.append('[voice]asplit=2[voice1][key]')
    fc.append('[mus][key]sidechaincompress=threshold=0.04:ratio=6:attack=40:release=600:makeup=1[duck]')
    SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'interviews', 'public', 'sfx', 'reel')
    e0 = TOTAL - END
    inputs.extend(['-i', os.path.join(SFX, 'whoosh.wav'), '-i', os.path.join(SFX, 'boom.wav')])
    w, b = m + 1, m + 2
    wm, bm = int((e0 - 0.35) * 1000), int(e0 * 1000)
    fc.append(f'[{w}:a]aresample=48000,volume=0.35,adelay={wm}|{wm}[wsh]')
    fc.append(f'[{b}:a]aresample=48000,volume=0.45,adelay={bm}|{bm}[bm]')
    fc.append(f"[duck]volume='if(gte(t,{e0}),1.6,1)':eval=frame[duck2]")
    fc.append('[voice1][duck2][wsh][bm]amix=inputs=4:normalize=0:duration=first[mix]')
else:
    fc.append('[voice]anull[mix]')
fc.append('[mix]loudnorm=I=-14:TP=-1.5:LRA=9[a]')

run(['ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
     '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
     '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', OUT])
print(json.dumps({'total': round(TOTAL, 2), 'starts': [round(s, 2) for s in starts], 'pieces': len(pieces)}))
