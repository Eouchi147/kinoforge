"""ap.py patch.txt [-w]: clear-telling corrections. Lines of the patch: '# film' then 'old english start => new english || new arabic' (no arabic = keep the old one). Keeps the number of lines and beats, prints what does not fit, and the beats that must be recorded again."""
import json,sys,re,os
D='/home/user/kinoforge/social/noor-films/scripts/'; F=None; J=None; W='-w' in sys.argv; todo={}; bad=0
def save():
    if J and W: json.dump(J,open(D+F+'.json','w'),ensure_ascii=False,indent=0)
for r in open(sys.argv[1]):
    r=r.strip()
    if not r: continue
    if r.startswith('# '):
        save(); F=r[2:].strip(); J=json.load(open(D+F+'.json')); todo[F]=set(); continue
    o,n=r.split(' => ',1); n,_,a=n.partition(' || '); hit=[tuple(map(int,o.split('.')))] if re.fullmatch(r'\d+\.\d+',o) else [(i,j) for i,b in enumerate(J['beats']) for j,l in enumerate(b) if l[0].lower().startswith(o.lower())]
    if len(hit)!=1:
        bad+=1; print('??',F,'|',o,'|',len(hit)); k=o.split()[0:3]
        for i,b in enumerate(J['beats']):
            for j,l in enumerate(b):
                if ' '.join(k).lower() in l[0].lower() or (len(k)>1 and ' '.join(k[1:]).lower() in l[0].lower()): print('     ',i,j,l[0][:90])
        continue
    i,j=hit[0]
    if i>=len(J['beats']) or j>=len(J['beats'][i]): print('??',F,o); bad+=1; continue
    l=J['beats'][i][j]
    if l[0]!=n.strip(): todo[F].add(i)
    if len(n.split())<.8*len(l[0].split()) and '-q' not in sys.argv: print('short',i,j,'|',l[0],'|',l[1],'=>',n)
    l[0]=n.strip(); l[1]=a.strip() or l[1]
    if re.search('[\u2013\u2014]|\\.\\.\\.',l[0]+l[1]): print('dash',F,n); bad+=1
save()
for f in todo:
    for i,b in enumerate((J if f==F else json.load(open(D+f+'.json')))['beats']):
        if ' '.join(l[0] for l in b).count('"')%2: print('quote',f,i)
t={k:sorted(v) for k,v in todo.items() if v}; print('films',len(t),'beats',sum(map(len,t.values())),'bad',bad,'WRITTEN' if W else '')
if W:
    P='/home/user/build/clear/todo.json'; T=json.load(open(P)) if os.path.exists(P) else {}
    for k,v in t.items(): T[k]=sorted(set(T.get(k,[]))|set(v))
    json.dump(T,open(P,'w'))
