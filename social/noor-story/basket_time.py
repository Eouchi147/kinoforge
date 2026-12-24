"""The basket on the river: times from the narrator's own words (a guess where a line is not recorded yet). Writes time-basket.json, prints the voice line. The second half of 28:7 (al-Hudhaify, 18.2 s to 33.1 s) is recited alone while the box drifts away."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../noor-montage'); from talk import Talk
v = 'fd' if os.path.exists(H + '/../noor-voices/takes/story-basket-f01__fd.json') else 'f'; HOLD = 15.2
k = Talk('story-basket', [[0, 1], [2, 3], [4], [5], [6], [7], [8], [9], [10], [11]], {4: HOLD}, v); at = k.at; end = k.t
on = dict(house=at(0, 'soldiers'), every=at(0, 'every'), cries=at(1, 'cries'), hear=at(1, 'hear'), hide=at(1, 'where'), heart=at(2, 'answer'), river=at(2, 'river'), what=at(3, 'in'), first=at(3, 'we'), second=at(3, 'and'), box=at(4, 'box'), go=at(4, 'lets'), takes=at(4, 'takes'), verse=k.quiet[4][0], palace=at(5, 'palace'),
    open=at(6, 'open'), sees=at(6, 'sees'), kill=at(6, 'do'), one=at(7, 'one'), another=at(7, 'another'), turns=at(7, 'turns'), sister=at(8, 'sister'), steps=at(8, 'steps'), mother=at(9, 'mother'), guards=at(9, 'guards'), kept=at(10, 'and', 'kept') if 'and' in [w[1] for w in k.tk[10][1]] else at(10, 'kept'), moses=at(11, 'moses'), water=at(11, 'water'))
say = []
for i, B in enumerate(k.B):
    W = k.tk[i][1]; n = 0; q = []
    for en, _ in B: q.append(k.st[i] + W[min(n, len(W) - 1)][0]); n += len(en.split())
    for (en, ar), a, b in zip(B, q, q[1:] + [k.st[i] + k.tk[i][0] + .45]): say.append([round(a - .06, 2), round(b - .12, 2), en, ar])
json.dump(dict(end=round(end + 5.2, 2), cuts=k.cuts[:-1], on={a: round(b, 2) for a, b in on.items()}, quiet=list(k.quiet.values()), black=round(end + .3, 2), title=round(end + 1.1, 2), say=say), open(H + '/time-basket.json', 'w'), ensure_ascii=False, indent=1)
print('end', round(end + 5.2, 2), k.cuts, k.quiet); print(' '.join(f'story-basket-f{i:02d}__{v} {round(x * 1000)}' for i, x in k.st.items()))
