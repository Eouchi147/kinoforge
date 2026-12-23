import subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt,fftconvolve
S=48000;rng=np.random.default_rng(3)
def load(k):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/box/{k}.flac','-f','f32le','-ac','2','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
def bp(a,lo,hi):
    a=sosfiltfilt(butter(2,lo/(S/2),'high',output='sos'),a,axis=0,padlen=0);return sosfiltfilt(butter(1,hi/(S/2),'low',output='sos'),a,axis=0,padlen=0)
n=int(S*.9);ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/S*7)[:,None];ir=bp(ir,250,3500);ir[:int(.012*S)]=0;ir/=np.sqrt((ir**2).sum(0))
#key,start,len,fadein,fadeout,lowcut,highcut,level,room
P=[('page',0,.5,.01,.1,150,6500,-25,.22),('drip2',0,1.6,.012,.6,150,6500,-27,.25),('air',0,1.3,.05,.3,120,5000,-31,.15),('colour',0,.75,.02,.12,150,5500,-27,.15),
('tick',0,.5,.003,.2,150,5000,-28,.3),('cup',2.15,.9,.02,.4,150,5500,-27,.25),('flutter',1.15,1.2,.15,.4,140,5000,-37,.12),('lights',2.1,.6,.05,.3,140,5000,-28,.25),
('swirl',0,2.4,.15,.9,130,5000,-32,.12),('songbird',1.3,2.6,.25,.9,300,6500,-29,.3)]
out=np.zeros((60*S,2));t=.4;L=[]
for k,s,d,fi,fo,lo,hi,lv,wet in P:
    a=load(k)[int(s*S):int((s+d)*S)];a=bp(np.vstack([a,np.zeros((S//10,2))]),lo,hi)[:len(a)];m=len(a)
    e=np.ones(m);i=int(fi*S);o=int(fo*S);e[:i]=np.sin(np.linspace(0,np.pi/2,i))**2;e[-o:]*=np.cos(np.linspace(0,np.pi/2,o))**2;a=a*e[:,None]
    w=np.stack([fftconvolve(a[:,c],ir[:,c]) for c in (0,1)],1);a=np.vstack([a,np.zeros((len(w)-m,2))])+wet*w
    h=int(.05*S);x=np.array([(a[j:j+h]**2).mean() for j in range(0,len(a)-h,h//2)]);r=10*np.log10(np.sort(x)[-6:].mean());a*=10**((lv-r+6)/20)
    pk=np.abs(a).max();a*=min(1,10**(-10/20)/pk);pk=np.abs(a).max()
    j=int(t*S);out[j:j+len(a)]+=a;F=np.abs(np.fft.rfft(a[:,0]))**2;q=np.fft.rfftfreq(len(a),1/S);print(f'{k:9}{t:5.1f}s pk{20*np.log10(pk):5.1f} cen{(F*q).sum()/F.sum():6.0f} lo{F[q<150].sum()/F.sum():.2f}')
    t+=d+1.7
out=out[:int((t)*S)]
out*=1.4
print(np.abs(out).max(),t)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(S),'-i','-','-c:a','aac','-b:a','256k','/mnt/project-files/video-series/sounds/ten-sounds.m4a'],input=out.astype(np.float32).tobytes(),check=True)
