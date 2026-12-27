"""The mountain above Makkah in The Night of Decree: the surah of the night (97) under the turning stars, until the first grey of the morning; the empty opening between the rocks; its path; the mountain that would have been lighter to move. The set is cave_mountain. Nobody is on it, and no shape and no light stands for anyone."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage, mount
B = stage.load('cv_mountain', 'cave_mountain/blender.py'); SHOTS = stage.shots('decree', 'peaks'); SETTINGS = B.SETTINGS; build = B.build; mix, S_ = stage.mix, stage.soft
ALIAS = {'verse': 'stars', 'mouth': 'gap', 'path': 'climb2', 'far': 'wide', 'mountain': 'path'}
B.LIGHT['gap'] = dict(B.DUSK, sun=(-.55, -.80), high=.16, power=1.5); B.DARK['gap'] = dict(col=(.20, .15, .19), far=700., most=.78); B.EXPO['gap'] = 1.25
B.LIGHT['path'] = dict(B.GOLD, sun=(.95, -.12), high=.20, power=8.)
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; first = st['now'] != ALIAS[n]; B.frame(bpy, stage.alias(ctx, ALIAS), st, i, t); K, cam = st['K'], st['cam']; gf = st['gf']; x, y = B.AT
    if n == 'verse':  # one whole night in one picture: the stars turn, then the edge of the sky grows pale
        d = S_((u - .62) / .38); w = B.sky(bpy, st, 'stars', sun=(-.55, -.62), high=.62 - .52 * d, warm=mix((.50, .66, 1.), (1., .66, .48), d), power=.42, sky=mix((.006, .012, .034), (.050, .095, .20), d), low=mix((.010, .016, .036), (.62, .36, .24), d), mid=mix((.008, .014, .036), (.20, .19, .27), d), glow=.25 * d); st['ns'].night(bpy, w) if d < .5 else None
        m = st['turn'] = mount.stars(bpy, w, k=.85 * (1 - .92 * d)); m.inputs['Rotation'].default_value = mount.milky(122, 40, 35, 22 * u - 8); bpy.context.scene.view_settings.exposure = 1.35 - .15 * d; stage.aim(K, cam, u, (3.4, -9.6, .95), (2.5, -9.2, 1.05), (-.4, 1.6, 4.4), lens=24)
    if n == 'far': stage.aim(K, cam, u, (x - 14, y - 10, gf(x - 14, y - 10) + 2.0), (x - 9, y - 10, gf(x - 9, y - 10) + 2.2), (-40, 0, 116.), lens=36)
    if n == 'mountain': stage.aim(K, cam, u, (x + 2.5, y - 5, gf(x + 2.5, y - 5) + .95), (x + 2.5, y - 1.5, gf(x + 2.5, y - 1.5) + 1.05), (10, 0, 172.), (0, 0, 196.), lens=46, fs=8., sharp=60.)
    cam.data.clip_end = 9000
