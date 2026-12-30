"""merge.py <n> <slug> <oldwords.json> <phrases.json|-> : new words + speakers + retimed phrases"""
import warnings;warnings.filterwarnings("ignore")
import json,sys,re,numpy as np,sherpa_onnx
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
n,slug,oldf,phf=sys.argv[1:5]
W=[w for s in json.load(open(f'/tmp/a/{n}.words.json')) for w in s]
W=[[a,b,w.strip()] for a,b,w in W if w.strip()]
for i in range(1,len(W)): W[i][0]=max(W[i][0],W[i-1][0])
A=np.fromfile(f'/tmp/a/{n}.f32',np.float32);DUR=len(A)/16000
O=json.load(open(oldf));t=0;OT=[]
for d in O['words']['dt']:t+=d;OT.append(t/100)
OT=np.array(OT);OS=np.array(O['words']['s'])
segs=[];cur=[0]
for i in range(1,len(W)):
    if W[i][0]-W[i-1][1]>0.35 or re.search(r'[.?!]$',W[i-1][2]) or W[i][0]-W[cur[0]][0]>12: segs.append(cur);cur=[i]
    else:cur.append(i)
segs.append(cur)
ex=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model='/tmp/a/spk.onnx',num_threads=4))
E=[];L=[];C=[]
for g in segs:
    a,b=W[g[0]][0],W[g[-1]][1];m=(OT>=a-.05)&(OT<=b+.05);k=m.sum();lab=None
    if k>=max(1,.5*len(g)): f=OS[m].mean();lab=int(f>.5);C.append(max(f,1-f))
    else:C.append(0)
    L.append(lab)
    c=(a+b)/2;h=max((b-a)/2,.6);x=A[int(max(0,c-h)*16000):int((c+h)*16000)];s=ex.create_stream();s.accept_waveform(16000,x);s.input_finished();v=np.array(ex.compute(s));E.append(v/np.linalg.norm(v))
E=np.array(E);D=np.array([W[g[-1]][1]-W[g[0]][0] for g in segs])
tr=[i for i in range(len(segs)) if C[i]>.95 and D[i]>1.5]
y=np.array([L[i] for i in tr]);lr=LogisticRegression(C=10,class_weight='balanced',max_iter=2000)
print('segs',len(segs),'train',len(tr),'cv',cross_val_score(lr,E[tr],y,cv=5).mean().round(3));lr.fit(E[tr],y)
# clean mislabeled training segments once
p=lr.predict_proba(E)[:,1];keep=[i for i in tr if abs(p[i]-L[i])<.5];lr.fit(E[keep],[L[i] for i in keep]);p=lr.predict_proba(E)[:,1]
S=[None]*len(W);chg=0;un=0
for i,g in enumerate(segs):
    conf=abs(p[i]-.5)*2
    if D[i]>=1 and conf>.6: s=int(p[i]>.5)
    elif L[i] is not None: s=L[i]
    else: s=int(p[i]>.5);un+=1
    if L[i] is not None and s!=L[i]: chg+=1;(D[i]>3 and print('  voice says',s,'old',L[i],round(W[g[0]][0]),' '.join(W[k][2] for k in g)[:90]))
    for k in g:S[k]=s
print('changed by voice',chg,'short+unlabeled',un,'words',len(W),'old words',len(OT),'share jay',S.count(0)/len(S))
nz=lambda x:re.sub(r"[^a-z0-9]",'',x.lower());wn=[nz(w[2]) for w in W];T=np.array([w[0] for w in W])
P=[];miss=[]
if phf!='-':
    for t0,s,txt,key,*hi in json.load(open(phf)):
        tk=[nz(x) for x in txt.split() if nz(x)];lo,hj=np.searchsorted(T,[t0-8,t0+14]);best=None
        for j in range(lo,hj):
            if wn[j]!=tk[0] and (len(tk)<2 or wn[j]!=tk[1]):continue
            win=wn[j:j+int(len(tk)*1.8)+4];q=0;pos=0
            for x in tk:
                if x in win[pos:]: pos=win.index(x,pos)+1;q+=1
            sc=q/len(tk)-abs(T[j]-t0)*.02
            if best is None or sc>best[0]:best=(sc,j,q/len(tk))
        if best and best[2]>=.7:P.append([round(float(T[best[1]]),2),S[best[1]],txt,key]+hi)
        else:miss.append([t0,s,txt,key]+hi)
P.sort();json.dump(dict(W=W,S=S,P=P,miss=miss,DUR=DUR),open(f'{slug}/work.json','w'))
print('phrases kept',len(P),'missed',len(miss));[print('  MISS',m) for m in miss[:60]]
