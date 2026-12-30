"""phr.py <slug>: carry the old hand-picked phrases onto the new words (by word alignment), then draft lines for the stretches between"""
import json,re,sys,difflib,bisect
k=sys.argv[1];O=json.load(open(k+'/old.json'));D=json.load(open(k+'/words2.json'));W,S=D['W'],D['S']
nz=lambda x:re.sub(r"[^a-z0-9*]",'',x.lower());t=0;OT=[]
for d in O['words']['dt']:t+=d;OT.append(t/100)
on=[nz(w) for w in O['words']['w']];wn=[nz(w[2]) for w in W];mp={}
for a,b,m in difflib.SequenceMatcher(None,on,wn,autojunk=False).get_matching_blocks():
    if m>=3:
        for j in range(m):mp[a+j]=b+j
ks=sorted(mp);P=[];miss=[]
for p in O['phrases']:
    tk=[nz(x) for x in p[2].replace(' -','-').split() if nz(x)];i=bisect.bisect_left(OT,p[0]-.02);j=bisect.bisect_left(ks,i)
    c=[ks[z] for z in(j-1,j) if 0<=z<len(ks)];z=min(c,key=lambda q:abs(q-i));g=mp[z]+(i-z);best=None
    for s in range(max(0,g-12),min(len(W),g+13)):
        if wn[s]!=tk[0]:continue
        pos=s;n=0
        for x in tk:
            for q in range(pos,min(len(W),s+len(tk)*2+4)):
                if wn[q]==x or('*' in x and re.fullmatch(x.replace('*','.'),wn[q])):pos=q+1;n+=1;break
        sc=n/len(tk)-abs(s-g)*.01
        if best is None or sc>best[0]:best=(sc,s,n/len(tk),pos)
    if best and best[2]>=.8:P.append([W[best[1]][0],S[best[1]],p[2],p[3],best[1],best[3]])
    else:miss.append(p[2])
P.sort();print(k,'kept',len(P),'of',len(O['phrases']),'miss',miss)
json.dump(P,open(k+'/oldp.json','w'))
