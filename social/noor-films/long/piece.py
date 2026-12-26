"""piece.py : one minute of each long film, tall, for the networks that do not take the long films. Whole shots of the film, in the film's own times, so nothing is told twice in two ways.
Writes <film>-piece.film.json (filmed with w 1080, h 1920, job "film") and says where its voice lies in the track of the film."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); FPS = 24
P = {  # windows of the film (from the first picture of a shot), and the small line at the top that says where and when we are
    'film-cave': dict(win=[(106.42, 152.75)], label=('Makkah, before Islam', 'مكة قبل الإسلام'),
        first=('If you are born a girl,', 'إن وُلدت بنتًا،', .43)),  # it opens on the line itself: the "And" before it is cut out of the voice (seconds)
    'film-road': dict(win=[(3.4, 35.1), (974.29, 991.3)], label=('Makkah, the first years of Islam', 'مكة، أول الإسلام')),
    'film-badr': dict(win=[(552.65, 591.2)], label=('After the battle of Badr', 'بعد غزوة بدر'),
        first=('There are seventy prisoners.', 'هناك سبعون أسيرًا.', .56), leave=[93], end=('camp', 'b_plain', 5)),  # tall, the last board of the film would stand behind the words
    'film-decree': dict(win=[(468.9, 523.2)], label=('A true story', 'قصة حقيقية'), leave=[76, 77], swap={78: ('stars', 'hira', 4)}, end=('sky', 'above', 2))}  # the verse stands on the sky, not on the lamp and the paper
def make(f):
    F = json.load(open(f'{H}/{f}.film.json')); S, W, at = [], [], 0.
    for a, b in P[f]['win']:
        d = at - a
        for i, s in enumerate(F['shots']):
            t0, t1 = s['first'] / FPS, (s['first'] + s['frames']) / FPS
            if t1 > a + 1.1 and t0 < b - .6 and i not in P[f].get('leave', []): S.append({**s, **dict(zip(('set', 'scene', 'shot'), P[f].get('swap', {}).get(i, ()))), 'at': round(s['at'] + d, 3), 'first': round((t0 + d) * FPS)})
        for x, y in zip(S, S[1:]):  # a shot that was left out: the one before it goes on until the next one has come in
            if x['first'] + x['frames'] < y['first'] + FPS: x['frames'] = y['first'] + FPS - x['first']
        W += [{**w, 'at': round(w['at'] + d, 3)} for w in F['words'] if a <= w['at'] < b and w['kind'] != 'chapter']; at += b - a
    N = round((at + 5.4) * FPS); e = P[f].get('end')
    if e: S[-1]['frames'] = round((at + 1) * FPS) - S[-1]['first']; S.append(dict(line='', set=e[0], scene=e[1], shot=e[2], at=round(at, 3), first=round(at * FPS), frames=0))
    S[-1]['frames'] = N - S[-1]['first']
    if 'first' in P[f]: W[0]['text'], W[0]['sub'] = P[f]['first'][:2]
    W.insert(0, dict(kind='label', text=P[f]['label'][0], sub=P[f]['label'][1], at=.25, secs=4.2))
    json.dump(dict(film=f + '-piece', of=f, tall=True, fps=FPS, frames=N, fade=24, open=.04, shots=S, words=W, windows=P[f]['win']), open(f'{H}/{f}-piece.film.json', 'w'), indent=0, ensure_ascii=False); print(f, round(N / FPS, 1), 's', [(s['scene'], s['shot'], s['first'], s['frames']) for s in S])
if __name__ == '__main__':
    for f in sys.argv[1:] or P: make(f)
