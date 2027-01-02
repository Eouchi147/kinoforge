"""slow.py <in.mp3> <out.mp3|wav> [f]: the whole recording played at f of its speed (pitch and throat go down together, nothing is rebuilt, so nothing can sound like a vocoder)"""
import sys,subprocess,json,os
def slow(a,b,f=.92):
    subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',f'aresample=48000:resampler=soxr:precision=28,asetrate={round(48000*f)},aresample=48000:resampler=soxr:precision=28','-ac','1']+(['-b:a','192k'] if b.endswith('mp3') else [])+[b],check=True)
    j=a[:-4]+'.json'
    if os.path.exists(j) and b.endswith('mp3'):
        d=json.load(open(j)); d['words']=[[round(x/f,3),round(y/f,3),w] for x,y,w in d['words']]; d['duration']=round(d['duration']/f,2); json.dump(d,open(b[:-4]+'.json','w'))
if __name__=='__main__': slow(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else .92)
