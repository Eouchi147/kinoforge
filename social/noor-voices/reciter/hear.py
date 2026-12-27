"""Hear one reciter's chapter (or a window of it), cut at his pauses, and say which words each piece holds. hear.py <chapter> [from] [to]"""
import sys; sys.path.insert(0,'/home/user/build/reciter'); import json,numpy as np,sherpa_onnx,time
from align import load
D='/home/user/build/asr/sherpa-onnx-whisper-turbo/'
def rec(threads=4):
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='ar',task='transcribe',num_threads=threads)
def pieces(x,gap=.28,most=26):
    n=320; e=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-7); v=e>np.percentile(e,90)-27; out=[]; i=0; N=len(v)
    while i<N:
        if not v[i]: i+=1; continue
        j=i; last=i
        while j<N and j-last<=gap/.02:
            if v[j]: last=j
            j+=1
        if (last-i)*.02>.15: out.append([i*.02,last*.02+.02])
        i=j
    return out
if __name__=='__main__':
    ch=int(sys.argv[1]); a=float(sys.argv[2]) if len(sys.argv)>2 else 0; b=float(sys.argv[3]) if len(sys.argv)>3 else None
    x=load(f'/home/user/build/aaqib/{ch:03}.m4a',a or None,b-a if b else None); R=rec(); t0=time.time()
    for s,e in pieces(x):
        st=R.create_stream(); st.accept_waveform(16000,x[max(0,int(s*16000)-3200):int(e*16000)+3200]); R.decode_stream(st); print(round(a+s,2),round(a+e,2),st.result.text)
    print('took',round(time.time()-t0,1),'for',round(len(x)/16000,1))
