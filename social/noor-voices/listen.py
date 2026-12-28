"""Listens to a verse read by Ali al-Hudhaify, or by another reciter with the name in front ("husary-006059"), (cdn.islamic.network) and writes when each word is said. Only for finding the cuts: the text on screen always comes from Tanzil."""
import json, os, urllib.request
from faster_whisper import WhisperModel, decode_audio
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(H + '/heard', exist_ok=True)
AYAHS = [7,286,200,176,120,165,206,75,129,109,123,111,43,52,99,128,111,110,98,135,112,78,118,64,77,227,93,88,69,60,34,30,73,54,45,83,182,88,75,85,54,53,89,59,37,35,38,29,18,45,60,49,62,55,78,96,29,22,24,13,14,11,11,18,12,12,30,52,52,44,28,28,20,56,40,31,50,40,46,42,29,19,36,25,22,17,19,26,30,20,15,21,11,8,8,19,5,8,8,11,11,8,3,9,5,4,7,3,6,3,5,4,5,6]
# "005032:14.5-30.6" = only that part, heard alone, so a phrase the reciter says twice shows itself; the times stay those of the whole file
M = WhisperModel('large-v3', device='cpu', compute_type='int8')
J = json.load(open(H + '/listen.json')); sh, n = int(os.environ.get('SHARD', 0)), int(os.environ.get('SHARDS', 1))
if J.get('takes') and J['takes'][sh::n]:  # our own Arabic takes heard again by the big model: {"takes": ["kalima-dua-f00__weston", ...], "name": "26-dec"}; what it heard goes to heard/takes-<name>-<shard>.json
    R = {}
    for t in J['takes'][sh::n]:
        S, _ = M.transcribe(decode_audio(f'{H}/takes/{t}.mp3'), language='ar', word_timestamps=True, beam_size=5); R[t] = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in S for w in s.words]; print(t, ' '.join(w[2] for w in R[t]), flush=True)
    json.dump(R, open(f'{H}/heard/takes-{J["name"]}-{sh}.json', 'w'), ensure_ascii=False)
A = {}  # {"verses": [...], "name": "ayyub"}: many verses go into one file, heard/verses-<name>-<shard>.json
for v in J.get('verses', [])[sh::n]:
    v, part = (v + ':').split(':')[:2]; x, y = (float(k) for k in part.split('-')) if part else (0, 1e4)
    who, num = v.split('-') if '-' in v else ('hudhaify', v); f = f'/tmp/{v}.mp3'
    with open(f, 'wb') as F:  # "100001+100002" = verses read one after the other, joined
        for k in num.split('+'):
            n = sum(AYAHS[:int(k[:3]) - 1]) + int(k[3:]); q = urllib.request.Request(f'https://cdn.islamic.network/quran/audio/{64 if who == "hudhaify" else 128}/ar.{who}/{n}.mp3', headers={'User-Agent': 'Mozilla/5.0'}); F.write(urllib.request.urlopen(q, timeout=60).read())
    S, _ = M.transcribe(decode_audio(f)[int(x * 16000):int(y * 16000)], language='ar', word_timestamps=True, beam_size=5); W = [[round(w.start + x, 2), round(w.end + x, 2), w.word.strip()] for s in S for w in s.words]
    if J.get('name'): A[v] = W; json.dump(A, open(f'{H}/heard/verses-{J["name"]}-{sh}.json', 'w'), ensure_ascii=False); print(v, len(W), flush=True); continue
    json.dump(W, open(f'{H}/heard/{v}{f"-{x:g}" if part else ""}.json', 'w'), ensure_ascii=False); print(v, part, W)
