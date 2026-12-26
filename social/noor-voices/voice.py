"""Noor voices: free text to speech only (OpenRouter ":free" models and Edge neural voices), each take word-timed by Whisper.
Usage: python3 voice.py jobs/<name>.json <out dir> [shard n]
job: {"list": true, "texts": {"id": "text" | {"text": "...", "lang": "ar"}},
      "voices": {"a": {"narrator": "a"}, "hamed": {"edge": "ar-SA-HamedNeural", "rate": "-8%"}, "x": {"model": "...:free", "voice": "..."},
                 "george": {"kokoro": "bm_george"}, "cb": {"chatterbox": true, "ref_audio": "..."}},
      "do": [["a", "id"], ...]}
Writes <text id>__<voice>.mp3 and .json (duration, what was heard, word times). The key is never printed."""
import asyncio, base64, json, os, re, subprocess, sys, time, urllib.request, urllib.error
here = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(here, '..', 'busier-stories')
J = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
shard, n = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
KEY = os.environ.get('OPENROUTER_API_KEY', ''); API = 'https://openrouter.ai/api/v1'
NARR = json.load(open(B + '/voices.json'))

def call(path, body=None):
    r = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=280) as x: return x.status, x.headers.get('Content-Type', ''), x.read()
    except urllib.error.HTTPError as e: return e.code, '', e.read()
    except Exception as e: return 0, '', str(e).encode()

def openrouter(v, text, wav):
    if v.get('narrator'): v = dict(NARR[v['narrator']], **v)
    assert v['model'].endswith(':free'), 'free models only'
    f = v.get('format', 'mp3'); b = {'model': v['model'], 'input': text, 'response_format': f}
    if v.get('voice'): b['voice'] = v['voice']
    if v.get('ref_audio'):
        c = base64.b64encode(open(os.path.join(B, v['ref_audio']), 'rb').read()).decode()
        b['input_references'] = [{'type': 'input_audio', 'input_audio': {'data': 'data:audio/mpeg;base64,' + c}}, {'type': 'text', 'text': v['ref_text']}]
    b.update(v.get('extra') or {})
    for k in range(5):
        st, ct, raw = call('/audio/speech', b)
        if st == 200 and len(raw) > 2000 and 'json' not in ct: break
        err = re.sub(r'"user_id"\s*:\s*"[^"]*"', '', raw[:300].decode('utf-8', 'replace')); print('retry', st, err)
        if 'per-day' in err: raise RuntimeError('daily free limit reached, try after 00:00 UTC')
        time.sleep(12 * (k + 1))
    else: raise RuntimeError(err)
    a = ['-f', 's16le', '-ar', str(v.get('pcm_rate', 24000)), '-ac', '1'] if f == 'pcm' else []
    subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', *a, '-i', 'pipe:0', '-b:a', '192k', wav], input=raw, check=True)

def edge(v, text, wav):
    import edge_tts
    for k in range(5):
        try: asyncio.run(edge_tts.Communicate(text, v['edge'], rate=v.get('rate', '+0%'), pitch=v.get('pitch', '+0Hz')).save(wav))
        except Exception as e: err = e
        if os.path.exists(wav) and os.path.getsize(wav) > 4000: return
        time.sleep(5 * (k + 1))
    if os.path.exists(wav): os.remove(wav)
    raise RuntimeError(str(err))

_K = {}
def kokoro(v, text, wav):  # open voices (Apache 2.0) on the runner itself: no key, no daily limit
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    P = _K.setdefault(v['kokoro'][0], None) or KPipeline(lang_code=v['kokoro'][0]); _K[v['kokoro'][0]] = P
    a = np.concatenate([np.asarray(x[2]) for x in P(text, voice=v['kokoro'], speed=v.get('speed', .95))]); sf.write(wav + '.wav', a, 24000); enc(wav)

def chatterbox(v, text, wav, lang):  # Chatterbox Multilingual (MIT), speaks Arabic, also on the runner
    import torch, soundfile as sf
    if 'tl' not in _K: _K['tl'] = torch.load; torch.load = lambda *a, **k: _K['tl'](*a, **dict(k, map_location='cpu'))
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    if 'cb' not in _K: _K['cb'] = ChatterboxMultilingualTTS.from_pretrained(device=torch.device('cpu'))
    kw = {'audio_prompt_path': os.path.join(B, v['ref_audio'])} if v.get('ref_audio') else {}; torch.manual_seed(v.get('seed', 3))
    a = _K['cb'].generate(text, language_id=lang, exaggeration=v.get('ex', .5), cfg_weight=v.get('cfg', .4), **kw); sf.write(wav + '.wav', a.squeeze().cpu().numpy(), _K['cb'].sr); enc(wav)

def enc(wav): subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', wav + '.wav', '-b:a', '192k', wav], check=True); os.remove(wav + '.wav')

if J.get('list') and shard == 0:
    st, ct, raw = call('/models?output_modalities=speech'); ms = json.loads(raw).get('data', []) if st == 200 else []
    free = [{'id': m['id'], 'voices': m.get('supported_voices') or (m.get('architecture') or {}).get('supported_voices'), 'about': (m.get('description') or '')[:600]} for m in ms if m['id'].endswith(':free')]
    import edge_tts; ev = [x['ShortName'] + ' ' + x['Gender'] for x in asyncio.run(edge_tts.list_voices()) if x['ShortName'].startswith('ar-') or 'Multilingual' in x['ShortName']]
    json.dump({'free': free, 'edge': ev}, open(out + '/_models.json', 'w'), indent=1)

import numpy as np
from faster_whisper import WhisperModel
W = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
bad = 0
for label, tid in J['do'][shard::n]:
    v = J['voices'][label]; t = J['texts'][tid]; t = {'text': t} if isinstance(t, str) else t; p = f'{out}/{tid}__{label}.mp3'
    text = t['text']
    for a, b in (v.get('replace') or {}).items(): text = text.replace(a, b)
    said = t.get('said') or (text.replace('ﷺ', 'صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ') if t.get('lang') == 'ar' else text)  # the sign alone came out garbled in one take of three (heard again on 26 Dec); said = another spelling for the voice, the text stays
    try: chatterbox(v, said, p, t.get('lang', 'en')) if v.get('chatterbox') else (edge if v.get('edge') else kokoro if v.get('kokoro') else openrouter)(v, said, p)
    except Exception as e:
        print('FAIL', label, tid, str(e)[:200]); bad += 1
        if 'daily free limit' in str(e): print('stopping: nothing more today'); break
        continue
    pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    seg, info = W.transcribe(pcm, language=t.get('lang', 'en'), word_timestamps=True, initial_prompt=t.get('hint'))
    ws = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in seg for w in s.words]
    json.dump({'voice': label, 'text': text, 'duration': round(info.duration, 2), 'heard': ' '.join(w[2] for w in ws), 'words': ws}, open(p[:-4] + '.json', 'w'), ensure_ascii=False, indent=0)
    print('ok', tid, label, round(info.duration, 1), ' '.join(w[2] for w in ws)[:300])
sys.exit(1 if bad and not [f for f in os.listdir(out) if f.endswith('.json') and '__' in f] else 0)
