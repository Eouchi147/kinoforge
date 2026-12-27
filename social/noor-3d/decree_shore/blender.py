"""The sea at night, perfectly calm, stars in the water and a small boat that hardly moves (The Night of Decree, 'And all that time, there is peace'). The set is road_shore. Nobody is shown, no light stands for anyone."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
B = stage.load('rd_shore', 'road_shore/blender.py'); SHOTS = stage.shots('decree', 'shore'); SETTINGS = B.SETTINGS
B.LIGHT['night'] = dict(B.MOON, sun=(-.72, .40), high=.50, power=1.1)
def build(bpy, ctx):
    """the same beach, but nobody has walked on it: no tracks under the words of the verse"""
    load = stage.load
    def smooth(name, path):
        m = load(name, path)
        if name == 'sd': m.press = lambda X, Y, Z, *a, **k: Z
        return m
    stage.load = smooth
    try: return B.build(bpy, ctx)
    finally: stage.load = load
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; B.frame(bpy, stage.alias(ctx, {'still': 'night'}), st, i, t); st['lamp'].l.hide_render = st['lamp'].f.hide_render = True; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('siraj')]
    x, y = st['B'][0]['at']; st['sea'](t + 20, .22); stage.aim(st['K'], st['cam'], u, (x - 7.5, y - 9.5, 1.7), (x - 6.3, y - 9.9, 1.8), (x + .8, y + 3, 2.1), lens=28, fs=0)
