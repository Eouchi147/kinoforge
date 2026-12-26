@art
def b_paper():  # sheets hung up to dry, long lines of string
    c = C()
    for k, y in enumerate((210, 640, 1070)):
        S = lambda x: y + 46 * math.sin(x / 1536 * math.pi); c.line([(x, S(x)) for x in range(0, 1537, 16)], 255, 2.6)
        for i in range(5): x = 60 + i * 300 + 90 * (k % 2); a = .05 * math.sin(i * 2.3 + k); w, h = 200, 268; R = lambda u, v: (x + u + a * v, S(x + u) + v - a * u); c.line([R(0, 0), R(w, 0), R(w, h), R(w * .5, h + 9 * math.sin(i)), R(0, h)], 235, 2.2, True); [c.line([R(26, 44 + 26 * j), R(w - 26 - 40 * (j % 3 == 2), 44 + 26 * j)], 120, 1.4) for j in range(8)]
    return c
def deed(n):  # a debt between two men: only one word differs
    c = C(900, 1180); c.para(f'هذا ما أقر به زيد أن عليه لعمرو {n} دينارا يؤديها إليه إلى آخر السنة وشهد على ذلك شاهدان', (110, 150, 790, 860), 84, lead=1.65); c.circ((620, 960), 74, 230, 5).circ((620, 960), 58, 200, 2); c.text('زيد', (620, 948), 62, 240, True); return c
@art
def p_deed(): return deed('تسعين')
@art
def p_deed2(): return deed('سبعين')
@art
def p_name(): c = C(900, 1180); c.text('زيد', (450, 520), 260, 255, True); c.line([(220, 760), (680, 760)], 180, 4); return c
@art
def p_order(): c = C(900, 1180); c.text('بأمر الخليفة', (450, 330), 150, 255, True); [c.line([(150 + 30 * (i % 2), 520 + 78 * i), (750, 520 + 78 * i)], 130, 3) for i in range(6)]; return c
@art
def p_debt(): c = C(900, 1180); c.text('دين', (450, 330), 220, 255, True); [c.line([(150 + 30 * (i % 2), 560 + 78 * i), (750, 560 + 78 * i)], 130, 3) for i in range(5)]; return c
@art
def m_silk(): return chart(40, 26, 100, 50, 1500, towns=(('Baghdad', 44.4, 33.3, 'mt'), ('Samarkand', 66.97, 39.65, 'mt'), ('Dunhuang', 94.7, 40.1, 'mt')), route=((94.7, 40.1), (88.5, 41.2), (81, 41.6), (75.9, 39.5), (71.5, 40.4), (66.97, 39.65), (61.8, 37.7), (57.7, 36.2), (51.4, 35.6), (47, 34.3), (44.4, 33.3)), size=62)
@art
def m_west2(): return chart(-11, 25, 47, 46, 1500, towns=(('Baghdad', 44.4, 33.3, 'mt'), ('Cairo', 31.24, 30.04, 'mt'), ('Fez', -5.0, 34.03, 'mt'), ('Spain', -.5, 39.0, 'rm')), route=((44.4, 33.3), (40.5, 34.8), (37, 35.6), (36, 33.2), (34.6, 31.4), (31.24, 30.04), (25, 31.2), (19.5, 30.6), (13.2, 32.4), (10, 35.2), (3, 35.8), (-5.0, 34.03), (-5.4, 35.9), (-3.6, 37.5), (-.5, 39.0)), size=62)
@art
def p_kagaz2(): c = C(900, 1180); c.text('الورق', (450, 330), 190, 255, True); [c.line([(150 + 30 * (i % 2), 540 + 78 * i), (750, 540 + 78 * i)], 130, 3) for i in range(7)]; return c
