_K = ('knife', 'hook', 'scissors', 'forceps', 'probe', 'spoon', 'saw', 'cautery')
def _tool(c, k, x, y, s, a=0., v=255, w=3):
    """one tool drawn in lines, its handle at (x, y), s long, a its angle (0: upwards)"""
    R = lambda q: [(x + s * (u * math.cos(a) + t * math.sin(a)), y - s * (t * math.cos(a) - u * math.sin(a))) for u, t in q]; L = lambda q, z=False: c.line(R(q), v, w, z); O = lambda u, t, r, n=26: L([(u + r * math.cos(i), t + r * math.sin(i)) for i in np.linspace(0, TAU, n)], True); h = lambda d, a0, a1: L([(-d, a0), (-d, a1), (d, a1), (d, a0)], True)
    if k == 'knife': h(.030, 0, .48); O(0, .51, .035); L([(-.028, .55), (-.05, .80), (.0, 1.0), (.055, .78), (.028, .55)], True)
    if k == 'hook': O(0, .04, .045); L([(0, .09), (0, .72), (.02, .88), (.09, .94), (.16, .90), (.17, .82), (.13, .77)]); L([(.03, .09), (.03, .70)])
    if k == 'scissors': [(O(s_ * .11, .10, .085), L([(s_ * .07, .18), (0, .52), (-s_ * .045, 1.), (s_ * .012, .53)])) for s_ in (-1, 1)]; O(0, .52, .018)
    if k == 'forceps': [L([(0, 0), (s_ * .07, .20), (s_ * .085, .55), (s_ * .02, .95), (0, 1.)]) for s_ in (-1, 1)]; L([(-.03, .02), (.03, .02)])
    if k == 'probe': [O(0, .06 + .055 * i, .026) for i in range(6)]; L([(0, .36), (0, .94)]); O(0, .97, .028)
    if k == 'spoon': h(.022, 0, .50); O(0, -.04, .04); L([(-.02, .50), (-.10, .62), (-.12, .82), (-.06, .97), (.06, .97), (.12, .82), (.10, .62), (.02, .50)], True)
    if k == 'saw': h(.034, 0, .34); L([(-.04, .36), (-.04, 1.)] + [(-.04 + .16, 1.)] + [(.12 + .028 * (i % 2), 1. - .64 * i / 24) for i in range(25)], True)
    if k == 'cautery': h(.026, 0, .30); L([(0, .30), (0, .84)]); L([(0, .84), (-.06, .92), (0, 1.0), (.06, .92)], True)
@art
def b_surgery():  # the drawings of the tools, large, in rows
    c = C(); q = np.random.default_rng(4)
    for r in range(5):
        for i in range(8): _tool(c, _K[(i * 3 + r * 5) % 8], 100 + 192 * i, 1480 - 300 * r, 236, .10 * math.sin(i * 2 + r), int(q.integers(150, 250)), 2)
        c.line([(20, 1500 - 300 * r), (1516, 1500 - 300 * r)], 110, 1.3)
    return c
def _page(K_, side):
    c = C(900, 1180)
    for i, k in enumerate(K_): y = 270 + 262 * i; _tool(c, k, 210, y - 62, 520, math.pi / 2, 255, 9); c.line([(170, y + 36), (740, y + 36)], 130, 4); c.line([(170 + 130 * (i % 2), y + 68), (740, y + 68)], 130, 4)
    return c
@art
def p_tools(): return _page(('knife', 'hook', 'scissors', 'spoon'), 0)  # his page of drawn tools, each with its lines of words
@art
def p_tools2(): return _page(('forceps', 'probe', 'saw', 'cautery'), 1)
@art
def p_chir():  # the printed Latin book
    c = C(900, 1180); c.text('Albucasis', (450, 190), 104); c.text('De Chirurgia', (450, 320), 86); c.line([(180, 400), (720, 400)], 190, 4); _tool(c, 'knife', 250, 880, 380, .18, 255, 9); _tool(c, 'scissors', 450, 880, 380, 0, 255, 9); _tool(c, 'hook', 640, 880, 380, -.12, 255, 9); [c.line([(170, y), (730, y)], 125, 3) for y in (960, 1010, 1060)]; return c
@art
def m_cordoba(): return chart(-11, 34.6, 5, 44.6, 1200, towns=(('Cordoba', -4.78, 37.88, 'rm'),), size=74)
