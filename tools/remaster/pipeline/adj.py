import json,sys,re
k=sys.argv[1];J=json.load(open(k+'/adj.json'));f=k+'/work2.json';D=json.load(open(f));P=[]
for p in D['P']:
    if p[2] in J['map']:
        if not J['map'][p[2]]:continue
        p[2]=J['map'][p[2]]
    P.append(p)
Q=json.load(open(k+'/words2.json'))['W'];nz=lambda y:re.sub(r"[^a-z0-9]",'',y.lower())
for t0,x in J['add']:
    t=[nz(q) for q in x.split()];q=[(w[0],nz(w[2])) for w in Q if t0-6<=w[0]<=t0+22]
    for i in range(len(q)):
        j=i;ok=True
        for z in t:
            m=[a for a in range(j,min(j+3,len(q))) if q[a][1]==z]
            if not m:ok=False;break
            j=m[0]+1
        if ok and q[i][1]==t[0]:P.append([q[i][0],0,x,max(t,key=len)]);break
    else:print('no',t0,x)
P.sort();D['P']=P;json.dump(D,open(f,'w'));print(len(P))
