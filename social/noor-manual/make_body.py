#!/usr/bin/env python3
"""make_body.py <folder mpfb2 of the package anny (PyPI, its data is CC0, from MakeHuman)> <out.npz>
Turns the free MakeHuman body into the small file the manual draws from: a plain young person, a shirt, trousers, a skeleton."""
import gzip, json, sys
from pathlib import Path
import numpy as np
D, out = Path(sys.argv[1]), sys.argv[2]
V, G, g = [], {}, None
for l in open(D / '3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g = l.split()[1]
    elif l.startswith('f '): G.setdefault(g, []).append([int(x.split('/')[0]) - 1 for x in l.split()[1:]])
V = np.array(V)
def target(n, k):
    for l in gzip.open(D / 'targets' / f'{n}.target.gz', 'rt'):
        if l.strip() and not l.startswith('#'): i, *d = l.split(); V[int(i)] += k * np.array([float(x) for x in d])
for r in ('african', 'asian', 'caucasian'): target(f'macrodetails/{r}-male-young', 1 / 3)
target('macrodetails/universal-male-young-averagemuscle-averageweight', 1)
target('macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions', .5)
def P(v): return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1) * .1  # metres, z up, facing -y
rig = json.load(open(D / 'rigs/standard/rig.default.json')); wt = json.load(open(D / 'rigs/standard/weights.default.json'))['weights']
def at(e):
    if e['strategy'] == 'CUBE': return V[np.unique(np.concatenate(G[e['cube_name']]))].mean(0)
    if e['strategy'] == 'VERTEX': return V[e['vertex_index']]
    return V[e['vertex_indices']].mean(0)
names = []
def walk(n):
    names.append(n); [walk(k) for k in sorted(rig) if rig[k]['parent'] == n]
walk('root'); ix = {n: i for i, n in enumerate(names)}
W = np.zeros((len(V), len(names)), np.float32)
for n, l in wt.items():
    for i, w in l: W[i, ix[n]] += w
W /= np.maximum(W.sum(1, keepdims=True), 1e-6)
print({k: len(v) for k, v in G.items() if not k.startswith('joint')}, 'height', np.ptp(P(V)[:13380, 2]).round(3), 'weightless', (W.sum(1) < .5).sum())
K = np.argsort(-W, 1)[:, :6]; kw = np.take_along_axis(W, K, 1); kw /= np.maximum(kw.sum(1, keepdims=True), 1e-6)
np.savez_compressed(out, V=P(V).astype(np.float32), K=K.astype(np.uint8), W=kw.astype(np.float32), names=names, parent=[ix.get(rig[n]['parent'], -1) for n in names],
    head=np.array([P(at(rig[n]['head'])) for n in names]), tail=np.array([P(at(rig[n]['tail'])) for n in names]),
    **{'f_' + k.replace('helper-', ''): np.array(G[k], np.int32) for k in ('body', 'helper-tights', 'helper-skirt', 'helper-hair')})
