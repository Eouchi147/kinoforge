"""build.py: time The Call (Busier edition) from its real audio. Reads ads/<id>/audio/dialogue.json and music.json,
writes ad.json audio, captions, cues, sfx, levels and duration, and a delayed copy of the score so its biggest rise
lands on the hang-up. Run after prep, before render:   python3 ads/busier-call/build.py ads/<id>
Lines kept from an earlier build keep their aligned captions and levels; new lines take Whisper's timings with the
script's own words when the counts match."""
import difflib, json, os, re, subprocess, sys, unicodedata
import numpy as np

GAP = 0.32          # silence between one speaker's last word and the next speaker's first word
ANSWER, FIRST = 1.33, 1.63

def plain(t): return re.sub(r'\[[^\]]*\]\s*', '', t).strip()

def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    return ''.join(c for c in w if c.isalnum() and not unicodedata.combining(c))

DIGITS = {'fr': 'zéro un deux trois quatre cinq six sept huit neuf', 'es': 'cero uno dos tres cuatro cinco seis siete ocho nueve',
          'en': 'zero one two three four five six seven eight nine'}

def spell(ws, lang):
    """Whisper writes a number read digit by digit as digits ("416", "-555"): spell each digit as the word the voice
    said, sharing the token's time, so the letters match the script's words."""
    names = DIGITS.get(lang, DIGITS['en']).split(); out = []
    for w in ws:
        d = [c for c in w['w'] if c.isdigit()]
        if not d or any(c.isalpha() for c in w['w']): out.append(w); continue
        step = (w['end'] - w['start']) / len(d)
        out += [{'w': names[int(c)], 'start': w['start'] + i * step, 'end': w['start'] + (i + 1) * step} for i, c in enumerate(d)]
    return out

def align(script, ws):
    """Script words timed from Whisper's tokens by matching their letters (Whisper splits "l'assistante", writes "40" for
    "quarante"); a script word with no matched letters is placed between its neighbours."""
    wc = []
    for w in ws:
        n = norm(w['w']); d = (w['end'] - w['start']) / max(1, len(n))
        wc += [(c, w['start'] + i * d, w['start'] + (i + 1) * d) for i, c in enumerate(n)]
    sw = script.split(); sc = []
    for k, w in enumerate(sw): sc += [(c, k) for c in norm(w)]
    sm = difflib.SequenceMatcher(None, ''.join(c for c, _ in sc), ''.join(c for c, _, _ in wc), autojunk=False)
    got = [[] for _ in sw]
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): got[sc[a + i][1]].append(wc[b + i])
    out = [{'w': w, 'start': min(x[1] for x in g), 'end': max(x[2] for x in g)} if g else {'w': w, 'start': None, 'end': None} for w, g in zip(sw, got)]
    for i, o in enumerate(out):
        if o['start'] is None:
            j = i
            while j < len(out) and out[j]['start'] is None: j += 1
            a = out[i - 1]['end'] if i else ws[0]['start']; b = out[j]['start'] if j < len(out) else ws[-1]['end']
            step = (b - a) / (j - i)
            for m in range(i, j): out[m]['start'], out[m]['end'] = a + (m - i) * step, a + (m - i + 1) * step
    return out

def shown(display, voiced):
    """Caption words timed from the voiced words when the voice reads them differently ("say": "six cent quarante-sept"
    on screen as "647"): equal words keep their times, each differing run shares out its voiced run's time."""
    D = display.split(); V = voiced
    if [norm(w) for w in D] == [norm(v['w']) for v in V]: return [{**v, 'w': d} for d, v in zip(D, V)]
    out = []
    sm = difflib.SequenceMatcher(None, [norm(w) for w in D], [norm(v['w']) for v in V], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            out += [{**V[j1 + m], 'w': D[i1 + m]} for m in range(i2 - i1)]
        elif i2 > i1:
            if j2 > j1:
                # a number read digit by digit ("six quatre sept") takes one voiced word per digit; otherwise share evenly
                wt = [sum(c.isdigit() for c in w) or 1 for w in D[i1:i2]]
                if sum(wt) != j2 - j1: wt = [1] * (i2 - i1)
                tot = sum(wt); acc = 0
                for m, w in enumerate(wt):
                    a = j1 + int(round(acc * (j2 - j1) / tot)); acc += w
                    b = max(a + 1, j1 + int(round(acc * (j2 - j1) / tot)))
                    out.append({'w': D[i1 + m], 'start': V[a]['start'], 'end': V[min(b, j2) - 1]['end']})
            else:   # a shown word with nothing voiced: a sliver at the previous word's end
                t0 = out[-1]['end'] if out else V[0]['start']
                out += [{'w': D[i1 + m], 'start': t0, 'end': t0} for m in range(i2 - i1)]
    return out

def levels(path):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True).stdout
    y = np.frombuffer(pcm, dtype=np.float32); hop = 400
    n = len(y) // hop; r = np.array([np.sqrt(np.mean(y[max(0, i * hop - hop // 2): i * hop + hop + hop // 2] ** 2)) for i in range(n)])
    r = np.convolve(r, np.ones(3) / 3, mode='same'); r = r / (np.percentile(r, 97) + 1e-9)
    return [round(float(v), 2) for v in np.clip(r, 0, 1)]

HERE = os.path.dirname(os.path.abspath(__file__))

def main(adir):
    # every Busier call ad shares this folder's scene: copy it in so the render uses the current one
    if os.path.abspath(adir) != HERE:
        import shutil; shutil.copy(os.path.join(HERE, 'index.html'), os.path.join(adir, 'index.html'))
    ad = json.load(open(os.path.join(adir, 'ad.json'))); A = ad.setdefault('audio', {})
    dj = json.load(open(os.path.join(adir, 'audio', 'dialogue.json')))['lines']
    mj = json.load(open(os.path.join(adir, 'audio', 'music.json')))
    old_caps = ad.get('captions') or []; old_lv = (ad.get('levels') or {}).get('lines') or []
    caps, lv, dlg = [], [], []; t = FIRST
    for k, L in enumerate(dj):
        P = ad['prep']['dialogue'][k]; script = plain(P['text']); voiced = plain(P.get('say', P['text']))
        oi = next((i for i, o in enumerate(old_caps) if o['text'] == script), None)
        kept = (L.get('reused') or 'lang' not in L) and oi is not None
        if kept:
            o = old_caps[oi]; rel = [{'w': w['w'], 'start': w['start'] - o['start'], 'end': w['end'] - o['start']} for w in o['words']]
        else:
            rel = shown(script, align(voiced, spell(L['words'], L.get('lang', 'en')) if script != voiced else L['words']))
        if k: t = max(t, prev_end + GAP - rel[0]['start'])
        start = round(t, 3)
        words = [{'w': w['w'], 'start': round(start + w['start'], 3), 'end': round(start + w['end'], 3)} for w in rel]
        caps.append({'who': L['who'], 'start': start, 'end': round(start + L['dur'], 3), 'text': script, 'words': words})
        lv.append(old_lv[oi] if kept and oi < len(old_lv) else levels(os.path.join(adir, L['file'])))
        dlg.append({'file': L['file'], 'start': start, 'text': script})
        prev_end = words[-1]['end']
    last = caps[-1]
    # the card slams in on the first word of the last line, or on ad.json "done_word" in it ("putting" in a transfer)
    dw = ad.get('done_word'); hit = [w for w in last['words'] if dw and norm(w['w']).startswith(norm(dw))]
    done = (hit[0] if hit else last['words'][0])['start']; hang = round(prev_end + 0.42, 3)
    # the score: its biggest rise lands on the hang-up
    src_beats = mj['beats']; rise = min(src_beats, key=lambda b: abs(b - mj['biggest_rise_s']))
    delay = round(hang - rise, 3)
    src = os.path.join(adir, 'audio', 'music.mp3'); late = os.path.join(adir, 'audio', 'music_late.mp3')
    if delay > 9:
        # a long call: the quiet opening of the score (its first 16 beats) loops under the call, then the whole score
        # plays, so the music is never silent for long and its rise still lands on the hang-up
        period = (src_beats[-1] - src_beats[0]) / (len(src_beats) - 1); xf = 1.0
        bed = 16 * period + xf; n = int(delay // (bed - xf)) + 1   # 16 beats a pass, so the beat grid runs on unbroken
        ins = sum([['-t', str(bed), '-i', src] for _ in range(n)], []) + ['-i', src]
        ch = '[0:a]'; fl = []
        for i in range(1, n + 1):
            fl.append(f'{ch}[{i}:a]acrossfade=d={xf}[x{i}]'); ch = f'[x{i}]'
        # the full score starts at n * (bed - xf); trim the head so it starts at `delay`
        head = n * bed - n * xf
        cut = round(head - delay, 3)
        fl.append(f'{ch}atrim=start={cut},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=2.5[o]')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', '-b:a', '256k', late], check=True)
        A.update(music='audio/music_late.mp3', music_offset=0)
    elif delay >= 0:
        ms = int(round(delay * 1000))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'adelay={ms}|{ms}', '-ar', '48000', '-b:a', '256k', late], check=True)
        A.update(music='audio/music_late.mp3', music_offset=0)
    else:
        A.update(music='audio/music.mp3', music_offset=-delay)
    A['music_src'] = 'audio/music.mp3'; A['music_delay_s'] = delay; A['dialogue'] = dlg
    beats = [round(b + delay, 3) for b in src_beats]; k = beats.index(round(rise + delay, 3))
    b = lambda i: beats[min(k + i, len(beats) - 1)]
    s2, s3, logo = b(1), b(3), b(5); ring_draw = round(logo - 0.304, 3)
    C = {'ring1': 0.43, 'ring2': 1.03, 'answer': ANSWER, **{f'line{i}': c['start'] for i, c in enumerate(caps)},
         'done': done, 'check': round(done + 0.24, 3), 'hangup': hang, 's1': hang, 's2': s2, 's3': s3,
         's3_out': round(ring_draw - 0.1, 3), 'ring_draw': ring_draw, 'logo': logo, 'tagline': b(6), 'url': b(7),
         'music_drop': round(rise + delay, 3), 'beats': [x for x in beats if x >= hang - 1.3]}
    ad['cues'] = C; ad['captions'] = caps; ad['levels'] = {'fps': 60, 'lines': lv}
    ad['duration'] = round(b(9) + 0.1, 2)
    ad['sfx'] = [{'t': 0.43, 'kind': 'ring'}, {'t': 1.03, 'kind': 'ring'}, {'t': ANSWER, 'kind': 'click'},
                 {'t': round(done - 0.05, 3), 'kind': 'whoosh'}, {'t': done, 'kind': 'pop'}, {'t': C['check'], 'kind': 'check'},
                 {'t': hang, 'kind': 'click'}, {'t': round(hang + 0.02, 3), 'kind': 'pop'},
                 {'t': round(s2 - 0.013, 3), 'kind': 'whoosh'}, {'t': s2, 'kind': 'pop'}, {'t': round(s2 + 0.3, 3), 'kind': 'check'},
                 {'t': round(s3 - 0.32, 3), 'kind': 'riser'}, {'t': round(s3 - 0.02, 3), 'kind': 'whoosh'}, {'t': s3, 'kind': 'pop'},
                 {'t': round(C['s3_out'] - 0.02, 3), 'kind': 'whoosh'}, {'t': logo, 'kind': 'impact'}, {'t': round(C['tagline'] - 0.008, 3), 'kind': 'chime'}]
    json.dump(ad, open(os.path.join(adir, 'ad.json'), 'w'), indent=1, ensure_ascii=False)
    print(adir, 'duration', ad['duration'], 'hangup', hang, 'music delay', delay, [(c['who'], c['start'], c['words'][-1]['end']) for c in caps])

if __name__ == '__main__':
    main(sys.argv[1].rstrip('/'))
