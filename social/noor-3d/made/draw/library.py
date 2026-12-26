@art
def b_library():  # shelves full of books, up and up, with ladders
    c = C(); q = np.random.default_rng(8)
    for r in range(9):
        y1 = 1500 - 166 * r; c.line([(0, y1), (1536, y1)], 220, 2.4); c.line([(0, y1 + 12), (1536, y1 + 12)], 120, 1.2); x = 0
        while x < 1520:
            w = int(q.integers(20, 52)); h = int(q.integers(88, 136)); lean = int(q.integers(14, 26)) if q.uniform() < .08 else 0
            if q.uniform() < .07: x += int(q.integers(30, 80)); continue
            c.line([(x + 2, y1), (x + 2 + lean, y1 - h), (x + w - 2 + lean, y1 - h), (x + w - 2, y1)], int(q.integers(120, 235)), 1.6, True); c.line([(x + 2 + lean * .8, y1 - h * .8), (x + w - 2 + lean * .8, y1 - h * .8)], 110, 1.1); x += w + lean
    for x0 in (384, 1152): [c.line([(x0 + d, 1500), (x0 + d + 60, 170)], 255, 3) for d in (-44, 44)]; [c.line([(x0 - 44 + 60 * k / 19, 1500 - 70 * k), (x0 + 44 + 60 * k / 19, 1500 - 70 * k)], 230, 2.2) for k in range(1, 19)]
    return c
_N = ('كتاب العين', 'الكتاب لسيبويه', 'الموطأ', 'كتاب الحيوان', 'كتاب البخلاء', 'أدب الكاتب', 'عيون الأخبار', 'البيان والتبيين', 'العقد الفريد', 'المجسطي', 'كتاب الحشائش', 'تاريخ الطبري', 'كتاب الأغاني', 'الكامل', 'فتوح البلدان', 'كتاب البلدان')
def _names(k):
    c = C(900, 1180); [(c.text(n, (600, 150 + 128 * i), 66, 255, True), c.circ((800, 152 + 128 * i), 7, 255, 7), c.line([(120, 160 + 128 * i), (330, 160 + 128 * i)], 120, 3)) for i, n in enumerate(_N[8 * k:8 * k + 8])]; return c
@art
def p_titles(): return _names(0)  # a page of names of books, all of them real and older than the library
@art
def p_titles2(): return _names(1)
@art
def p_margin():  # the first leaf of a book, and the note a reader wrote in it: the author, his birth, his death
    c = C(900, 1180); c.text('كتاب الأغاني', (450, 200), 112, 255, True); c.line([(200, 300), (700, 300)], 150, 3); [c.text(t, (450, y), 70, 255, True) for t, y in (('مؤلفه أبو الفرج الأصبهاني', 560), ('ولد سنة أربع وثمانين ومئتين', 700), ('وتوفي سنة ست وخمسين وثلاثمئة', 840))]; return c
@art
def p_note():  # the same note, small, in the margin of other copies
    c = C(700, 420); [c.text(t, (350, y), 58, 255, True) for t, y in (('مؤلفه أبو الفرج الأصبهاني', 90), ('ولد سنة أربع وثمانين ومئتين', 210), ('وتوفي سنة ست وخمسين وثلاثمئة', 330))]; return c
@art
def p_gift():  # two lines inside the cover of a paperback of today
    c = C(700, 1040); c.text('I loved this one.', (350, 400), 74); c.text('Now it is yours.', (350, 530), 74); return c
@art
def p_novel():  # the cover of a paperback
    c = C(700, 1040); [c.line([(70 + 14 * i, 640 + 46 * math.sin(i / 6 + k) + 58 * k) for i in range(41)], 255 - 24 * k, 6) for k in range(6)]; c.circ((350, 380), 120, 255, 7); c.line([(120, 160), (580, 160)], 255, 9); c.line([(200, 200), (500, 200)], 200, 6); return c
