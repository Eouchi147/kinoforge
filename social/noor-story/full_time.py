"""Times of the whole film, from the narrator's own words. Writes time-full.json, prints the voice line for the mix."""
import json, os
K = '../noor-voices/takes/story-elephant-%02d__fd.json'; J = json.load(open('../noor-voices/jobs/22-three-full.json'))['texts']; one = json.load(open('time.json')); W = lambda s: s.lower().strip('.,:?!')
def take(i):
    if os.path.exists(K % i): d = json.load(open(K % i)); return d['duration'], [(w[0], W(w[2])) for w in d['words']]
    print('guess', i); t, o = 0., []
    for w in J[f'story-elephant-{i:02d}']['text'].split(): o.append((t, W(w))); t += .33 + (.35 if w[-1] in ',:.?' else 0)
    return t, o
tk = {i: take(i) for i in range(11)}; st = {0: .15, 1: 7.3}
# phrases on screen: (reading, words, arabic)
P = {3: [('The old books say', 'تروي كتب السيرة'), ('their leader went to the general.', 'أن سيّدهم ذهب إلى القائد'), ('The general thought:', 'فظنّ القائد'), ('now he will beg for the temple.', 'أنه سيتوسّل من أجل البيت'), ('He said:', 'قال'), ('your soldiers took my camels.', 'جنودك أخذوا إبلي'), ('I would like them back.', 'فردّها عليّ')],
 4: [('The general laughed.', 'تعجّب القائد'), ('I came to destroy', 'جئت لأهدم'), ('your holy house,', 'بيتكم'), ('and you talk to me about camels?', 'وتكلّمني في الإبل؟')],
 5: [('And he said:', 'فقال'), ('I am the owner of the camels.', 'أنا ربّ الإبل'), ('The house has an owner too.', 'وإن للبيت ربًّا'), ('And He will protect it.', 'سيمنعه')],
 6: [('Morning came.', 'جاء الصباح'), ('The people went up into the hills.', 'وصعد الناس إلى الجبال'), ('The soldiers pointed the elephant', 'ووجّه الجنود الفيل'), ('at the city.', 'نحو مكة'), ('It knelt down.', 'فبرك')],
 7: [('They turned it to the south.', 'وجّهوه إلى الجنوب'), ('It got up and walked.', 'فقام يهرول'), ('They turned it back to the city.', 'ثم وجّهوه إلى مكة'), ('It knelt down again.', 'فبرك مرة أخرى')],
 2: [('Then the sky went dark.', 'ثم أظلمت السماء'), ('Not clouds.', 'لم تكن غيومًا'), ('Birds.', 'بل طيورًا')],
 8: [('Wave after wave,', 'أسرابًا متتابعة'), ('each carrying small stones.', 'ترمي بحجارة من سجّيل')],
 9: [('The biggest animal,', 'أضخم حيوان'), ('and the smallest birds.', 'وأصغر طيور'), ('And it was not the big one', 'ولم يكن الأضخم'), ('who won.', 'هو الذي انتصر')],
 10: [('People called it', 'وسمّى الناس ذلك العام'), ('the year of the elephant.', 'عام الفيل'), ('And in that same year,', 'وفي ذلك العام'), ('in that same city,', 'في تلك المدينة'), ('a baby was born,', 'وُلد طفل'), ('whose father had already died.', 'كان أبوه قد مات'), ('The house had been kept safe', 'لقد حُفظ البيت'), ('for him.', 'من أجله')]}
GAP = {3: 1.6, 4: .7, 5: 1.0, 6: 1.6, 7: 1.0, 2: 1.0, 8: .5, 9: 1.7, 10: 1.7}; t = st[1] + tk[1][0]; say = [x for x in one['say'] if x[0] < 13]; at = {}
for i in (3, 4, 5, 6, 7, 2, 8, 9, 10):
    st[i] = t + GAP[i]; t = st[i] + tk[i][0]; ws = tk[i][1]; k = 0; s = []
    for en, ar in P[i]: at[i, en] = st[i] + ws[min(k, len(ws) - 1)][0]; s.append((at[i, en], en, ar)); k += len(en.split())
    for j, (a, en, ar) in enumerate(s): b = s[j + 1][0] if j + 1 < len(s) else t + .45; say.append([round(a - .06, 2), round(b - .12, 2), en, ar])
word = lambda i, w: st[i] + next(x[0] for x in tk[i][1] if x[1] == w)
on = dict(morning=st[6] - .8, pointed=at[6, 'The soldiers pointed the elephant'] + .2, kneel=at[6, 'It knelt down.'] - .1, south=at[7, 'They turned it to the south.'] + .1, gets=at[7, 'It got up and walked.'] - .1, back=at[7, 'They turned it back to the city.'] + .1, kneel2=at[7, 'It knelt down again.'] - .1, dark=st[2] + .1, birds=at[2, 'Birds.'] - .1, same=at[10, 'And in that same year,'])
cuts = [st[3] - .8, st[4] - .35, at[5, 'The house has an owner too.'] - .3, st[6] - .8, st[9] - .9, st[10] - .9]; end = t + 5.6
one['end'] = 99; one['stop'] = 99
json.dump(dict(end=round(end, 2), cuts=[round(c, 2) for c in cuts], mix=[1.5, 1.0, 1.4, 1.5, 1.6, 1.6], on={k: round(v, 2) for k, v in on.items()}, black=round(t + .9, 2), title=round(t + 1.7, 2), one=one, notes=[[5.2, 6.9, 'Elephant photographed in 1887'], [round(cuts[0] + 1.2, 2), round(cuts[0] + 4.4, 2), 'Camels photographed in 1887']], say=say), open('time-full.json', 'w'), ensure_ascii=False, indent=1)
print('end', round(end, 1), [round(c, 1) for c in cuts], on); print(' '.join(f'story-elephant-{i:02d}__fd {round(st[i] * 1000)}' for i in st))
