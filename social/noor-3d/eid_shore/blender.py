"""The sea in the first light of the morning, small waves on the sand, under the recitation of 2:185 (the Eid film). One calm picture; nobody is there, the sun stays outside the picture and nothing stands for anyone. The set is road_shore."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('rd_shore', 'road_shore/blender.py'); SHOTS = stage.shots('eid', 'shore'); SETTINGS = B.SETTINGS; build = B.build
B.LIGHT['hunters'] = dict(B.DAWN, sun=(-.92, -.30), high=.26, power=4.6, warm=(1., .74, .54), sky=(.16, .30, .54), low=(1., .74, .58), mid=(.62, .62, .70), glow=.3); B.EXPO['hunters'] = .55
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; first = st.get('now') is None; B.frame(bpy, stage.alias(ctx, {'verse': 'hunters'}), st, i, t); [setattr(a['o'], 'hide_render', True) for a in st['C'].actors]
    for o in [b[k] for b in st['B'] for k in 'os'] + [o for o in bpy.data.objects if o.name.split('.')[0] == 'stone']: o.hide_render = True
    [setattr(o[0], 'hide_render', False) for o in st['dv'].o]; st['dv'](q['t'] * .5 + 1); stage.aim(st['K'], st['cam'], u, (-6.2, -3.4, 1.15), (-4.4, -3.0, 1.30), (1.5, 10., 1.05), (2.4, 10., 1.25), lens=30, fs=0)
