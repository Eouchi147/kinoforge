"""Busier Stories: narration with Kokoro-82M (Apache-2.0), the engine Residual Continuum's narrator uses.
script.json -> voice.wav (48 kHz) + timeline.json (every word with start and end, every beat with its start).

Script: {"voice": "af_heart" or "bm_george:0.55+bm_lewis:0.3", "lang": "en-us", "speed": 0.98,
         "beats": [{"say": "In {2008|two thousand eight}, ...", "v": {...visual...}}, ...]}
  {shown|spoken}  show one thing on screen, say another.   //  a longer pause.
Word times: each phrase (split at , . ? ! : ;) is voiced alone, so phrase edges are exact; words inside a phrase are
spread by spoken length. Usage: python3 voice.py <story dir> [--models DIR]
"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

d = sys.argv[1]
models = sys.argv[sys.argv.index('--models') + 1] if '--models' in sys.argv else os.environ.get('KOKORO_DIR', 'models')
S = json.load(open(os.path.join(d, 'script.json')))
K = Kokoro(os.path.join(models, 'kokoro-v1.0.onnx'), os.path.join(models, 'voices-v1.0.bin'))

def style(spec):
    if ':' not in spec and '+' not in spec: return spec
    acc = None
    for part in spec.split('+'):
        n, w = part.split(':'); v = K.get_voice_style(n) * float(w)
        acc = v if acc is None else acc + v
    return acc

VOICE = style(S['voice']); LANG = S.get('lang', 'en-us'); SPEED = S.get('speed', 0.98)
SR_IN = 24000
PAUSE = {',': .16, ';': .22, ':': .22, '.': .34, '?': .38, '!': .34, '//': .7}

def tokens(text):
    """-> list of (shown, spoken) words, with punctuation kept on the shown word."""
    out = []
    for m in re.finditer(r'\{([^|}]+)\|([^}]+)\}([^\s]*)|(//)|(\S+)', text):
        if m.group(1): out.append((m.group(1) + (m.group(3) or ''), m.group(2) + (m.group(3) or '')))
        elif m.group(4): out.append(('//', '//'))
        else: out.append((m.group(5), m.group(5)))
    return out

def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a[:0]
    return a[max(0, idx[0] - 240): idx[-1] + 480]

audio = [np.zeros(int(.25 * SR_IN), np.float32)]; t = .25
words, beats = [], []
for bi, b in enumerate(S['beats']):
    beats.append({'i': bi, 'start': round(t, 3), 'word0': len(words), 'v': b.get('v', {})})
    toks = tokens(b['say'])
    phrase = []
    def flush(end_punct):
        global t
        if not phrase: return
        text = ' '.join(sp for _, sp in phrase)
        a, sr = K.create(text, voice=VOICE, speed=SPEED, lang=LANG)
        a = trim(a.astype(np.float32)); dur = len(a) / SR_IN
        weights = [len(re.sub(r'[^A-Za-z0-9]', '', sp)) + 2 for _, sp in phrase]
        tot = sum(weights); acc = 0
        for (sh, sp), w in zip(phrase, weights):
            s0 = t + dur * acc / tot; acc += w; s1 = t + dur * acc / tot
            words.append({'w': sh, 'start': round(s0, 3), 'end': round(s1, 3), 'beat': bi})
        audio.append(a); t += dur
        p = PAUSE.get(end_punct, .12)
        audio.append(np.zeros(int(p * SR_IN), np.float32)); t += p
        phrase.clear()
    for sh, sp in toks:
        if sh == '//':
            flush('//'); continue
        phrase.append((sh, sp))
        if re.search(r'[,.;:?!]["”\']?$', sp):
            flush(re.sub(r'["”\']', '', sp)[-1])
    flush('.')
    beats[-1]['end'] = round(t, 3)
audio.append(np.zeros(int(1.2 * SR_IN), np.float32)); t += 1.2
raw = os.path.join(d, 'voice_raw.wav'); sf.write(raw, np.concatenate(audio), SR_IN)
# the narrator chain: a touch of warmth, gentle compression, a small room (after RC's narrator fx, in ffmpeg)
chain = ('aresample=48000,highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=1.5,'
         'equalizer=f=7500:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,'
         'aecho=0.9:0.85:28|47:0.10|0.06')
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', raw, '-af', chain, '-ac', '1', os.path.join(d, 'voice.wav')], check=True)
json.dump({'duration': round(t + 1.6, 3), 'words': words, 'beats': beats, 'hook': S.get('hook', ''), 'series': S.get('series', ''),
           'title': S.get('title', ''), 'end': S.get('end', {})}, open(os.path.join(d, 'timeline.json'), 'w'), indent=1)
print(f'{d}: {len(words)} words, {len(beats)} beats, {t:.1f} s')
