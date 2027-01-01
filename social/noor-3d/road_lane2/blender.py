"""The lane of The Road once more: the white noon without hens, the door that stays shut while the two speak, and the morning after the night of the armed men: the fire is out, their spears lean on the wall, nobody is there. cutfilm.py takes a picture from <scene>2 when it is there."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
def calm(B):
    old, stage = B.frame, B.stage; B.SHOTS.append(dict(name='morning', dur=5.25)); noon = B.LIGHT['noon']
    early = (dict(sun=(-.62, -.36), high=.62, power=8., warm=(1., .74, .50), sky=(.17, .33, .62), low=(.98, .74, .54), mid=(.56, .58, .66), gain=1.2, glow=1.2), dict(col=(.94, .76, .60), far=280.), .95)
    def frame(bpy, ctx, st, i, t):
        q = ctx['timeline'].at(t + 1e-6); n, u = q['name'], q['u']; B.LIGHT['noon'] = early if n == 'morning' else noon
        if st.get('last') != n: st['last'] = n; st['now'] = None
        old(bpy, stage.alias(ctx, {'morning': 'noon'}), st, i, t); st['door'].rotation_euler.z = 0.; [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]
        if n == 'morning':
            [setattr(o, 'hide_render', False) for o in st['spears']]; [setattr(o, 'hide_render', not o.name.startswith('sticks')) for o in st['fo']]
            stage.aim(st['K'], st['cam'], u, (-5.0, 6.0, 1.30), (-4.3, 6.5, 1.26), (1.5, 8.7, 1.25), None, lens=30, fs=3.5, sharp=6.2)
    B.frame = frame
tall.of(globals(), 'road_lane', True, fix=calm, noon=1.0, door=1.0, morning=1.0)
