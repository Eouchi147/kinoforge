"""An engraved map of western Arabia from real height data: hachures down every slope, water lines along the coast, paper."""
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
q=np.load('/tmp/art/dem.npz'); D=q['d'].astype(np.float32); z,x0,y0=q['o']; S=1.6; D=cv2.resize(D,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); H,W=D.shape; rng=np.random.default_rng(5)
def P(lon,lat): n=2**z; return np.array([((lon+180)/360*n-x0)*256*S,((1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n-y0)*256*S])
land=(cv2.GaussianBlur(D,(0,0),3)>0).astype(np.uint8); n,L,st,_=cv2.connectedComponentsWithStats(land); 
for i in range(1,n):
    if st[i][4]<900: land[L==i]=0
n,L,st,_=cv2.connectedComponentsWithStats(1-land)
for i in range(1,n):
    if st[i][4]<9000: land[L==i]=1
G=cv2.GaussianBlur(D,(0,0),5); gx=cv2.Sobel(G,cv2.CV_32F,1,0)/8; gy=cv2.Sobel(G,cv2.CV_32F,0,1)/8; sl=np.hypot(gx,gy)
print(W,H,np.percentile(sl[land>0],[50,80,95,99]))
ink=np.zeros((H,W),np.float32); K=4
lay=np.zeros((H,W),np.uint8)
# hachures: rows of short strokes, longer and closer on the steep sides, heavier on the side away from the light
step=9; ys,xs=np.mgrid[step//2:H:step,step//2:W:step]; xs=(xs+rng.uniform(-4,4,xs.shape)).clip(0,W-1).astype(int).ravel(); ys=(ys+rng.uniform(-4,4,ys.shape)).clip(0,H-1).astype(int).ravel(); o=rng.permutation(len(xs))
for i in o:
    x,y=xs[i],ys[i]; s=sl[y,x]
    if not land[y,x] or s<4.5: continue
    ux,uy=gx[y,x]/s,gy[y,x]/s; sh=.5+.5*(-(ux*-.7+uy*-.7)); k=min(1,(s-4)/34); ln=5+13*k; a=int(60+185*min(1,.25+k)*(.35+.65*sh)); w=1 if k*sh<.42 else 2
    pts=[(x,y)]; px,py=x,y
    for _ in range(3):
        a1,b1=int(np.clip(py,0,H-1)),int(np.clip(px,0,W-1)); s1=max(sl[a1,b1],1e-3); px-=gx[a1,b1]/s1*ln/3; py-=gy[a1,b1]/s1*ln/3; pts.append((px,py))
    cv2.polylines(lay,[np.int32(np.array(pts)*8)],False,a,w,cv2.LINE_AA,3)
ink=np.maximum(ink,lay/255.)
dist=cv2.distanceTransform(1-land,cv2.DIST_L2,5); 
for i,d in enumerate(np.cumsum([5,7,8,10,12,14,17,20,24])): ink=np.maximum(ink,(np.clip(1.15-np.abs(dist-d),0,1)*(.62-.055*i)).astype(np.float32))
c=cv2.morphologyEx(land,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)); ink=np.maximum(ink,cv2.GaussianBlur(c.astype(np.float32),(0,0),.7)*.95)
wash=cv2.GaussianBlur((1-land).astype(np.float32),(0,0),14)
# paper
def N(s,a): v=cv2.resize(rng.standard_normal((int(H/s)+3,int(W/s)+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return v*a
pap=np.array([236,221,188],np.float32)/255; stain=N(500,.03)+N(160,.018)+N(40,.008)+N(2,.018)+N(6,.012)
img=pap[None,None]*(1+stain)[...,None]; img*=1-wash[...,None]*np.array([.13,.07,.05],np.float32); inkc=np.array([52,38,24],np.float32)/255
k=(ink*(.86+N(3,.12)+N(30,.06))).clip(0,1)[...,None]; img=img*(1-k)+inkc*k
im=Image.fromarray((img.clip(0,1)*255).astype(np.uint8)); T=Image.new('L',(W,H)); d=ImageDraw.Draw(T); f=lambda n,s: ImageFont.truetype(f'/tmp/art/fonts2/{n}.ttf',s)
def spaced(s,fn,x,y,sp,ang=0,al=235):
    w=sum(fn.getlength(c) for c in s)+sp*(len(s)-1); t=Image.new('L',(int(w)+80,fn.size*2)); e=ImageDraw.Draw(t); X=40
    for c in s: e.text((X,fn.size),c,font=fn,fill=al,anchor='ls'); X+=fn.getlength(c)+sp
    t=t.rotate(ang,expand=True,resample=Image.BICUBIC); T.paste(255,(int(x-t.width/2),int(y-t.height/2)),t)
rs=P(38.6,19.6); spaced('THE RED SEA',f('IMFeENit28P',92),*rs,34,-57)
ya=P(44.6,14.6); spaced('YEMEN',f('IMFeENsc28P',150),*ya,60)
ar=P(45.4,21.6); spaced('ARABIA',f('IMFeENsc28P',190),*ar,120,14)
t=np.array(T,np.float32)/255; a=np.array(im,np.float32)/255; halo=cv2.GaussianBlur((t>.3).astype(np.float32),(0,0),9).clip(0,.35)/.35*.72; base=pap*(1-.05); a=a*(1-halo[...,None])+base*halo[...,None]; a=a*(1-t[...,None])+inkc*t[...,None]
cv2.imwrite('map.jpg',(a[...,::-1]*255).clip(0,255).astype(np.uint8)); print('Makkah',P(39.826,21.4225),'Sanaa',P(44.2,15.35),'Taif',P(40.415,21.27))
cv2.imwrite('/tmp/art/_m.jpg',cv2.resize((a[...,::-1]*255).clip(0,255).astype(np.uint8),None,fx=.38,fy=.38,interpolation=cv2.INTER_AREA))
