"""The two backgrounds Sam chose, as long as a film needs: bed.py voices|strings <seconds> <tune 0-5> <out.wav>   (run where the recordings are: /tmp/bg, see z.py and mk.py)
voices: men of VocalSet (CC BY 4.0, Wilkins, Seetharaman, Wahl and Pardo: say so in the caption), deep and soft, over rubbed glass. strings: a bowed cello section (VSCO 2 CE, CC0). No echo added, ever."""
import numpy as np, parselmouth, json, subprocess, sys
from parselmouth.praat import call
from scipy.signal import butter, sosfilt, sosfiltfilt
R=44100; rng=np.random.default_rng(int(sys.argv[3])); N=json.load(open('notes.json'))
T=float(sys.argv[2]); n=int(T*R)
def fl(x,lo=None,hi=None,o=2):
    if hi: x=sosfiltfilt(butter(o,hi,'low',fs=R,output='sos'),x)
    if lo: x=sosfiltfilt(butter(o,lo,'high',fs=R,output='sos'),x)
    return x
def take(f,a,b):
    s=parselmouth.Sound('v/'+f); s=s.convert_to_mono() if s.n_channels>1 else s
    return (s if s.sampling_frequency==R else s.resample(R)).extract_part(a+.03,b-.03)
def sing(f,a,b,contour,dur):
    """a real sung note, moved to new pitches: contour = [(sec,midi)...] in final time"""
    s=take(f,a,b); L=s.duration; m=call(s,'To Manipulation',0.01,65,600); k=dur/L
    p=s.to_pitch(0.01,65,600); h=p.selected_array['frequency']; t=p.xs(); ok=h>0; med=np.median(h[ok]); 
    res=np.interp(np.arange(0,L,.01),t[ok],12*np.log2(h[ok]/med)); K=9; res=np.convolve(np.pad(res,K//2,'edge'),np.ones(K)/K,'valid')
    pt=call('Create PitchTier','p',0,L); c=np.array(contour,float)
    for i,x in enumerate(np.arange(0,L,.01)): call(pt,'Add point',x,440*2**((np.interp(x*k,c[:,0],c[:,1])+.45*np.clip(res[i],-.6,.6)-69)/12))
    call([pt,m],'Replace pitch tier'); dt=call('Create DurationTier','d',0,L); call(dt,'Add point',L/2,k); call([dt,m],'Replace duration tier')
    y=call(m,'Get resynthesis (overlap-add)').values[0]; e=np.sqrt(fl(y*y,hi=3,o=1).clip(1e-9)); return y/np.maximum(e,.25*np.median(e))
U=[o for o in N if 'long' in o[0] and not o[0].startswith('m9') and o[4]<.33 and o[2]-o[1]>2.2]
def near(m): return sorted(U,key=lambda o:abs(o[3]-m)+(0 if '_u' in o[0] else .6)+rng.random()*1.2)
def put(B,y,t,g,pan,at=.9,rl=1.1):
    y=y*np.minimum(1,np.minimum(np.arange(len(y))/(at*R),np.arange(len(y))[::-1]/(rl*R)))**1.0; y=y*1
    w=np.sin(np.pi/2*np.minimum(1,np.minimum(np.arange(len(y))/(at*R),np.arange(len(y))[::-1]/(rl*R))))**2; i=int(t*R)
    y=y*0+y*1 if False else y
    j=min(n,i+len(y)); 
    if i<0 or i>=n: return
    B[0,i:j]+=g*np.cos(pan)*y[:j-i]; B[1,i:j]+=g*np.sin(pan)*y[:j-i]
def held(B,line,g,voices):
    """several men hold a slow line, breathing at different moments"""
    for v in range(voices):
        t=-1.2*rng.random()*0; o0=.35*v; t=o0*.5; pan=np.pi/4+(v-(voices-1)/2)*.9/max(1,voices-1)
        while t<T-1.5:
            m=np.interp(t+1.6,[a for a,_ in line],[b for _,b in line]); s=near(m)[v%3]; d=min(4.4,(s[2]-s[1])*1.35)
            det=rng.normal(0,.05); c=[(x,np.interp(t+x,[a for a,_ in line],[b for _,b in line])+det) for x in np.arange(0,d,.1)]
            put(B,sing(s[0],s[1],s[2],c,d),t,g,pan); t+=d-1.0-.25*rng.random()
def hum(x,c=620): 
    y=np.stack([fl(q,lo=85,hi=c) for q in x]); return y+.10*np.stack([fl(q,lo=c,hi=1800,o=1) for q in x])
def smp(name): return np.fromfile(f'i/{name}.f32',np.float32).astype(float)
def shift(x,s): r=2**(s/12); return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
def trim(x): a=np.abs(x); i=np.argmax(a>.02*a.max()); return x[max(0,i-200):]
def norm(B,db=-23):
    a=fl(B.mean(0),lo=120); return B*10**(db/20)/np.sqrt((a**2).mean())
def steps(*p):  # (time, note) with soft glides
    o=[]
    for i,(t,m) in enumerate(p):
        if i: o.append((t-.18,p[i-1][1]))
        o.append((t+.12,m))
    return [(0,p[0][1])]+o+[(99,p[-1][1])]
KEY = (0, -2, 1, -3, 2, -1)[int(sys.argv[3]) % 6]
# four chords a tune: low, middle, top; soft steps only, never a sad turn
TUNES = [[(48, 55, 60), (48, 57, 60), (45, 57, 60), (43, 55, 62)], [(48, 55, 64), (45, 57, 64), (41, 57, 60), (43, 55, 59)], [(41, 53, 60), (48, 55, 60), (43, 55, 62), (48, 55, 64)], [(45, 57, 60), (41, 57, 60), (48, 55, 64), (43, 55, 62)], [(48, 55, 62), (48, 55, 60), (41, 57, 60), (43, 57, 62)], [(48, 57, 64), (43, 55, 62), (41, 57, 60), (48, 55, 60)]]
C = TUNES[int(sys.argv[3]) % 6]; BAR = (6.4, 5.8, 7.0, 6.1, 6.7, 7.4)[int(sys.argv[3]) % 6]; CH = [tuple(m + KEY for m in C[i % 4]) for i in range(int(T / BAR) + 2)]
def line(v, dv=0): return steps(*[(i * BAR, c[v] + dv) for i, c in enumerate(CH)])
def glass(): 
    B = np.zeros((2, n)); src = [('glass1', 63), ('glass2', 66), ('glass3', 70), ('glass4', 74)]
    for i, c in enumerate(CH):
        for v, m in enumerate((c[0] + 12, c[1], c[2])):
            nme, k = min(src, key=lambda q: abs(q[1] - m - 6)); x = smp(nme); x = shift(x[int(.1 * len(x)):int(.9 * len(x))], m - k); x = x / np.sqrt((x ** 2).mean()); x = np.concatenate([x, x[::-1], x])[:int((BAR + 3) * R)]; put(B, fl(x, lo=70, hi=1500), i * BAR + .25 * v, (.8, .5, .4)[v], .5 + .25 * v, at=2.4, rl=2.8)
    return B
def voices():
    B = np.zeros((2, n)); held(B, line(0, -5 if False else 0), .85, 4); held(B, line(1), .5, 3); held(B, line(2), .5, 3); return np.stack([fl(q, lo=75, hi=340) for q in B]) * 1.5 + .32 * glass()
def strings():
    B = np.zeros((2, n)); K = {'D2': 38, 'F2': 41, 'A2': 45, 'C3': 48, 'E3': 52, 'G3': 55, 'B3': 59, 'D4': 62}
    for v, g in ((-1, .8), (0, .7), (1, .6), (2, .55)):
        N_ = [c[0] - 12 if v < 0 else c[v] for c in CH]; i = 0
        while i < len(N_):
            j = i
            while j < len(N_) and N_[j] == N_[i]: j += 1
            m, t, e = N_[i], i * BAR - .5 * (i > 0), min(T, j * BAR + .5); nm = min(K, key=lambda q: abs(K[q] - m)); x = trim(smp('cel_' + nm)); x = shift(x[int(.3 * R):int(6.8 * R)], m - K[nm]); x = x / np.sqrt((x ** 2).mean())
            while t < e - 1.2: L = min(len(x), int((e - t) * R)); put(B, fl(x[:L], lo=60, hi=1500, o=1), t, g * .9, .5 + .14 * (v + 1), at=1.3, rl=1.4); t += len(x) / R - 1.3
            i = j
    return B
B = norm({'voices': voices, 'strings': strings}[sys.argv[1]](), -22); e = np.sqrt(sosfiltfilt(butter(1, .5, fs=R, output='sos'), (B ** 2).mean(0)).clip(1e-8)); B = norm(B * np.clip(.08 / np.maximum(e, .012), .3, 3) ** .6, -22); B *= min(1, .8 / np.abs(B).max())
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', '44100', '-ac', '2', '-i', '-', '-ar', '48000', sys.argv[4]], input=B.T.astype(np.float32).tobytes(), check=True); print(sys.argv[1:], 'ripple', round(float(np.std(20 * np.log10(np.sqrt((B[:, R * 3:-R * 3].mean(0)[:len(B[0]) // R * R - 6 * R].reshape(-1, R // 2) ** 2).mean(1))))), 2))
