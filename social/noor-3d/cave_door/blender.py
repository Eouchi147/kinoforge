"""A house in Makkah at night, seen from its yard (The Cave, 'It starts very small'): a door stands open by a hand's width and a line of lamplight lies on the ground. Nobody is shown."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
SHOTS = stage.shots('cave', 'door'); SETTINGS = {'samples': 48, 'look': 'AgX - Medium High Contrast', 'exposure': .9, 'max_bounces': 6, 'denoising_prefilter': 'FAST'}; S_ = stage.soft
def build(bpy, ctx):
    import room as R; r = R.Room(bpy, 5); r.light('night', (.35, -.75), .60); r.din.data.energy = r.dwin.data.energy = 0; mount.stars(bpy, bpy.context.scene.world, k=.6, rot=mount.milky(170, 36, 30)); K, T = r.K, r.T; g = lambda x, y: -.10
    T.put(r.I.folded((.6, -.2, .02), .5, .4, 4, 'dye-madder', 0, 5, .03) + T.jar((1.15, -.35, .0), .6, 'clay', 4, 0) + [T.box((1.35, .55, .22), (.5, .5, .44), 'palmwood')], 'inner'); lamp = r.nt.Lamp(K, (1.35, .55, .445), 170., 3, 1.3, .3)
    r.C.add('hen', 'rest', (), at=(R.W + 1.5, 1.35, -.10), face=230, smooth=1); r.C.add('goat', 'stand', (), at=(R.W + 2.1, -1.3, -.10), face=70, smooth=1); T.finish(); return dict(r=r, R=R, lamp=lamp, cam=K.cam(35, 2.8))
def frame(bpy, ctx, st, i, t):
    r, W = st['r'], st['R'].W; u = t / SHOTS[0]['dur']; r.open(3 + 17 * S_((t - .5) / 2.4)); loc = stage.aim(r.K, st['cam'], u, a=(W + 3.05, -1.05, 1.05), b=(W + 2.75, -.60, 1.00), to=(W + .1, .56, .58), lens=30, fs=2.8, sharp=2.9); r.set(t + 2, loc); st['lamp'](t); bpy.context.scene.view_settings.exposure = 1.15
