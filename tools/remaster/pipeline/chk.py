import json,sys,re
U=.01
k=sys.argv[1];d=json.load(open(k+'/data.json'));Q=d['words'];P=d['phrases']
t=0;W=[]
for a,b,c in zip(Q['dt'],Q['d'],Q['w']):
    t+=a;W.append((t*U,b,c))
nz=lambda x:re.sub(r"[^a-z0-9]",'',x.lower())
for p in P:
    w=[nz(x[2]) for x in W if p[0]-1<=x[0]<=p[0]+14]
    pos=0;miss=[]
    for q in p[2].split():
        q=nz(q)
        if '*' in p[2] and q not in w and len(q)>2:q0=[z for z in w if z[:1]==q[:1] and z[-2:]==q[-2:]];q=q0[0] if q0 else q
        try:pos=w.index(q,pos)+1
        except ValueError:miss.append(q)
    if miss:print(round(p[0]),p[2],'MISSING',miss,'|',' '.join(w[:22]))
print('-- gaps')
T=[p[0] for p in P]
for a,b in zip(T,T[1:]):
    if b-a>10.5:print(round(a),round(b),' '.join(x[2] for x in W if a+1<x[0]<b))
