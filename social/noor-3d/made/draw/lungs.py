@art
def b_lungs():  # trees that are also the pipes of the lungs: branch after branch after branch
    c = C(); q = np.random.default_rng(6)
    def go(x, y, a, l, d):
        x1, y1 = x + l * math.cos(a), y + l * math.sin(a); m = [(x + (x1 - x) * t + 7 * math.sin(math.pi * t) * (1 if d % 2 else -1), y + (y1 - y) * t) for t in np.linspace(0, 1, 8)]; c.line(m, max(90, 255 - 24 * (7 - d)), .9 + .55 * d)
        if d: [go(x1, y1, a + s * q.uniform(.30, .58), l * q.uniform(.70, .84), d - 1) for s in (-1, 1)]
        else: c.circ((x1, y1), 4, 170, 1.4)
    [go(x, 1500, -math.pi / 2 + .02 * i, 300, 7) for i, x in enumerate((256, 768, 1280))]; return c
@art
def p_nafis():  # what he wrote: the heart is solid there, no opening to be seen, and none that cannot be seen
    c = C(900, 1180); c.text('شرح تشريح القانون', (450, 180), 84, 255, True); c.line([(200, 270), (700, 270)], 150, 3); [c.text(t, (450, y), 78, 255, True) for t, y in (('جرم القلب هناك مصمت', 480), ('ليس فيه منفذ ظاهر', 650), ('ولا منفذ غير ظاهر', 820))]; return c
_H = lambda s, x0, y0: [(x0 + s * 16 * math.sin(t) ** 3, y0 - s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in np.linspace(0, TAU, 80)]
@art
def p_pulmo():  # a printed page of Europe, three hundred years later
    c = C(900, 1180); c.text('De Pulmonibus', (450, 150), 84); c.line([(150, 225), (750, 225)], 200, 3); c.line(_H(9, 450, 560), 255, 5, True); c.line([(450, 520), (450, 700)], 255, 9); L = lambda s: [(450 + s * (150 + 120 * math.sin(math.pi * u) ** .7), 380 + 400 * u) for u in np.linspace(0, 1, 24)] + [(450 + s * (170 + 18 * math.sin(math.pi * u)), 780 - 380 * u) for u in np.linspace(0, 1, 16)]; [c.line(L(s), 230, 5, True) for s in (-1, 1)]; [c.line([(450 + s * 60, 430), (450 + s * 110, 360), (450 + s * 190, 420)], 220, 6) for s in (-1, 1)]; [c.line([(150, y), (750 - 120 * (y > 1050), y)], 125, 3) for y in (890, 940, 990, 1040, 1090)]; return c
@art
def p_quest(): c = C(500, 640); c.text('?', (250, 320), 420); return c  # a question on a small sheet
