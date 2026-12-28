"""The ant who warned her friends: when each line and word lands (narrator D). After the ant's call a real reciter reads her words (Qur'an 27:18, Aaqib Azeez) and everything else is silent. Writes time.json (the film) and time.js (the words), prints the voice line."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(H + '/../../noor-films/scripts/lantern-ant.json'))['beats']; B[2][2:] = [['Big feet.', 'أقدام كبيرة،'], ['Big horses.', 'وخيول كبيرة.']]; t = .35; st, W, say = [], [], []
CUT = (8.07, 27.94)  # the seconds of the recitation that are heard: from "an ant said" to the end (aaqib-027018.flac; he does not breathe between "said" and "O ants")
PARTS = [(8.07, 'قَالَتْ نَمْلَةٌ يَـٰٓأَيُّهَا ٱلنَّمْلُ ٱدْخُلُوا۟ مَسَـٰكِنَكُمْ', 'an ant said, “O ants,<br>enter your dwellings,'), (16.85, 'لَا يَحْطِمَنَّكُمْ سُلَيْمَـٰنُ وَجُنُودُهُۥ', 'that you not be crushed<br>by Solomon and his soldiers'), (22.85, 'وَهُمْ لَا يَشْعُرُونَ', 'while they<br>perceive not.”')]  # text: Tanzil, meaning: Saheeh International
PAUSE = {5: .55, 8: 2.2}  # a longer breath after these lines
for i, b in enumerate(B):
    d = json.load(open(f'{H}/../../noor-voices/takes/lantern-ant-{i + 10}__d.json')); st.append(round(t, 3)); w = [round(t + x[0], 2) for x in d['words']]; W.append(w); n = 0; q = []
    for en, _ in b: q.append(w[n]); n += len(en.split())
    assert n == len(w), (i, n, len(w))
    k = 0
    for (en, ar), a, e in zip(b, q, q[1:] + [t + d['duration'] + .3]): m = len(en.split()); say.append([round(a - .05, 2), round(e - .1, 2), en, ar.replace('إنه سليمان.', 'إنه سليمان عليه السلام.'), w[k:k + m]]); k += m
    t += d['duration'] + PAUSE.get(i, .5)
    if i == 4: intro = round(t + .1, 2); verse = round(intro + 2.7, 2); vend = round(verse + CUT[1] - CUT[0], 2); t = vend + .9
P = [round(verse + a - CUT[0], 2) for a, *_ in PARTS]; parts = [[a, b, ar, en] for a, b, (_, ar, en) in zip(P, P[1:] + [vend + .1], PARTS)]
out = dict(parts=parts, st=st, w=W, say=say, intro=intro, verse=verse, vend=vend, talk=round(t - .5, 2), end=round(t + 3.2, 2)); json.dump(out, open(H + '/time.json', 'w'), ensure_ascii=False); open(H + '/time.js', 'w').write('const TT=' + json.dumps(out, ensure_ascii=False))
print('end', out['end'], 'intro', intro, 'verse', verse, vend, st); print(' '.join(f'lantern-ant-{i + 10}__d {round(x * 1000)}' for i, x in enumerate(st)))
