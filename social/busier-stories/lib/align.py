"""Busier Stories: use a finished narration (any voice engine) instead of Kokoro.
stories/<id>/narration.mp3 + script.json -> voice.wav (48 kHz) + timeline.json, the same files voice.py writes, so
mix.py, finish.py and every story video work unchanged. Word times come from the audio itself: Parakeet TDT 0.6B
(sherpa-onnx) hears the take, its words are lined up with the script, and words it wrote differently (numbers, names)
are placed between their neighbours. Also prints what it heard and every difference (the ear proxy).
Usage: python3 align.py <story dir> --model DIR [--audio FILE] [--min-match 0.7]
Exit code 2 when fewer words line up than --min-match: the take is not what the script says.
"""
import json, os, re, subprocess, sys, difflib
import numpy as np, sherpa_onnx

d = sys.argv[1]; M = sys.argv[sys.argv.index('--model') + 1]
src = sys.argv[sys.argv.index('--audio') + 1] if '--audio' in sys.argv else os.path.join(d, 'narration.mp3')
MIN = float(sys.argv[sys.argv.index('--min-match') + 1]) if '--min-match' in sys.argv else 0.7   # digits for numbers count as misses
S = json.load(open(os.path.join(d, 'script.json')))
LEAD, TAIL_PAUSE, TAIL = 0.25, 0.34, 2.8   # as voice.py: quiet before the first word, pause after the last, hold for the lockup
SR = 16000
LATE = 0.06   # the recogniser marks a word about this much before its sound starts (measured against the onsets after pauses)


def tokens(text):   # same as voice.py: (shown, spoken) words, punctuation kept on the shown word
    out = []
    for m in re.finditer(r'\{([^|}]+)\|([^}]+)\}([^\s]*)|(//)|(\S+)', text):
        if m.group(1): out.append((m.group(1) + (m.group(3) or ''), m.group(2) + (m.group(3) or '')))
        elif m.group(4): continue
        else: out.append((m.group(5), m.group(5)))
    return out


def pcm(path, rate, extra=()):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', path, *extra, '-ac', '1', '-ar', str(rate), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


# 1. the take: trim the quiet at both ends, then the same lead as a Kokoro take
a = pcm(src, SR)
env = np.convolve(np.abs(a), np.ones(320) / 320, 'same'); loud = np.where(env > 0.012)[0]
if not len(loud): raise SystemExit('the narration is silent')
i0, i1 = max(0, loud[0] - 320), min(len(a), loud[-1] + 640)
cut0, speech = i0 / SR, (i1 - i0) / SR
duration = round(LEAD + speech + TAIL_PAUSE + TAIL, 3)
chain = (f'atrim=start={cut0:.3f}:duration={speech:.3f},asetpts=PTS-STARTPTS,aresample=48000,highpass=f=75,'
         f'loudnorm=I=-18:TP=-1.5:LRA=11,aresample=48000,adelay={int(LEAD * 1000)}:all=1,apad=whole_dur={duration}')
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', src, '-af', chain, '-ac', '1', '-ar', '48000',
                os.path.join(d, 'voice.wav')], check=True)

# 2. what the recogniser hears, with a time for every word (cut at quiet points so each piece is short)
a = pcm(os.path.join(d, 'voice.wav'), SR); n = len(a)
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{M}/encoder.int8.onnx', decoder=f'{M}/decoder.int8.onnx',
      joiner=f'{M}/joiner.int8.onnx', tokens=f'{M}/tokens.txt', model_type='nemo_transducer', num_threads=4)
heard, pos, firsts = [], 0, set()
while pos < n:
    firsts.add(len(heard))
    end = min(n, pos + 10 * SR)
    if end < n:
        w = np.abs(a[end - 3 * SR:end]); e = np.convolve(w, np.ones(1600) / 1600, 'same'); end = end - 3 * SR + int(np.argmin(e))
    st = rec.create_stream(); st.accept_waveform(SR, a[pos:end]); rec.decode_stream(st); r = st.result
    cur, t0 = '', None
    for tok, ts in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or tok.startswith('▁') or cur == '':
            if cur: heard.append((cur, t0))
            cur, t0 = tok.strip(' ▁'), ts + pos / SR + LATE
        else: cur += tok
    if cur: heard.append((cur, t0))
    pos = end
speech_end = LEAD + speech
# the sound itself: which 10 ms frames carry voice, and where each phrase starts after a pause
fr = 0.01; hop = int(SR * fr); envf = np.array([np.abs(a[i:i + hop]).mean() for i in range(0, n - hop, hop)])
voiced = np.convolve((envf > 0.012).astype(float), np.ones(5) / 5, 'same') > 0.3
sound = np.cumsum(voiced) * fr                            # seconds of sound up to each frame
to_sound = lambda t: float(sound[min(len(sound) - 1, max(0, int(t / fr)))])
from_sound = lambda v: min(len(sound) - 1, int(np.searchsorted(sound, v))) * fr
onsets, quiet = [], 0
for i, v in enumerate(voiced):
    if v:
        if quiet >= 20 or i == quiet: onsets.append(((i - quiet) * fr, i * fr))   # (pause start, sound start) after 0.2 s of quiet, or the very first sound
        quiet = 0
    else: quiet += 1
def out_of_pause(t, first):   # the recogniser stamps the first word of a piece too early: move a time that falls in a pause to the next sound
    i = min(len(voiced) - 1, max(0, int(t / fr)))
    if voiced[i]: return t
    j = i + int(np.argmax(voiced[i:])) if voiced[i:].any() else i
    # ... but a last word with a quiet ending ("back.") is stamped just after its sound stops: it stays with its own phrase
    before = np.nonzero(voiced[:i])[0]
    if not first and len(before) and (i - before[-1]) * fr <= 0.2 and (j - i) * fr >= 0.3: return max(0.0, (before[-1] + 1) * fr - 0.15)
    return j * fr
heard = [(w, out_of_pause(t, k in firsts)) for k, (w, t) in enumerate(heard)]

# 3. line the script up with what was heard
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
shown, said, owner = [], [], []            # said: every spoken word; owner: which shown word it belongs to
for bi, b in enumerate(S['beats']):
    for sh, sp in tokens(b['say']):
        k = len(shown); shown.append({'w': sh, 'beat': bi})
        parts = [x for x in map(norm, sp.split()) if x] or [norm(sh) or 'x']
        said += parts; owner += [k] * len(parts)
got = [norm(w) for w, _ in heard]
sm = difflib.SequenceMatcher(a=said, b=got, autojunk=False)
when = [None] * len(said); diffs = []
for tag, a1, a2, b1, b2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(a2 - a1): when[a1 + k] = heard[b1 + k][1]
    else:
        if a2 > a1 and b2 > b1: when[a1] = heard[b1][1]   # a respelled stretch starts where the recogniser's version starts
        diffs.append((' '.join(said[a1:a2]), ' '.join(got[b1:b2])))
# fill the gaps between known times, each word weighted by its length
known = [i for i, t in enumerate(when) if t is not None]
if not known: raise SystemExit('nothing in the take matches the script')
wt = [len(x) + 2 for x in said]
# ... measured in sounding time only, so a word is never placed inside a pause
for i in range(known[0]): when[i] = max(LEAD, when[known[0]] - sum(wt[i:known[0]]) * 0.045)
for ka, kb in zip(known, known[1:] + [None]):
    if kb is None:
        hi = min(speech_end, when[ka] + sum(wt[ka:]) * 0.06); idx = range(ka + 1, len(said))
    else:
        hi = when[kb]; idx = range(ka + 1, kb)
    tot = sum(wt[ka:(kb if kb is not None else len(said))]); acc = wt[ka]
    va, vb = to_sound(when[ka]), to_sound(hi)
    for i in idx:
        when[i] = from_sound(va + (vb - va) * acc / tot); acc += wt[i]
when[0] = max(LEAD, when[0])   # the recogniser can place the very first word before the sound starts
for i in range(1, len(when)): when[i] = max(when[i], when[i - 1] + 0.02)   # never out of order

# 4. the timeline, in voice.py's shape
words = []
for k, sw in enumerate(shown):
    first = owner.index(k); words.append({'w': sw['w'], 'start': round(when[first], 3), 'end': 0.0, 'beat': sw['beat']})
for q, o in onsets:   # a phrase starts exactly where its sound starts
    k = next((i for i, w in enumerate(words) if w['start'] > o - 0.08), None)
    if k is not None and words[k]['start'] - o < 0.45 and (k == 0 or words[k - 1]['start'] < o - 0.08):
        words[k]['start'] = round(max(o, words[k - 1]['start'] + 0.02 if k else o), 3)
    else:               # no word there: one stamped in the pause (or on the tail of the last word) belongs to this phrase
        late = [i for i, w in enumerate(words) if q - 0.05 <= w['start'] < o - 0.08]
        if late and (late[-1] + 1 == len(words) or words[late[-1] + 1]['start'] > o): words[late[-1]]['start'] = round(o, 3)
for i, w in enumerate(words):
    nxt = words[i + 1]['start'] if i + 1 < len(words) else speech_end
    w['end'] = round(min(max(w['start'] + .12, nxt - .02), w['start'] + 1.2), 3)
beats = []
for bi, b in enumerate(S['beats']):
    w0 = next(i for i, w in enumerate(words) if w['beat'] == bi)
    beats.append({'i': bi, 'start': LEAD if bi == 0 else words[w0]['start'], 'word0': w0, 'v': b.get('v', {})})
for bi, b in enumerate(beats):
    b['end'] = round(beats[bi + 1]['start'] if bi + 1 < len(beats) else speech_end + TAIL_PAUSE, 3)
json.dump({'duration': duration, 'words': words, 'beats': beats, 'hook': S.get('hook', ''), 'series': S.get('series', ''),
           'title': S.get('title', ''), 'end': S.get('end', {})}, open(os.path.join(d, 'timeline.json'), 'w'), indent=1)

# 5. the report
for bi, b in enumerate(beats):
    e = b['end']; print(f"[{bi}] {b['start']:.2f} " + ' '.join(w for w, t in heard if b['start'] - .05 <= t < e - .05))
for s_, g_ in diffs: print(f'   script: {s_!r} -> heard: {g_!r}')
ratio = sum(1 for t in sm.get_opcodes() if t[0] == 'equal' for _ in range(t[2] - t[1])) / len(said)
print(f'{d}: {len(words)} words, {len(beats)} beats, {duration} s; {ratio:.0%} of the spoken words heard as written')
if ratio < MIN: print(f'::error::only {ratio:.0%} of the words line up (need {MIN:.0%}): wrong or broken take'); sys.exit(2)
