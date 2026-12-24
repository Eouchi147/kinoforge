"""When each piece lands: from the narrator's own words. Writes time-five.json and prints the voice line for the mix."""
import json, os
K = '../noor-voices/takes/asked-five-%02d__d.json'; old = json.load(open('time.json'))
GUESS = {4: 'The Prophet, peace be upon him, asked his friends: if you had a river at your door, and washed in it five times a day, would any dirt be left on you?', 5: 'They said: nothing. He said: that is what five prayers do.', 6: 'The Prophet kept asking for less, until only five were left.', 7: 'But God kept the reward of fifty. You pray five. You are paid for fifty.'}
def take(i):
    if os.path.exists(K % i): d = json.load(open(K % i)); return d['duration'], [(w[0], w[2].lower().strip('.,:?!')) for w in d['words']]
    print('guess', i); t, o = 0., []
    for w in GUESS[i].split(): o.append((t, w.lower().strip('.,:?!'))); t += .33 + (.35 if w[-1] in ',:.?' else 0)
    return t, o
def at(i, *names):  # the second the first of these words is said, after the word before the bar
    ws = tk[i][1]; k = 0
    for n in names:
        while ws[k][1] not in n.split('/'): k += 1
        t = ws[k][0]; k += 1
    return st[i] + t
tk = {i: take(i) for i in range(8)}; g = dict(old['on']); cuts = old['cuts'][:2]; st = {0: .13, 1: 4.32, 2: 9.26}; c = lambda x: (cuts.append(round(x, 2)), x)[1]
c(old['cuts'][2]); st[4] = c(st[2] + tk[2][0] + .75) - .02 + .3 if 0 else cuts[2] + .25; st[5] = st[4] + tk[4][0] + .45; st[3] = c(st[5] + tk[5][0] + .75) + .15; st[6] = st[3] + tk[3][0] + .75; st[7] = c(st[6] + tk[6][0] + .85) + .15; e = c(st[7] + tk[7][0] + .9)
sh = st[3] - (old['on']['fifty'] - 4.64)
for k in ('surprise', 'notalways', 'itwas', 'fifty'): g[k] += sh
g.update(river=at(4, 'river') - .1, door=at(4, 'door') - .15, shirt=at(4, 'washed') - .75, fivetimes=at(4, 'five/5'), dirt=at(4, 'dirt') - .1, nothing=at(5, 'nothing') - .05, does=at(5, 'five/5') - .05)
g['wash'] = g['fivetimes'] + .3; g['step'] = (g['nothing'] + .15 - g['wash']) / 4.55
g.update(asking=at(6, 'kept'), less=at(6, 'less'), only=at(6, 'five/5'), kept=at(7, 'reward'), reward50=at(7, 'fifty/50') - .05, youpray=at(7, 'you'), pray5=at(7, 'pray', 'five/5') - .05, end=e + .45)
S = json.load(open('../noor-films/scripts/asked-five.json'))['beats']; say = [x for x in old['say'] if x[0] < 11.5]
for x in old['say']:
    if x[0] > 16: say.append([round(x[0] + sh, 2), round(min(x[1] + sh, st[6] - .1), 2), x[2]])
def sub(i, b, starts):
    ends = starts[1:] + [st[i] + tk[i][0] + .5]
    for (e_, a), t0, t1 in zip(S[b], starts, ends): say.append([round(t0 - .05, 2), round(t1 - .08, 2), a])
sub(4, 3, [st[4], at(4, 'if'), at(4, 'washed') - .1, at(4, 'would')]); sub(5, 4, [st[5], at(5, 'he')]); sub(6, 6, [st[6], at(6, 'until')]); sub(7, 7, [st[7], at(7, 'you')])
say.append([round(e + .5, 2), round(e + 3.4, 2), 'ما السؤال الذي تودّ أن تسأله؟'])
json.dump(dict(end=round(e + 4.0, 2), cuts=cuts, on={k: round(v, 3) for k, v in g.items()}, say=sorted(say)), open('time-five.json', 'w'), ensure_ascii=False, indent=1)
print('end', e + 4, 'cuts', cuts); print(' '.join(f'asked-five-{i:02d}__d {round(st[i] * 1000)}' for i in sorted(st)))
