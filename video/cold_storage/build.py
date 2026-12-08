#!/usr/bin/env python3
"""Cold storage walkthrough for City Cool AC Systems Contracting LLC: stabilize + grade + upscale the chosen shots,
cut them to the ElevenLabs voiceover, add lower-third labels, a logo end card and the music bed.

usage: build.py SOURCE_VIDEO WORK_DIR OUT_BASENAME [--music music.mp3] [--fresh]
Writes OUT_BASENAME_16x9.mp4 (1920x1080) and OUT_BASENAME_9x16.mp4 (1080x1920, for Reels).
Voice lines: WORK_DIR/vo/line01.mp3 .. line08.mp3 and line09b.mp3 (the line naming the company).
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, WORK, OUTB = sys.argv[1], sys.argv[2], sys.argv[3]
MUSIC = sys.argv[sys.argv.index('--music') + 1] if '--music' in sys.argv else None
FRESH = '--fresh' in sys.argv
SEG_DIR = os.path.join(WORK, 'segs2'); os.makedirs(SEG_DIR, exist_ok=True)
PY = '/root/.claude/skills/effects/.venv/bin/python'
W, H, FPS = 1920, 1080, 30
XF = 0.35
LEAD, GAP, OUTRO = 1.0, 0.9, 1.8
LOGO = os.path.join(HERE, 'citycool_logo_white.png')
COMPANY = 'CITY COOL AC SYSTEMS CONTRACTING LLC'
SFX = os.path.join(HERE, '..', 'interviews', 'public', 'sfx', 'reel')

SHOTS = [
    [(5.8, 12.0)],                              # 1 entry corridor
    [(142.0, 149.5)],                           # 2 the big processing hall opening up
    [(46.0, 51.9), (14.0, 18.2)],               # 3 frozen storage: pallet racking, then a frozen room
    [(34.0, 41.5)],                             # 4 container freezer rooms with twin evaporators
    [(104.0, 110.0)],                           # 5 green-floor chill rooms
    [(120.0, 121.6), (124.0, 131.2)],           # 6 blast chiller / blast freezer units and doors
    [(196.0, 201.6), (315.5, 320.0)],           # 7 processing area, strip curtains
    [(182.0, 186.0), (176.5, 181.0)],           # 8 staircase / mezzanine, evaporator wall
    [(338.0, 350.0)],                           # 9 wide blue-floor hall under the end card
]
LABELS = {3: 'FROZEN STORAGE  ·  -18°C', 4: '4 CONTAINER FREEZERS', 5: 'CHILLERS  ·  0 TO 4°C',
          6: 'BLAST CHILLER  &  BLAST FREEZER', 7: 'PROCESSING AREA'}
GRADE = ('grayworld,eq=contrast=1.08:brightness=0.015:saturation=1.12,'
         'colortemperature=temperature=7200:mix=0.35')
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FONT_M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FONT_S = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(path):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]))


lines = [os.path.join(WORK, 'vo', f'line{i:02d}.mp3') for i in range(1, 9)] + [os.path.join(WORK, 'vo', 'line09b.mp3')]
ld = [dur(p) for p in lines]
starts, t = [], LEAD
for d in ld:
    starts.append(t); t += d + GAP
TOTAL = starts[-1] + ld[-1] + OUTRO
E0 = starts[-1] + 0.15          # end card (logo + company) comes up as the company is named

bounds = [0.0] + starts[1:] + [TOTAL]
pieces = []
for i, shots in enumerate(SHOTS):
    need = bounds[i + 1] - bounds[i]
    for (a, b) in shots:
        if need <= 0.01: break
        take = min(b - a, need)
        pieces.append((a, take)); need -= take
    if need > 0.01:
        a, l = pieces[-1]; pieces[-1] = (a, l + need)

# 1) each piece: padded extract -> feature/phase stabilizer -> grade -> 1080p
seg_files = []
for k, (a, l) in enumerate(pieces):
    L = l + (XF if k < len(pieces) - 1 else 0)
    pad0 = min(1.0, a)
    raw = os.path.join(SEG_DIR, f'r{k:02d}.mp4'); stb = os.path.join(SEG_DIR, f't{k:02d}.mp4'); out = os.path.join(SEG_DIR, f's{k:02d}.mp4')
    seg_files.append(out)
    if os.path.exists(out) and not FRESH: continue
    run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{a - pad0:.3f}', '-t', f'{L + pad0 + 1.0:.3f}', '-i', SRC, '-an', '-vf', f'fps={FPS}',
         '-c:v', 'libx264', '-crf', '8', '-preset', 'fast', raw])
    run([PY, '-I', os.path.join(HERE, 'stab.py'), raw, stb, '--mode', 'phase', '--sigma', '10', '--norot', '--zoom', '1.12'])
    vf = (f'trim=start={pad0:.3f}:duration={L:.3f},setpts=PTS-STARTPTS,'
          f'format=gbrpf32le,{GRADE},format=yuv420p,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.55:5:5:0')
    run(['ffmpeg', '-loglevel', 'error', '-y', '-i', stb, '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out])

# 2) join with dissolves into one graded master (no text)
master = os.path.join(SEG_DIR, 'master.mp4')
if FRESH or not os.path.exists(master) or os.path.getmtime(master) < max(os.path.getmtime(f) for f in seg_files):
    inputs, fc, prev, acc = [], [], '0:v', 0.0
    for f in seg_files: inputs += ['-i', f]
    for k in range(1, len(seg_files)):
        acc += pieces[k - 1][1]
        fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={XF}:offset={acc:.3f}[x{k}]'); prev = f'x{k}'
    run(['ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', f'[{prev}]',
         '-c:v', 'libx264', '-crf', '10', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-t', f'{TOTAL:.3f}', master])


def alpha(t0, t1, f=0.4):
    return f"if(lt(t,{t0}),0,if(lt(t,{t0}+{f}),(t-{t0})/{f},if(lt(t,{t1}-{f}),1,if(lt(t,{t1}),({t1}-t)/{f},0))))"


def esc(s):
    return s.replace(':', r'\:').replace("'", r"\'")


def compose(vertical, out):
    fc = []
    if vertical:
        # sharp square crop of the shot over a blurred, darkened fill of the same shot
        fc.append('[0:v]split=2[bgsrc][fgsrc]')
        fc.append('[bgsrc]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.10:saturation=0.9[bg]')
        fc.append('[fgsrc]crop=1080:1080:420:0[fg]')
        fc.append('[bg][fg]overlay=0:400[base]')
        vw, vh = 1080, 1920
        lab_x, lab_y, lab_fs = 80, 1530, 50
    else:
        fc.append('[0:v]null[base]')
        vw, vh = W, H
        lab_x, lab_y, lab_fs = 126, H - 206, 52
    ov = []
    for i, txt in LABELS.items():
        t0 = starts[i - 1] + 0.2; t1 = starts[i - 1] + ld[i - 1] + 0.5
        ov.append(f"drawbox=x={lab_x - 30}:y={lab_y - 4}:w=8:h={int(lab_fs * 1.42)}:color=white@1.0:t=fill:enable='between(t,{t0},{t1})'")
        ov.append(f"drawtext=fontfile={FONT_B}:text='{esc(txt)}':x={lab_x}:y={lab_y}:fontsize={lab_fs}:fontcolor=white:alpha='{alpha(t0, t1)}':"
                  f"shadowcolor=black@0.45:shadowx=0:shadowy=3")
    if vertical:   # small brand line at the top of the reel throughout (fades out under the end card)
        ov.append(f"drawtext=fontfile={FONT_S}:text='{esc(COMPANY)}':x=(w-tw)/2:y=250:fontsize=30:fontcolor=white@0.85:alpha='{alpha(0.6, E0 + 0.2, 0.6)}'")
    fade = f"min(1,max(0,(t-{E0})/0.6))"
    ov.append(f"drawbox=x=0:y=0:w=iw:h=ih:color=0x0E1B26@0.66:t=fill:enable='gte(t,{E0})'")
    if vertical:
        ty, cy, sy, lsz = 1020, 1150, 1240, 300
        ov.append(f"drawtext=fontfile={FONT_B}:text='{esc(COMPANY)}':x=(w-tw)/2:y={ty}:fontsize=44:fontcolor=white:alpha='{fade}'")
        ov.append(f"drawtext=fontfile={FONT_B}:text='COLD STORAGE.':x=(w-tw)/2:y={cy}:fontsize=84:fontcolor=white:alpha='{fade}'")
        ov.append(f"drawtext=fontfile={FONT_M}:text='BUILT FOR SCALE.':x=(w-tw)/2:y={sy}+30:fontsize=56:fontcolor=white@0.92:alpha='{fade}'")
        logo_y = 620
    else:
        ty, cy, sy, lsz = 640, 760, 860, 230
        ov.append(f"drawtext=fontfile={FONT_B}:text='{esc(COMPANY)}':x=(w-tw)/2:y={ty}:fontsize=46:fontcolor=white:alpha='{fade}'")
        ov.append(f"drawtext=fontfile={FONT_B}:text='COLD STORAGE.  BUILT FOR SCALE.':x=(w-tw)/2:y={cy}:fontsize=58:fontcolor=white@0.92:alpha='{fade}'")
        logo_y = 330
    fc.append(f"[base]{','.join(ov)}[txt]")
    # logo: white mark, fades in with the end card
    fc.append(f"[1:v]scale=-1:{lsz},format=rgba,fade=t=in:st={E0:.3f}:d=0.6:alpha=1[lg]")
    fc.append(f"[txt][lg]overlay=x=(W-w)/2:y={logo_y}:enable='gte(t,{E0})',fade=t=in:st=0:d=0.6,fade=t=out:st={TOTAL - 0.8:.3f}:d=0.8[v]")

    # audio: voice lines at their starts, music ducked under the voice, soft whoosh into the end card (no impact)
    inputs = ['-i', master, '-loop', '1', '-t', f'{TOTAL:.3f}', '-i', LOGO]
    n = 2
    for p in lines: inputs += ['-i', p]
    vo = []
    for i in range(len(lines)):
        ms = int(starts[i] * 1000)
        fc.append(f'[{n + i}:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120,adelay={ms}|{ms},apad=whole_dur={TOTAL:.3f}[vo{i}]')
        vo.append(f'[vo{i}]')
    fc.append(f"{''.join(vo)}amix=inputs={len(lines)}:normalize=0,atrim=0:{TOTAL:.3f}[voice]")
    m = n + len(lines)
    inputs += ['-i', MUSIC, '-i', os.path.join(SFX, 'whoosh.wav')]
    fc.append(f"[{m}:a]aresample=48000,atrim=0:{TOTAL:.3f},asetpts=PTS-STARTPTS,volume=0.32,afade=t=out:st={TOTAL - 1.2:.3f}:d=1.2[mus]")
    fc.append('[voice]asplit=2[voice1][key]')
    fc.append('[mus][key]sidechaincompress=threshold=0.04:ratio=6:attack=40:release=600:makeup=1[duck]')
    fc.append(f"[duck]volume='if(gte(t,{E0 + 6.0}),1.6,1)':eval=frame[duck2]")
    wm = int((E0 - 0.35) * 1000)
    fc.append(f'[{m + 1}:a]aresample=48000,volume=0.3,adelay={wm}|{wm}[wsh]')
    fc.append('[voice1][duck2][wsh]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[a]')
    run(['ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
         '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
         '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', out])


compose(False, OUTB + '_16x9.mp4')
compose(True, OUTB + '_9x16.mp4')
print(json.dumps({'total': round(TOTAL, 2), 'end_card': round(E0, 2), 'starts': [round(s, 2) for s in starts], 'pieces': len(pieces)}))
