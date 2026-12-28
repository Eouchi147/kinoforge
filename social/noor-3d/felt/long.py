# Papa is a mountain (numbers 460 to 479). Today: a big round back of blue wool that a little one climbs; never more than the back. The night long ago: a mosque of palm trunks, its lamps, the stars over its roof of leaves; nobody is shown, nothing stands for anybody.
@stage
def lg(b, K):
    S = Box(b, K); S.light('room', (0, 0, .9)); S.room('#d5d3ba', win=(1.75, 2.05), rug=None, dots='#eee9d2', paper='stripes', floor=('#c0a07a', '#a98660')); S.wsky.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = lin('#ffb978'); r = np.random.default_rng(3); bo = rabbit(S, '#b98a5e', dress='gold', who='boy', k=1); g = rabbit(S, k=0); pa = rabbit(S, '#a97a4e', dress='#3f6f92', who='papa', k=2)
    hl = K.empty('hill'); S.soft('back', [egg((0, 0, .10), (1.02, .80, .92)), egg((-.55, 0, .0), (.72, .72, .72)), egg((.55, 0, .0), (.66, .66, .60))], '#3f6f92', (26000, .045, 1.4, .0042), .05, 8, par=hl); a = np.linspace(0, math.pi, 50); S.stitches([(1.36 * math.cos(q) * .0 + .30, -.79 * math.cos(q) * .0 - .82 * math.cos(q), .10 + .94 * math.sin(q)) for q in np.linspace(.12, math.pi - .12, 50)], 'linen', .12, .4, .014, lift=(0, 0, .012), par=hl); S.stitches([(-.42, -.80 * math.cos(q), .08 + .92 * math.sin(q)) for q in np.linspace(.12, math.pi - .12, 50)], 'linen', .12, .4, .014, lift=(0, 0, .012), par=hl)
    ru = K.grid('prug', *[x for x in (lambda X, Y: (X, Y, .02 + 0 * X))(*np.meshgrid(np.linspace(-1.75, 1.75, 30), np.linspace(-.75, .75, 16)))], S.felt('coral'), loc=(0, .1, 0)); S.stitches([(x, -.66, .03) for x in np.linspace(-1.68, 1.68, 30)], 'linen', .10, .4, .012, par=ru); S.merge('frng', [tube([(s * 1.75, y, .02), (s * 1.88, y + .01, .012)], .010, 5) for s in (-1, 1) for y in np.linspace(-.72, .72, 26)], 'linen', par=ru); S.shelf((-1.75, 1.85, 1.85)); S.lamp((-1.75, 1.80, 1.88), .55, 1., 22); hrt = S.soft('heart', [egg((-.09, 0, .06), (.12, .07, .12), (0, .5, 0)), egg((.09, 0, .06), (.12, .07, .12), (0, -.5, 0)), egg((0, 0, -.06), (.10, .065, .11))], '#d9503f', (900, .02, 1.2, .0026), .02, 5)
    def base(t): bo.at(0, 11).stand().look().wave().ears().face(.8, 0, t); bo.e.scale = (.62,) * 3; g.at(0, 12).stand().look().wave().ears().face(.6, 0, t); pa.at(0, 14).stand().look().wave().face(.8, 0, t); pa.e.scale = (1.35,) * 3; hl.location = (0, .1, 0); show(hl, True); k = .010 * math.sin(t * 1.7); hl.scale = (1, 1, 1 + k); hrt.location = (0, 13, 0)
    return dict(S=S, bo=bo, g=g, pa=pa, hl=hl, base=base, ru=ru, hrt=hrt)
def _top(x): return .10 + .92 * math.sqrt(max(0, 1 - (x / 1.02) ** 2))  # the height of the back at x
def _f(T, t, u, L): b_ = T['bo'].at(mix(-1.95, -1.45, ease(0, .6, u)), -.55, 0, .35).look(.1, .35).face(.7, 0, t, .6 if .3 < u < .8 else None).wave(.3, 1.9 * ease(.4, .6, u), .1, .3); b_.step(t, 1 - ease(.5, .62, u))
V(460, 'lg', ((-.3, -2.9, .35), (-.2, 0, .90)), ((-.2, -3.1, .40), (-.1, 0, .95)), secs=1.8, f=_f)
def _f(T, t, u, L): T['bo'].at(-1.45, -.55, 0, .35).look(-.6 * ease(.4, .7, u), .1).face(.9, 0, t).wave(.2, .2); T['g'].at(1.35, -.75, 0, US - .7).look(.0, .05).face(.7, 0, t).wave(.2, 1.2, .1, .1)
V(461, 'lg', ((-.1, -3.3, .7), (-.05, 0, 1.05)), ((.0, -4.4, 1.2), (0, 0, 1.38)), secs=2.8, f=_f)
def _climb(T, t, q, f=7.):
    x = -1.32 + 1.25 * q; z = max(0, _top(x) - .06) if x > -1.0 else mix(0, _top(-1.0), (x + 1.32) / .32); b_ = T['bo'].at(x, -.18, z, .25); b_.e.rotation_euler = (0, -.95 * (1 - q) ** .8, .25); b_.wave(1.9 + .6 * math.sin(t * f), 1.9 - .6 * math.sin(t * f), .15, .15); [setattr(j, 'rotation_euler', (0, -.6 + .7 * math.sin(t * f + (0 if s > 0 else math.pi)), 0)) for j, s in b_.foot]; return b_
def _f(T, t, u, L): k = u * 3; _climb(T, t, min(1, (math.floor(k) + ease(.15, .75, k % 1)) / 3) - .06 * (1 - ease(0, .2, k % 1)) * (k > 1)).look(0, .2).face(.6, 0, t)
V(462, 'lg', ((-.5, -3.2, 1.0), (-.25, 0, 1.18)), ((-.2, -3.3, 1.15), (-.1, 0, 1.30)), secs=2.2, step=2, f=_f)
def _ride(T, t, b=1., a=US + .5): b_ = T['bo'].at(-.05, -.10, .92 + .07 * b * abs(math.sin(t * 6)), a); b_.sit(1); T['hl'].scale = (1, 1, 1 - .02 * b * abs(math.cos(t * 6))); b_.b.rotation_euler = (0, .12 * b * math.sin(t * 12), 0); return b_
def _f(T, t, u, L): _ride(T, t).face(1, 0, t, .7 if u < .6 else None).wave(1.2 + .3 * math.sin(t * 12), 1.2 + .3 * math.sin(t * 12), .2, .2).ears(.6 * math.sin(t * 12))
V(463, 'lg', ((.2, -3.3, 1.3), (0, 0, 1.55)), ((.0, -2.9, 1.3), (0, 0, 1.52)), secs=1.6, step=2, f=_f)
def _f(T, t, u, L): _ride(T, t, .5).face(.9, 0, t).wave(.5, .5); T['g'].at(1.30, -.95, 0, US - 1.1).look(.1 + .5 * ease(.7, .85, u), .15).face(.35, 0, t).wave(.2, .2)
V(464, 'lg', ((.2, -4.2, 1.15), (.1, 0, 1.42)), ((.2, -3.8, 1.1), (.15, 0, 1.35)), secs=3.4, f=_f)
def _f(T, t, u, L): T['g'].at(.35, -1.15, 0, US + .1).look(.25 * math.sin(t * 1.3), .15, .12).face(.3, 0, t, .5 if u < .5 else None).wave(.2, 1.9, .15, -.05); _ride(T, t, .3).face(.9, 0, t)
V(465, 'lg', ((.2, -3.2, 1.1), (.2, 0, 1.25)), ((.25, -2.9, 1.1), (.25, 0, 1.2)), focus=(.35, -1.1, .9), secs=1.4, f=_f)
def _f(T, t, u, L): b_ = _ride(T, 0., 0.); b_.look(.0, -.2, .2).face(.6, 1, t).wave(.2, .2).ears(-.4); b_.b.rotation_euler = (.12, .10, 0); T['g'].at(1.30, -.75, 0, US - .6).look(-.05, .1).face(.7, 0, t).wave(.2, .2)
V(475, 'lg', ((.1, -4.0, 1.15), (.05, 0, 1.42)), ((.05, -3.4, 1.15), (0, 0, 1.38)), secs=2.8, f=_f)
def _f(T, t, u, L): show(T['hl'], False); p = T['pa'].at(-.10, .10, 0, US + .25).sit(1); q = ease(.35, .65, u); p.look(.25, -.28).face(.95, 1 if u > .6 else 0, t).wave(1.0 + .3 * q, .6 + .9 * q, -.1 * q, -.2 * q); b_ = T['bo'].at(mix(.95, .36, q), mix(-1.0, -.72, q), 0, mix(2.6, 2.15, q)).look(0, .3).face(1, 1 if u > .65 else 0, t).wave(.9 + .8 * q, .9 + .8 * q, .5, .5); b_.step(t, 1 - ease(.55, .68, u)); T['hrt'].location = (.18, -.55, 1.75 + .6 * ease(.65, 1, u)); T['hrt'].scale = (max(.001, 1.1 * out(.65, .8, u)),) * 3; T['g'].at(-1.35, -.65, 0, US + .8).look(.1, .1).face(.9, 0, t)
V(476, 'lg', ((.05, -4.3, 1.1), (0, 0, 1.38)), ((.05, -3.5, 1.05), (0, 0, 1.22)), secs=4., step=2, f=_f)
@stage
def lm(b, K):
    S = Box(b, K); S.light('night', (0, 0, .5)); S.fill.data.energy = 90; S.rim.data.energy = 40; K.world('#4c639a', .42); r = np.random.default_rng(3); S.sandy(c='#c9ab7a', c2='#d9c090', n=150000, y=(-4.5, 6)); K.box('bw', (12, .3, 3.3), S.felt('#b98f64'), .05, loc=(0, 5.2, 1.6)); S.sky('night', hills=False, y=14); tr = S.wood('#8a6238', .8); q = []
    for x in (-2.35, -.82, .82, 2.35):
        for y in (1.6, 4.2): S.merge('trk', [rod([(x, y, 0), (x + .03, y, 3.3)], .17)] + [tube([(x + .185 * math.cos(a), y + .185 * math.sin(a), z + .05 * math.sin(a * 3)) for a in np.linspace(0, 6.283, 22)], .034, 6) for z in np.arange(.15, 3.2, .17)], tr)
    S.merge('beam', [rod([(-3.2, y, 3.36), (3.2, y, 3.36)], .11) for y in (1.6, 4.2)] + [rod([(x, 1.62, 3.5), (x, 5.2, 3.5)], .07) for x in (-2.85, -1.85, -1.3, -.35, .35, 1.3, 1.85, 2.85)], tr)
    for i in range(34): x = -3.1 + 6.2 * ((i * .618) % 1); y = r.uniform(1.4, 4.9); a = r.uniform(-.5, .5) + (math.pi if i % 2 else 0); L_ = r.uniform(1.0, 1.4); t_ = np.linspace(0, 1, 26); C = np.stack([x + L_ * t_ * math.cos(a), y + L_ * t_ * math.sin(a), 3.62 + .06 * np.sin(t_ * 3)], 1); S.merge('frond', [(np.stack([C[k], C[k] + A([.03, .03, 0]), C[k] + A([math.cos(a + s * 1.0), math.sin(a + s * 1.0), -.25]) * .34 * math.sin(math.pi * min(1, .15 + t_[k] * .85)) ** .6], 0), A([[0, 1, 2]])) for k in range(2, 26) for s in (-1, 1)], ('#5f7a3a', '#6f8a45', '#7f8a4a')[i % 3], smooth=False)
    e = K.empty('hang', (.0, 1.6, 2.35)); S.merge('rp', [tube([(0, 0, .55), (0, 0, 1.0)], .012, 5)], 'linen', par=e); LA = S.lamp((0, 0, 0), .46, 1., 60, par=e); LB = []
    for x, y, z in ((-1.62, 1.6, 2.35), (1.62, 1.6, 2.35), (-.80, 4.0, 2.40), (.80, 4.0, 2.40)): h = K.empty('hang', (x, y, z)); S.merge('rp', [tube([(0, 0, .46), (0, 0, 1.0)], .012, 5)], 'linen', par=h); LB.append((h, S.lamp((0, 0, 0), .46, 1., 50, par=h)))
    bl = K.area((.1, -.6, 4.1), (-.42, 1.4, 3.6), .5, 0, '#ffd0a0'); bl.visible_camera = False
    def base(t): e.rotation_euler = (.03 * math.sin(t * 1.1), .05 * math.sin(t * .9), 0); bl.data.energy = 0; [setattr(h, 'rotation_euler', (.03 * math.sin(t * 1.1 + i), .05 * math.sin(t * .9 + i * 1.7), 0)) for i, (h, q) in enumerate(LB)]; LA['p'].data.energy = 60 * (1 + .04 * math.sin(t * 9)); S.drift(t)
    return dict(S=S, base=base, bl=bl, LA=LA, LB=LB, e=e)
V(466, 'lm', ((.3, -5.2, 1.6), (0, 1.5, 1.75)), ((.1, -4.2, 1.5), (0, 1.5, 1.7)), focus=(0, 1.2, 1.), secs=3.2)
V(467, 'lm', ((-.5, -.9, 1.75), (-.15, 1.6, 2.35)), ((.1, -.6, 1.85), (.0, 1.6, 2.42)), focus=(0, 1.6, 2.5), secs=3.6)
V(468, 'lm', ((-1.3, -4.0, 1.35), (-1.0, 1.5, 1.9)), ((1.3, -4.0, 1.35), (1.0, 1.5, 1.9)), focus=(0, 1.6, 1.8), secs=4.4)
def _f(T, t, u, L): T['bl'].data.energy = 16
V(469, 'lm', ((-.35, -2.4, 1.6), (-.30, 1.0, 3.55)), ((-.30, -1.9, 1.7), (-.25, 1.0, 3.75)), stop=0, secs=2.4, f=_f)
V(470, 'lm', ((1.0, -1.2, 1.25), (1.05, 1.6, 1.85)), ((1.15, -.6, 1.45), (1.25, 1.6, 2.15)), focus=(1.6, 1.6, 2.5), secs=2.8)
def _f(T, t, u, L): [setattr(h, 'rotation_euler', (.16 * math.sin(t * 4 + i) * (1 - .6 * u), .20 * math.sin(t * 3.6 + i * 1.7) * (1 - .6 * u), 0)) for i, (h, q) in enumerate(T['LB'] + [(T['e'], 0)])]
V(471, 'lm', ((-.3, -4.6, .75), (-.1, 1.5, 1.55)), ((.2, -4.3, .75), (.1, 1.5, 1.55)), focus=(0, 1.6, 1.8), secs=3., step=2, f=_f)
V(472, 'lm', ((-1.5, -1.0, 1.1), (-.9, 3.0, 2.0)), ((-.9, -.4, 1.2), (-.5, 3.4, 2.05)), focus=(-.8, 4.0, 2.5), secs=4.)
V(473, 'lm', ((1.1, -2.2, 1.2), (.75, 2.6, 2.25)), ((.9, -1.9, 1.25), (.65, 2.6, 2.3)), focus=(0, 1.5, 2.4), secs=1.8)
V(474, 'lm', ((.0, -3.0, 1.0), (.05, 1.5, 1.3)), ((.0, -5.6, 1.7), (0, 1.5, 1.72)), focus=(0, 1.0, .8), secs=3.)
