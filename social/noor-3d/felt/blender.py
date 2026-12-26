"""Little Lantern (20 films): one toy world of felt. The tools and the light: kit.py; the puppets: kin.py; the places of each film: one file per film (row of twenty numbers each). Nobody of the stories is ever a puppet: only animals, things, and today's rabbit family.
A shot: V(number, place, (camera, looks at) at the start, the same at the end, lens, stop, focus, step, secs, f). A place: @stage def name(b, K) returns its things and base(t), which puts everybody back where they belong. f(T, t, u, L) then moves the puppets of this shot: t seconds, u from 0 to 1, L the length of the shot (t jumps by the step of the shot, as in real stop motion; the camera glides).
STEP is written by ../ways/steps.py felt from the step= of the shots."""
import importlib.util, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); sys.path[:0] = [H, D]
_q = importlib.util.spec_from_file_location('felt_custom', D + '/custom/blender.py'); CU = importlib.util.module_from_spec(_q); _q.loader.exec_module(CU)
from kit import *; from kin import *
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..'); mix, ease, out = CU.mix, CU.ease, CU.out
SETTINGS = dict(samples=40, look='AgX - Medium High Contrast', exposure=.25, max_bounces=4, clamp_indirect=4)
HOLD = True  # between two key pictures the puppets keep still: the frame comes from the first key alone (film.py)
LEN = 0  # seconds of the shot in the film, set by film.py; without it the shot's own secs
STEP = {}
SHOTS, STAGES, STEPS = {}, {}, {}
def stage(f): STAGES[f.__name__] = f; return f
def V(n, stage, a, b, lens=(45, 47), stop=5., ex=0., focus=None, step=3, secs=4., **k): SHOTS[n] = dict(stage=stage, a=a, b=b, lens=lens, stop=stop, ex=ex, focus=focus, secs=secs, k=k); STEPS[n] = step
def seq(u, *a):
    """seq(u, (from, value), ...): the value that holds at u"""
    v = a[0][1]
    for q, x in a:
        if u >= q: v = x
    return v
FILMS = ['cast', 'anger', 'ark', 'basket', 'camel', 'cat', 'dog', 'hands', 'hoopoe', 'kisses', 'long', 'moon', 'nughayr', 'race', 'seed', 'share', 'sleep', 'spring', 'stars', 'truth', 'whale']
for _f in FILMS:
    if os.path.exists(f'{H}/{_f}.py'): exec(compile(open(f'{H}/{_f}.py').read(), f'{H}/{_f}.py', 'exec'), globals())
EACH, DURATION = 4., 4. * (max(SHOTS) + 1); CU.SHOTS, CU.STAGES = SHOTS, STAGES; build = CU.build
def shot(S, n, u):
    s = SHOTS[n]; T = CU.place(S, s['stage']); K = T['K']; S['b'].context.scene.view_settings.exposure = SETTINGS['exposure'] + s['ex']; L = LEN or s['secs']; q = STEPS[n] / 24; t = math.floor(u * L / q + 1e-4) * q if STEPS[n] < 12 else u * L; u_ = min(1., t / L); T.get('base') and T['base'](t); f = s['k'].get('f'); f and f(T, t, u_, L); e = u * u * (3 - 2 * u) * .4 + u * .6; q = [np.array([mix(x, y, e) for x, y in zip(*p)]) for p in zip(s['a'], s['b'])]; c = T['cam'].data; K.look(T['cam'], tuple(q[0]), tuple(q[1]), lens=mix(*s['lens'], e)); fo = s['focus']; c.dof.use_dof = s['stop'] > 0; c.dof.aperture_fstop = s['stop'] or 8; c.dof.focus_distance = float(np.linalg.norm((np.array(fo) if fo else q[1]) - q[0]))
def frame(bpy, ctx, S, i, t): n = int(t / EACH); shot(S, n, (t - n * EACH) / EACH)
