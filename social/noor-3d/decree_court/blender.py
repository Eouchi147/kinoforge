"""A lane of Makkah in The Night of Decree: the most powerful men of the city walk by in their cloaks (nameless, from behind); then only the lane itself: the empty way, the cloth that beats again and again, the shade that closes over the sand, the picture that loses its sharpness, birds that go up, and one calm picture for the verse (80:1-4). The set is road_lane.
The blind man, the Prophet and every Companion are never shown, and nothing stands for them."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'films')); import stage
B = stage.load('rd_lane', 'road_lane/blender.py'); SHOTS = stage.shots('decree', 'court'); SETTINGS = B.SETTINGS; S_, mix = stage.soft, stage.mix; L_ = B.LIGHT; D, N, E = L_['donkeys'], L_['noon'], L_['evening']
GOLD = (dict(D[0], sun=(-.70, .60), high=.42, power=8.), D[1], 1.35)
L_.update({'men': GOLD, 'silk': (dict(D[0], sun=(.55, .80), high=.36, power=8.), D[1], 1.30), 'lane': (dict(N[0], sun=(.30, .62), high=.80), dict(col=(.90, .76, .58), far=170.), 1.05), 'cloth': (dict(N[0], sun=(.35, .80), high=.60, power=9.), dict(col=(.88, .80, .70), far=300.), .85),
           'shade': (dict(N[0], sun=(-.10, .55), high=.85, power=11.), N[1], .80), 'blur': (dict(N[0], sun=(-.30, .70), high=.70), dict(col=(.92, .80, .62), far=130.), .95), 'birds': (dict(D[0], sun=(-.55, .70), high=.40, power=8.), dict(col=(.90, .72, .54), far=420.), 1.05),
           'verse': (dict(D[0], sun=(-.80, .42), high=.17, power=5.5, warm=(1., .54, .28), sky=(.095, .18, .40)), dict(col=(.80, .50, .34), far=300.), 1.55), 'street': (dict(D[0], sun=(.62, .55), high=.44, power=8.5), D[1], 1.25)})
def build(bpy, ctx):
    st = B.build(bpy, ctx); C, gz, T, W = st['C'], st['gz'], st['T'], st['W']; M1, E1, TV = 'man', 'elder', ('turban', 'veil')
    def who(n, *A):
        for a in A: st['shot'].setdefault(n, []).append(C.add(a[0], a[1], a[2], at=(a[3], a[4], 0), face=a[5], ground=gz, **a[6]))
    R = lambda robe, head, mantle, ph=0, **k: dict(robe=robe, head=head, mantle=mantle, cloak=True, mantles=1., go=True, smooth=1, phase=ph, **k)
    who('men', (E1, 'm_walk_neutral_02', ('turban',), -.80, 9.9, 180, R('cream', 'cream', 'madder')), (M1, 'm_walk_neutral', ('turban',), .90, 9.6, 180, R('sand', 'saffron', 'teal', 9)), (E1, 'm_walk_neutral_02', ('turban',), .30, 10.3, 180, R('olive', 'linen', 'indigo', 5)), (M1, 'm_walk_neutral', ('turban',), -.36, 10.1, 180, R('rust', 'madder', 'brown', 13)), (E1, 'm_walk_neutral_02', TV, -.85, 11.4, 180, R('grey', 'olive', 'plum', 17)), (M1, 'm_walk_neutral', TV, .75, 11.7, 180, R('cream', 'sand', 'madder', 21)), (E1, 'm_walk_neutral_02', ('turban',), .0, 12.3, 180, R('sand', 'teal', 'brown', 25)), (M1, 'm_walk_neutral', TV, -.55, 13.4, 180, R('olive', 'cream', 'indigo', 29)))  # seven of them side by side and far off, nobody in front, nobody alone: no one can be taken for him
    who('silk', ('camel', 'walk', ('silk', 'halter'), .10, 9.4, 180, dict(go=True, phase=4, smooth=1)), (M1, 'm_walk_slow_01', ('turban',), -.78, 8.2, 180, R('cream', 'saffron', 'madder', 7)), (E1, 'm_walk_stroll_01', ('turban',), .82, 8.5, 180, R('sand', 'cream', 'teal', 3)), ('camel', 'walk', ('rugs', 'halter'), -.30, 14.6, 180, dict(go=True, phase=15)))
    who('lane', ('hen', 'rest', (), .55, 4.9, 210, dict(smooth=1)), ('hen', 'rest', (), .95, 4.2, 120, dict(phase=9, smooth=1)), ('hen', 'rest', (), -.75, 6.4, 60, dict(phase=17, smooth=1)), ('hen', 'rest', (), .25, 7.3, 300, dict(phase=23, smooth=1)))
    who('blur', ('donkey', 'walk', ('panniers',), .1, 11.0, 180, dict(go=True, smooth=1)), ('donkey', 'walk', ('panniers',), -.65, 13.0, 180, dict(go=True, phase=11)), ('goat2', 'walk', (), -.85, 9.9, 180, dict(go=True, phase=5, smooth=1)), ('goat', 'walk', (), .75, 9.6, 180, dict(go=True, smooth=1)))
    who('birds', ('goat', 'stand', (), -5.0, 11.7, 100, {})); who('verse', ('goat', 'stand', (), -5.4, 10.9, 70, dict(smooth=1)), ('goat2', 'graze', (), -6.6, 9.6, 40, dict(phase=20, smooth=1)), ('hen', 'rest', (), -3.6, 8.6, 210, dict(smooth=1)))
    F = ['kameez']; K_ = ['sand', 'olive', 'madder', 'cream', 'indigo', 'rust', 'brown', 'plum', 'grey']
    who('street', *[((M1, E1, 'woman')[i % 3], ('m_walk_neutral', 'm_walk_stroll_01', 'f_walk_neutral')[i % 3], ((TV, TV, ())[i % 3]), x, y, f, dict(go=True, smooth=1 if y < 11 else 0, phase=i * 5, robe=K_[i], head=K_[(i + 4) % 9], **(dict(cloak=True, mantle=K_[(i + 2) % 9]) if i % 3 == 0 else {}))) for i, (x, y, f) in enumerate(((-.95, 11.0, 180), (.05, 13.6, 180), (.95, 10.8, 180), (-.40, 11.4, 180), (.40, 15.0, 180), (-1.0, 14.0, 180), (.35, 16.2, 180), (-.6, 18.4, 180), (.9, 19.6, 180)))], ('donkey', 'walk', ('panniers',), -.05, 14.6, 180, dict(go=True)))
    # a long cloth over the lane, tied at one side only: the wind lifts it again and again
    W.add(T.awning((-1.7, 8.2, 3.05), (1.7, 8.3, 3.35), (1.7, 10.9, 3.30), (-1.7, 10.8, 2.95), .50, seed=44, amp=2.6), 'dye-rust', (5, 2)); st['up'] = stage.load('mk', 'alive_market/set.py').Doves(18, (-4.6, 9.5, .2), (-1.2, 14.5, 12.), 2.9, 2.0, 1.1, 5); return st
def frame(bpy, ctx, st, i, t):
    q = ctx['timeline'].at(t + 1e-6); n, u, tt = q['name'], q['u'], q['t']; B.frame(bpy, ctx, st, i, t); K = st['K']; aim = lambda a, b, to, to2=None, k=u, **w: stage.aim(K, st['cam'], k, a, b, to, to2, **w)
    if n == 'men': aim((.30, 1.1, 1.25), (.15, 2.3, 1.35), (-.05, 9, 1.45), lens=32, fs=4., sharp=8.)
    if n == 'silk': aim((-1.15, 5.6, 1.35), (-.95, 6.3, 1.45), (.05, 10.2, 1.75), lens=36, fs=2.4, sharp=3.7)
    if n == 'lane': aim((-.10, -1.2, 1.25), (.05, .9, 1.20), (.0, 14, 1.35), lens=30, fs=3.5, sharp=6.5)
    if n == 'cloth': aim((-.9, 6.1, 1.15), (-.75, 6.5, 1.12), (.25, 9.9, 3.15), lens=24, fs=0)
    if n == 'shade': aim((-.55, 5.7, .78), (-.45, 6.2, .70), (.15, 9.6, .02), lens=30, fs=3.2, sharp=3.2)
    if n == 'blur': c = aim((-.25, 5.6, 1.45), (-.25, 5.6, 1.45), (.05, 14, 1.35), lens=36); k = S_(u / .72); d = st['cam'].data; d.dof.use_dof = True; d.dof.aperture_fstop = 5.6 * (.07 ** k); d.dof.focus_distance = 6. * (.055 ** k)
    if n == 'birds': aim((-4.6, 3.6, 1.15), (-4.3, 4.3, 1.3), (-1.6, 13, 4.2), (-1.0, 14, 7.0), k=S_(u), lens=25, fs=0)
    if n == 'verse': aim((-6.9, 3.9, 1.55), (-6.0, 4.5, 1.62), (1.4, 11.0, 2.55), lens=27, fs=0)
    if n == 'street': aim((.55, 2.6, 1.95), (.35, 3.8, 1.85), (-.05, 12, 1.30), lens=32, fs=4., sharp=8.)
    [setattr(o[0], 'hide_render', True) for o in st['doves'].o]; [setattr(o[0], 'hide_render', n != 'birds') for o in st['up'].o]; st['up'](tt + .15)
