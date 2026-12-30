"""Two pictures on the hill once more: 'answer' without the man through whom the camera went, 'turn' from farther off and from the side, so that the wrapped faces stay small. cutfilm.py takes a picture from <scene>3 when it is there."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alive')); import tall
LEN = {'answer': 4.5, 'turn': 7.0}
def again(B):
    [x.update(dur=LEN[x['name']]) for x in B.SHOTS if x['name'] in LEN]; old, draw = B.cam, B.frame
    def cam(n, u, st):
        c = old(n, u, st)
        if n == 'turn': z = c['a'][2] - 1.74; c = dict(a=(6.0, 13.5, z + 3.5), b=(7.4, 12.2, z + 3.3), to=(17.5, -2.5, z + 1.7), lens=40, fs=4., sharp=14.)
        return c
    def frame(bpy, ctx, st, i, t):
        r = draw(bpy, ctx, st, i, t)
        if ctx['timeline'].at(t + 1e-6)['name'] == 'answer': [setattr(a['o'], 'hide_render', True) for a in st['C']['listen'].actors if min(math.dist(a['o'].location[:2], p) for p in ((11., -5.9), (11.25, -5.7), (11.5, -5.5))) < 1.25]
        return r
    B.cam, B.frame = cam, frame
tall.of(globals(), 'cave_hill', True, fix=again, **{k: 1.0 for k in LEN})
