# The star with a spelling mistake (numbers 300 to 329): a brass word with two dots, and the red star on the giant's shoulder.
OR = dict(betel=(5.919, 7.41, .5), rigel=(5.242, -8.2, .1), bella=(5.418, 6.35, 1.6), mint=(5.533, -.3, 2.2), alnil=(5.604, -1.2, 1.7), alnit=(5.679, -1.94, 1.7), saiph=(5.796, -9.67, 2.1), meis=(5.585, 9.93, 3.4))
def sr(b, K, **k): return Bench(b, K).studio(*k.pop('c', ('#050a1e', '#24407c')), 'b-star', line='#cfe0ff', top=k.pop('top', 'night'), cool='#9fb8ff', key='#ffd9a0', power=k.pop('power', .8), glow=k.pop('glow', .8), lines=k.pop('lines', .30), warm=.35, **k)
def halo(B, r, col, k=1., par=None, loc=(0, 0, 0)):
    """a round breath of light around a star, seen from the front; put(v) makes it stronger or weaker"""
    K = B.K; H_ = []
    def f(N, L, p):
        c = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); m.inputs['Location'].default_value = (-1, -1, 0); m.inputs['Scale'].default_value = (2, 2, 1); g = N.new('ShaderNodeTexGradient'); g.gradient_type = 'QUADRATIC_SPHERE'; w = N.new('ShaderNodeMath'); w.operation = 'POWER'; w.inputs[1].default_value = 1.7; x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = k; H_.append(x); L.new(c.outputs['UV'], m.inputs[0]); L.new(m.outputs[0], g.inputs[0]); L.new(g.outputs['Fac'], w.inputs[0]); L.new(w.outputs[0], x.inputs[0]); e, t, a = N.new('ShaderNodeEmission'), N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeAddShader'); e.inputs[0].default_value = lin(col); L.new(x.outputs[0], e.inputs[1]); L.new(e.outputs[0], a.inputs[0]); L.new(t.outputs[0], a.inputs[1]); L.new(a.outputs[0], N['Material Output'].inputs['Surface'])
    o, _ = B.sheet_('halo', 5, 5, K.mat('halo%s%.3f%s' % (col, r, loc), '#ffffff', 1, tex=f), lambda U, V: ((U - .5) * 2 * r, 0 * U, (V - .5) * 2 * r), par=par, loc=loc); o.visible_shadow = o.visible_glossy = o.visible_diffuse = False
    def put(v): H_[0].inputs[1].default_value = k * v
    return put
def redstar(B, r=.20, loc=(0, 0, 0), par=None):
    K = B.K; e = K.empty('rs', loc, par); hold = []
    def f(N, L, p):
        c = N.new('ShaderNodeTexCoord'); m = N.new('ShaderNodeMapping'); hold.append(m); L.new(c.outputs['Object'], m.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.7 / r * .5; n.inputs['Detail'].default_value = 5.; n.inputs['Distortion'].default_value = 1.2; L.new(m.outputs[0], n.inputs['Vector']); q = N.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .32; q.color_ramp.elements[0].color = lin('#7a1206'); q.color_ramp.elements[1].position = .70; q.color_ramp.elements[1].color = lin('#ffb060'); z = q.color_ramp.elements.new(.52); z.color = lin('#f0501c'); L.new(n.outputs[0], q.inputs[0]); s = N.new('ShaderNodeEmission'); s.inputs[1].default_value = 2.6; L.new(q.outputs[0], s.inputs[0]); L.new(s.outputs[0], N['Material Output'].inputs['Surface'])
    V, F = FK.ico(4); o = B.merge('st', [(V * r, F)], K.mat('red%.3f%s' % (r, loc), '#ff5a2a', 1, tex=f), par=e); o.visible_shadow = False; h = halo(B, r * 3.4, '#ff5a22', .9, par=e, loc=(0, r * 1.02, 0)); p = K.point((0, -r * 1.6, 0), 30 * (r / .2) ** 1.5, '#ff7a3a', r * .8, par=e)
    def put(t, k=1.): hold[0].inputs['Location'].default_value = (.10 * t * r * 3, .06 * t * r * 3, 0); e.scale = (k * (1 + .015 * math.sin(t * 2.2)),) * 3; h((.9 + .12 * math.sin(t * 2.6)) * min(1, k)); p.data.energy = 30 * (r / .2) ** 1.5 * k * (.95 + .07 * math.sin(t * 2.6))
    e['k'] = 1; return e, put
def board(B, w=1.75, h=1.22, par=None, loc=(0, .18, 0)):
    """a dark board on two feet, on which letters are fixed; its front is at y = -.03 of the board"""
    K = B.K; e = K.empty('bo', loc, par); wd = B.m('wood'); B.box('bb', (w, .05, h), K.mat('slt', '#2c3558', .85), .01, par=e, loc=(0, 0, h / 2 + .07)); [B.box('bf', z, wd, .008, par=e, loc=p) for z, p in (((w + .12, .09, .06), (0, 0, h + .10)), ((w + .12, .09, .06), (0, 0, .04)), ((.06, .09, h), (-w / 2 - .03, 0, h / 2 + .07)), ((.06, .09, h), (w / 2 + .03, 0, h / 2 + .07)))]; [B.box('bg', (.08, .42, .05), wd, .01, par=e, loc=(s * w * .42, 0, .025)) for s in (-1, 1)]; return e
def yad(B, par, size=1.28, mat='brass', loc=(0, 0, 0)):
    """the Arabic word for hand; its two dots are pieces of their own (o, place)"""
    L = [A(l) for l in LET['amiri|يد']['loops']]; i = min(range(len(L)), key=lambda q: len(L[q])); two = L.pop(i); q = [A(list(two[8:20])), A(list(two[20:]) + list(two[:8]))]; L += [(z - z.mean(0)) * .90 + z.mean(0) for z in q]  # the font joins the two dots in one outline: cut them at the waist
    w = LET['amiri|يد']['w']; ar = [float(np.prod(l.max(0) - l.min(0))) for l in L]; big = max(ar); P = lambda l: [((x - w / 2) * size, y * size) for x, y in l]; e = B.K.empty('yad', loc, par); body = B.cut('ya', [P(l) for l, a in zip(L, ar) if a > .06 * big], .10, mat, .008, par=e, rot=(math.pi / 2, 0, 0)); D_ = []
    for l, a in sorted([(l, a) for l, a in zip(L, ar) if a <= .06 * big], key=lambda q: q[0][:, 0].mean()): c = (l.max(0) + l.min(0)) / 2; c2 = ((c[0] - w / 2) * size, c[1] * size); d = B.K.empty('dot', (c2[0], 0, c2[1]), e); B.cut('do', [[(x - c2[0], y - c2[1]) for x, y in P(l)]], .10, mat, .008, par=d, rot=(math.pi / 2, 0, 0)); D_.append((d, A((c2[0], 0, c2[1]))))
    return e, body, D_
@stage
def st_word(b, K):  # the word on its board, two dots under it, and above it the red star
    B = sr(b, K); bo = board(B); y, body, D_ = yad(B, bo, loc=(.0, -.075, .66)); r, put = redstar(B, .19, (0, .30, 1.86)); n = B.text('Betelgeuse', .30, 'gold', .09, par=bo, bevel=.006, loc=(0, -.07, .56)); show_(n, False); T_ = dict(S=B, bo=bo, y=y, body=body, D=D_, r=r, put=put, n=n); T_['base'] = B.rest(); return T_
def fallen(T, k, t0):  # the left dot: k = seconds since it let go; from the board to the bench, then it rolls towards us
    d, p = T['D'][0]; z0 = p[2] + .66; g = 1.9; tf = math.sqrt(2 * (z0 - .07) / g / 1.6); s = max(0., k); f = min(s, tf); z = z0 - .5 * g * 1.6 * f * f; b_ = max(0., s - tf); z = max(z, .07) + .10 * abs(math.sin(b_ * 7)) * math.exp(-b_ * 4); d.location = (p[0] - .10 * s - .16 * (1 - math.exp(-b_ * 1.4)), p[2] * 0 - .06 * s - .42 * (1 - math.exp(-b_ * 1.6)), z - .66 - .0); d.rotation_euler = (1.45 * (1 - math.exp(-b_ * 3)) if b_ else 0., 2.4 * s if s < tf else 2.4 * tf + 1.2 * (1 - math.exp(-b_ * 2)), 0)
def first(T, t, u, L): T['put'](t); d, p = T['D'][0]; d.location = (p[0] + .006 * math.sin(t * 31) * ease(.6, 1.4, t), p[1], p[2] + .004 * math.sin(t * 27) * ease(.6, 1.4, t)); fallen(T, t - 2.0, 0) if t > 2.0 else None
V(300, 'st_word', orb(-16, 5, 4.9, (0, .1, 1.04)), orb(-4, 7, 4.4, (0, .1, 1.02)), (58, 60), 3.8, step=2, secs=3., f=first)  # 300 a red star above an Arabic word; one of its two dots trembles, and falls
V(303, 'st_word', orb(18, 6, 4.4, (0, .1, .78)), orb(6, 8, 3.8, (0, .1, .74)), (58, 60), 3.6, step=3, secs=3., f=lambda T, t, u, L: T['put'](t))  # 303 the word: the hand
def lit(T, t, u, L):
    T['put'](t)
    for i, (d, p) in enumerate(T['D']): k = math.exp(-((t - .9 - .5 * (1 - i)) / .28) ** 2); d.scale = (1 + .35 * k,) * 3; d.location = (p[0], p[1] - .10 * k, p[2])
V(304, 'st_word', orb(-14, 0, 2.6, (.18, .1, .62)), orb(-4, 2, 2.2, (.18, .1, .60)), (58, 60), 3., step=2, secs=3., f=lit)  # 304 close: the two dots
V(305, 'st_word', orb(-6, 3, 2.7, (.10, .0, .52)), orb(6, 12, 3.0, (.08, -.1, .40)), (58, 58), 3., step=2, secs=2.5, f=lambda T, t, u, L: (T['put'](t), fallen(T, t - .4, 0)))  # 305 one dot comes off and rolls away
def grey(T, t, u, L): T['put'](t, .55); fallen(T, 9., 0); m = T['body'].data.materials[0]; k = ease(.4, 2.0, t); T['S'].L['key'].data.energy *= 1 - .75 * k; T['S'].L['rim'].data.energy *= 1 - .4 * k
V(308, 'st_word', orb(14, 10, 4.4, (0, .0, .74)), orb(4, 12, 4.0, (0, .0, .70)), (58, 60), 3.6, step=3, secs=3., f=grey)  # 308 with one dot the word stands in the shade: it means nothing
def named(T, t, u, L): T['put'](t); show_(T['y'], False); show_(T['n'], True); T['S'].L['key'].data.energy *= .3 + 1.1 * ease(0, .9, t)
V(309, 'st_word', orb(-12, 5, 5.2, (0, .1, 1.05)), orb(0, 7, 4.8, (0, .1, 1.05)), (58, 60), 3.8, step=3, secs=2.5, f=named)  # 309 in its place, letters of gold: Betelgeuse
V(319, 'st_word', orb(12, 12, 5.4, (0, .0, .98)), orb(-2, 9, 4.6, (0, .0, 1.02)), (58, 60), 3.8, step=3, secs=4., f=lambda T, t, u, L: (T['put'](t), fallen(T, 9., 0)))  # 319 the word, the star, and one dot that lies on the bench
@stage
def st_sky(b, K):  # the winter sky over quiet roofs: the giant made of stars
    B = sr(b, K, c=('#02040f', '#132a5c'), lines=0., power=.30, glow=.9); q = np.random.default_rng(3); kx = .098; XY = lambda h, d: (-(h - 5.56) * 15 * kx, 1.0, 1.72 + d * kx * .92); 
    for i, (x, y, w, h, f) in enumerate(((-1.10, .10, .52, .44, 1), (-.60, .30, .44, .62, 2), (-.12, .12, .46, .40, 1), (.40, .28, .50, .56, 1), (.95, .10, .52, .46, 1), (1.32, .34, .34, .70, 2), (-1.42, .40, .34, .60, 1), (.12, .52, .5, .58, 1))): B.house((x, y, 0), w, w * .8, h, ('#8f8aa0', '#7d7a94', '#9a92a4')[i % 3], f, dome=i in (2, 6), win=.07)
    wh = K.mat('sw', '#dfe8ff', 1, emit=4.5); n = 210; S_ = np.stack([q.uniform(-2.0, 2.0, n), 1.05 + 0 * q.uniform(0, 1, n), q.uniform(.72, 3.4, n)], 1); sz = q.uniform(.25, 1., n) ** 2.2; many = B.drops(n, .015, K.mat('sm', '#cfdcff', 1, emit=2.6), 1); H_ = {}
    for k, (h, d, m) in OR.items():
        x, y, z = XY(h, d)
        if k == 'betel': r, put = redstar(B, .062, (x, y, z)); continue
        s = .034 - .006 * m; B.merge('s', [egg((x, y, z), (s,) * 3)], wh); H_[k] = halo(B, s * 5, '#a8c4ff', .55, loc=(x, y + .03, z))
    P_ = {k: A(XY(h, d)) for k, (h, d, m) in OR.items()}; lm = K.mat('ln', '#6f92d8', 1, emit=.8); LN = []
    for a, c in ('betel meis', 'meis bella', 'bella betel', 'betel alnit', 'bella mint', 'mint alnil', 'alnil alnit', 'alnit saiph', 'mint rigel', 'rigel saiph') and [l.split() for l in ('betel meis', 'meis bella', 'bella betel', 'betel alnit', 'bella mint', 'mint alnil', 'alnil alnit', 'alnit saiph', 'mint rigel', 'rigel saiph')]: d = (P_[c] - P_[a]) / np.linalg.norm(P_[c] - P_[a]); o = B.bar('li', P_[a] + d * .07, P_[c] - d * .05, .0045, lm, 6); LN.append(o)
    T_ = dict(S=B, put=put, many=many, st=S_, sz=sz, LN=LN, P=P_, r=r); T_['base'] = B.rest(); return T_
def sky(T, t, k=None, li=1.): i = np.arange(len(T['sz'])); T['many'](T['st'], T['sz'] * (.8 + .35 * np.sin(t * 2.2 + i * 1.7)) * (1 if k is None else k)); T['put'](t); [(show_(o, li > .02), setattr(o, 'scale', (1, 1, max(.01, min(1, max(0, li * len(T['LN']) - j)))))) for j, o in enumerate(T['LN'])]
def SK_(x, z, d, az=0, el=2): return orb(az, el, d, (x, 1., z))
V(301, 'st_sky', SK_(0, 1.34, 6.2, -12, 1), SK_(0, 1.50, 5.4, -3, 1), (56, 56), 5., ex=.35, step=3, secs=3., f=lambda T, t, u, L: sky(T, t, li=0.))  # 301 the winter sky over the roofs; a red star
V(302, 'st_sky', SK_(-.10, 1.72, 4.4, 8, 0), SK_(-.40, 2.20, 2.6, 0, 0), (56, 56), 5., ex=.35, step=2, secs=2.5, f=lambda T, t, u, L: sky(T, t, li=ease(0, 1.5, t)))  # 302 lines join the stars of the giant; the red one is on the shoulder
V(317, 'st_sky', SK_(0, 1.70, 5.2, 14, 1), SK_(0, 1.85, 6.0, 4, 1), (56, 54), 5., ex=.35, step=3, secs=3., f=lambda T, t, u, L: sky(T, t, np.clip((t * 95 - np.arange(210)) / 12, 0, 1), 0.))  # 317 star after star lights up
@stage
def st_copy(b, K):  # a desk in Europe: the book, and the copy
    B = sr(b, K, top='walnut', c=('#0a0c1c', '#3a4470')); B.open_(.82, 1.08, .11, 'p-bad', 'p-yad', '#5a2a1c', loc=(0, .06, 0)); B.lamp((-1.14, .10, 0), 2.8, 40, .3); pn = K.empty('pn', (-.30, .20, .14)); fe = B.K.mat('fe', '#f0ead8', .8, Sheen_Weight=.4); B.bar('ps', (0, 0, 0), (.13, .07, .40), .008, fe, par=pn); f = K.empty('pf', (.13, .07, .38), pn); B.leaf_('pf', .62, .17, fe, par=f, rot=(0, -1.15, .5), bend=.18, n=16); B.pot('ik', .10, .13, B.m('enamel', '#1b3f52'), .5, .55, loc=(1.05, .32, 0)); T_ = dict(S=B, pn=pn); T_['base'] = B.rest(); return T_
def quill(T, t, u, L): T['pn'].location = (-.34 - .10 * math.sin(t * 1.3) + .012 * math.sin(t * 13), .16 + .05 * math.sin(t * 2.1) + .012 * math.sin(t * 17), .155)
V(306, 'st_copy', orb(-22, 30, 4.4, (0, .06, .14)), orb(-8, 34, 3.9, (0, .06, .14)), (58, 60), 3.5, ex=.2, step=3, secs=3., f=quill)  # 306 a desk in Europe: a book is copied with a quill
V(307, 'st_copy', orb(12, 48, 2.7, (.40, .16, .14)), orb(-6, 50, 2.7, (-.40, .16, .14)), (58, 58), 3., ex=.2, step=3, secs=3., f=lambda T, t, u, L: T['pn'].__setattr__('location', (-.10, -.36, .15)))  # 307 from the word with two dots to the copy with one
@stage
def st_dict(b, K):  # an old dictionary
    B = sr(b, K, top='walnut', c=('#0a0c1c', '#3a4470')); B.open_(.82, 1.08, .13, 'p-ruled', 'p-dict', '#2f3a5a', loc=(0, .06, 0)); ln = K.empty('ln', (.34, .34, .32)); B.turn('lr', [(.25, -.015), (.275, -.015), (.285, 0), (.275, .015), (.25, .015), (.245, 0), (.25, -.015)], 'brass', 90, par=ln); B.bar('lh', (.20, -.20, 0), (.50, -.52, .02), .028, 'wood', par=ln); B.turn('lg', [(0, -.010), (.17, -.007), (.25, 0), (.17, .007), (0, .010)], K.mat('lens', '#ffffff', .0, Transmission_Weight=1., IOR=1.25), 90, par=ln); B.lamp((-1.14, .20, 0), 2.8, 40, .3); T_ = dict(S=B, ln=ln); T_['base'] = B.rest(); return T_
V(310, 'st_dict', orb(-16, 40, 3.8, (.10, .10, .16)), orb(-2, 46, 2.9, (.30, .20, .16)), (58, 60), 3.2, ex=.2, step=3, secs=4., f=lambda T, t, u, L: setattr(T['ln'], 'location', (mix(.70, .40, ease(.2, 2.6, t)), mix(-.30, .24, ease(.2, 2.6, t)), .26)))  # 310 a dictionary: armpit
def globe(B, r=.46, par=None, loc=(0, 0, 0), tilt=.4):
    """a globe of the sky, of brass; turn e['ball']"""
    K = B.K; e = K.empty('gl', loc, par); br = B.m('brass'); h = r + .34; ax = K.empty('ax', (0, 0, h), e); ax.rotation_euler = (0, tilt, 0); ba = K.empty('ba', (0, 0, 0), ax); n, m = 72, 37; U, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m)); o = K.grid('gb', r * np.cos(U * TAU) * np.sin(V_ * math.pi), r * np.sin(U * TAU) * np.sin(V_ * math.pi), -r * np.cos(V_ * math.pi), B.img('m-globe', on='#a8742c', ink='#fff0c4', rough=.3, metal=.75), par=ba); B.uv(o, m, n); o.data.shade_smooth(); B.merge('ri', [tube([((r + .05) * math.sin(a), 0, (r + .05) * math.cos(a)) for a in np.linspace(0, TAU, 80)], .016, 8)], br, par=ax); B.merge('ho', [tube(ring(r + .09, h), .020, 8)], br, par=e); [B.bar('le', ((r + .09) * math.cos(a), (r + .09) * math.sin(a), h), ((r * .75) * math.cos(a), (r * .75) * math.sin(a), .03), .018, br, par=e) for a in (.6, .6 + TAU / 4, .6 + TAU / 2, .6 + 3 * TAU / 4)]; B.merge('fo', [tube(ring(r * .75, .03), .022, 8)], br, par=e); [B.bar('pi', (0, 0, s * r), (0, 0, s * (r + .06)), .012, br, par=ax) for s in (-1, 1)]; return e, ba
@stage
def st_globe(b, K):  # the globe of the sky; the Greek list; the Arabic book
    B = sr(b, K); g, ba = globe(B, .50, loc=(0, .10, 0)); s = K.empty('s'); f = lambda U, V, k=1.: ((U - .5) * .80, (V - .5) * 1.5 * k, .006 + .10 * np.clip(np.abs(V - .5) * 2 - .88, 0, 1) * 4); o, put = B.sheet_('sc', 6, 60, B.img('p-greek', on='#e6cf9c'), f, th=.006, par=s); R_ = [B.bar('ro', (-.48, y, .06), (.48, y, .06), .045, 'wood', par=s) for y in (-.78, .78)]; bk = K.empty('bk'); B.open_(.86, 1.12, .13, 'p-bear', 'p-bear2', '#23305a', par=bk, loc=(0, 0, 0)); la = K.empty('la'); lb = K.empty('lb', (0, 0, 0), la); B.open_(.82, 1.08, .11, 'p-ruled', 'p-names', '#5a2a1c', par=lb); [show_(x, False) for x in (s, bk, la)]; T_ = dict(S=B, g=g, ba=ba, s=s, sp=put, R=R_, bk=bk, la=la); T_['base'] = B.rest(); return T_
def spin_(T, t, w=.45): T['ba'].rotation_euler = (0, 0, -.9 + w * t)
V(311, 'st_globe', orb(-24, 8, 4.1, (0, .1, .84)), orb(-8, 10, 3.5, (0, .1, .84)), (58, 60), 3.6, ex=.25, step=2, secs=2.5, f=lambda T, t, u, L: spin_(T, t))  # 311 a globe of the sky, with Arabic names
def scroll(T, t, u, L): show_(T['g'], False); show_(T['s'], True); k = ease(.1, 2.0, t); q = max(.08, k); T['sp'](q); [setattr(r.location, 'y', s * .78 * q) for r, s in zip(T['R'], (-1, 1))]
V(312, 'st_globe', orb(-18, 42, 4.3, (0, 0, .06)), orb(-4, 46, 3.9, (0, 0, .06)), (58, 60), 3.4, ex=.25, step=2, secs=3., f=scroll)  # 312 a scroll opens: a list of 1022 stars
def both(T, t, u, L): show_(T['bk'], True); T['g'].location = (.62, .72, 0); T['g'].scale = (.78,) * 3; T['bk'].location = (-.12, -.30, 0); T['bk'].scale = (.80,) * 3; spin_(T, t)
V(313, 'st_globe', orb(-20, 24, 5.0, (.05, .10, .36)), orb(-8, 26, 4.5, (.05, .10, .36)), (58, 60), 3.8, ex=.25, step=2, secs=3.5, f=both)  # 313 an Arabic book in front of the globe
def bears(T, t, u, L): show_(T['g'], False); show_(T['bk'], True)
V(314, 'st_globe', orb(-14, 44, 4.1, (0, .02, .12)), orb(0, 50, 3.6, (0, .02, .12)), (58, 60), 3.4, ex=.25, step=5, secs=3., f=bears)  # 314 the same stars, drawn twice
V(315, 'st_globe', orb(-10, 50, 2.5, (-.44, .04, .14)), orb(10, 50, 2.5, (.44, .04, .14)), (58, 58), 3., ex=.25, step=3, secs=4., f=bears)  # 315 from the ground, and turned round, as on a globe
def latin_(T, t, u, L): show_(T['g'], False); show_(T['la'], True)
V(316, 'st_globe', orb(16, 40, 4.0, (.10, .02, .12)), orb(4, 44, 3.2, (.30, .04, .12)), (58, 60), 3.4, ex=.25, step=5, secs=3.5, f=latin_)  # 316 a book of Europe with the Arabic names
@stage
def st_three(b, K):  # three small stands, a star over each
    B = sr(b, K); O = []; wh = K.mat('sw', '#dfe8ff', 1, emit=5.)
    for i, (n, x, y, col) in enumerate((('p-aldebaran', -.78, .10, '#ffb070'), ('p-deneb', 0, -.12, '#cfe0ff'), ('p-altair', .78, .10, '#f4f4ff'))): e = K.empty('e', (x, y, 0)); e.rotation_euler = (0, 0, -x * .30); B.turn('ft', [(0, 0), (.20, 0), (.21, .02), (.16, .05), (.05, .07), (.03, .12), (.03, .62), (0, .62)], 'brass', 60, par=e); p = K.empty('p', (0, -.12, .06), e); p.rotation_euler = (math.radians(62), 0, 0); B.box('pb', (.66, .22, .025), 'dark', .006, par=p); B.pic('pp', .64, .20, B.img(n, on='#b98a34', ink='#2a1a08', rough=.35, metal=.7), par=p, loc=(0, 0, .014)); s = K.empty('s', (0, 0, .82), e); m = K.mat('s%d' % i, col, 1, emit=5.); B.merge('st', [egg((0, 0, 0), (.055,) * 3)], m, par=s); h = halo(B, .34, col, .8, par=s, loc=(0, .06, 0)); q = K.point((0, -.12, 0), 12, col, .06, par=s); O.append((e, s, h, q))
    T_ = dict(S=B, O=O); T_['base'] = B.rest(); return T_
def three(T, t, u, L):
    for i, (e, s, h, q) in enumerate(T['O']): k = ease(.15 + .95 * i, .65 + .95 * i, t); s.scale = (max(.01, k * (1 + .25 * math.sin(math.pi * k))),) * 3; h(k); q.data.energy = 12 * k
V(318, 'st_three', orb(-14, 12, 4.7, (0, 0, .48)), orb(2, 12, 4.4, (0, 0, .48)), (58, 60), 3.6, ex=.25, step=2, secs=4., f=three)  # 318 three stars light up over their names: Aldebaran, Deneb, Altair
