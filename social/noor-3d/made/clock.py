# The elephant that told the time (numbers 30 to 59): the clock of al-Jazari, what everybody saw and what nobody saw.
def ck(b, K, **k): return Bench(b, K).studio('#2a0f22', '#8e3d58', 'b-clock', top='walnut', cool='#ffc2b0', **k)
@stage
def ck_ele(b, K):
    B = ck(b, K); E_ = TH.elephant(B, inside=True, cloth='#1f6b74', skin='#8d99ab'); return dict(S=B, base=B.rest(), E=E_)
def E0(T, t, door=0., turn_=0., sink=0., down=0., lean=0.):
    """door open, the bird turned, how deep the bowl is (0 floats empty, 1 on the ground), how far the front serpent is down"""
    E_ = T['E']; E_['door'].rotation_euler = (0, 0, -2.1 * door); E_['bird'].rotation_euler = (0, .16 * lean, turn_); w = E_['bowl']; w.location.z = .845 - .015 * math.sin(t * 2.3) * (1 - min(1, sink * 6)) - (.03 * min(1, sink * 2) + .165 * ease(.5, 1, sink)); E_['fill'].location.z = .02 + .06 * min(1, sink * 2); E_['fill'].scale = (.5 + .78 * min(1, sink * 2),) * 2 + (1,); show_(E_['jet'], 0 < sink < .48); E_['jet'].scale = (1, 1, 1 + .25 * math.sin(t * 17)); x = w.location; E_['dr'][0]['j'].rotation_euler = (0, .95 * down, 0); s = (.045 * (1 - ease(.5, 1, sink))); E_['rope']([(x[0] + s * math.sin(math.pi * i / 11), .02, x[2] + .08 + (1.93 - x[2] - .08) * i / 11) for i in range(12)])
def mouth(T): import mathutils; h = T['E']['dr'][0]; a = h['j'].rotation_euler[1]; return A((-.02 + .41 * math.cos(a) + .235 * math.sin(a), -.33, 1.64 - .41 * math.sin(a) + .235 * math.cos(a)))
def ballat(T, k):
    """0 to 1: out of the dome, down into the mouth"""
    o = T['E']['ball']; show_(o, True); a, b, c = A((.20, -.24, 2.02)), A((.345, -.33, 2.0)), mouth(T); o.location = tuple(mix(a, b, k / .55) if k < .55 else b + (c - b) * A((((k - .55) / .45), 0, ((k - .55) / .45) ** 2)))
V(30, 'ck_ele', orb(-24, 8, 5.0, (.06, 0, .98)), orb(-14, 10, 4.5, (.06, 0, .98)), (58, 60), 4., step=3, secs=3.5, f=lambda T, t, u, L: E0(T, t, lean=math.sin(max(0, t - .4) * 5) * (t < 2.2), turn_=.5 * ease(.3, .7, t) - .9 * ease(1.4, 1.8, t)))  # 30 the clock; everything is still, only the bird tilts its head
V(31, 'ck_ele', orb(-36, 6, 2.4, (.02, 0, 1.86)), orb(-12, 10, 2.0, (.02, 0, 1.93)), (60, 62), 2.4, step=2, secs=2.5, up=.14, f=lambda T, t, u, L: E0(T, t, turn_=9 * t * ease(0, .5, t)))  # 31 close: the bird spins
def b32(T, t, u, L): E0(T, t, turn_=7 * t); ballat(T, ease(.5, 2.0, t) if t < 1.4 else min(1, .60 + (t - 1.23) * .55))
V(32, 'ck_ele', orb(-22, 8, 2.5, (.20, -.20, 1.58)), orb(-30, 10, 2.3, (.22, -.22, 1.56)), (58, 60), 2.8, step=2, secs=4., up=.12, f=b32)  # 32 a ball rolls out of the dome and falls into the mouth of the serpent
def b33(T, t, u, L): d = ease(.4, 2.2, t) ** 1.4; E0(T, t, down=d); o = T['E']['ball']; show_(o, True); o.location = tuple(mouth(T))
V(33, 'ck_ele', orb(-34, 10, 2.5, (.20, -.20, 1.50)), orb(-26, 6, 2.4, (.24, -.22, 1.42)), (58, 60), 2.8, step=2, secs=3.5, up=.12, f=b33)  # 33 he is heavy now, down he goes
def b34(T, t, u, L):
    g = ease(1.5, 2.6, t); E0(T, t, down=1 - .0 * g); o = T['E']['ball']; m = mouth(T); k = max(0., t - .55); z = m[2] - 2.6 * k * k; show_(o, z > 1.33); o.location = (mix(m[0], .42, min(1, k * 5)), -.335, max(1.32, z)); E0(T, t, down=1 - g)
V(34, 'ck_ele', orb(-30, 14, 1.9, (.34, -.30, 1.36)), orb(-20, 18, 1.7, (.38, -.30, 1.36)), (58, 60), 2.4, step=2, secs=3., up=.12, f=b34)  # 34 he drops the ball into a vase, and rises again
def b35(T, t, u, L): E0(T, t); k = (t % 1.1); T['E']['mal'].rotation_euler = (0, mix(-.95, .30, min(1, max(0, k - .38) * 7)) if k < .6 else mix(.30, -.95, ease(.6, 1.05, k)), 0); T['E']['gong'].rotation_euler = (.05 * math.sin(k * 40) * math.exp(-max(0, k - .53) * 6) * (k > .53), 0, 0)
V(35, 'ck_ele', orb(-20, 14, 2.5, (.62, 0, 1.30)), orb(-8, 16, 2.3, (.64, 0, 1.30)), (58, 60), 2.8, step=2, secs=3., up=.12, f=b35)  # 35 a mallet, where the driver should be: bang
V(36, 'ck_ele', orb(-8, 8, 4.4, (.04, 0, .95)), orb(4, 8, 3.4, (0, 0, .92)), (58, 60), 3.6, step=2, secs=4., f=lambda T, t, u, L: E0(T, t, door=ease(.7, 2.6, t)))  # 36 his side opens like a cupboard
V(37, 'ck_ele', orb(12, 14, 2.0, (0, -.05, .74)), orb(2, 20, 1.75, (0, -.05, .74)), (56, 58), 2.8, step=2, secs=4., up=.12, f=lambda T, t, u, L: E0(T, t, 1.))  # 37 in his belly there is water, and on the water a bowl
V(38, 'ck_ele', orb(6, 34, 1.25, (0, .0, .76)), orb(-4, 30, 1.1, (0, .0, .76)), (56, 58), 2.4, step=2, secs=3., up=.12, f=lambda T, t, u, L: E0(T, t, 1., sink=.10 + .04 * t))  # 38 close: one tiny hole, the water springs up through it
V(39, 'ck_ele', orb(-6, 12, 1.7, (0, -.05, .72)), orb(6, 9, 1.6, (0, -.05, .71)), (56, 58), 2.8, step=2, secs=4., up=.12, f=lambda T, t, u, L: E0(T, t, 1., sink=.2 + .8 * ease(.2, 3.4, t)))  # 39 it fills, it sinks
V(40, 'ck_ele', orb(-10, 8, 3.0, (0, 0, .92)), orb(-18, 6, 3.4, (.02, 0, 1.22)), (56, 56), 3.4, step=2, secs=3.5, f=lambda T, t, u, L: E0(T, t, 1., sink=.6 + .4 * ease(0, 1.2, t), turn_=8 * max(0, t - 1.3)))  # 40 it pulls a rope, up to the bird
V(41, 'ck_ele', orb(14, 16, 1.7, (0, -.05, .70)), orb(6, 13, 1.6, (0, -.05, .70)), (56, 58), 2.8, step=3, secs=3., up=.12, f=lambda T, t, u, L: E0(T, t, 1., sink=1.))  # 41 now the bowl lies at the bottom
V(42, 'ck_ele', orb(-32, 9, 4.6, (.05, 0, .95)), orb(-22, 9, 3.7, (.10, 0, 1.05)), (58, 58), 3.6, step=3, secs=4., f=lambda T, t, u, L: E0(T, t, 1., sink=1.))  # 42 who brings it back up? the open elephant, the serpent above
def b43(T, t, u, L): d = ease(.5, 3.0, t); E0(T, t, 1., sink=1 - d, down=d); o = T['E']['ball']; show_(o, True); o.location = tuple(mouth(T))
V(43, 'ck_ele', orb(-26, 8, 3.7, (.10, -.05, 1.05)), orb(-14, 8, 3.4, (.10, -.05, 1.02)), (56, 56), 3.6, step=2, secs=5., f=b43)  # 43 he bends down with the ball, and the bowl comes up
V(44, 'ck_ele', orb(8, 24, 1.7, (0, -.03, .76)), orb(-2, 18, 1.5, (0, -.03, .76)), (56, 58), 2.6, step=2, secs=3., up=.12, f=lambda T, t, u, L: E0(T, t, 1., sink=.02 + .05 * t))  # 44 it floats, it starts to fill
V(50, 'ck_ele', orb(26, 8, 4.8, (.06, 0, .98)), orb(8, 10, 4.3, (.06, 0, .98)), (58, 60), 3.8, step=3, secs=3.5, f=lambda T, t, u, L: E0(T, t, door=1 - ease(.3, 2.0, t)))  # 50 the best part nobody sees: he closes again
V(51, 'ck_ele', orb(-20, 7, 2.9, (.04, 0, 1.50)), orb(-8, 9, 2.5, (.04, 0, 1.60)), (58, 60), 3., step=2, secs=4.5, f=lambda T, t, u, L: E0(T, t, turn_=9 * max(0, t - 2.6), lean=math.sin(t * 5) * (t < 1.4)))  # 51 the bird is still; and it starts again
@stage
def ck_far(b, K):  # where the parts came from: a bowl with a hole from India, a serpent of silk roads
    B = ck(b, K); E_ = TH.elephant(B, k=.62, loc=(-.10, .55, 0), cloth='#1f6b74', skin='#8d99ab'); w = K.empty('w', (-.62, -.62, 0)); B.dish('bs', .46, .30, B.m('enamel', '#1f5f78'), par=w); B.turn('wt', [(0, 0), (.40, 0)], 'water', 80, par=w, loc=(0, 0, .22)); bo = B.dish('bo', .17, .12, 'copper', .012, .3, par=w, loc=(0, 0, .17)); B.turn('jt', [(0, 0), (.014, 0), (.008, .05), (.018, .08), (0, .09)], B.m('water', '#bfe9f4'), 20, par=bo, loc=(0, 0, .01)); lf = B.m('#4d7a3a', None, .5); q = np.random.default_rng(3)
    pb = K.empty('pb', (.78, -.66, .03)); pb.rotation_euler = (0, 0, .5); B.merge('st', [tube(bez((-.36, 0, .02), (-.1, .05, .05), (.2, -.04, .03), (.40, .02, .02)), .010, 6)], B.m('#5a4a2a'), par=pb); [B.leaf_('lf', .26, .13, lf, par=pb, loc=(x, 0, .03), rot=(0, 0, s_ * 1.0)) for x, s_ in ((-.25, 1), (-.10, -1), (.08, 1), (.24, -1))]; B.merge('pp', [egg((x + q.normal() * .012, -.05 - .022 * i + q.normal() * .008, .035 + abs(q.normal()) * .012), (.017,) * 3) for x in (-.18, .02, .16) for i in range(9)], B.m('#7a2a1c', None, .5), par=pb); return dict(S=B, base=B.rest(), E=E_, bo=bo, w=w)
def far(T, t, u, L): T['bo'].location.z = .17 + .008 * math.sin(t * 2.2); T['bo'].rotation_euler = (0, 0, t * .3); T['E']['dr'][0]['j'].rotation_euler = (0, .12 * math.sin(t * 1.6), 0)
V(45, 'ck_far', orb(-12, 16, 5.0, (0, -.10, .62)), orb(-2, 18, 4.4, (0, -.10, .62)), (62, 64), 3.6, step=3, secs=3., f=far)  # 45 the elephant, a branch of pepper, a bowl in water
V(46, 'ck_far', orb(-26, 34, 2.4, (-.62, -.62, .18)), orb(-14, 30, 2.1, (-.62, -.62, .18)), (62, 64), 2.6, step=2, secs=4., f=far)  # 46 a bowl with a hole, on water
V(47, 'ck_far', orb(-36, 10, 1.9, (.06, .38, 1.02)), orb(-24, 8, 1.7, (.08, .38, 1.04)), (62, 64), 2.6, step=2, secs=3., f=far)  # 47 the serpents, close
V(48, 'ck_far', orb(14, 12, 4.6, (0, .05, .78)), orb(2, 14, 4.2, (0, .05, .78)), (62, 64), 3.6, step=3, secs=4., f=far)  # 48 all of it on one clock
