# stable sung notes: file, start, end, midi, wobble, loudness
import parselmouth, numpy as np, glob, json, os
out=[]
for f in sorted(glob.glob('/tmp/bg/v/*.wav')):
    try: s=parselmouth.Sound(f)
    except Exception: print("bad",f); continue
    s=s.convert_to_mono() if s.n_channels>1 else s
    p=s.to_pitch(0.01,65,600); h=p.selected_array['frequency']; t=p.xs(); m=np.where(h>0,69+12*np.log2(np.maximum(h,1)/440),np.nan)
    i=0
    while i<len(m):
        if np.isnan(m[i]): i+=1; continue
        j=i+1
        while j<len(m) and not np.isnan(m[j]) and abs(m[j]-np.nanmedian(m[max(i,j-25):j]))<.7: j+=1
        if t[j-1]-t[i]>.7:
            seg=m[i:j]; a=s.values[0][int(t[i]*s.sampling_frequency):int(t[j-1]*s.sampling_frequency)]
            out.append((os.path.basename(f),round(t[i],2),round(t[j-1],2),round(float(np.median(seg)),2),round(float(np.std(seg)),2),round(float(np.sqrt((a**2).mean())),4)))
        i=max(j,i+1)
json.dump(out,open('/tmp/bg/notes.json','w')); 
L=[o for o in out if 'long' in o[0]]
for o in L: print(*o)
S=[o for o in out if 'long' not in o[0]]; print(len(S)); 
from collections import Counter; print(sorted(Counter(round(o[3]) for o in S if o[2]-o[1]>1).items()))
