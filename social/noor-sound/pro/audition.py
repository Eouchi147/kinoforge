import subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,fftconvolve
S=48000;rng=np.random.default_rng(3)
def load(k):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/box/{k}.flac','-f','f32le','-ac','2','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def bp(a,lo,hi):
    a=sosfiltfilt(butter(2,lo/(S/2),'high',output='sos'),a,axis=0,padlen=0);return sosfiltfilt(butter(1,hi/(S/2),'low',output='sos'),a,axis=0,padlen=0)
n=int(S*.9);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/S*7)[:,None];ir=bp(ir,250,3500);ir[:int(.012*S)]=0;ir/=np.sqrt((ir**2).sum(0))
#key,start,len,fadein,fadeout,lowcut,highcut,level,room
P=[('page',0,.5,.01,.12,110,14000,-25,0),('drip',0,.14,.002,.05,110,12000,-27,0),('air',0,1.2,.05,.35,110,9000,-31,0),('colour',0,.7,.015,.1,110,12000,-27,0),
('tick',0,.13,.002,.08,110,11000,-28,0),('cup',2.18,.38,.005,.25,110,12000,-27,0),('flutter',1.15,1.1,.15,.35,120,10000,-36,0),('click',0,.12,.002,.05,110,9000,-28,0),
('swirl',0,2.2,.12,.8,110,9000,-31,0),('songbird',1.45,1.8,.12,.3,300,12000,-29,0)]
out=np.zeros((60*S,2));t=.4;L=[]
for k,s,d,fi,fo,lo,hi,lv,wet in P:
    a=load(k)[int(s*S):int((s+d)*S)];a=bp(np.vstack([a,np.zeros((S//10,2))]),lo,hi)[:len(a)];m=len(a)
    e=np.ones(m);i=int(fi*S);o=int(fo*S);e[:i]=np.sin(np.linspace(0,np.pi/2,i))**2;e[-o:]*=np.cos(np.linspace(0,np.pi/2,o))**2;a=a*e[:,None]
    h=int(.02*S);x=np.array([(a[j:j+h]**2).mean() for j in range(0,len(a)-h,h//2)]);r=10*np.log10(np.sort(x)[-6:].mean());a*=10**((lv-r+6)/20)
    pk=np.abs(a).max();a*=min(1,10**(-10/20)/pk);pk=np.abs(a).max()
    j=int(t*S);out[j:j+len(a)]+=a;F=np.abs(np.fft.rfft(a[:,0]))**2;q=np.fft.rfftfreq(len(a),1/S);E=np.array([(a[j2:j2+240]**2).mean() for j2 in range(0,len(a)-240,240)]);pi=int(E.argmax());db=10*np.log10(E/E.max()+1e-9);bl=np.nonzero(db[pi:]<-30)[0];print('fall30',round((bl[0] if len(bl) else -1)*5),'ms',f'{k:9}{t:5.1f}s pk{20*np.log10(pk):5.1f} cen{(F*q).sum()/F.sum():6.0f} lo{F[q<150].sum()/F.sum():.2f}')
    t+=d+1.7
out=out[:int((t)*S)]
out*=1.4
print(np.abs(out).max(),t)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(S),'-i','-','-c:a','libmp3lame','-b:a','256k','/mnt/project-files/video-series/sounds/ten-sounds-dry.mp3'],input=out.astype(np.float32).tobytes(),check=True)
