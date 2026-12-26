# ---- 6 Choose a pillar, sit down (100-119): the mosque al-Azhar in Cairo as a school: a teacher with his back to a pillar, students in half a circle. People are wooden pegs without faces, in the town small beads
CX, CY = np.linspace(-.93, .93, 7), (0., .36, .72, 1.08)
@stage
def cairo_i(b, K):
    s = Model(b, K); s.table(lambda x, y: -.06 + 0 * x, '#8a7350', R=1.62, tex='sandy_gravel', size=.4, n=(40, 200)); m = s.mini('clothp', .9, (120, .4, .0014), .07, Sheen_Weight=.35); st = s.ground('plastered_wall_04', .6, .9, 1.); wd = s.mini('woodp', .55, (60, .3, .002), .16); C_, P_, Q_, H_, L_ = Mini(4), Mini(5), Mini(15), Mini(6), Mini(7); g = P_.g
    mat = K.grid('mat', *np.meshgrid(np.linspace(-1.2, 1.2, 2), np.linspace(-.52, 1.30, 2)), np.zeros((2, 2)), tile(K, 'straw', 'hessian_230', .35, '#c2a468', .95, 1.)); red = K.grid('red', *np.meshgrid(np.linspace(-1.2, 1.2, 2), np.linspace(-.52, 1.30, 2)), np.full((2, 2), .003), tile(K, 'carp', 'knitted_fleece', .30, '#ff4a3c', .95, .8)); K.box('slab', (2.52, 1.86, .058), tile(K, 'fl', 'plastered_wall_04', .8, '#b7a27a', .9, .8), .006, loc=(0, .39, -.031))
    for y in CY:
        for x in CX: shaft(C_, (x, y), .50, .021)
        o = s.cut('arc', [comb(CX[-1] - CX[0] + .62, .30, 8, .425, .38, 1.12)], .045, tile(K, 'arc%d' % int(y * 100), 'plastered_wall_04', .7, '#d8c8a4', .9, .8), .003); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, y + .0225, .515)
    C_.box((0, 1.32), (2.44, .05, .84), 0, 0, '#cbb98f'); C_.make(K, 'cols', st)
    RB = ['#5d7a72', '#8a4b3a', '#b98a3f', '#4d5d7a', '#7a5a6b', '#d9cdb2', '#6b6f3f', '#a86a45']; T_ = []; pts = [(3, 0), (4, 0), (1, 0), (5, 1), (2, 1), (0, 1), (3, 2), (6, 2), (1, 2), (4, 3), (5, 2), (2, 3), (0, 3), (6, 0)]
    for n, (i, j) in enumerate(pts):
        x, y = CX[i], CY[j]; peg(P_, (x, y - .062), .002, 1.12, '#efe6d2', turban='#f6f1e4', sit=True, H=H_); k = 7; r = .145; T_.append((x, y))
        for q in range(k):
            a = math.pi * (1.06 + .88 * q / (k - 1)); p = (x + r * math.cos(a), y - .072 + r * 1.05 * math.sin(a))
            if n == 0 and q == 4: continue  # the place that is still free
            peg(P_, p, .002, .92, g.choice(RB), turban=g.choice(['#f3ede0', '#e2d2b0', '#7a4a3a', '#f3ede0']), sit=True, ang=math.atan2(y - .07 - p[1], x - p[0]), H=H_); H_.lathe((p[0] * .80 + x * .20, p[1] * .80 + (y - .07) * .20 + .0), [(0, .001), (.007, .002), (.0085, .008), (.005, .012), (.0045, .010)], 12, .002, '#3f5f6b')
        for sg in (-1, 1): H_.box((x + sg * .012, y - .118), (.0035, .036, .036), 0, .002, '#7a5230', top=None)
        for sg in (-1, 1): v = A([(0, -.020, .022), (sg * .030, -.020, .034), (sg * .030, .020, .034), (0, .020, .022)]) + (x, y - .118, .012); P_.put(v, [(0, 1, 2, 3)] if sg > 0 else [(3, 2, 1, 0)], '#efe2c2', soft=True)
        L_.lathe((x + .046, y - .020), [(0, 0), (.011, .001), (.012, .008), (.008, .013)], 14, .002, '#a87a3a'); L_.part(egg((x + .046, y - .020, .026), (.0045, .0045, .0105)), '#ffd08a', lit=.02)
        if j < 3 and i > 0: s.L['p%d' % n] = K.point((x + .046, y - .045, .05), .16, '#ffb050', .012)
    MOD = ['#3d6fb0', '#2f3440', '#c4463a', '#e2b63a', '#4a8a63', '#8a8f98', '#d98a5a', '#6a4a8a']
    for n, (i, j) in enumerate(pts[:8]):
        x, y = CX[i], CY[j]; peg(Q_, (x, y - .062), .004, 1.12, '#5a6470', turban='#f6f1e4', sit=True)
        for q in range(8): a = math.pi * (1.06 + .88 * q / 7); p = (x + .150 * math.cos(a), y - .072 + .158 * math.sin(a)); w = q > 4; peg(Q_, p, .004, .92, g.choice(MOD), sit=True, ang=math.atan2(y - .07 - p[1], x - p[0]), scarf=g.choice(['#e8dcc8', '#7a5a6b', '#33404d', '#b9c7c2']) if w else None); g.random() < .5 and Q_.box((p[0] * 1.0 + .030 * math.cos(a), p[1] + .030 * math.sin(a)), (.026, .016, .032), a + 1.57, .004, g.choice(MOD), taper=.15); g.random() < .7 and Q_.box((p[0] * .8 + x * .2, p[1] * .8 + (y - .07) * .2), (.024, .017, .003), a, .004, g.choice(['#efe2c2', '#2f6f86', '#8a3a2f']))
    for z, n, m_ in ((P_, 'pegs', m), (H_, 'heads', wd), (L_, 'lamps', s.mini('lampb', .5)), (Q_, 'today', m)): z.make(K, n, m_)
    one = K.empty('one'); w_ = Mini(9); peg(w_, (0, 0), 0, 1., '#3f7a86', head='#8a5a38', turban='#f3ede0'); w_.make(K, 'onep', m, par=one); two = K.empty('two'); w_ = Mini(9); peg(w_, (0, 0), 0, .92, '#3f7a86', head='#8a5a38', turban='#f3ede0', sit=True, ang=math.pi / 2); w_.make(K, 'twop', m, par=two)
    lid = K.empty('lid', (0, .39, .86)); s.box('roof', (2.5, 1.9, .035), tile(K, 'rf', 'white_plaster_02', .8, '#cbb98f', .95, .8), .006, par=lid); [s.box('bm', (.03, 1.86, .04), 'oak', .003, par=lid, loc=(x, 0, -.036)) for x in np.linspace(-1.2, 1.2, 14)]; [s.bar('w', (x, y, .01), (x, y, 3.), .0022, 'brass', 6, lid) for x in (-1.1, 1.1) for y in (-.8, .8)]
    q = math.pi * (1.06 + .88 * 4 / 6); FREE = (CX[3] + .145 * math.cos(q), CY[0] - .072 + .152 * math.sin(q)); return dict(S=s, base=s.rest(Q_.o, red, one, two, lid), today=(Q_.o, red), old=(P_.o, H_.o, L_.o, mat), one=one, two=two, free=FREE, lid=lid)
NILE = way([(-.52, -1.02), (-.60, -.55), (-.54, -.10), (-.62, .35), (-.56, 1.0)])
@stage
def cairo(b, K):
    s = Model(b, K); riv = lambda x, y: near(NILE, x, y); land = lambda x, y: .010 * ss(.07, .10, riv(x, y)) - .006 + .004 * nz(x * 6, y * 6) + .05 * ss(.80, 1., x) * nz(x * 5, y * 5, 2)
    s.table(land, lambda x, y, z: (lambda n, gr: (rgb('#b8945f') * (1 - n * .4) + rgb('#9a7a4c') * n * .4) * (1 - gr) + rgb('#5f7038') * gr)(nz(x * 6, y * 6, 4)[..., None], ((1 - ss(.12, .20, riv(x, y))) * ss(.35, .5, nz(x * 9, y * 9, 7) + .1))[..., None]), tex='sand_01', size=.25); s.sea(.0002, c='#1d4650', c2='#33686a'); M, W, A_ = Mini(4), Mini(5), Mini(6); m = s.mini(); g = M.g; AZ = (.06, .02); OC = ('#c2a272', '#b08e5e', '#cfb488', '#a5834f', '#bf9a68')
    inA = lambda x, y: (np.abs(x - AZ[0]) < .165) & (np.abs(y - AZ[1]) < .135) | ((np.abs(x - AZ[0]) < .045) & (y < AZ[1]) & (y > -.52))
    town(M, W, lambda x, y: (riv(x, y) > .13) & (x > -.6) & ~inA(x, y), z=land, cell=.034, h=(.020, .058), cols=OC, skip=.04, lanes=(6, 7), turn=lambda x, y: .25 * math.sin(3 * x + 2 * y))
    def mam(M, p, h, k=1., c='#d6c39a', z=0.): M.box(p, (.022 * k, .022 * k, h * .42), 0, z, c); M.lathe(p, [(.0105 * k, 0), (.0100 * k, h * .26), (.0155 * k, h * .27), (.0155 * k, h * .285), (.0072 * k, h * .29), (.0068 * k, h * .44), (.0110 * k, h * .445), (.0110 * k, h * .455), (.0040 * k, h * .46), (.0042 * k, h * .50), (.0078 * k, h * .545), (.0060 * k, h * .59), (.0012 * k, h * .615), (0, h * .66)], 12, z + h * .42, c, soft=True); W.lathe(p, [(.0157 * k, 0), (.0157 * k, .0018)], 12, z + h * .700, '#ffd48c', lit=float(g.uniform(.1, .7)))
    for x, y in s.scatter(30, lambda x, y: (riv(x, y) > .17) & (x > -.5) & (np.hypot(x - AZ[0], y - AZ[1]) > .24) & ((np.abs(x - AZ[0]) > .10) | (y > 0)), gap=.13, R=.9, seed=6): mam(M, (x, y), g.uniform(.10, .16), .85, g.choice(['#d6c39a', '#c8b083', '#dccba6'])); g.random() < .6 and M.lathe((x + .035, y), [(.021, 0), (.021, .034)] + [(r, .034 + z) for r, z in cap(.0205, 1.25)], 16, 0, '#d0bd92')
    # the mosque: a white court, halls of arches around it, its towers
    a0 = AZ; c = '#dccdab'; A_.box(a0, (.300, .240, .006), 0, .004, '#cfc0a0'); A_.box((a0[0], a0[1] - .015), (.170, .110, .003), 0, .0095, '#f3efe5')
    for p, q in (((0, .085), (.300, .080, .034)), ((-.118, -.020), (.064, .130, .030)), ((.118, -.020), (.064, .130, .030)), ((0, -.103), (.300, .036, .030))): A_.box(A(p) + a0, q, 0, .008, c, lip=.0022)
    for i in range(13): A_.box((a0[0] - .078 + .013 * i, a0[1] + .0445), (.0075, .0014, .019), 0, .0125, '#6b5638'); i < 9 and [A_.box((a0[0] + sx * .0855, a0[1] - .062 + .013 * i), (.0014, .0075, .017), 0, .0125, '#6b5638') for sx in (-1, 1)]
    for i in range(9): W.ball((a0[0] - .07 + .0175 * i, a0[1] + .042, .020), .0020, '#ffd08a', lit=.05 + .05 * i)
    A_.lathe((a0[0], a0[1] + .060), [(.017, 0), (.017, .010)] + [(r, .010 + z) for r, z in cap(.0165, 1.15)], 20, .041, '#e2d5b6'); [mam(A_, (a0[0] + x, a0[1] + y), h, 1.05, '#e6d9ba', .008) for x, y, h in ((-.050, -.098, .20), (.030, -.098, .185), (-.100, -.095, .165))]; A_.box((a0[0], a0[1] - .122), (.030, .006, .040), 0, .005, '#e2d5b6'); A_.box((a0[0], a0[1] - .1255), (.012, .003, .026), 0, .005, '#3d2a1c'); [A_.box((x, y), (.011, .024, .0032), g.uniform(0, 3), .0125, g.choice(['#b9965a', '#a8844a'])) for x, y in zip(g.uniform(a0[0] - .06, a0[0] + .06, 10), g.uniform(a0[1] - .055, a0[1] + .025, 10))]
    for x, y, h in ((-.88, .10, .10), (-.90, .28, .085), (-.86, -.06, .055)): M.lathe((x, y), [(h * .86, 0), (0, h)], 4, 0, '#c9ab73', rot=math.pi / 4, soft=False)
    for z, n in ((M, 'town'), (W, 'win'), (A_, 'azhar')): z.make(K, n, m)
    s.grow('palm', s.scatter(70, lambda x, y: (riv(x, y) > .088) & (riv(x, y) < .125), gap=.03), .06); bo = [s.boat(loc=(*NILE[i][:2], .001), rot=r, k=.07) for i, r in ((14, 1.5), (30, 1.7), (52, -1.4), (66, 1.6))]
    nb = 26; bd = [s.beads(nb, .0050, c) for c in ('#efe6d2', '#8a4b3a', '#4d6d86', '#b98a3f')]; bk = s.drops(nb * 4, .0062, K.mat('bask', '#8a6236', .9), 1, .55); br = s.drops(nb * 12, .0030, K.mat('bread', '#d9a45a', .8), 1, .6)
    def bring(t):
        """a line of people with baskets of bread on their way to the gate"""
        n = nb * 4; f = (np.arange(n) / n + t * .05) % 1.; y = -.50 + f * .375; x = a0[0] + .008 * np.sin(9 * f + 1) + np.where(np.arange(n) % 2, .007, -.007); z = np.asarray(land(x, y)); P = np.column_stack([x, y, z + .005 + .0018 * np.abs(np.sin(t * 9 + np.arange(n)))]); [q(P[i::4]) for i, q in enumerate(bd)]; e = np.arange(n) % 2 == 0; Q = P[e] + (0, 0, .0085); bk(Q); br(np.concatenate([Q + (dx, dy, .0034) for dx, dy in ((-.0026, -.001), (.0026, -.001), (0, .0026))]))
    return dict(S=s, base=s.rest(), bring=bring)
@stage
def cairo_p(b, K):
    s = Model(b, K); s.table(lambda x, y: -.06 + 0 * x, '#8a7350', R=2.2, tex='sandy_gravel', size=.4, n=(20, 100)); K.grid('mat', *np.meshgrid(np.linspace(-1.5, 1.5, 2), np.linspace(-1.2, 2.0, 2)), np.zeros((2, 2)), tile(K, 'straw', 'hessian_230', .55, '#b89a60', .95, 1.)); C_ = Mini(4)
    for y in (.15, .95, 1.75): [shaft(C_, (x, y), 1.5, .085) for x in (-.62, .62)]
    C_.make(K, 'cols', s.ground('plastered_wall_04', .6, .9, 1.)); mt, put = s.wipe('w-ij0', 'w-ij1'); PG = K.empty('page', (.06, -.42, .004)); PG.rotation_euler = (0, 0, .10); s.pic('pg', .54, .71, mt, par=PG, curl=.02, th=.002)
    tint = ['#e2cfa4', '#d9c290', '#ccb07a', '#c0a068', '#b39058', '#a5814a', '#97723f', '#8a6636']; old = []
    for i, c in enumerate(tint): e = K.empty('old', (.06 + .05 * math.sin(i * 2.2), -.42 + .47 * (i + 1), .004)); e.rotation_euler = (0, 0, .08 * math.sin(i * 1.7 + 1)); s.pic('po', .54, .71, s.img('w-ij%d' % (2 + i % 3), on=c, ink=('#2a1c10', '#35230f', '#3f2b16')[min(2, i // 3)]), par=e, curl=.02 + .012 * i, th=.002); old.append(e)
    pen = K.empty('pen'); s.merge('reed', [tube([(0, 0, 0), (.004, 0, .022), (.012, 0, .06), (.20, .02, .62)], [.0022, .008, .013, .015], 14)], K.mat('reedm', '#a9793f', .5), par=pen); s.merge('nib', [tube([(0, 0, -.001), (.005, 0, .028)], [.0026, .0086], 10)], s.m('ink'), par=pen)
    s.turn('pot', [(0, 0), (.050, .002), (.058, .035), (.044, .058), (.030, .064), (.028, .060), (.040, .050), (.030, .046), (0, .046)], 'enamel', 40, loc=(.46, -.50, 0)); s.lamp((-.40, -.50, .0), 1.5, 4., .5); return dict(S=s, base=s.rest(pen), put=put, PG=PG, pen=pen, old=old)
def _in(T, day=.5, night=.35, low=.45, side=.9): T['S'].sky(day, night, low=low, side=side, lamps=1.)
def _c0(T, t, u, L): _in(T, .62, .3, .30); show_(T['lid'], True); T['lid'].location.z = .86 + 1.35 * ease(-.2, 1.9, t); T['lid'].rotation_euler = (0, .02 * math.sin(t * 1.3), 0)
V(100, 'cairo_i', ((-.35, -1.75, 1.72), (0, .22, .10)), ((-.12, -1.42, .98), (0, .16, .10)), (44, 44), 2., ex=.35, f=_c0, step=3, secs=3)  # @0 the roof lifts off a forest of pillars; at the foot of each a lamp, a teacher, half a circle of students: wooden pegs
def _c1(T, t, u, L):
    _in(T); fx, fy = T['free']; k = ease(0, L * .72, t); W_ = way([(-.75, -.50), (-.45, -.42), (-.12, -.44), (fx, fy - .04)]); i = min(int(k * 79), 78); f = k * 79 - i; p = W_[i] * (1 - f) + W_[i + 1] * f; d = k >= .999; show_(T['one'], not d); show_(T['two'], d); T['one'].location = (p[0], p[1], .002 + .010 * abs(math.sin(t * 8)) * (k < .98)); T['one'].rotation_euler = (0, .06 * math.sin(t * 8), 0); T['two'].location = (fx, fy, .002)
V(101, 'cairo_i', ((-.40, -1.10, .46), (-.16, -.12, .10)), ((-.06, -.98, .40), (.03, -.08, .08)), (46, 46), 2., ex=.4, f=_c1, step=2, secs=3)  # @1 a new student walks past the pillars, and sits down in the free place
V(102, 'cairo_i', ((-.18, -.62, .16), (.0, -.06, .085)), ((.52, -.64, .17), (.34, -.06, .085)), (46, 46), 2., ex=.4, f=lambda T, t, u, L: (_in(T), show_(T['two'], True), setattr(T['two'], 'location', (*T['free'], .002))), step=4, secs=6)  # @2 low past two pillars: a teacher with his back to the stone, students on the floor, another book at the next one
V(103, 'cairo', ((-.02, -.52, .30), (.06, .02, .02)), ((-.40, -1.62, 1.02), (.0, -.02, .02)), (46, 46), 2., ex=.4, f=lambda T, t, u, L: T['S'].sky(mix(.62, .16, u), mix(.3, .8, u), low=mix(.45, .9, u), lamps=ease(L * .1, L * .9, t)), step=5, secs=8)  # @4 out over the roofs: a white court, towers, the lamps of a huge city, the river, three pyramids far off
V(104, 'cairo', ((.015, -.66, .11), (.055, -.30, .015)), ((.045, -.50, .085), (.062, -.12, .030)), (48, 48), 1.9, ex=.1, f=lambda T, t, u, L: (T['S'].sky(.95, low=.25, side=.3), T['bring'](t)), step=2, secs=3)  # @7 a line of people carries baskets of bread to the gate
def _pen(T, k, t, up=0.): PG = T['PG']; T['put'](k); show_(T['pen'], True); x = .27 - .54 * k; y = .355 - .71 * (930 + 14 * math.sin(k * 70)) / 1180; c, s_ = math.cos(.10), math.sin(.10); T['pen'].location = (PG.location.x + x * c - y * s_, PG.location.y + x * s_ + y * c, .008 + up + .004 * abs(math.sin(k * 60)))
def _c5(T, t, u, L): T['S'].sky(.45, .3, low=.4, side=1.0); _pen(T, .22, t, .05 + .010 * math.sin(t * 1.6))
V(105, 'cairo_p', ((-.32, -1.45, .80), (.04, -.40, .0)), ((-.14, -1.22, .74), (.05, -.46, .0)), (44, 46), 2.2, ex=.2, f=_c5, step=4, secs=5)  # @8 a sheet of paper on the floor beside a pillar; a reed pen waits over the empty line at the bottom
def _c6(T, t, u, L): T['S'].sky(.45, .3, low=.4, side=1.0); k = ease(L * .10, L * .80, t) if L else 1; _pen(T, .20 + .62 * k, t, .06 * ease(L * .82, L * .95, t))
V(106, 'cairo_p', ((-.10, -1.02, .52), (.06, -.55, .0)), ((.10, -.96, .46), (.06, -.60, .0)), (46, 48), 2., ex=.2, f=_c6, step=2, secs=5)  # @10 the pen writes the last line: the name of the teacher
V(107, 'cairo_p', ((.06, -1.30, .66), (.06, -.30, .0)), ((.06, -.38, .62), (.07, 1.0, .0)), (42, 42), 2., ex=.25, f=lambda T, t, u, L: (T['S'].sky(.45, .3, low=.4, side=1.0), T['put'](1.)), step=4, secs=4)  # @12 the paper lies in a row with others, older and browner, one teacher after another, away between the pillars
def _c8(T, t, u, L): T['S'].sky(.80, low=.12, side=1.05); [show_(o, True) for o in T['today']]; [show_(o, False) for o in T['old']]; [setattr(l.data, 'energy', 0) for k, l in T['S'].L.items() if k.startswith('p')]
V(108, 'cairo_i', ((-.26, -.82, .26), (.0, -.08, .07)), ((.16, -1.16, .46), (.04, .0, .08)), (46, 44), 2., ex=.1, f=_c8, step=5, secs=6)  # @13 today, daylight, a red carpet: the same pillar, a new circle, some with school bags
