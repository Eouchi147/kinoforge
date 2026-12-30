"""The market street of Makkah in The Road: an empty bowl that people walk past, the chain on its post, the strong who pass the poor, men who talk close together, an ordinary morning with nobody near us (the line speaks of one man). Everybody is nameless, from behind or with the cloth across the face."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('cv_market', 'cave_market/blender.py'); A = B.A; SHOTS = stage.shots('road', 'market'); SETTINGS = A.SETTINGS; P = dict; M_, E_, W_, TV, dress, walkers = A.M_, A.E_, A.W_, A.TV, A.dress, A.walkers; mix = stage.mix; S_ = stage.soft
A.CROWD.update({
    'poor3': [(E_, 'm_walk_neutral_02', TV, .05, 15.2, 181, dress(0, go=True, cloak=True, robe='cream', head='cream', mantle='madder', mantles=1.)), (M_, 'm_walk_neutral', TV, -.10, 20.2, 1, dress(3, go=True, robe='olive', head='saffron', robes=1.)), (E_, 'm_walk_stroll_01', TV, .55, 22.4, 0, dress(5, go=True, robe='indigo', head='linen')), (W_, 'f_walk_neutral', (), -.02, 25.4, 0, dress(6, go=True, robe='plum', head='plum')), (M_, 'm_walk_slow_01', TV, .75, 16.4, 179, dress(8, go=True, robe='rust', head='wool')), ('goat', 'walk', (), .9, 19.6, 0, P(go=True))] + walkers(12, 19., 1.5, 131, .5, 1.5),
    'chain2': A.CROWD['chain'], 'poor4': A.CROWD['poor2'],
    'listen': [(E_, 'm_gestic_talk_neutral_01', TV, .42, 11.35, -48, dress(5, robe='sand', head='indigo', robes=0.)), (M_, 'm_gestic_listen_neutral_01', TV, -.38, 11.70, 62, dress(8, robe='madder', head='linen', cloak=True, mantle='brown')), (E_, 'm_gestic_talk_relaxed_01', TV, .18, 12.35, 12, dress(2, robe='grey', head='cream', cloak=False))] + walkers(13, 14.2, 1.3, 141, .6, 1.7),
    'known': [('camel', 'walk', ('rugs', 'halter'), -.55, 21.5, 0, P(go=True, phase=5)), ('donkey', 'walk', ('panniers',), .8, 15.5, 180, P(go=True, fur=(.74, .84, .92))), ('goat', 'walk', (), -.2, 13.2, 180, P(go=True)), ('goat2', 'stand', (), 1.0, 11.6, 230, P()), ('hen', 'rest', (), .35, 10.6, 60, P())] + walkers(16, 20., 1.2, 151, .5, 1.6)})
A.LIGHT.update({'poor3': dict(sun=(-.35, .82), high=.62, warm=(1., .74, .48), exp=1.0), 'chain2': dict(A.LIGHT['chain'], sun=(-.45, .72), exp=.60), 'poor4': dict(sun=(.30, .82), high=.55, warm=(1., .72, .46), exp=.80), 'listen': dict(sun=(-.60, .55), high=.42, power=8.5, warm=(1., .66, .38), exp=1.0), 'known': dict(sun=(.40, .88), high=.34, power=9., warm=(1., .70, .44), exp=.85)})
_cam = A.cam
def cam(name, t, d):
    if name == 'poor3': d = sum(s['dur'] for s in SHOTS if s['name'].startswith('poor3'))
    u = t / d; e = S_(u); f = S_((u - .42) / .38)
    if name == 'poor3' and (v := stage.view((0, 0, 0), (0, 0, 0), (-.05, 19.6, 1.05), None)): k = v[0]; loc = mix(v[1], v[2], k); return loc, v[3], v[5], v[6], v[7] or math.dist(loc, v[3])  # its second and third camera
    if name == 'poor3': return mix((-.40, 15.20, .50), (-.28, 15.42, .56), u), mix((-.62, 16.6, .20), (-.05, 19.6, 1.05), f), 32, 2.8, mix((1.25,), (3.6,), f)[0]
    if name == 'chain2': return mix((-.30, 6.85, .46), (-.52, 6.70, .50), e), mix((-.96, 8.0, .50), (-.90, 8.0, .56), e), 38, 2.4, 1.40
    if name == 'poor4': return mix((-.20, 15.1, .55), (-.32, 15.35, .52), u), mix((-.95, 17.0, .66), (-1.0, 17.0, .64), u), 38, 2.4, 2.05
    if name == 'listen': return mix((-1.55, 8.60, 1.46), (-1.15, 8.75, 1.45), u), (.10, 11.7, 1.42), 46, 2.0, 3.25
    if name == 'known': return mix((.9, 7.6, 2.55), (.55, 8.5, 2.25), u), mix((-.1, 15, 1.1), (0, 16, 1.3), u), 30, 4., 5.
    return _cam(name, t, d)
A.cam = cam
def build(bpy, ctx):
    st = B.build(bpy, ctx); import things as I; I.mats(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.split('.')[0] == 'bowl']; st['T'].put(I.bowl((-.70, 16.35, st['M'].gz(-.70, 16.35) - .004), .150, .085, 'turned', 3), 'emptybowl'); st['T'].finish(); return st
def frame(bpy, ctx, st, i, t): B.frame(bpy, ctx, st, i, t); st['chain'].hide_render = ctx['timeline'].at(t + 1e-6)['name'] != 'chain2'
