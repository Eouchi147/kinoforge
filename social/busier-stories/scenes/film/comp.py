"""Track the plain cream front of the box in the Muse hero clip and put the code-made label on it.
Run in a work folder holding f4/NNN.jpg (frames of the hero clip) and label.png: python3 comp.py <first> <last>.
Writes c4/NNN.png. The label follows the panel corners (convex hull of the cream region), keeps fingers on top
(cream mask as alpha), takes the clip's own shading, and gets motion blur from sub-frame samples."""
import cv2, numpy as np, sys, os
F0,F1=int(sys.argv[1]),int(sys.argv[2])   # file numbers inclusive
label=cv2.imread('label.png').astype(np.float32); LH,LW=label.shape[:2]
def order(q):
    q=np.array(q,np.float32); s=q.sum(1); d=q[:,0]-q[:,1]
    return np.array([q[np.argmin(s)],q[np.argmax(d)],q[np.argmax(s)],q[np.argmin(d)]],np.float32)  # TL TR BR BL
def pmask(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,W=im.shape[:2]
    m=((hsv[...,1]>30)&(hsv[...,1]<115)&(hsv[...,2]>175)&(hsv[...,0]>=10)&(hsv[...,0]<=28)).astype(np.uint8)
    m[int(H*.62):]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); return (lab==k).astype(np.uint8)
def quad(mask):
    cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); c=max(cs,key=cv2.contourArea)
    hull=cv2.convexHull(c); per=cv2.arcLength(hull,True)
    for eps in (0.02,0.03,0.04,0.06,0.08):
        ap=cv2.approxPolyDP(hull,eps*per,True)
        if len(ap)==4: break
    return order(ap.reshape(-1,2)) if len(ap)==4 else None
frames={}; masks={}; quads={}
for n in range(F0-1,F1+2):
    im=cv2.imread(f'f4/{n:03d}.jpg'); frames[n]=im; masks[n]=pmask(im); quads[n]=quad(masks[n])
ns=sorted(frames)
# side/bottom ratios from frames where the panel is clear of the frame edges
rl=[];rr=[]
for n in ns:
    q=quads[n]
    if q is None or q[:,1].min()<6 or q[:,0].min()<6: continue
    b=np.linalg.norm(q[2]-q[3]); rl.append(np.linalg.norm(q[0]-q[3])/b); rr.append(np.linalg.norm(q[1]-q[2])/b)
RL,RR=np.median(rl),np.median(rr); print('ratios',RL,RR,len(rl))
Q=[]
for n in ns:
    q=quads[n]
    if q is None: Q.append(None); continue
    q=q.copy()
    if q[0,1]<6 or q[1,1]<6 or q[0,0]<6:
        b=np.linalg.norm(q[2]-q[3])
        ul=(q[0]-q[3]); ul/=np.linalg.norm(ul); ur=(q[1]-q[2]); ur/=np.linalg.norm(ur)
        q[0]=q[3]+ul*RL*b; q[1]=q[2]+ur*RR*b
    Q.append(q)
for i,q in enumerate(Q):
    if q is None: Q[i]=Q[i-1]
Q=np.array(Q)   # (N,4,2)
# light temporal smoothing where motion is slow
S=Q.copy()
for i in range(1,len(Q)-1):
    v=np.abs(Q[i+1]-Q[i-1]).max()
    if v<14: S[i]=0.25*Q[i-1]+0.5*Q[i]+0.25*Q[i+1]
src=np.array([[0,0],[LW,0],[LW,LH],[0,LH]],np.float32)
os.makedirs('c4',exist_ok=True)
for i,n in enumerate(ns):
    if n<F0 or n>F1: continue
    im=frames[n].astype(np.float32); H,W=im.shape[:2]
    acc=np.zeros_like(im); K=24
    for k in range(K):
        u=(k/(K-1)-0.5)*0.6     # shutter of 0.6 frame
        q=S[i]+(S[i+1]-S[i-1])*0.5*u
        M=cv2.getPerspectiveTransform(src,q.astype(np.float32))
        acc+=cv2.warpPerspective(label,M,(W,H),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    lab=acc/K
    m=masks[n]; me=cv2.erode(m,np.ones((7,7),np.uint8)); a=cv2.GaussianBlur(me.astype(np.float32),(0,0),2.2)[...,None]
    gray=cv2.cvtColor(frames[n],cv2.COLOR_BGR2GRAY).astype(np.float32)
    ref=np.median(gray[me>0]) if me.sum()>50 else 230
    shade=np.clip(cv2.GaussianBlur(gray,(0,0),1.5)/ref,0.55,1.12)[...,None]
    tint=np.array([0.90,0.97,1.0],np.float32)   # warm lamp light, BGR
    out=im*(1-a)+(lab*shade*tint*0.96)*a
    cv2.imwrite(f'c4/{n:03d}.png',np.clip(out,0,255).astype(np.uint8))
print('done')
