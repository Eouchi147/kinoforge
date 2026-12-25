# ---- How much food is too much?
def capsules(K, m, pts, s, name='cap', seed=0, ratio=2.4):
    """Many small long grains, laid where they fall: one mesh."""
    r = np.random.default_rng(seed); a, b_ = 5, 8; th, ph = np.meshgrid(np.linspace(0, math.pi, a), np.linspace(0, 2 * math.pi, b_, endpoint=False), indexing='ij'); base = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), ratio * np.cos(th)], -1).reshape(-1, 3); idx = np.arange(a * b_).reshape(a, b_); q = np.stack([idx[:-1], idx[1:], np.roll(idx, -1, 1)[1:], np.roll(idx, -1, 1)[:-1]], -1).reshape(-1, 4); n = len(pts); d = r.normal(size=(n, 3)) * (1, 1, .45); d /= np.linalg.norm(d, axis=1)[:, None]; u_ = np.cross(d, r.normal(size=(n, 3))); u_ /= np.linalg.norm(u_, axis=1)[:, None]; w = np.cross(d, u_); R_ = np.stack([u_, w, d], -1); V_ = np.einsum('nij,kj->nki', R_, base) * (s * r.uniform(.85, 1.15, n))[:, None, None] + np.asarray(pts)[:, None]; F = (q[None] + (np.arange(n) * a * b_)[:, None, None]).reshape(-1, 4)
    me = K.D.meshes.new(name); me.from_pydata(V_.reshape(-1, 3).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.append(m); o = K.D.objects.new(name, me); K.b.context.scene.collection.objects.link(o); return o
def heap(r_, h, n, seed=0, p=2.2): r = np.random.default_rng(seed); a, q = r.uniform(0, 2 * math.pi, n), np.sqrt(r.random(n)); return np.stack([q * r_ * np.cos(a), q * r_ * np.sin(a), h * (1 - q ** p)], -1)
def M_(K, n, *a, **k): return K.D.materials.get(n) or K.mat(n, *a, **k)
GLZ = ('#e9e1cf', '#2f5f6b', '#b9672f', '#6f7f3c', '#8d2f2a', '#d3a23c')
def food(K, kind, loc, s=1., rot=0., par=None, seed=0):
    """One dish on the table, full."""
    e = K.empty('dish', loc, par=par); e.rotation_euler = (0, 0, rot); e.scale = (s,) * 3; r = np.random.default_rng(seed + 100); g = M_(K, f'gz{seed % 6}', GLZ[seed % 6], .16, Coat_Weight=.7, Coat_Roughness=.05); at = lambda o: setattr(o, 'parent', e); wh = M_(K, 'gz0', GLZ[0], .16, Coat_Weight=.7, Coat_Roughness=.05)
    deep = kind in ('stew', 'soup', 'salad', 'olives', 'hummus', 'greens'); R_ = .115 if deep else .155
    if deep: K.lathe('bo', [(0, 0), (.050, 0), (.053, .006), (.095, .035), (R_, .062), (R_ - .005, .063), (.090, .040), (.050, .012), (0, .010)], g, 110, par=e)
    else: K.lathe('pl', [(0, 0), (.095, 0), (.10, .004), (R_, .020), (R_ - .003, .022), (.098, .009), (0, .008)], g, 110, par=e)
    if kind == 'rice':
        th, q = np.meshgrid(np.linspace(0, 2 * math.pi, 90), np.linspace(0, 1, 30)); K.grid('mo', .125 * q * np.cos(th), .125 * q * np.sin(th), .008 + .058 * (1 - q ** 2.2) + .003 * np.sin(9 * th) * q, M_(K, 'ricem', '#efe0b8', .8), par=e); P_ = heap(.125, .060, 2600, seed); P_[:, 2] += .010; at(capsules(K, M_(K, 'rice', '#f3e6c4', .55, Subsurface_Weight=.2), P_, .0017, seed=seed, ratio=2.6)); at(capsules(K, M_(K, 'saf', '#e8a52a', .55), heap(.10, .064, 330, seed + 1) + (0, 0, .011), .0018, seed=seed + 1, ratio=2.6)); at(capsules(K, M_(K, 'rais', '#3a1a10', .5), heap(.09, .062, 26, seed + 2) + (0, 0, .013), .0048, seed=2, ratio=1.4)); at(capsules(K, M_(K, 'almo', '#d9a868', .6), heap(.09, .062, 24, seed + 3) + (0, 0, .014), .0040, seed=3, ratio=2.1))
    elif kind in ('stew', 'soup'):
        m = M_(K, 'stw', '#6d1f0a', .10, Coat_Weight=.6) if kind == 'stew' else M_(K, 'sou', '#c98420', .10, Coat_Weight=.6); th, q = np.meshgrid(np.linspace(0, 2 * math.pi, 90), np.linspace(0, 1, 30)); K.grid('li', .101 * q * np.cos(th), .101 * q * np.sin(th), .050 + .002 * np.sin(6 * th + 4 * q) * q, m, par=e)
        if kind == 'stew': b_ = prop(K, 'namaqualand_boulder_04'); mm = b_.copy(); mm.materials.clear(); mm.materials.append(M_(K, 'meat', '#5b2a14', .38, bump=(160, .7, .002), Coat_Weight=.4)); [setattr(K.add('me', mm, loc=(x * .072, y * .072, .050), rot=tuple(r.uniform(0, 6, 3)), par=e), 'scale', (r.uniform(.026, .038) / max(b_['size'][:2]),) * 3) for x, y in r.uniform(-.72, .72, (9, 2))]
        at(capsules(K, M_(K, 'herb', '#3f6b22', .7), np.column_stack([r.uniform(-.066, .066, (70, 2)), np.full(70, .0535)]), .0016, seed=5, ratio=1.8))
    elif kind in ('salad', 'greens'):
        lf = [M_(K, f'lf{i}', c, .5, Subsurface_Weight=.15) for i, c in enumerate(('#4f7d2a', '#6c9a35', '#335a1f'))]
        for i in range(46): a, q = r.uniform(0, 6.28), math.sqrt(r.random()); U, W_ = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 9)); o = K.grid('lf', U * .014 * np.sin(math.pi * W_) ** .7, .042 * (W_ - .5), .006 * U ** 2 + .008 * np.sin(4 * W_ + i), lf[i % 3], loc=(.080 * q * math.cos(a), .080 * q * math.sin(a), .052 + .026 * (1 - q * q) + r.uniform(0, .008)), rot=tuple(r.uniform(-.7, .7, 2)) + (r.uniform(0, 6.28),), par=e)
        if kind == 'salad': tm = M_(K, 'tom', '#b8231a', .22, Coat_Weight=.5); [K.lathe('to', [(.013 * math.sin(q), .013 * math.cos(q)) for q in np.linspace(0, math.pi, 16)], tm, 24, loc=(.066 * math.cos(a) * q_, .066 * math.sin(a) * q_, .070 + .014 * (1 - q_)), par=e) for a, q_ in zip(r.uniform(0, 6.28, 9), np.sqrt(r.random(9)))]
    elif kind == 'bread': [flatbread(K, (r.normal(0, .010), r.normal(0, .010), .010 + .017 * i), r.uniform(0, 6), .118, par=e, seed=seed + i) for i in range(5)]
    elif kind in ('dates', 'olives'):
        m = M_(K, 'date', '#5a2a10', .26, Coat_Weight=.5, bump=(150, .5, .0014)) if kind == 'dates' else M_(K, 'oliv', '#4b5a20', .20, Coat_Weight=.6); n = 60 if kind == 'dates' else 90; P_ = heap(.100 if kind == 'dates' else .082, .044 if kind == 'dates' else .030, n * 2, seed); P_[:, 2] += .016 if kind == 'dates' else .044; at(capsules(K, m, P_, .0105 if kind == 'dates' else .0085, seed=seed, ratio=1.75 if kind == 'dates' else 1.2))
    elif kind == 'hummus':
        th, q = np.meshgrid(np.linspace(0, 2 * math.pi, 130), np.linspace(0, 1, 60)); K.grid('hu', .100 * q * np.cos(th), .100 * q * np.sin(th), .050 + .005 * np.sin(26 * q + th) * (1 - .5 * q), M_(K, 'hum', '#d3b07a', .6), par=e); K.lathe('oi', [(0, .0545), (.018, .0545), (.022, .0525)], M_(K, 'oil', '#a8860c', .04, Coat_Weight=1.), 40, par=e); at(capsules(K, M_(K, 'papr', '#a5381a', .8), np.column_stack([r.normal(0, .035, (160, 2)), np.full(160, .0565)]), .0008, seed=8, ratio=1.2))
    elif kind == 'skewers':
        mm, st = M_(K, 'keb', '#5a2712', .42, bump=(210, .8, .002), Coat_Weight=.3), M_(K, 'skw', '#b9bdc2', .25, 1)
        for i in range(6): y = -.062 + .025 * i; K.lathe('sk', [(.0014, -.165), (.0014, .165)], st, 10, loc=(0, y, .024), rot=(0, math.pi / 2, r.normal(0, .03)), par=e); q, w = np.meshgrid(np.linspace(0, 2 * math.pi, 26), np.linspace(-1, 1, 60)); R2 = .0125 * (1 - np.abs(w) ** 8) * (1 + .10 * np.sin(w * 21 + i)); K.grid('kb', .098 * w, y + R2 * np.cos(q), .025 + R2 * np.sin(q), mm, par=e)
    elif kind == 'pastry':
        pm, pi_ = M_(K, 'past', '#c98932', .30, Coat_Weight=.6, bump=(120, .6, .0018)), M_(K, 'pist', '#7c9a3a', .8)
        for i in range(-3, 4):
            for j in range(-3, 4):
                x, y = .033 * i + .0165 * (j % 2), .029 * j
                if math.hypot(x, y) < .112: K.flat('pa', [[(-.0155, 0), (0, -.0265), (.0155, 0), (0, .0265)]], .011, .002, pm, loc=(x, y, .020), par=e); K.lathe('ps', [(.0045, 0), (.003, .003), (0, .004)], pi_, 10, loc=(x, y, .032), par=e)
    elif kind == 'fruit': [put(K, n, (x, y, .012), a, w=w_, par=e) for n, x, y, a, w_ in (('food_pomegranate_01', -.045, .03, .4, .085), ('food_pomegranate_01', .05, .035, 2., .080), ('lemon', .0, -.055, .3, .062), ('lemon', .075, -.035, 1.9, .060))]
    elif kind == 'cake': put(K, 'carrot_cake', (0, 0, .010), .3, w=.21, par=e)
    return e
def flatbread(K, loc, rot=0., R_=.12, half=None, par=None, seed=0, th_=.012):
    """A round flat loaf, blistered by the oven; half: torn in two, only one side of it."""
    r = np.random.default_rng(seed); W = 700; yy, xx = np.mgrid[:W, :W]; n1, n2 = noise(xx / 60., yy / 60., seed + 3, 5), noise(xx / 22., yy / 22., seed + 9, 4); k = np.clip((n1 * .5 + n2 * .62 - .64) * 5, 0, 1)[..., None]; nm = f'brd{seed % 4}'; m = K.D.materials.get(nm) or pic(K, nm, np.clip(np.array((176, 116, 42)) * (1 - k) + np.array((92, 46, 14)) * k + 14 * (n2 - .5)[..., None], 0, 255).astype(np.uint8), .85, bump=160); e = K.empty('fb', loc, par=par); e.rotation_euler = (0, 0, rot)
    a, q = np.meshgrid(np.linspace(0, 2 * math.pi, 150), np.linspace(0, 1, 60)); x, y = R_ * q * np.cos(a), R_ * q * np.sin(a) * .96; x = x * (1 + .03 * np.sin(3 * a + seed)); up = th_ * (1 - q ** 7) * (.75 + .55 * noise(x * 28 + seed, y * 28, seed, 4)) + .002
    if half is not None: tear = .006 * np.sin(y * 90 + seed) + .004 * np.sin(y * 230); x = np.maximum(x, tear) if half > 0 else np.minimum(x, tear)
    for z, nme in ((up, 'top'), (up * 0 + .0006, 'bot')): o = K.grid(nme, x, y, z, m, par=e); id_ = np.arange(x.size).reshape(x.shape); f = np.stack([id_[:-1, :-1], id_[:-1, 1:], id_[1:, 1:], id_[1:, :-1]], -1).reshape(-1); uv = np.stack([x / R_ / 2 + .5, y / R_ / 2 + .5], -1); o.data.uv_layers.new(name='u').data.foreach_set('uv', uv.reshape(-1, 2)[f].reshape(-1).astype(np.float32))
    if half is not None: cr = M_(K, 'crumb', '#ead0a0', .95, bump=(300, .8, .002)); v, z = np.meshgrid(np.linspace(-R_ * .95, R_ * .95, 90), np.linspace(0, 1, 6)); tear = .006 * np.sin(v * 90 + seed) + .004 * np.sin(v * 230); K.grid('cr', tear + 0 * z, v, z * (th_ * .95 * (1 - (np.abs(v) / R_) ** 7)) + .0004, cr, par=e)
    return e
def cloth(K, w, d, z, m, loc=(0, 0), drop=.26):
    """A table cloth: flat on top, hanging in soft folds round the edge."""
    s, v = np.meshgrid(np.linspace(0, 1, 700), np.linspace(0, 1, 40)); P_ = 2 * (w + d); q = s * P_; x = np.where(q < w, q - w / 2, np.where(q < w + d, w / 2, np.where(q < 2 * w + d, w / 2 - (q - w - d), -w / 2))); y = np.where(q < w, -d / 2, np.where(q < w + d, q - w - d / 2, np.where(q < 2 * w + d, d / 2, d / 2 - (q - 2 * w - d)))); nx, ny = np.where(q < w, 0, np.where(q < w + d, 1, np.where(q < 2 * w + d, 0, -1))), np.where(q < w, -1, np.where(q < w + d, 0, np.where(q < 2 * w + d, 1, 0))); f = .004 + .022 * v * (1 + np.sin(q * 24 + 2 * np.sin(q * 3))); K.grid('cs', loc[0] + x + nx * f, loc[1] + y + ny * f, z - drop * v, m); K.box('ct', (w + .008, d + .008, .003), m, .001, loc=(*loc, z))
KINDS = ('rice', 'stew', 'salad', 'skewers', 'soup', 'hummus', 'bread', 'rice', 'olives', 'stew', 'pastry', 'dates', 'greens', 'fruit')
@stage
def feast(b, K):
    """A dining table seen like a runway: fourteen dishes, no free spot; an apron over the last chair. Later the same table, one pot, two chairs close together."""
    T = {'w': K.world('#5f78ad', .20)}; ground(K, 'herringbone_parquet', 1.5, '#8a6748', .4, .6); wall(K, 'painted_plaster_wall', 2.4, '#96794f', 3.1, skirt_='#cbbf9f'); z = .765; m = K.mat('clo', '#cfc3a8', .88, bump=(420, .4, .0006), Sheen_Weight=.2); cloth(K, 1.16, 2.5, z, m, (0, .30)); wd = tile(K, 'wd', 'dark_wood', 1., '#8a6040', .5, .8); [K.box('lg', (.07, .07, .74), wd, .005, loc=(x, y, .37)) for x in (-.48, .48) for y in (-.85, 1.45)]; z += .002
    T['full'] = K.empty('full', (0, 0, 0)); T['late'] = K.empty('late', (0, 0, 0)); xs = (-.30, .30, 0); r = np.random.default_rng(2)
    P_ = [(-.32, -.70), (.12, -.74), (-.04, -.38), (.38, -.42), (-.38, -.22), (.10, -.02), (.40, .16), (-.30, .16), (.04, .36), (.38, .56), (-.34, .56), (.04, .74), (-.30, .98), (.30, 1.00)]
    for i, ((x, y), n) in enumerate(zip(P_, KINDS)): food(K, n, (x, y, z), 1.34, r.uniform(0, 6), T['full'], i)
    pl, sil = M_(K, 'gz0', GLZ[0], .16, Coat_Weight=.7, Coat_Roughness=.05), K.mat('sil', '#c9ccd0', .2, 1)
    for i in range(4): K.lathe('sp', [(0, 0), (.07, 0), (.074, .003), (.115, .013), (.113, .015), (.072, .007), (0, .006)], pl, 80, loc=(.0, 1.36, z + .009 * i), par=T['full'])
    for i, (x, y, a) in enumerate(((-.86, -.35, -math.pi / 2), (.86, -.25, math.pi / 2), (-.86, .55, -math.pi / 2), (.86, .60, math.pi / 2), (-.86, 1.40, -math.pi / 2), (.0, 1.86, math.pi))): o = put(K, 'dining_chair_02', (x, y, 0), a, h=.97, par=T['full'])
    T['steam'] = [steam(K, (x, y, z + .09), .11, .30, .50, seed=i + 3) for i, (x, y) in enumerate((P_[0], P_[1], P_[4], P_[7], P_[9]))]; T['so'] = [o for o in K.D.objects if o.name.startswith('steam')]
    ap = K.mat('apr', '#a8402e', .9, bump=(330, .5, .001), Sheen_Weight=.25); s, v = np.meshgrid(np.linspace(-1, 1, 110), np.linspace(-1, 1, 120)); L_ = .40; yb = 2.075; X = .20 * s * (1 + .10 * np.abs(v)) + .012 * np.sin(v * 5); f = .010 * np.sin(s * 11 + v * 3) * np.abs(v) ** .7; Z = 1.0 - L_ * np.clip(np.abs(v) - .05, 0, 1) + .006 * np.sin(s * 7); Y = yb + np.where(v < 0, -.028, .028) * np.clip(np.abs(v) / .06, 0, 1) - np.where(v < 0, f + .015, -f - .015) * np.clip(np.abs(v) * 2, 0, 1); K.grid('ap', X, Y - .22 * 0, Z, ap, par=T['full']).modifiers.new('t', 'SOLIDIFY').thickness = .003; [tube(K, [(q * .20, yb - .045, .80), (q * .24, yb - .06, .70), (q * .22, yb - .055, .55), (q * .26, yb - .06, .42)], .005, ap, par=T['full'], res=3) for q in (-1, 1)]
    # late in the evening
    po = put(K, 'pot_enamel_01', (0, .10, z), .4, w=.30, par=T['late']); flatbread(K, (-.21, -.20, z), .3, .115, 1, T['late'], 2); flatbread(K, (.17, -.24, z), 2.9, .115, 1, T['late'], 2); [K.lathe('bo', [(0, 0), (.040, 0), (.043, .005), (.074, .040), (.071, .041), (.040, .009), (0, .008)], M_(K, 'gz1', GLZ[1], .16, Coat_Weight=.7), 90, loc=(x, -.44, z), par=T['late']) for x in (-.19, .19)]; [teaglass(K, (x, -.16, z), .05, par=T['late']) for x in (-.40, .40)]; [put(K, 'dining_chair_02', (x, -1.36, 0), a, h=.97, par=T['late']) for x, a in ((-.33, math.pi - .28), (.33, math.pi + .28))]
    hanging(K, (0, -.05, 2.62), 105, .20, size=125); T['l2'] = K.empty('l2', (0, 0, 0)); hanging(K, (0, 1.0, 2.62), 105, .20, size=125); K.area((-1.9, -1.9, 1.9), (0, .1, .7), 1.4, 40, '#93abe0'); K.area((1.5, -1.7, 2.2), (0, .2, .8), .9, 40, '#ffcf9a'); return T
@moves
def mv_feast(T, K, k, u):
    l = 'late' in k; K.show(T['full'], not l); K.show(T['late'], l); [setattr(o, 'hide_render', l) for o in T['so']]; [blow(m, u * k['secs'] + k.get('t', 0)) for m in T['steam']]
V(600, 'feast', ((-.02, -1.75, 1.22), (.0, .10, .80)), ((.0, -1.02, 1.12), (.0, .85, .82)), (30, 32), 5.6, focus=(0, .1, .8), step=3)                         # 600 low over a table with fourteen dishes
V(601, 'feast', ((1.05, .55, 1.52), (.0, 1.98, .80)), ((.85, .92, 1.42), (.0, 2.02, .78)), (40, 43), 4., focus=(0, 2.05, .85), step=3)                          # 601 an apron thrown over the last chair
V(602, 'feast', ((.95, -2.45, 1.62), (.0, -.55, .70)), ((.72, -2.15, 1.52), (.0, -.50, .72)), (32, 34), 4., focus=(0, -.5, .8), late=1, ex=.4)                        # 602 late: one pot, two chairs close to each other
V(603, 'feast', ((.26, -.98, 1.12), (-.02, -.16, .80)), ((.14, -.86, 1.08), (-.02, -.18, .79)), (42, 45), 2.8, focus=(0, -.2, .78), late=1)                      # 603 two halves of a loaf on the cloth
V(604, 'feast', ((.30, -1.10, 1.02), (-.08, -.32, .80)), ((.18, -.62, 1.02), (.0, .30, .80)), (44, 44), 2.8, focus=(0, -.25, .8), step=3, t=5.)                  # 604 the dishes, near
V(605, 'feast', ((.42, -1.35, 1.50), (.02, .20, .76)), ((.10, -1.15, 1.62), (.0, .24, .76)), (34, 34), 5.6, focus=(0, .1, .8), step=3, t=9.)                  # 605 the table from above
@stage
def loaves(b, K):
    """A small clay room, a high window. On the floor a round mat of palm leaves: three loaves, then one and a half on either side, and a small dish of vinegar."""
    T = {}; K.world('#8a86a4', .20); clayroom(K, y=1.15); r = np.random.default_rng(4); pa = [K.mat(f'pa{i}', c, .75, bump=(60, .4, .001)) for i, c in enumerate(('#a88b50', '#957841', '#b89c62'))]; R_ = .52  # a long plait, sewn round and round
    for i in range(15): q = np.linspace(0, 2 * math.pi, 150); rr = .035 * i + .0175 + .035 * q / (2 * math.pi) * 0; w = np.linspace(-1, 1, 7); A, W_ = np.meshgrid(q, w); rad = rr + .0168 * W_; K.grid('pl', rad * np.cos(A), rad * np.sin(A), .006 + .0036 * (1 - W_ ** 2) + .0016 * np.sin(A * rr * 260 + W_ * 5 * (-1) ** i), pa[(i * 2 + (i > 10)) % 3])
    T['three'] = K.empty('t', (0, 0, 0)); T['halves'] = K.empty('h', (0, 0, 0)); z = .012; [flatbread(K, (x, y, z), a, .125, None, T['three'], s) for x, y, a, s in ((-.17, -.06, .3, 0), (.15, -.12, 2., 1), (.03, .19, 4., 2))]
    for s in (-1, 1): flatbread(K, (s * .30, -.02, z), .8 * s, .125, None, T['halves'], 0 if s < 0 else 1); flatbread(K, (s * .10, -.20, z), -.25 if s > 0 else math.pi + .25, .125, 1, T['halves'], 2)
    cl = clay(K, 'vd', '#9a5a34', .4, .25); T['vin'] = K.empty('v', (0, .13, z)); K.lathe('vb', [(0, 0), (.032, 0), (.036, .005), (.062, .026), (.066, .034), (.061, .035), (.055, .026), (.032, .010), (0, .009)], cl, 90, par=T['vin']); K.lathe('vi', [(0, .0265), (.0555, .0265), (.0575, .0275)], K.mat('vi', '#2a0a08', .02, Coat_Weight=1.), 80, par=T['vin']); ja = clay(K, 'ja', '#a4683c', .5); jar(K, ja, (.92, .70, 0), .3, s=1.15)
    day(K, (-1.7, -.55, 2.5), (.02, .0, .02), 900, '#ffd8a4', .62, .80, 1, 1, .34, .04, 44, .03); K.area((1.5, -1.3, 1.5), (0, 0, .1), 1., 11, '#a9b4d8'); T['du'] = dust(K, '#ffe2b0', 260, (-.6, -.5, .05), (.5, .5, 1.1), 3, .0004, 2.2); return T
@moves
def mv_loaves(T, K, k, u): h = 'half' in k; K.show(T['three'], not h); K.show(T['halves'], h); K.show(T['vin'], 'vin' in k)
V(610, 'loaves', ((-.62, -1.18, .88), (.0, .0, .06)), ((-.20, -1.16, .84), (.0, .0, .06)), (36, 38), 4., focus=(0, -.05, .03))                              # 610 three loaves on a mat of palm leaves
V(611, 'loaves', ((.0, -.92, 1.08), (.0, -.02, .02)), ((.0, -.78, .98), (.0, -.03, .02)), (38, 40), 4., focus=(0, -.1, .03), half=1)                             # 611 one and a half on either side
V(612, 'loaves', ((.34, -.52, .40), (.0, .10, .03)), ((.22, -.42, .36), (.0, .11, .03)), (44, 47), 2.8, focus=(0, .12, .04), half=1, vin=1)                    # 612 and between them a small dish of vinegar
V(613, 'loaves', ((.0, -.30, 1.42), (.0, -.02, .02)), ((.0, -.36, 1.62), (.0, -.02, .02)), (34, 34), 5.6, focus=(0, -.05, .03), half=1, vin=1)                 # 613 the whole table, from above
