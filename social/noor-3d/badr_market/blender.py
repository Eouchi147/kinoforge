"""The market of Makkah (The Wells of Badr, 'their goods were sold'): what was carried out of the empty houses lies in a heap in the street, and people look through it. Everybody is nameless, from behind or with the cloth across the face."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
R = stage.load('r_market', 'road_market/blender.py'); A = R.A; SHOTS = stage.shots('badr', 'market'); SETTINGS = A.SETTINGS; P = dict; M_, E_, TV, dress = A.M_, A.E_, A.TV, A.dress; mix = stage.mix
A.CROWD['sold'] = [(E_, 'm_gestic_talk_neutral_01', TV, 1.05, 12.15, -62, dress(5, robe='sand', head='indigo', robes=0.)), (M_, 'm_crouch_idle', TV, -.62, 12.05, 28, dress(8, robe='madder', head='linen')), (E_, 'm_gestic_listen_neutral_01', TV, .35, 12.75, 4, dress(2, robe='grey', head='cream', robes=1.)), (M_, 'm_walk_neutral', TV, -.75, 15.4, 182, dress(3, go=True, robe='olive', head='saffron', robes=1.)), (M_, 'm_walk_neutral', ('turban', 'veil', 'burden'), .7, 17.6, 180, dress(4, go=True, robe='rust', head='wool')), ('donkey', 'stand', ('panniers',), 1.45, 14.6, 215, P(phase=5))] + [w for w in A.CROWD['listen'] if w[4] > 19]
A.LIGHT['sold'] = dict(sun=(-.42, .78), high=.55, warm=(1., .74, .48), exp=.95); _cam = A.cam
def cam(name, t, d):
    if name == 'sold': u = t / d; return mix((-.55, 8.45, 1.62), (-.25, 8.75, 1.50), u), (.12, 11.4, .62), 34, 3.2, 2.6
    return _cam(name, t, d)
A.cam = cam
def build(bpy, ctx):
    st = R.build(bpy, ctx); import things as I, wear, town as T; g = st['M'].gz; z = lambda a, b: g(a, b) + .012; q = I.folded((.05, 10.95, z(0, 11)), .60, .46, 5, 'dye-indigo', 12, 3, .036) + I.folded((.02, 10.98, z(0, 11) + .18), .55, .42, 3, 'dye-saffron', 20, 5, .034) + I.satchel((-.42, 10.75, z(-.4, 10.75)), -30, 1., .7) + I.waterskin((.12, 10.42, z(.1, 10.4)), 14, 1.) + I.bowl((-.28, 10.36, z(-.3, 10.4)), .13, .075, 'turned', 2) + I.bowl((-.27, 10.37, z(-.3, 10.4) + .035), .11, .066, 'turned', 5) + T.jar((.60, 10.80, z(.6, 10.8)), .52, 'clay', 3, 0) + T.jar((.78, 11.12, z(.8, 11.1)), .40, 'clay', 7, 1) + T.basket((.48, 10.40, z(.5, 10.4)), .17, .16, 'spice-dates', 2) + wear.roll((-.05, 11.42, z(0, 11.4) + .13), 1.35, .13, 'rug', 'rollend', (1, .10, 0), 2) + wear.roll((.10, 11.66, z(0, 11.6) + .11), 1.1, .11, 'blanket', 'rollend', (1, -.06, 0), 5) + [T.box((-.70, 11.15, z(-.7, 11.1) + .17), (.46, .30, .30), 'palmwood'), T.box((-.70, 11.15, z(-.7, 11.1) + .34), (.49, .33, .035), 'palmwood')]; T.put(q, 'taken'); return st
def frame(bpy, ctx, st, i, t): R.frame(bpy, ctx, st, i, t)
