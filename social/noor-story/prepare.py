import sys; sys.path.insert(0,'/tmp/art'); import cv2,numpy as np,math,urllib.request,concurrent.futures as cf
from cut import mask
p=cv2.imread('/tmp/art/met/266431.jpg'); R=[(227,668),(719,1144),(1190,1624),(1676,2110)]; X=[258,846,1429,2012,2590,3172]
E=[]
g=cv2.cvtColor(p,6)
for r in range(4):
    for c in range(6):
        y0,y1=R[r]; im=p[y0+3:y1,X[c]+4:X[c]+576]; im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); im=cv2.copyMakeBorder(im,0,40,0,0,cv2.BORDER_REPLICATE)
        m=mask(im); m=np.clip((m-.42)/.35,0,1); m=cv2.GaussianBlur(m,(0,0),1.2); n,L,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); k=1+np.argmax(st[1:,4]); m*=cv2.dilate((L==k).astype(np.uint8),np.ones((5,5)))
        G=cv2.cvtColor(im,6).astype(np.float32); mu,sd=G[m>.8].mean(),G[m>.8].std(); G=(G-mu)/sd*34+92; E.append((r*6+6-c,G,m))
for j,v in ((7,7),(8,6),(9,5),(10,4),(11,3),(12,2)):
    im=cv2.imread(f'/tmp/art/met/v{v}.jpg'); im=cv2.resize(im,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA); m=mask(im); m=np.clip((m-.42)/.35,0,1); n,L,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); k=1+np.argmax(st[1:,4]); m*=cv2.dilate((L==k).astype(np.uint8),np.ones((5,5))); G=cv2.cvtColor(im,6).astype(np.float32); G=(G-G[m>.8].mean())/G[m>.8].std()*34+92; E=[e for e in E if e[0]!=j]+[(j,G,m)]
for i,(n,G,m) in enumerate(E):
    pale=cv2.GaussianBlur(G,(0,0),7)>150; q,L,st,_=cv2.connectedComponentsWithStats((pale&(m>.2)).astype(np.uint8)); bad=np.isin(L,[k for k in range(1,q) if st[k][4]>1500 and st[k][1]>G.shape[0]*.4]); E[i]=(n,G,m*(1-cv2.GaussianBlur(cv2.dilate(bad.astype(np.uint8),np.ones((13,13))).astype(np.float32),(0,0),1.5)))
E.sort(key=lambda a:a[0]); 
def box(m): ys,xs=np.nonzero(m>.5); return xs.min(),xs.max(),ys.min(),ys.max()
out=np.zeros((24,1000,1400,2),np.uint8)
for i,(n,G,m) in enumerate(E):
    a,b,c,d=box(m); top=np.nonzero(m[:,:].max(1)>.5)[0][0]; body=m[top:top+int((d-top)*.45)]; bx=np.nonzero(body.max(0)>.5)[0]; cx=(bx.min()+bx.max())/2; s=800/(d-c); M=np.float32([[s,0,720-s*cx],[0,s,940-s*d]]); out[i,...,0]=cv2.warpAffine(G,M,(1400,1000),flags=cv2.INTER_CUBIC,borderValue=90).clip(0,255); out[i,...,1]=(cv2.warpAffine(m,M,(1400,1000))*255).clip(0,255)
np.savez_compressed('elephant.npz',e=out)
s=[cv2.resize((o[...,0]*(o[...,1]/255.)+200*(1-o[...,1]/255.)).astype(np.uint8),(330,236)) for o in out]; cv2.imwrite('/tmp/art/_s.jpg',np.vstack([np.hstack(s[i:i+6]) for i in range(0,24,6)]))
