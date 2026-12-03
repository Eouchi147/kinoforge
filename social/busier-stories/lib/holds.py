"""List every shot that stays on screen longer than a limit (default 4.5 s). Usage: python3 holds.py <story dir> [limit]"""
import json, sys, os
TL = json.load(open(os.path.join(sys.argv[1], 'timeline.json'))); lim = float(sys.argv[2]) if len(sys.argv) > 2 else 4.5
sh = []
for b in TL['beats']:
    for v in (b['v'] if isinstance(b['v'], list) else [b['v']]):
        sh.append((TL['words'][b['word0'] + v['at']]['start'] - .1 if v.get('at') else b['start'], b['i'], v.get('k')))
bad = 0
for i, (s0, bi, k) in enumerate(sh):
    e = sh[i + 1][0] if i + 1 < len(sh) else TL['duration']
    if e - s0 > lim: bad += 1; print(f'beat {bi} {k}: {e - s0:.1f} s')
print(f'{len(sh)} shots, {bad} over {lim} s')
