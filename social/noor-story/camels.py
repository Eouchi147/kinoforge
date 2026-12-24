import sys; sys.path.insert(0,'/tmp/art'); import cv2,numpy as np
from cut import mask
im=cv2.imread('/tmp/art/ca1.jpg'); out=[]
Y=[(375,560),(590,775),(808,990),(1022,1205),(1255,1435)]; X0=[(700,995),(1125,1425),(1565,1865),(2000,2340)]
# last row further down
Y.append((1465,1650))
for r,(y0,y1) in enumerate(Y):
    for c,(x0,x1) in enumerate(X0):
        g=im[y0:y1,x0:x1].astype(np.float32); red=g[...,2]; red=cv2.resize(red,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); out.append((r,c,red))
E=[]
for r,c,g in out:
    G=g.clip(0,255); m=mask(cv2.cvtColor(G.astype(np.uint8),8)); m=np.clip((m-.4)/.3,0,1); n,L,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8)); m*=cv2.dilate((L==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5)))
    G=cv2.GaussianBlur(G,(0,0),1.6); G=(G-G[m>.8].mean())/G[m>.8].std()*42+110; ys,xs=np.nonzero(m>.5); E.append((G,m,xs.min(),xs.max(),ys.min(),ys.max()))
hh=np.median([e[5]-e[4] for e in E]); O=np.zeros((24,520,900,2),np.uint8)
for i,(G,m,a,b,c,d) in enumerate(E):
    up=m[c:c+int((d-c)*.62)]; col=np.nonzero(up.max(0)>.5)[0]; s=440/(d-c); cx=(col.min()+col.max())/2; M=np.float32([[s,0,450-s*cx],[0,s,490-s*d]]); O[i,...,0]=cv2.warpAffine(G.astype(np.float32),M,(900,520),flags=cv2.INTER_CUBIC,borderValue=110).clip(0,255); O[i,...,1]=(cv2.warpAffine(m.astype(np.float32),M,(900,520))*255).clip(0,255)
np.savez_compressed('/tmp/art/camel.npz',c=O)
q=[cv2.resize((o[...,0]*(o[...,1]/255.)+215*(1-o[...,1]/255.)).astype(np.uint8),(300,205)) for o in O]; cv2.imwrite('/tmp/s.jpg',np.vstack([np.hstack(q[i:i+4]) for i in range(0,24,4)]))
