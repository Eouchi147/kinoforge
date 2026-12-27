"""A house in Makkah that is not theirs any more (The Wells of Badr, 'their houses were taken'): the door stands open, nameless men carry the things out."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('r_lane', 'road_lane/blender.py'); SHOTS = stage.shots('badr', 'lane'); SETTINGS = R.SETTINGS
R.LIGHT['sold'] = (dict(sun=(-.86, .10), high=.62, power=9., warm=(1., .78, .54), sky=(.20, .38, .70), low=(.94, .78, .58), mid=(.62, .64, .66), gain=1.2), dict(col=(.92, .78, .60), far=300.), .85)
def build(bpy, ctx):
    st = R.build(bpy, ctx); C, T = st['C'], st['T']; import things as I, wear; I.mats(); z = st['gz']; TV = ('turban', 'veil'); L = st['shot']['sold'] = []
    for who, mv, p, x, y, f, k in (('man', 'm_walk_neutral', TV + ('burden',), 1.75, 7.95, 270, dict(go=True, robe='olive', head='madder')), ('elder', 'm_walk_neutral_02', TV, .55, 7.35, 236, dict(go=True, robe='sand', head='indigo', phase=9)), ('elder', 'm_gestic_talk_neutral_01', TV, .75, 9.75, 330, dict(robe='wool', head='saffron')), ('man', 'm_gestic_listen_neutral_01', TV, -.10, 10.35, 105, dict(robe='grey', head='cream', robes=1.)), ('donkey', 'stand', ('panniers',), -1.35, 9.6, 200, dict(phase=7)), ('camel', 'low', ('halter', 'rugs'), -2.3, 12.6, 235, dict(phase=3)), ('hen', 'rest', (), -2.9, 7.6, 40, {})): L.append(C.add(who, mv, p, at=(x, y, 0), face=f, ground=z, smooth=1, **k))
    b = lambda x, y: (x, y, z(x, y) + .012); T.put(I.folded(b(1.25, 6.85), .58, .44, 5, 'dye-madder', 80, 3, .036) + T.jar(b(1.35, 9.05), .52, 'clay', 3, 0) + T.jar(b(1.10, 9.30), .38, 'clay', 6, 1) + wear.roll((.92, 6.65, z(.9, 6.6) + .13), 1.2, .12, 'rug', 'rollend', (.25, 1, 0), 2) + T.basket(b(1.30, 6.30), .20, .19, 'spice-dates', 4) + I.satchel(b(.45, 9.0), 200, 1., .8), 'taken'); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u, tt = q['u'], q['t']; R.frame(bpy, ctx, st, i, t); st['door'].rotation_euler.z = math.radians(78); stage.aim(st['K'], st['cam'], u, (-4.4, 5.6, 1.62), (-3.7, 6.0, 1.52), (1.5, 8.5, 1.15), lens=28, fs=5., sharp=5.2)
