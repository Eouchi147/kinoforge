"""Finish a character scene: burn word-by-word captions (from timeline.json) and add the mix.
The scene itself is rendered silent and without captions, in any technique (three.js, canvas, Blender).
Usage: python3 finish.py <silent.mp4> <scene audio dir> <out.mp4> [--no-captions] [--hi F2C14E] [--y 1410] [--size 78] [--font "Inter ExtraBold"] [--fps 30] [--crf 20]
Captions sit in a band around y 1330..1480 of a 1080x1920 frame: keep faces and hands out of it.
"""
import json, os, subprocess, sys, tempfile

src, d, out = sys.argv[1], sys.argv[2], sys.argv[3]
def opt(k, dflt):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else dflt
HI = opt('--hi', 'F2C14E'); Y = int(opt('--y', 1410)); SIZE = int(opt('--size', 78)); FONT = opt('--font', 'Inter ExtraBold'); FPS = opt('--fps', '30'); CRF = opt('--crf', '20')
TL = json.load(open(os.path.join(d, 'timeline.json')))
W = TL['words']

def bgr(rgb): return rgb[4:6] + rgb[2:4] + rgb[0:2]
def ts(x):
    x = max(0, x); h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'

# groups of up to 3 words, never across a beat or a sentence end
groups, cur = [], []
for i, w in enumerate(W):
    cur.append(i)
    last = i + 1 == len(W) or W[i + 1]['beat'] != w['beat'] or w['w'][-1] in '.?!' or len(cur) == 3
    if last: groups.append(cur); cur = []

lines = []
for gi, g in enumerate(groups):
    g_end = min(W[g[-1]]['end'] + .35, W[groups[gi + 1][0]]['start'] - .04 if gi + 1 < len(groups) else TL['duration'])
    for k, i in enumerate(g):
        a = W[i]['start'] if k else W[g[0]]['start'] - .04
        b = min(W[g[k + 1]]['start'] if k + 1 < len(g) else g_end, g_end)   # never past the group's end: two captions must not share a frame
        if b - a < .03: continue                                            # a word that starts as the next group does keeps the previous highlight
        txt = ' '.join(('{\\c&H' + bgr(HI) + '&}' + W[j]['w'] + '{\\c&HFFFFFF&}') if j == i else W[j]['w'] for j in g)
        lines.append(f'Dialogue: 0,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\pos(540,{Y})}}{txt}')

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT},{SIZE},&H00FFFFFF,&H00FFFFFF,&H00141008,&H96000000,0,0,0,0,100,100,-1,0,1,7,3,5,60,60,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(lines) + '\n'

with tempfile.TemporaryDirectory() as td:
    p = os.path.join(td, 'cap.ass'); open(p, 'w').write(ass)
    r = subprocess.run(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-i', src, '-i', os.path.join(d, 'mix.wav'),
                        '-vf', "scale=1080:1920:flags=lanczos" + ('' if '--no-captions' in sys.argv else f",ass={p}"), '-map', '0:v', '-map', '1:a',
                        '-c:v', 'libx264', '-crf', CRF, '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', FPS,
                        '-c:a', 'aac', '-b:a', '160k', '-t', str(TL['duration']), '-movflags', '+faststart', out])
    sys.exit(r.returncode)
