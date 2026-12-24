import onnxruntime as ort,numpy as np,cv2,sys
S=ort.InferenceSession('/tmp/art/isnet.onnx',providers=['CPUExecutionProvider'])
def mask(im):
    x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32); x=x/max(x.max(),1)-.5; y=S.run(None,{S.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; y=(y-y.min())/(y.max()-y.min()); return cv2.resize(y,im.shape[1::-1],interpolation=cv2.INTER_CUBIC).clip(0,1)
if __name__=='__main__':
    p=cv2.imread('/tmp/art/met/266431.jpg'); print(p.shape); g=cv2.cvtColor(p,6); cv2.imwrite('/tmp/art/_p.jpg',p[150:1300,150:2100]); 
    out=[]
    for i in range(2,8):
        im=cv2.imread(f'/tmp/art/met/v{i}.jpg'); m=mask(im); out.append(cv2.resize((im*m[...,None]+np.array([60,160,60])*(1-m[...,None])).astype(np.uint8),(800,600)))
    cv2.imwrite('/tmp/art/_s.jpg',np.vstack([np.hstack(out[:3]),np.hstack(out[3:])]))
