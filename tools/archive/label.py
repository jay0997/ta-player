"""Speaker labels from anchors.py (Riverside raw-clock sentence starts/ends) -> spk.json + lines.txt, same format as ep.py prep."""
import json, re, sys, difflib
slug=sys.argv[1]; D=slug+'/'
W=json.load(open(D+'words.json'))['w']; ns={}; exec(open(D+'anchors.py').read(),ns); A=ns['A']
OFF=float(sys.argv[2]) if len(sys.argv)>2 else 689
norm=lambda t: re.sub(r"[^a-z0-9]",'',t.lower())
wn=[norm(w[2]) for w in W]; T=[w[0]/100 for w in W]
def find(text, t0, lo=-240, hi=90, last=False):
    toks=[norm(x) for x in text.split() if norm(x)]
    if len(toks)<3: return None
    toks=toks[-6:] if last else toks[:7]; n=len(toks); best=(0,None)
    for j in range(len(W)-n+1):
        if not (t0+lo <= T[j] <= t0+hi): continue
        r=difflib.SequenceMatcher(None,wn[j:j+n],toks,autojunk=False).ratio()
        if r>best[0] or (r==best[0] and best[1] is not None and abs(T[j]-t0)<abs(T[best[1]]-t0)): best=(r,j)
    return (best[1], best[1]+n) if best[0]>=(0.5 if n>=5 else 0.7) else None
lab=[None]*len(W); spans=[]; miss=0; off=677
for rs,re_,s,a,b in sorted(A):
    k=0 if s=='J' else 1
    h1=find(a, rs-off, lo=-40, hi=40) or find(a, rs-off, lo=-160, hi=160)
    if h1 and len(a.split())>=5: off=0.4*off+0.6*(rs-T[h1[0]])
    h2=find(b, re_-off, lo=-60, hi=90, last=True) if b else None
    if not h1: miss+=1
    if h1 and h2 and h2[1]>h1[0] and T[h2[1]-1]-T[h1[0]]<150: spans.append((h1[0],h2[1],k))
    else:
        for h in (h1,h2):
            if h: spans.append((h[0],h[1],k))
spans.sort(key=lambda x:-(x[1]-x[0]))
for a,b,k in spans:
    for i in range(a,b): lab[i]=k
for i in range(len(lab)):
    if lab[i] is None:
        j=i-1
        while j>=0 and lab[j] is None: j-=1
        lab[i]=lab[j] if j>=0 else 0
import os
if os.path.exists(D+'ranges.py'):
    rn={}; exec(open(D+'ranges.py').read(),rn)
    for a,b,k in rn['R']:
        for i,w in enumerate(W):
            if a*100<=w[0]<b*100: lab[i]=0 if k=='J' else 1
json.dump(lab,open(D+'spk.json','w'))
L=[];cur=None
for i,w in enumerate(W):
    if cur is None or lab[i]!=cur['s'] or w[0]-cur['e']>90 or cur['n']>=24: cur={'s':lab[i],'b':w[0],'e':w[1],'t':w[2],'n':1}; L.append(cur)
    else: cur['t']+=' '+w[2]; cur['e']=w[1]; cur['n']+=1
    if re.search(r'[.?!]["\']?$',w[2]) and cur['n']>=6: cur=None
open(D+'lines.txt','w').write(''.join(f"{l['b']/100:.0f}|{'JG'[l['s']]}|{l['t']}\n" for l in L))
print('anchors',len(A),'start-missed',miss,'host',lab.count(0),'guest',lab.count(1))
