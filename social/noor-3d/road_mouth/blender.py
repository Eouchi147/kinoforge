"""From the dark of the small cave, low (The Road, \"they will see us\"): the feet of the men who search come and stand before the opening; the rock wall inside; and, for the verse, the quiet opening when they are gone. Nobody inside is shown and nothing stands for them; the men outside are nameless and seen up to the belt."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
import numpy as np
B = stage.load('al_mouth', 'alive_mouth/blender.py'); SHOTS = stage.shots('road', 'mouth'); SETTINGS = dict(B.SETTINGS); S_ = stage.soft
SKY = {'steps': B.SUN, 'feet': B.SUN, 'dark': B.SUN, 'quiet': dict(B.SUN, sun=(-.55, .70), high=.30, power=6.5, warm=(1., .62, .36), sky=(.16, .30, .58), low=(.92, .62, .40), mid=(.58, .52, .52))}; EXPO = {'steps': .35, 'feet': .40, 'dark': 1.0, 'quiet': .40}
def build(bpy, ctx):
    st = B.build(bpy, ctx); from kit3d import prop; import cast; cv = stage.load('cv', 'alive_caravan/set.py'); C = st['C']; gz = C.actors[0]['ground']; K = st['K']
    C2 = cast.Cast(); st['C2'] = C2; D = ['olive', 'rust', 'indigo', 'wool', 'sand', 'madder', 'linen']
    for i, (who, mv, x0, y0, fc) in enumerate((('man', 'm_walk_neutral', 6.2, 1.9, 270), ('elder', 'm_walk_stroll_01', 9.0, 2.5, 268), ('man', 'm_walk_slow_01', -8.5, 3.2, 92), ('elder', 'm_walk_neutral_02', 12.5, 1.7, 271), ('man', 'm_walk_neutral', -12.0, 2.3, 90), ('man', 'm_walk_slow_01', 14.2, 3.6, 268), ('elder', 'm_walk_stroll_01', 17.5, 2.0, 270), ('man', 'm_walk_neutral', -17.0, 1.9, 91))): C2.add(who, mv, ('turban', 'veil', 'spear') if i % 3 else ('turban', 'veil'), at=(x0, y0, 0), face=fc, go=True, ground=gz, robe=D[i % 7], head='linen', phase=i * 7, cloak=i == 2, mantle='brown')
    C2.add('man', 'm_idle_look_around_01', ('turban', 'veil', 'spear'), at=(-1.02, 1.85, 0), face=-14, ground=gz, robe='brown', head='sand', phase=60); C2.add('elder', 'm_gestic_talk_neutral_01', ('turban', 'veil'), at=(-1.75, 2.15, 0), face=62, ground=gz, robe='sand', head='madder', phase=33)
    st['tw'] = [K.add('bush', prop(K, q), loc=(x, y, gz(x, y) - .02), rot=(0, 0, a)) for q, x, y, a in (('wild_rooibos_bush', 1.18, .72, .4), ('shrub_03', -1.32, .95, 2.), ('wild_rooibos_bush', -2.5, 4.4, 1.), ('shrub_03', 2.6, 5.8, 3.), ('wild_rooibos_bush', .6, 8.8, 5.)) if prop(K, q)]
    for o, h in zip(st['tw'], (.34, .30, .7, .6, .8)): k = h / max(o.data['size']); o.scale = (k, k, k)
    st['gr'] = stage.load('hills_', 'cave_hills/blender.py').Grass(bpy, cast, 150, lambda q, i: ((-1) ** i * q.uniform(.75, 1.7), q.uniform(.25, 1.1)) if i < 60 else (q.normal() * 2.6, 3.6 + abs(q.normal()) * 4), seed=4, ground=gz)
    st['cv'], st['now'], st['old'] = cv, None, None; return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; c = st['cam']
    if st['now'] != n:
        st['now'] = n; st['old'] = st['cv'].heaven(**SKY[n], old=st['old']); bpy.context.scene.view_settings.exposure = EXPO[n]; [setattr(a['o'], 'hide_render', n in ('dark', 'quiet') or n == 'steps' and not a.get('v')) for a in st['C'].actors + st['C2'].actors]
    if n == 'steps': loc = stage.aim(st['K'], c, u, (.10, -2.95, .40), (-.10, -2.75, .42), (.15, 1.2, .68), lens=27, fs=2.8, sharp=3.7); T0 = tt - 1.0
    elif n == 'feet': loc = stage.aim(st['K'], c, S_(u), (-.42, -2.85, .47), (-.18, -1.95, .43), (.05, 1.2, .62), lens=30, fs=2.8, sharp=(.0, 1.4, .5)); T0 = tt + 3.6
    elif n == 'dark': loc = stage.aim(st['K'], c, u, (.62, -2.55, .50), (.50, -2.35, .50), (-1.55, -.35, .60), lens=30, fs=2.8, sharp=2.2); T0 = 0
    else: loc = stage.aim(st['K'], c, S_(u), (-.10, -3.05, .42), (-.04, -2.15, .47), (.05, 1.5, .66), lens=29, fs=3.2, sharp=(0, .4, .4)); T0 = 0
    if n in ('steps', 'feet'): st['C'].set(T0); st['C2'].set(T0)
    st['gr'](t); st['dust'](t + 5, loc); [setattr(o, 'rotation_euler', (.030 * math.sin(t * 1.9 + k) + .016 * math.sin(t * 4.3 + k * 2), .036 * math.sin(t * 1.6 + k * 1.7), o.rotation_euler.z)) for k, o in enumerate(st['tw'])]
    for k, (o, (x, y, a, s)) in enumerate(zip(st['grains'], st['G'])): a = (a - .2 if n == 'steps' else a + 1.6 + (k % 5) * .35 if n == 'feet' else 1e3); p = tt - a; z = 1.10 - 4.9 * p * p if p > 0 else 9; o.location = (x, y, max(z, .09) if p > 0 else 9); o.rotation_euler = (p * 7, p * 5, 0) if p > 0 else (0, 0, 0)
