"""The mountain in the south by night (The Road): the way up between the rocks under the stars. Goats of the mountain stand on both sides and look; nobody is on the path."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('cv_mount', 'cave_mountain/blender.py'); mount = B.mount; SHOTS = stage.shots('road', 'mountain'); SETTINGS = B.SETTINGS; 
B.LIGHT['down'] = dict(B.LIGHT['down'], warm=(.24, .44, 1.), sun=(.55, -.30))
def build(bpy, ctx):
    st = B.build(bpy, ctx)  # the flock of the mountain, awake: five goats together beside the path
    for a, (x, y, f, k) in zip(st['C']['slope'][0].actors, ((1.55, 8.3, 215, 1.), (2.5, 9.3, 250, 1.), (-1.5, 9.6, 150, .95), (.95, 11.2, 235, .6), (-2.3, 11.4, 120, 1.))): a['at'][:2] = x, y; a['face'] = math.radians(f); a['v'] *= .5; a['size'] = k; a['o'].scale = (k,) * 3
    return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); u = q['u']; B.frame(bpy, stage.alias(ctx, {'night2': 'down'}), st, i, t); s = lambda x, y: float(mount.steep(x, y)); [setattr(r[0], 'hide_render', True) for r in st['roll']]; [setattr(o, 'hide_render', True) for o in st['D']['slope'].o]
    [setattr(a['o'], 'hide_render', False) for a in st['C']['slope'][0].actors]; bpy.context.scene.view_settings.exposure = 1.25
    stage.aim(st['K'], st['cam'], u, (.5, 2.6, s(.5, 2.6) + .75), (.2, 5.4, s(.2, 5.4) + .95), (.2, 16, s(.2, 16) + 1.6), (-.2, 19, s(-.2, 19) + 2.4), lens=25, fs=3.2, sharp=5.)
