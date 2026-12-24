import sys, zipfile, io, re, os, time, urllib.request
U='https://zenodo.org/api/records/1442513/files/VocalSet11.zip/content'
class F(io.RawIOBase):
    def __init__(s): s.p=0; s.n=2077243579; s.c={}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def read(s,k=-1):
        k=s.n-s.p if k<0 else min(k,s.n-s.p); B=1<<20; out=b''
        while len(out)<k:
            b,o=divmod(s.p+len(out),B)
            if b not in s.c:
                if len(s.c)>30: s.c.pop(next(iter(s.c)))
                for t in range(5):
                    try:
                        r=urllib.request.urlopen(urllib.request.Request(U,headers={'User-Agent':'python-urllib/3','Range':f'bytes={b*B}-{min(s.n,(b+1)*B)-1}'}),timeout=60); assert r.status==206,r.status; s.c[b]=r.read(); break
                    except Exception as e:
                        if t==4: raise
                        time.sleep(3*(t+1))
            out+=s.c[b][o:o+k-len(out)]
        s.p+=k; return out
z=zipfile.ZipFile(F())
if sys.argv[1]=='ls': open('/tmp/bg/ls.txt','w').write('\n'.join(f'{q.file_size//1000}k|{q.filename}' for q in z.infolist() if q.filename.endswith('.wav') and '__MACOSX' not in q.filename))
else:
    for f in open(sys.argv[1]).read().split('\n'):
        if f: d='/tmp/bg/v/'+os.path.basename(f); os.path.exists(d) or open(d,'wb').write(z.read(f)); print(d,flush=True)
