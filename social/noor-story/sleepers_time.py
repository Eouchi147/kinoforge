"""The boys who slept: times from the narrator's own words (a guess where a line is not recorded yet). Writes time-sleepers.json, prints the voice line. 18:10 (al-Hudhaify, whole, 15.8 s) is recited alone at night in the cave."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../noor-montage'); from talk import Talk
v = 'fd' if os.path.exists(H + '/../noor-voices/takes/story-sleepers-f01__fd.json') else 'f'; HOLD = 15.9
k = Talk('story-sleepers', [[i] for i in range(11)], {4: HOLD}, v); at = k.at; end = k.t
on = dict(coin=at(0, 'coin') - .35, baker=at(0, 'baker'), boy=at(0, 'then'), where=at(0, 'where'), old=at(0, 'three/300'), idols=at(2, 'idols'), stand=at(2, 'stand'), homes=at(3, 'homes'), hide=at(3, 'and'), lord=at(4, 'our'), close=at(4, 'close'), verse=k.quiet[4][0],
    sleep=at(5, 'sleep'), up=at(5, 'comes'), leans=at(5, 'leans'), down=at(5, 'goes'), turn=at(5, 'turn'), dog=at(5, 'dog'), kings=at(6, 'kings'), learns=at(6, 'learns'), wake=at(7, 'wake'), how=at(7, 'how'), hungry=at(7, 'hungry'), walks=at(8, 'walks'), night=at(9, 'night'), ends=at(9, 'ends'), many=at(10, 'how'), knows=at(10, 'knows'), stood=at(10, 'stood'))
say = []
for i, B in enumerate(k.B):
    W = k.tk[i][1]; n = 0; q = []
    for en, _ in B: q.append(k.st[i] + W[min(n, len(W) - 1)][0]); n += len(en.split())
    for (en, ar), a, b in zip(B, q, q[1:] + [k.st[i] + k.tk[i][0] + .45]): say.append([round(a - .06, 2), round(b - .12, 2), en, ar])
c = k.cuts[:-1]; cuts = sorted(c + [round(on['where'] - .25, 2), round(on['hide'] - .2, 2)])  # two lines show two pictures
json.dump(dict(end=round(end + 5.2, 2), cuts=cuts, on={a: round(b, 2) for a, b in on.items()}, quiet=list(k.quiet.values()), black=round(end + .3, 2), title=round(end + 1.1, 2), say=say), open(H + '/time-sleepers.json', 'w'), ensure_ascii=False, indent=1)
print('end', round(end + 5.2, 2), cuts, k.quiet); print(' '.join(f'story-sleepers-f{i:02d}__{v} {round(x * 1000)}' for i, x in k.st.items()))
