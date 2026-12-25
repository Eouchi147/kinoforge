"""poses_more.py: walking, running, pushing, sitting on the ground, and what the later films of Show Me How need. A posture is a plain dict, as in poses.py."""
import numpy as np
from poses import *
def walk(P, ph, step=.27, arm=.20, y=0., wide=.075, turn=0.):
    """one moment of a calm walk towards -y. ph 0..1 is one full cycle; at 0 the left heel lands, the right hand is in front"""
    S = standing(P); F, need = {}, []
    for q, o in (('L', 0.), ('R', .5)):
        u = (ph + o) % 1.; x = side(q) * wide
        if u < .60:  # on the ground: the body passes over it, at the end the heel rises
            v = u / .60; b = -step * .92 + 2 * step * .92 * v; lift = 34. * float(ease((v - .55) / .45)); a = ankle(P, b + BALL, lift, x); roll = -16. * (1 - float(ease(v / .18))); F[q] = (a + np.array([0, 0, .010 * (1 - float(ease(v / .18)))]), (side(q) * .05, -1, .1), lift + roll, side(q) * 5., 0. if lift + roll > 0 else roll)
        else:  # in the air, close to the ground
            v = (u - .60) / .40; e = float(ease(v)); b = step * .92 - 2 * step * .92 * e; r = 34. * (1 - e) ** 1.0 - 16. * float(ease((v - .5) / .5)) + 14. * np.sin(np.pi * v) * (1 - v); a = ankle(P, b + BALL, max(r, 0), x); F[q] = (a + np.array([0, 0, .055 * np.sin(np.pi * v)]), (side(q) * .05, -1, .1), r, side(q) * 5., r)
        need.append(F[q][0])
    hp = P.j('upperleg01.L'); r0 = P.j('root'); L = .992 * sum(leg(P)); z = min(n[2] + np.sqrt(max(L ** 2 - (n[1] - hp[1]) ** 2 - (abs(n[0]) - hp[0]) ** 2, .01)) for n in need) - hp[2]; S['root'] = np.array([0, y, z]); S['pitch'] = 2.; S['nod'] = -4.; c = np.cos(2 * np.pi * ph)
    S['feet'] = {q: (f[0] + np.array([0, y, 0]), *f[1:]) for q, f in F.items()}; sh = P.j('upperarm01.L')
    S['hands'] = {q: (np.array([side(q) * .245, sh[1] + .01 + y + side(q) * arm * c * 1. - .03, .055 + z + .055 * c * c]), (side(q) * .35, 1, 0), palm(P, q, (side(q) * .05, -.15 + side(q) * c * .35, -1), (-side(q), .1, 0)), 0) for q in 'LR'}; S['fingers'] = {q: (22., 0.) for q in 'LR'}; S['turn'] = 0.; return S
def run(P, ph, step=.42):
    """a man in a great hurry, towards -y: both feet leave the ground"""
    S = standing(P); S['pitch'], S['spine'], S['neck'], S['nod'] = 17., 6., -6., -8.; S['root'] = np.array([0, .06, .02 + .045 * abs(np.sin(2 * np.pi * ph))]); an = P.j('foot.L')[2]; F = {}
    for q, o in (('L', 0.), ('R', .5)): a = 2 * np.pi * (ph + o); c, s = np.cos(a), np.sin(a); y = -step * c; up = max(s, 0) * -1; h = .06 + (.30 * max(-s, 0) + .16 * max(-c, 0) * 1.); lift = 58. * max(-c, 0) + 36 * max(-s, 0) - 12 * max(c, 0) ** 2; F[q] = (np.array([side(q) * .085, y * (1. if c > 0 else 1.05), an + h]), (side(q) * .05, -1, .35), lift, side(q) * 3., lift)
    S['feet'] = F; put(P, S); sh = {q: P.joint(f'upperarm01.{q}') for q in 'LR'}; c = np.cos(2 * np.pi * ph)
    S['hands'] = {q: (sh[q] + np.array([side(q) * (.03 - .06 * max(side(q) * c, 0)), -.08 - .24 * -side(q) * c * -1 * -1, -.33 + .20 * max(-side(q) * c, 0) + .03]), (side(q) * .35, 1, -.45), palm(P, q, (0, -1. if -side(q) * c > 0 else -.55, .55 if -side(q) * c > 0 else -.5), (-side(q), 0, .1)), 1) for q in 'LR'}; S['fingers'] = {q: (50., 0.) for q in 'LR'}; return S
def crosslegged(P):
    """sitting on the ground, back upright, both shins crossed in front, hands resting on the knees"""
    h = (.10, FLOOR + .115); S = standing(P); S['root'] = hip(P, h, 0.); S['pitch'] = 0.; S['neck'], S['nod'] = 6., 0.; F = {}
    F['L'] = (np.array([-.135, -.255, FLOOR + .060]), (1., -.35, .30), 62., -78., 62.); F['R'] = (np.array([.125, -.165, FLOOR + .062]), (-1., -.35, .30), 62., 78., 62.); S['feet'] = F; S['hands'] = {}; put(P, S)
    for q in 'LR': s = side(q); k = P.joint(f'lowerleg01.{q}'); S['hands'][q] = (k + np.array([-s * .03, .080, .105]), (s * .8, .8, -.2), palm(P, q, (s * .10, -.9, -.35), (0, -.35, -1)), 1)
    S['fingers'] = {q: (24., 3.) for q in 'LR'}; return S
def shift(S, at):
    """the same posture somewhere else on the ground"""
    d = np.array([at[0], at[1], at[2] if len(at) > 2 else 0.]); A = dict(S); A['root'] = np.asarray(S['root'], float) + d; A['hands'] = {q: (h[0] + d, *h[1:]) for q, h in S['hands'].items()}; A['feet'] = {q: (h[0] + d, *h[1:]) for q, h in S['feet'].items()}; return A
def looking(S, a, nod=None):
    """the same posture, the head turned: + to its own left"""
    A = dict(S); A['look'] = a
    if nod is not None: A['nod'] = nod
    return A
def raised_hands(P):
    S = standing(P); S['hands'] = {q: (*h[:3], 1) for q, h in S['hands'].items()}; return S
