"""Writes the STEP line of blender.py from the step= of every shot (film.py reads it as text). Run it after adding shots: python3 steps.py, or python3 steps.py felt for the scene next door."""
import re, os, glob, sys
H = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(H, '..', sys.argv[1]) if len(sys.argv) > 1 else H; S = {}; E = 3 if len(sys.argv) > 1 else 12  # the step of a shot that names none
for p in sorted(glob.glob(H + '/*.py')):
    if os.path.basename(p) in ('blender.py', 'steps.py'): continue
    for x in open(p):
        m = re.match(r'V\((\d+),', x)
        if m: q = re.search(r'\bstep=(\d+)', x); assert int(m[1]) not in S, m[1]; S[int(m[1])] = int(q[1]) if q else E
s = open(H + '/blender.py').read(); s = re.sub(r'\nSTEP = \{[^}]*\}', '\nSTEP = {' + ', '.join(f'{k}: {v}' for k, v in sorted(S.items()) if v != 12) + '}', s, count=1); open(H + '/blender.py', 'w').write(s); print(len(S), 'shots')
