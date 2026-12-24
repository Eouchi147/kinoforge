import numpy as np, parselmouth, json, subprocess, sys
from parselmouth.praat import call
from scipy.signal import butter, sosfilt, sosfiltfilt
R=44100; rng=np.random.default_rng(5); N=json.load(open('notes.json'))
T=26.0; n=int(T*R)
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
def drone_v(g=1):
    B=np.zeros((2,n)); held(B,steps((0,48)),1.0*g,4); held(B,steps((0,55)),.5*g,3); held(B,steps((0,60)),.55*g,4); return B
def one():
    B=np.zeros((2,n)); held(B,steps((0,48)),1.,4); held(B,steps((0,55),(6,57),(12,55),(18,57)),.5,3); held(B,steps((0,60),(6,62),(12,64),(18,62)),.62,4); return hum(B)
def lead(B,g=1.,oct=0):
    P=[(1.2,[(0,60),(1.2,62),(2.2,64)],4.6),(6.4,[(0,64),(1.0,65),(1.7,64),(2.5,62)],4.6),(11.8,[(0,62),(1.0,64),(2.0,67)],4.8),(17.2,[(0,65),(1.0,64),(1.9,62),(2.9,60)],5.2)]
    for i,(t,p,d) in enumerate(P):
        for w,(s,gg,pan) in enumerate([(near(p[1][1])[0],1,.78),(near(p[1][1])[1],.45,.62)]):
            q=[(a,b+oct+(.04 if w else 0)) for a,b in p]; put(B,sing(s[0],s[1],s[2],steps(*q),d),t+.03*w,g*gg,pan,at=.5,rl=1.2)
def two():
    B=drone_v(.62); H=hum(B); L=np.zeros((2,n)); lead(L,1.5); return H+hum(L,900)
def glassy(g=1,base=0):
    B=np.zeros((2,n)); src=[('glass1',63),('glass2',66),('glass3',70),('glass4',74)]
    for v,(m,t0,gg) in enumerate([(48,0,.9),(55,.6,.55),(60,1.4,.6),(64,5,.3),(67,9,.28),(60,11,.4),(55,12,.5),(48,10.5,.8),(62,15,.28),(64,18,.25)]):
        nme,k=min(src,key=lambda q:abs(q[1]-m-6)); x=smp(nme); a,b=int(.1*len(x)),int(.9*len(x)); x=shift(x[a:b],m+base-k); x=x/np.sqrt((x**2).mean()); x=np.concatenate([x,x[::-1]])[:int(12*R)]
        put(B,fl(x,lo=70,hi=1500),t0,gg*g,.45+.09*(v%8),at=2.4,rl=3.2)
    return B
def three(): return glassy()
def four():  # deep: the same men an octave lower, very dark, over glass
    B=np.zeros((2,n)); held(B,steps((0,43),(12,45),(18,43)),.55,3); held(B,steps((0,48),),.9,4); held(B,steps((0,55),(12,57),(18,55)),.45,3); X=np.zeros((2,n))
    return np.stack([fl(q,lo=75,hi=330) for q in B])*1.5+.32*glassy()
def harp(P,g=1.):
    B=np.zeros((2,n)); K={'D2':38,'F2':41,'A2':45,'C3':48,'E3':52,'G3':55,'B3':59,'D4':62,'F4':65,'A4':69,'C5':72,'E5':76}
    for t,m,v in P:
        nm=min(K,key=lambda q:abs(K[q]-m)); x=trim(smp('harp_'+nm)); x=shift(x,m-K[nm]); x=x/np.abs(x).max(); i=int(t*R); j=min(n,i+len(x)); x=fl(x,lo=60,hi=3800,o=1)*np.minimum(1,np.arange(len(x))[::-1]/(1.5*R)); pan=.55+.02*(m-48)
        B[0,i:j]+=v*g*np.cos(pan)*x[:j-i]; B[1,i:j]+=v*g*np.sin(pan)*x[:j-i]
    return B
HP=[(.6,48,1),(1.5,55,.7),(2.4,60,.8),(3.3,64,.75),(6.0,48,.8),(6.9,57,.7),(7.8,60,.75),(8.7,65,.75),(11.4,48,.9),(12.3,55,.7),(13.2,64,.8),(14.1,67,.8),(16.8,50,.8),(17.7,57,.65),(18.6,62,.7),(19.5,60,.75),(21.3,48,.8),(21.35,55,.5)]
def five(): return norm(one(),-25)+norm(harp(HP),-24)
def six():
    B=np.zeros((2,n)); K={'D2':38,'F2':41,'A2':45,'C3':48,'E3':52,'G3':55,'B3':59,'D4':62}
    for v,(m,t0,d,g) in enumerate([(36,0,99,.9),(48,.3,99,.7),(55,0,6,.6),(57,5.4,6.6,.6),(55,11.4,6.4,.6),(57,17.2,7,.55),(60,1,5,.5),(62,5.6,6,.5),(64,11.2,6.4,.55),(62,17,3.8,.5),(60,20,4,.5)]):
        nm=min(K,key=lambda q:abs(K[q]-m)); x=trim(smp('cel_'+nm)); x=shift(x[int(.3*R):int(6.8*R)],m-K[nm]); x=x/np.sqrt((x**2).mean()); t=t0
        while t<min(T,t0+d)-1: L=min(len(x),int((t0+d-t)*R)); put(B,fl(x[:L],lo=60,hi=1500,o=1),t,g*.9,.5+.08*(v%6),at=1.3,rl=1.4); t+=len(x)/R-1.3
    return B
F={'1':one,'2':two,'3':three,'4':four,'5':five,'6':six}
LV={'1':0,'2':0,'3':0,'4':1,'5':0,'6':0}
V=np.zeros(n)
for k,t in (('00',9.6),('01',None),('02',None)):
    x=np.fromfile(f'bee{k}.f32',np.float32).astype(float); t=t or tt; i=int(t*R); j=min(n,i+len(x)); 
    if k=='02' and t+len(x)/R>T-.6: break
    V[i:j]+=x[:j-i]; tt=t+len(x)/R+.45
V*=10**(-17/20)/np.sqrt((V[np.abs(V)>.01]**2).mean()); ve=np.interp(np.arange(n)/R,[0,9.0,9.6,tt-.4,tt+.8,T],[1,1,0,0,1,1])
for k in sys.argv[1:]:
    B=norm(F[k](),-22); e=np.sqrt(sosfiltfilt(butter(1,.5,fs=R,output='sos'),(B**2).mean(0)).clip(1e-8)); B=norm(B*np.clip((.08/np.maximum(e,.012)),.3,3)**.6,-22); fade=np.minimum(1,np.minimum(np.arange(n)/(1.5*R),np.arange(n)[::-1]/(2.5*R))); g=10**((-9*(1-ve))/20)
    O=B*fade*g+V; pk=np.abs(O).max(); O*=min(1,.84/pk); (O.T.astype(np.float32)).tofile(f'o{k}.f32'); (B.T.astype(np.float32)).tofile(f'b{k}.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','2','-i',f'o{k}.f32','-b:a','192k',f'o{k}.mp3']); print(k,round(pk,2),round(tt,1),flush=True)
