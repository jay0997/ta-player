"""words.py <n> <slug> <old words json>: new Whisper words + old punctuation where the words match + speakers"""
import warnings;warnings.filterwarnings("ignore")
import json,sys,re,difflib,collections,os,numpy as np,sherpa_onnx
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
n,k,oldf=sys.argv[1:4]
nz=lambda x:re.sub(r"[^a-z0-9]",'',x.lower())
W=[[w[0],w[1],w[2].strip()] for s in json.load(open(f'/tmp/a/{n}.words.json')) for w in s if w[2].strip()]
i=1
while i<len(W):
    W[i][0]=max(W[i][0],W[i-1][0])
    if re.match(r"^([-'’&]\w|,\d|\.\d|%)",W[i][2]) and W[i][0]-W[i-1][1]<.3: W[i-1][2]+=W[i][2];W[i-1][1]=W[i][1];del W[i]
    else:i+=1
subs=json.load(open(k+'/fix.json'))['subs'] if os.path.exists(k+'/fix.json') else []
fx=set()
for a,b in subs:
    A=a.split();B=b.split();assert len(A)==len(B);c=0
    for i in range(len(W)-len(A)+1):
        if all(nz(W[i+j][2])==nz(A[j]) for j in range(len(A))):
            for j in range(len(A)):W[i+j][2]=B[j]+re.search(r'[.,?!]*$',W[i+j][2]).group(0);fx.add(i+j)
            c+=1
    print('sub',a,'->',b,c)
O=json.load(open(oldf));OW=[re.sub(r'^[-–] *','',w.strip()) for w in O['words']['w']];OS=O['words']['s']
wn=[nz(w[2]) for w in W];on=[nz(w) for w in OW]
sm=difflib.SequenceMatcher(None,wn,on,autojunk=False);lab=[None]*len(W);src=[0]*len(W)
for a,b,m in sm.get_matching_blocks():
    for j in range(m):
        if m<3 and len(wn[a+j])<4: continue
        lab[a+j]=OS[b+j];src[a+j]=1
        if a+j not in fx and re.sub(r'[^\w]','',OW[b+j]).lower()==wn[a+j]: W[a+j][2]=OW[b+j]
print('words',len(W),'matched to old',sum(src))
pd='/tmp/a/pun/sherpa-onnx-online-punct-en-2024-08-06/'
pm=sherpa_onnx.OnlinePunctuation(sherpa_onnx.OnlinePunctuationConfig(model_config=sherpa_onnx.OnlinePunctuationModelConfig(cnn_bilstm=pd+'model.onnx',bpe_vocab=pd+'bpe.vocab')))
runs=[];r=[]
for i in range(len(W)):
    if r and W[i][0]-W[i-1][1]>2: runs.append(r);r=[]
    r.append(i)
    if re.search(r'[.,?!]$',W[i][2]):runs.append(r);r=[]
runs.append(r);fixed=0
for r in runs:
    if len(r)<16: continue
    for a in range(0,len(r),50):
        c=r[a:a+50];t=[re.sub(r'[.,?!]+$','',W[i][2]).lower() for i in c];out=pm.add_punctuation_with_case(' '.join(t)).split()
        if len(out)!=len(c):continue
        for i,o in zip(c[:-1],out[:-1]):
            p=re.search(r'[.?!,]$',o)
            if p and nz(W[i][2]) not in('um','uh','a','the','to','and','my','of','with','like'):W[i][2]+=p.group(0);fixed+=1
cap=collections.Counter();low=collections.Counter()
for i,w in enumerate(W):
    if i and not re.search(r'[.?!]$',W[i-1][2]):(cap if w[2][:1].isupper() else low)[nz(w[2])]+=1
proper={q for q in cap if cap[q]>low[q]*1.5 and len(q)>2}|{'i','im','ive'}
# speakers by sentence
segs=[];c=[0]
for i in range(1,len(W)):
    if W[i][0]-W[i-1][1]>.45 or re.search(r'[.?!]$',W[i-1][2]):segs.append(c);c=[i]
    else:c.append(i)
segs.append(c)
A=np.fromfile(f'/tmp/a/{n}.f32',np.float32)
ex=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model='/tmp/a/spk.onnx',num_threads=2))
E=[];L=[];C=[]
for g in segs:
    v=[lab[i] for i in g if lab[i] is not None];f=np.mean(v) if v else .5
    L.append(int(f>.5) if v else None);C.append(max(f,1-f)*(len(v)/len(g)))
    a,b=W[g[0]][0],W[g[-1]][1];m=(a+b)/2;h=min(max((b-a)/2,.5),4);x=A[int(max(0,m-h)*16000):int((m+h)*16000)]
    s=ex.create_stream();s.accept_waveform(16000,x);s.input_finished();e=np.array(ex.compute(s));E.append(e/np.linalg.norm(e))
E=np.array(E);D=np.array([W[g[-1]][1]-W[g[0]][0] for g in segs])
tr=[i for i in range(len(segs)) if C[i]>.95 and D[i]>3];y=np.array([L[i] for i in tr]);lr=LogisticRegression(C=10,class_weight='balanced',max_iter=2000)
print('segs',len(segs),'train',len(tr),'cv',cross_val_score(lr,E[tr],y,cv=5).mean().round(3))
for _ in range(3):
    lr.fit(E[tr],[int(L[i]) for i in tr]);p=lr.predict_proba(E)[:,1];tr=[i for i in range(len(segs)) if L[i] is not None and C[i]>.9 and D[i]>2 and abs(p[i]-L[i])<.5]
S=[None]*len(W);chg=0
for i,g in enumerate(segs):
    cf=abs(p[i]-.5)*2;s=None
    if D[i]>=.9 and cf>.7:s=int(p[i]>.5)
    elif L[i] is not None:s=L[i]
    elif D[i]>=.8 and cf>.5:s=int(p[i]>.5)
    if s is not None and L[i] is not None and s!=L[i]:chg+=1
    for q in g:S[q]=s
for i in range(len(S)):
    if S[i] is None:S[i]=S[i-1] if i else 0
print('voice overrides',chg,'jay share',round(S.count(0)/len(S),2),'model marks',fixed)
for i,w in enumerate(W):
    q=nz(w[2]);new=i==0 or re.search(r'[.?!]$',W[i-1][2]) or S[i]!=S[i-1]
    if S[i]!=S[i-1] and i and not re.search(r'[.?!]$',W[i-1][2]):W[i-1][2]=re.sub(r',$','',W[i-1][2])+('.' if not re.search(r'[-–]$',W[i-1][2]) else '')
    if new or q in proper or re.match(r"i['’]",w[2]):w[2]=w[2][:1].upper()+w[2][1:]
    elif w[2][:1].isupper() and low[q]>cap[q]:w[2]=w[2][:1].lower()+w[2][1:]
if not re.search(r'[.?!]$',W[-1][2]):W[-1][2]+='.'
json.dump(dict(W=W,S=S,DUR=len(A)/16000),open(k+'/words.json','w'))
for i in range(len(W)):
    if i==len(W)-1 and nz(W[i][2])=='keep':W[i][2]='keep';W.append([W[i][1],min(W[i][1]+.5,len(A)/16000),'learning.']);S.append(S[i])
json.dump(dict(W=W,S=S,DUR=len(A)/16000),open(k+'/words.json','w'))
txt='';ls=None
for i,w in enumerate(W):
    if S[i]!=ls:txt+=f'\n[{int(w[0]//60)}:{int(w[0]%60):02d}] {"JG"[S[i]]}: ';ls=S[i]
    txt+=w[2]+' '
open(k+'/transcript.txt','w').write(txt)
