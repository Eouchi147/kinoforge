"""Makkah in its dry valley, about the year 600, from above the roofs: in the morning and at dawn (The Cave). Everybody is nameless and far away."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
SHOTS = stage.shots('cave', 'city'); SETTINGS = {'samples': 26, 'look': 'AgX - Medium High Contrast', 'exposure': .15, 'max_bounces': 4, 'denoising_prefilter': 'FAST'}; mix = stage.mix
LIGHT = {'above': dict(sun=(-.70, .55), high=.46, power=8.5, warm=(1., .74, .48), sky=(.16, .36, .72)), 'dawn': dict(sun=(.86, .50), high=.12, power=6.5, warm=(1., .56, .32), sky=(.09, .16, .36), low=(.95, .55, .34), mid=(.50, .42, .48), glow=1.)}
AIR = {'above': dict(col=(.90, .72, .54), far=700., most=.80), 'dawn': dict(col=(.66, .46, .40), far=800., most=.70)}
def build(bpy, ctx):
    M = stage.load('mk', 'alive_market/set.py'); cv = stage.load('cv', 'alive_caravan/set.py'); import town as T; m = M.City(); m.sun.hide_render = True; m.S.append(M.Doves(22, (-50, -44, 15), (4, -34, 21), 3.6, 2.6, 1.25)); return dict(m=m, T=T, cv=cv, cam=m.K.cam(30, 0), now=None, sky=cv.heaven(**LIGHT['above']))
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; m = st['m']
    if st['now'] != n: st['now'] = n; st['sky'] = st['cv'].heaven(old=st['sky'], **LIGHT[n]); st['T'].haze(**AIR[n], power=.92); st['T'].finish(); bpy.context.scene.view_settings.exposure = {'above': .15, 'dawn': .45}[n]
    if n == 'above': loc, to, lens = mix((-47, -80, 25), (-41, -71, 21.5), u), (2, -1, 1.5), 32
    else: loc, to, lens = mix((-62, -34, 11.5), (-57, -30.5, 10.6), u), (0, -4, 3.4), 34
    m.set(t + 1.5, loc); stage.aim(m.K, st['cam'], 0, loc, loc, to, lens=lens)
