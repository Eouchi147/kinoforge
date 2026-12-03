"""Ear proxy: transcribe a story's voice.wav with Parakeet TDT 0.6B (sherpa-onnx) and print what it heard per beat,
then move every caption word to the time the recogniser heard it (when the words line up).
Usage: python3 asr.py <story dir> --model DIR"""
import json, os, re, subprocess, sys, difflib
import numpy as np, sherpa_onnx
d = sys.argv[1]; M = sys.argv[sys.argv.index('--model') + 1]
rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{M}/encoder.int8.onnx', decoder=f'{M}/decoder.int8.onnx',
      joiner=f'{M}/joiner.int8.onnx', tokens=f'{M}/tokens.txt', model_type='nemo_transducer', num_threads=4)
raw = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', os.path.join(d, 'voice.wav'), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
TL = json.load(open(os.path.join(d, 'timeline.json')))
heard = []
for b in TL['beats']:   # one beat at a time keeps the model on short audio
    s0, s1 = int(max(0, b['start'] - .1) * 16000), int((b['end'] + .05) * 16000)
    st = rec.create_stream(); st.accept_waveform(16000, a[s0:s1]); rec.decode_stream(st); r = st.result
    # tokens -> words with times
    words, cur, t0 = [], '', None
    for tok, ts in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or tok.startswith('▁') or cur == '':
            if cur: words.append((cur, t0))
            cur, t0 = tok.strip(' ▁'), ts + s0 / 16000
        else: cur += tok
    if cur: words.append((cur, t0))
    heard += words
    print(f"[{b['i']}] {r.text.strip()}")
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
said = [norm(w['w']) for w in TL['words']]; got = [norm(w) for w, _ in heard]
sm = difflib.SequenceMatcher(a=said, b=got, autojunk=False); moved = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            TL['words'][i1 + k]['start'] = round(heard[j1 + k][1], 3); moved += 1
for i, w in enumerate(TL['words']):   # end = next start, capped
    nxt = TL['words'][i + 1]['start'] if i + 1 < len(TL['words']) else w['end']
    w['end'] = round(min(max(w['start'] + .12, nxt - .02), w['start'] + 1.2), 3)
json.dump(TL, open(os.path.join(d, 'timeline.json'), 'w'), indent=1)
print(f'aligned {moved} of {len(said)} words; ratio {sm.ratio():.2f}')
