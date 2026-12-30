import json,sys,re
k=sys.argv[1];G=float(sys.argv[2]);D=json.load(open(k+'/work.json'));W,S,P,M=D['W'],D['S'],D['P'],D['miss']
MP={'gonna':['going','to'],'wanna':['want','to'],'gotta':['got','to'],'jazz':['jaz'],'cause':['because'],'cuz':['because'],'five':['5'],'nine':['9'],'mic':['mike']}
nz=lambda x:re.sub(r"[^a-z0-9*]",'',x.lower())
seq=[]
for i,w in enumerate(W):
    for part in re.split('-',w[2]):
        for q in MP.get(nz(part),[nz(part)]):
            if q:seq.append((q,i))
def eq(a,b): return a==b or('*' in a and re.fullmatch(a.replace('*','.'),b) is not None)
left=[]
for m in M:
    tk=[q for x in re.split(r'[ -]',m[2]) for q in MP.get(nz(x),[nz(x)]) if q];best=None
    for j,(q,i) in enumerate(seq):
        if abs(W[i][0]-m[0])>14 or not eq(tk[0],q) and not(len(tk)>1 and eq(tk[1],q)):continue
        pos=j;c=0
        for x in tk:
            for z in range(pos,min(len(seq),j+len(tk)*2+3)):
                if eq(x,seq[z][0]):pos=z+1;c+=1;break
        sc=c/len(tk)-abs(W[i][0]-m[0])*.02
        if best is None or sc>best[0]:best=(sc,i,c/len(tk))
    if best and best[2]>=.7:P.append([W[best[1]][0],S[best[1]],m[2],m[3]]+m[4:])
    else:left.append(m)
P.sort();D['P']=P;D['miss']=left;json.dump(D,open(k+'/work2.json','w'));print('P',len(P),'left',[(m[0],m[2]) for m in left])
T=[p[0] for p in P]+[D['DUR']];a=W[0][0]
for b in T:
    g=[i for i,w in enumerate(W) if a+1<w[0]<b-.3]
    sp=sum(W[i][1]-W[i][0] for i in g)
    if b-a>G and sp>G*.45:
        o='';ls=None
        for i in g:
            if S[i]!=ls:o+=f' |{"JB"[S[i]]} {W[i][0]:.0f}: ';ls=S[i]
            o+=W[i][2]+' '
        print(f'[{a:.0f}-{b:.0f}]',o)
    a=b
