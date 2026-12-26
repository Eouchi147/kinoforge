"""inkkit.py: what a film of What Would You Do? is written with. The same file is read twice: by ink3d.py, which builds and films its places, and by story.py, which lays out the page and only needs the names.
In a film: SPOT = the one colour; @stage def place(b, K) ... return T; @moves def mv_place(T, K, k, u); V('panel', 'place', (camera, target), (camera, target), lens, ex=brightness in stops, spot='names of the coloured things', sky='brush' | 'paper' | 'black', hz=where the brushed sky ends, **k)."""
import math, os, sys
import numpy as np
if os.environ.get('INK_SHOOT'):
    import importlib.util
    _d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'noor-3d', 'ways'); _q = importlib.util.spec_from_file_location('ways_all', _d + '/blender.py'); WAYS = importlib.util.module_from_spec(_q); _q.loader.exec_module(WAYS)
    globals().update({k: v for k, v in vars(WAYS).items() if not k.startswith(('__', 'mv_'))}); import inkprops; globals().update({k: v for k, v in vars(inkprops).items() if not k.startswith('__')}); PANELS = {}
    def V(n, stage, a, b, lens=(45, 47), ex=0., step=1, spot='', sky='brush', hz=.45, **k): PANELS[n] = dict(stage=stage, a=a, b=b, lens=lens, ex=ex, step=step, spot=spot.split(), sky=sky, hz=hz, k=dict(dict(secs=4.), **k))
else:
    PANELS = {}
    def V(n, stage, a, b, lens=(45, 47), ex=0., step=1, spot='', sky='brush', hz=.45, **k): PANELS[n] = dict(stage=stage, step=step, spot=spot.split(), k=k)
    def stage(f): return f
    moves = stage
# ---- the page: which cell of the nine, which sentences are said there ("beat.sentence"), which panels it holds
PAGE = []
def cell(at, say, art, cut=None, slant=30, sea=0., light=False, y=228, lead=False, when=None): PAGE.append(dict(at=at, say=say.split(), art=art.split(), cut=cut, slant=slant, sea=sea, light=light, y=y, when=when))
def ask(at, first, second, right=1, cut=.45): PAGE.append(dict(at=at, ask=(first, second), right=right, cut=cut))  # first, second: (panel, what it says, the same in Arabic); right: the one that takes the colour
