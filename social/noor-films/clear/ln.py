import json,sys
for n in sys.argv[1:]:
    J=json.load(open('/home/user/kinoforge/social/noor-films/scripts/'+n+'.json')); print('##',n)
    for i,b in enumerate(J['beats']): print(i,' ¦ '.join(l[0]+(' ['+l[1]+']' if len(l)>1 and not l[0] else '') for l in b))
