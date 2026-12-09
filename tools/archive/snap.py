# snap draft phrases (Riverside text, rough times) onto Whisper words -> picks.py
import json,re,sys,difflib
s=sys.argv[1]; W=json.load(open(f'{s}/words.json'))['w']; D=json.load(open(f'{s}/draft.json'))
norm=lambda t:re.sub(r"[^a-z0-9]","",t.lower()); wn=[norm(w[2]) for w in W]; T=[w[0]/100 for w in W]
out=[];miss=[]
for t,txt in D:
    toks=[norm(x) for x in txt.split() if norm(x)]; n=len(toks); best=(0,None)
    for j in range(len(W)):
        if abs(T[j]-t)>60: continue
        for L in (n-1,n,n+1):
            seg=wn[j:j+L]; r=difflib.SequenceMatcher(None,toks,seg).ratio()
            if r>best[0]: best=(r,j,L)
    if best[0]>=0.7:
        r,j,L=best; words=' '.join(W[k][2] for k in range(j,j+L)); out.append((round(T[j],1),words))
    else: miss.append((t,txt,round(best[0],2)))
with open(f'{s}/picks.py','w') as f:
    f.write('PH=[\n'+''.join(f'({a},{json.dumps(b)}),\n' for a,b in out)+']\n')
print(s,'snapped',len(out),'missed',len(miss)); [print(' ',m) for m in miss]
