"""What the first writers wrote on, with the real words on it: skins, flat white stones, the ribs of palm leaves (pictures from leaves.py). Parts for town.put(); a name is a picture in films/leaves/. bare=True gives the same thing before anybody wrote on it."""
import math, os
import numpy as np
import town as T, wear
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leaves'); ASP = {'skin1': 1.422, 'skin2': 1.472, 'skin3': 1.472, 'last': 1.472, 'stone1': 1.713, 'stone2': 1.803, 'stone3': 1.803, 'rib1': 10.165, 'rib2': 10.165, 'rib3': 10.165, 'leaf_r': .74, 'leaf_l': .74, 'pen': 1.6}
def mat(K, name, rough=.7):
    if 'w_' + name not in T._t:
        def f(n, l, p): i = n.new('ShaderNodeTexImage'); i.image = K.D.images.load(os.path.join(L, name + '.jpg'), check_existing=True); i.interpolation = 'Cubic'; l.new(i.outputs[0], p.inputs['Base Color'])
        T._t['w_' + name] = K.mat('w_' + name, '#ffffff', {'s': .55}.get(name[0], rough) if name[:5] == 'stone' else rough, bump=(190, .35, .0010), tex=f)
    return 'w_' + name
def skin(K, name, at, w, deg=0., seed=0, curl=.02, bare=None):
    """a piece of leather: its edge cut by hand, its corners lifted"""
    U, V = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(-1, 1, 54)); h = w / ASP[name]; nz = T.nz; EX = 1 + .030 * nz(V * 1.9 + seed * 3.1, U * 0 + 1.5, seed) + .014 * nz(V * 6 + seed, U * 0 + 4, seed); EY = 1 + .045 * nz(U * 2.1 + seed * 2.3, V * 0 + 7, seed + 2) + .018 * nz(U * 7 + seed, V * 0 + 2, seed); c = np.clip(np.abs(U) - .55, 0, 1) * np.clip(np.abs(V) + .15, 0, 1); Z = .003 + curl * 2.6 * c ** 1.5 * (1 + .6 * np.sin(U * 2 + V * 3 + seed)) + w * .012 * (1 + nz(U * 1.8 + seed, V * 1.8, seed))
    return T.moved([wear.grid(np.stack([U * w / 2 * EX, V * h / 2 * EY, Z], -1), bare or mat(K, name), False, (1, 1))], at, deg)
def stone(K, name, at, w, deg=0., seed=0, th=.026, bare=None):
    """a flat stone, worn round"""
    U, V = np.meshgrid(np.linspace(-1, 1, 72), np.linspace(-1, 1, 56)); h = w / ASP[name] * 1.02; k = .78; X = U * np.sqrt(1 - k * V ** 2 / 2); Y = V * np.sqrt(1 - k * U ** 2 / 2); q = np.maximum(np.abs(U), np.abs(V)); nz = T.nz; Z = th * (1 - np.clip((q - .74) / .26, 0, 1) ** 2.4) + .0026 * nz(U * 2.3 + seed, V * 2., seed) * (q < 1); r = 1 + .035 * nz(X * 1.7 + seed, Y * 1.7, seed + 3)
    return T.moved([wear.grid(np.stack([X * w / 2 * r, Y * h / 2 * r, Z], -1), bare or mat(K, name), False, (1, 1))], at, deg)
def rib(K, name, at, L_=.56, deg=0., seed=0, bend=.02, bare=None):
    """the broad foot of a palm leaf, dried and scraped"""
    s = np.linspace(-1, 1, 110); q = np.linspace(-1, 1, 18); S, Q = np.meshgrid(s, q); w = L_ / ASP['rib1'] / 2 * (1.10 - .22 * (S + 1) / 2 + .05 * np.sin(S * 5 + seed)); Z = .004 + .011 * (1 - np.abs(Q) ** 2.6) + bend * (1 - S ** 2) + .0012 * T.nz(S * 7, Q * 2, seed); P = np.stack([S * L_ / 2, Q * w + .006 * np.sin(S * 2.2 + seed), Z], -1); B = P.copy(); B[..., 2] = Z - .011 * (1 - np.abs(Q) ** 4) - .001; ends = [wear.grid(np.stack([P[:, i], B[:, i]]), 'reed', False, (1, 1)) for i in (0, -1)]
    return T.moved([wear.grid(P, bare or mat(K, name), False, (1, 1)), wear.grid(B[::-1], 'reed', False, (6, 1)), *ends], at, deg)
