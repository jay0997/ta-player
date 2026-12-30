import json,re,sys,bisect
k=sys.argv[1];D=json.load(open(k+'/draft.json'));Z=json.load(open(k+'/words2.json'));W=Z['W'];T=[w[0] for w in W];nz=lambda x:re.sub(r"[^a-z0-9*]",'',x.lower())
ed={};hi=set()
for L in open(k+'/ed.txt').read().splitlines():
    if not L.strip():continue
    a,_,b=L.partition(' ');b=b.strip()
    if b.endswith('*') :hi.add(int(a));b=b[:-1].strip()
    ed[int(a)]=b
TR=set('OF THE AND A AN TO BECAUSE IS WITH FOR OR BUT THAN IN AS IF WHO WHICH AT MY YOUR THAT WAS ARE SO'.split());LD=r"^(AND|SO|BUT|YOU KNOW,?|BECAUSE|CAUSE|I MEAN,?|LIKE|NOW|HEY,|WELL,|YEAH,|UH,|OR|ACTUALLY,?) +"
out=[];IDX=[]
for i,p in enumerate(D):
    x=p[2];t=p[0]
    if i in ed:x=ed[i]
    else:
        for _ in range(3):x=re.sub(LD,'',x)
        x=re.sub(r"\b(\w+(?:'\w+)?),? \1\b",r'\1',x).replace(' -','-')
        w=x.split()
        while len(w)>2 and w[-1] in TR:w=w[:-1]
        x=' '.join(w).rstrip('.,')
    if not x or len(x.split())<2:continue
    tk=[nz(q) for q in x.split()][:3];j0=bisect.bisect_left(T,t-.05);best=(0,j0)
    for j in range(j0,min(len(W),j0+16)):
        c=0;pos=j
        if nz(W[j][2])!=tk[0]:continue
        for q in tk:
            for z in range(pos,min(len(W),pos+3)):
                if nz(W[z][2])==q:pos=z+1;c+=1;break
        if c-.01*(j-j0)>best[0]:best=(c-.01*(j-j0),j)
    t=T[best[1]] if best[1]<len(T) else t;q=[y for y in x.split()];key=nz(max(q,key=len))
    IDX.append((i,x,t));out.append([t,p[1],x,key]+([1] if i in hi else []))
out.sort();json.dump(dict(P=out,miss=[]),open(k+'/work2.json','w'));print(k,len(out),'highlighted',sum(len(p)>4 for p in out))
bad=[p[2] for p in out if len(p[2].split())>11];print('long',bad)

if len(sys.argv)>2:print(' | '.join(f'{i} {x}' for i,x,t in IDX))
