def twig(c, x, y, L, a, n=7, v=235, k=1.):  # a branch of laurel: long smooth leaves, small round berries
    R = lambda u, d: (x + u * math.cos(a) - d * math.sin(a), y + u * math.sin(a) + d * math.cos(a)); c.line([R(u, 26 * math.sin(u / L * 3)) for u in np.linspace(0, L, 40)], v, 3)
    for i in range(n):
        u = L * (i + .6) / n; s = 1 if i % 2 else -1; l = 170 * k * (1 - .35 * i / n); b = a + s * .95; p = R(u, 26 * math.sin(u / L * 3)); t = np.linspace(0, 1, 26); w = .17 * l * np.sin(np.pi * t ** .9); Q = lambda q, d: (p[0] + q * l * math.cos(b) - d * math.sin(b), p[1] + q * l * math.sin(b) + d * math.cos(b)); c.line([Q(q, d) for q, d in zip(t, w)] + [Q(q, -d) for q, d in zip(t[::-1], w[::-1])], v, 2.4, True); c.line([Q(0, 0), Q(1, 0)], int(v * .7), 1.5); i % 2 and [c.circ((p[0] + 24 * math.cos(b + 2.2 + j), p[1] + 24 * math.sin(b + 2.2 + j)), 12, v, 2.4) for j in range(2)]
@art
def b_soap():
    c = C(); [twig(c, x, y, L, a) for x, y, L, a in ((180, 1480, 620, -1.35), (760, 1300, 560, -1.75), (1240, 1500, 640, -1.45), (330, 760, 560, -1.65), (1010, 640, 520, -1.3))]; return c
@art
def p_ghar():  # the stamp of a soap house: laurel soap, Aleppo
    c = C(600, 600); [c.circ((300, 300), r, 255, t) for r, t in ((262, 9), (236, 3))]; c.text('صابون غار', (300, 236), 128, 255, True).text('حلب', (300, 390), 128, 255, True); return c
@art
def m_syria(): return chart(34.4, 32.2, 42.6, 38.4, 1200, towns=(('Aleppo', 37.16, 36.2, 'lm'), ('Damascus', 36.3, 33.51, 'lm')), size=58)
@art
def p_rihla():  # Ibn Battuta on the soap of Sarmin
    c = C(900, 1180); c.para('وبها يصنع الصابون الآجري ويجلب إلى مصر والشام ويصنع بها أيضا الصابون المطيب لغسل الأيدي ويصبغونه بالحمرة والصفرة', (110, 130, 790, 1100), 74, lead=1.7); return c
