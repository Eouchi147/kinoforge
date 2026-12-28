"""The Story, new telling: python3 write.py scripts.txt [-w]. Turns the plain text of the stories into noor-films/scripts/story-<film>.json (layout tale).
# film | title | cover     > caption / caption / caption     S a new source     V beat after which the verse comes (counted like in the script: the beat before it has the number V, 0 = first)
Then the beats, one empty line between them, every line 'english || arabic'. Checks: two or three lines a beat, no dashes, pronouns without a name."""
import json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/../noor-films/scripts/'; W = '-w' in sys.argv; bad = 0; n = words = 0
for part in re.split(r'^# ', open(sys.argv[1]).read(), flags=re.M)[1:]:
    head, *rest = part.split('\n'); F, title, cover = [x.strip() for x in head.split('|')]; P = f'{D}story-{F}.json'; J = json.load(open(P)); cap = None; src = []; V = None; body = []
    for l in rest:
        if l.startswith('> '): cap = [x.strip() for x in l[2:].split(' / ')]
        elif l.startswith('S '): src.append(l[2:].strip())
        elif l.startswith('V '): V = int(l[2:])
        else: body.append(l)
    B = [[[x.strip() for x in l.split('||')] for l in b.strip().split('\n')] for b in re.split(r'\n\s*\n', '\n'.join(body).strip())]
    for i, b in enumerate(B):
        for l in b:
            if len(l) != 2 or not all(l): print('??', F, i, l); bad += 1; continue
            if re.search('[\u2013\u2014]|\\.\\.\\.', l[0] + l[1]): print('dash', F, i, l[0]); bad += 1
            if re.search('[a-z]', l[1]): print('latin in arabic', F, i, l[1]); bad += 1
            if re.search(r'Prophet Muhammad(?!, peace)', l[0]): print('blessing', F, i, l[0])
            if 'النبي' in l[1] and 'ﷺ' not in l[1] and 'النبيّ' not in l[1]: print('blessing ar', F, i, l[1])
        if '-p' in sys.argv and re.match(r'(And |But |Then |So )?(he|she|they|his|her|their)\b', b[0][0], re.I): print('pronoun first', F, i, b[0][0][:80])
    if V is not None and 'verses' in J: J['verses'][0]['after'] = V
    if ('verses' in J) != (V is not None): print('verse?', F, 'verses' in J, V); bad += 1
    k = sum(len(l[0].split()) for b in B for l in b); n += 1; words += k; print(F, len(B), 'beats', k, 'words', round(k / 3.04 + len(B) * .8 + 3), 's')
    if W:
        J.update(title=title, cover=cover, layout='tale', series='The Story', size=[1080, 1920], lang='en', beats=B, notes=[]); J['caption'] = cap or J.get('caption'); J['sources'] = J.get('sources', []) + [s for s in src if s not in J.get('sources', [])]; J.setdefault('tags', ['Islam', 'Quran', 'Stories']); J.pop('fields', None)
        json.dump(J, open(P, 'w'), ensure_ascii=False, indent=0)
print(n, 'films', words, 'words', 'bad', bad)
