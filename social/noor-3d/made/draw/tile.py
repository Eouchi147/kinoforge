TI = json.load(open(H + '/tile.json')) if os.path.exists(H + '/tile.json') else dict(pieces={}, one={}, patch=[])
@art
def b_tile():  # the lines alone, wide
    c = C(); S = lambda p: (768 + (p[0] + .35) * 122, 768 - (p[1] + .15) * 122); [c.line([S(q) for q in P], 235, 1.8, True) for v in TI['pieces'].values() for P in v]; return c
def photo(cols, back, z=52., off=(0, 0), arch=True, wall=(214, 180, 128), sky=(150, 190, 214)):  # a photograph: a piece of wall with tiles
    c = C(700, 900, 0, True); c.a[:] = wall; t = np.linspace(0, math.pi / 2, 30); A_ = [(110, 900), (110, 430)] + [(110 + 240 * (1 - math.cos(u)), 430 - 300 * math.sin(u) ** 1.1) for u in t]; A_ = A_ + [(700 - x, y) for x, y in A_[::-1]] if arch else [(0, 0), (700, 0), (700, 900), (0, 900)]
    m = C(700, 900); m.fill(A_, 255); k = C(700, 900, 0, True); k.a[:] = back; ks = sorted(TI['pieces'], key=float)
    for i, n in enumerate(ks): [k.fill([(350 + (x + off[0]) * z, 450 - (y + off[1]) * z) for x, y in P], cols[i % len(cols)] if float(n) < 5 else cols[0]) for P in TI['pieces'][n]]
    c.a = np.where(m.a[..., None] > 127, k.a, c.a); arch and [c.line(A_, (120, 86, 52), t_, False) for t_ in (12,)]; g = np.random.default_rng(int(z)); c.a = np.clip(c.a * (1 - .28 * np.linspace(0, 1, c.a.shape[0])[:, None, None] ** 2) + g.normal(0, 4, c.a.shape[:2])[..., None], 0, 255).astype(np.uint8); c.line([(14, 14), (686, 14), (686, 886), (14, 886)], (248, 245, 238), 28, True); return c
BLUE = [(24, 62, 128), (196, 146, 52), (52, 160, 172), (30, 84, 150), (110, 196, 196), (236, 236, 226), (38, 110, 160)]
@art
def h_isfahan(): return photo(BLUE, (236, 238, 230), 44.)
@art
def h_red(): return photo([(142, 62, 40), (224, 190, 120), (176, 96, 58), (120, 48, 34)], (238, 220, 184), 78., (2.4, 3.))
@art
def h_green(): return photo([(38, 92, 70), (214, 180, 90), (74, 138, 100), (30, 70, 62)], (234, 232, 210), 60., (-3, -2), False)
@art
def h_sand(): return photo([(172, 128, 78), (208, 168, 112), (190, 150, 96), (150, 108, 64)], (226, 196, 146), 36., (1, 2))
@art
def h_grey(): return photo([(92, 100, 110), (180, 180, 176), (130, 138, 146), (70, 78, 88)], (222, 220, 212), 90., (4, 0), False)
@art
def m_uz(): return chart(50, 27, 76, 47, 1300, towns=(('Uzbekistan', 63.5, 42.0, 'mt'), ('Bukhara', 64.42, 39.77, 'lm'), ('Isfahan', 51.67, 32.65, 'lm')), size=58)
@art
def p_plan():  # a scroll of a master builder: the lines, and the five shapes under them
    c = C(900, 1180); S = lambda p, z=88: (450 + p[0] * z, 470 - p[1] * z)
    for n, P, l in TI['patch']:
        if math.hypot(*np.mean(P, 0)) < 3.9: c.line([S(q) for q in P], 90, 1.6, True); [c.line([S(a), S(b)], 255, 4) for a, b in l]
    c.fill([(0, 860), (900, 860), (900, 1180), (0, 1180)], 0); [(lambda P, m: (c.line([(130 + 160 * i + (x - m[0]) * 38, 1010 - (y - m[1]) * 38) for x, y in P], 220, 2.4, True), [c.line([(130 + 160 * i + (a[0] - m[0]) * 38, 1010 - (a[1] - m[1]) * 38), (130 + 160 * i + (b[0] - m[0]) * 38, 1010 - (b[1] - m[1]) * 38)], 160, 1.6) for a, b in TI['one'][n]['L']]))(TI['one'][n]['P'], np.mean(TI['one'][n]['P'], 0)) for i, n in enumerate('DHPBR')]; return c
@art
def p_ask(): c = C(900, 1180); c.text('?', (450, 480), 420); [c.line([(170, y), (730, y)], 110, 2.5) for y in (820, 900, 980)]; return c
