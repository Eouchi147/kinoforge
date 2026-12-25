"""You Asked: what happens on Friday? The mats that emptied when the caravan came, the week with one day marked, the list at the door, back to work, the hidden moment, the sun going down over the mats.   python3 friday.py sheet out.jpg | out.mp4"""
from paperprops import *
begin('friday'); rm = lambda r=58, c='#C98A42': art(2 * r, 2 * r, (f'c {r} {r} {r}', c), (f'c {r} {r} {r * .72}', '#E0B06A'), (f'c {r} {r} {r * .40}', c), lip=5)
# 1. twelve stayed
scene('#C9A25E'); P(torn(1010, 1120, SAND, 1.1, 9), 540, 1130, d=-.05); q = np.random.default_rng(4); pos = [(130 + 137 * i, 830 + 128 * j) for j in range(6) for i in range(7)]; stay = {8, 9, 10, 11, 12, 15, 16, 17, 18, 19, 23, 25}; t0 = tm('ran')
P(rm(70, '#8E3B3A'), 540, 690, d=-.02, lift=.6)
for n, (x, y) in enumerate(pos):
    P(rm(), x, y, d=-.02, lift=.6)
    m = big(shoe(118, ['#8A5A34', '#5F4A34', '#A8653A', '#3E3A33'][n % 4], True), 1); c = group(150, 150, (m, 50, 75), (big(shoe(118, ['#8A5A34', '#5F4A34', '#A8653A', '#3E3A33'][n % 4], False), 1), 102, 75)); s = P(c, x, y, d=0, lift=.8, k=.72, mv=None if n in stay else go(f'ran+{q.uniform(-.3, .7):.2f}', 1.1, 1100 * (1 if x > 400 else -1), q.uniform(-200, 300), q.uniform(-60, 60)), until=None if n in stay else 'ran+1.9')
head('Everybody', 'ran|ran out.', size=(150, 230)); head('Only', 'twelve|12 men', 'stayed|stayed.', size=(130, 210, 160), cols=('WHITE', 'CLAY', 'WHITE')); head('friday|It was a Friday.', size=(150,)); head('standing|The Prophet stood,', 'speaking|speaking to them.', size=(110, 120)); pbuh(900, 600, 'speaking', .66)
for i in range(3): P(camel(.62), 1300 + 330 * i, 1330, 'caravan', d=.06, how='', lift=2.4, mv=(lambda i, a: lambda u: (-250 * max(0, u - a) if u - a < 4.0 else -1000, 9 * math.sin(5 * u + i) * (u - a < 4.0), 1.5 * math.sin(5 * u + i) * (u - a < 4.0), 1))(i, tm('caravan')))
head('then|A caravan came,', 'food|full of food.', size=(120, 150)); head("qur'an|The Qur'an wrote it down:", 'left~1|"They left', 'standing~2|you standing."', size=(94, 170, 150), cols=('WHITE', 'GOLD', 'CLAY')); note("Qur'an 62:11", 860, 1540, 'left')
# 2. once a week
scene('TEAL'); D7 = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']; tg = [P(big(tag(s, CLAY if i != 5 else GOLD), .62 if i != 5 else .8), *((190 + 235 * i, 760) if i < 4 else (290 + 250 * (i - 4), 930)), .1 * i, r=(i * 23) % 7 - 3, d=.02) for i, s in enumerate(D7)]; ring(540, 930, 150, 100, 'answer', .5, until='everyone-.35'); head('So what happens', 'friday|on Friday?', size=(116, 180)); head('Short answer:', 'once|once a week,', 'stop|we stop everything.', size=(100, 150, 120), cols=('WHITE', 'GOLD', 'CLAY'))
head('neighbourhood|The neighbourhood', 'together|prays together.', size=(118, 140), cols=('GOLD', 'CLAY')); head('short~2|A short talk.', size=(170,)); gone('then-.35', *tg, mark=False)
im_ = P(big(mat(), .92), 540, 760, 'then', d=.0); a0 = tm('everyone') - f.start[f.k]
for j in range(3):
    for i in range(6): P(big(mat(170, 250, '#9C3D2E' if j < 2 else '#6B4A66'), .80), 130 + 164 * i, 1010 + 225 * j + (18 if j == 2 else 0), a0 + .04 * (i + 6 * j), d=-.01, lift=1)
head('then|Then', 'everyone|everyone prays.', size=(130, 150)); head('men|A duty for men.', 'women|Women are welcome.', size=(130, 118), cols=('WHITE', 'GOLD'))
# 3. the list at the door
scene('#8E7A9A'); P(door(.95), 290, 1010, d=.0, lift=2.4); P(page_(380, 620, 0, '#FBF8F0', head='Friday'), 780, 1010, d=.02, r=2, lift=2.4)
A_ = [('first', camel(.56), 'a camel'), ('cow', cow(.56), 'a cow'), ('ram', ram(.6), 'a ram'), ('chicken', hen(.62), 'a chicken'), ('egg', egg_(.62), 'an egg')]
for i, (w, p, s) in enumerate(A_): P(p, (150, 360, 560, 745, 900)[i], 1470 - p.shape[0] / 2 + 60, w, d=.05 + .004 * i, lift=2); P(V_ink(f'{i + 1}. {s}', 60), 770, 850 + 84 * i, w + '+.2', r=2, d=.022, lift=0, how='')
head('At the door,', 'angels|angels write', 'who|who comes.', size=(120, 160, 150)); [head(f'{w}|{s}', size=(z,), cols=c) for w, s, z, c in (('first', 'The first: a camel.', 124, ('WHITE', 'GOLD')), ('cow', 'Then a cow. A ram.', 124, ('GOLD', 'CLAY')), ('chicken', 'A chicken. An egg.', 124, ('CLAY', 'WHITE')))]; head('talk|The talk begins:', 'list|they close the list,', 'listen|and listen.', size=(110, 110, 170), cols=('WHITE', 'WHITE', 'CLAY')); note('Sahih al-Bukhari 929', 800, 1540, 'close')
# 4. back to work
scene('SKYB'); aw = lambda c: art(420, 520, ('r 20 110 380 400', '#A8743E'), ('r 50 190 320 200', '#4A2E1C'), ('r 10 380 400 40 6', '#C08E54'), ('M0 110L40 10L380 10L420 110Z', c), *[(f'M{40 + 85 * i} 10L{85 * i * 1.0:.0f} 110l84 0L{40 + 85 * i + 76} 10Z', WHITE) for i in range(1, 5, 2)]); ground('#B9A58E', 1370, 330); st = [P(aw(c), x, 1150, d=.0 + .02 * i, lift=2) for i, (x, c) in enumerate(((290, '#C4552D'), (790, '#3E6E93')))]; [P(disc(26, hx(c), 4), 170 + 60 * i, 1165, 'work', d=.03, lift=.6) for i, c in enumerate(('#C4452D', '#EDAD33', '#7BA557', '#C4452D', '#EDAD33'))]; P(big(loaf(), .42), 720, 1165, 'work+.2', d=.03); P(big(loaf(), .42), 870, 1165, 'work+.3', d=.03); P(big(taxi(), .72), 540, 1430, 'spread', how='left', d=.06, lift=2.4)
sh = [P(art(330, 210, ('r 0 0 330 210', '#9AA7A6'), *[(f'M0 {30 * i}L330 {30 * i}', '#6E7C7B', 5) for i in range(1, 7)]), x, 1150, d=.035 + .001 * i, lift=.8, mv=go('back', .7, 0, -205), until='back+.6') for i, x in enumerate((290, 790))]
head('And after?', size=(170,)); head('go|Go back', 'work|to work.', size=(150, 220), cols=('GOLD', 'CLAY')); head("spread|Spread out, look", 'what|for what God gives.', size=(118, 120), cols=('WHITE', 'OLIVE')); note("Qur'an 62:10", 860, 1540, "qur'an")
# 5. a hidden moment
scene('PLUM'); P(clock(330), 540, 1050, d=.0, lift=2.6); P(clockhand(330), 540, 1050, d=.004, lift=.4, mv=lambda q: (0, 0, 24 * q, 1)); sl = P(piece([(0, 0), (-26, -318), (26, -318)], GOLD, 4, .4), 540 + 160 * 0, 1050 - 160, 'small', d=.01, lift=1, mv=lambda q, a=tm('hidden'): (0, 0, 0, 1) if q < a else (200 * float(ease((q - a) / .6)), 130 * float(ease((q - a) / .6)), 58 * float(ease((q - a) / .6)), 1 - .5 * float(ease((q - a) / .8))))
head('somewhere|Somewhere that day,', 'small|one small moment', 'hidden|is hidden.', size=(104, 124, 170), cols=('WHITE', 'WHITE', 'GOLD')); head('whoever|Whoever asks God in it', 'given|is given it.', size=(96, 190), cols=('WHITE', 'CLAY')); head('showed|His hand showed', 'short|how short it is.', size=(120, 140))
# 6. until the sun goes down
scene(); heaven('#8E3B3A', '#EE9A4A', h=1000, y=620); a = f.start[f.k]; P(disc(120, hx('#F6C65B')), 540, 620, d=-.09, mv=lambda q: (0, 26 * (q - a), 0, 1)); P(torn(1090, 900, hx('#C9A06A'), 1.1, 9), 540, 1340, d=-.05); T_ = [(150 + 156 * i, 1080 + 170 * j) for j in range(3) for i in range(6)]; order = np.random.default_rng(2).permutation(18)
for n, k in enumerate(order): P(rm(62), *T_[k], None if n < 5 else f"stay+{.18 * (n - 5):.2f}", d=-.02, lift=.8)
head('during|During the talk', 'prayer|and the prayer?', size=(118, 140)); head('last|The last hour', 'sunset|before sunset?', size=(130, 150), cols=('GOLD', 'CLAY')); head('stay|Stay until', 'end|the end.', size=(140, 210)); head('ask|Ask again while', 'sun|the sun goes down.', size=(120, 124), cols=('WHITE', 'OLIVE'))
finish()
