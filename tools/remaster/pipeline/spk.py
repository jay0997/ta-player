import warnings;warnings.filterwarnings("ignore")
import json,sys,re,numpy as np
from sklearn.linear_model import LogisticRegression
k=sys.argv[1];D=json.load(open(k+'/words.json'));W=D['W'];S0=np.array(D['S']);E=np.load(k+'/emb.npy');H=.4
t=np.array([(w[0]+w[1])/2 for w in W]);c=np.arange(len(E))*H
tr=[];y=[]
if len(sys.argv)>2:   # no usable old speaker labels: cluster the voices, and pick Jay by voice from an episode already done
    from sklearn.cluster import KMeans
    R=json.load(open('tapanga/words2.json'));Er=np.load('tapanga/emb.npy');j=[int((w[0]+w[1])/2/H) for w,q in zip(R['W'],R['S']) if q==0];jc=Er[j].mean(0);jc/=np.linalg.norm(jc)
    talk=[i for i,x in enumerate(c) if ((t>x-.8)&(t<x+.8)).sum()>=4]
    km=KMeans(2,n_init=10,random_state=0).fit(E[talk]);C2=km.cluster_centers_/np.linalg.norm(km.cluster_centers_,axis=1,keepdims=True);cj=C2@jc;J=int(cj.argmax());print('likeness to Jay',cj.round(2),'sizes',np.bincount(km.labels_))
    m=E[talk]@C2.T;mg=m[:,J]-m[:,1-J];q=np.abs(mg)>np.quantile(np.abs(mg),.35)
    tr=[talk[i] for i in range(len(talk)) if q[i]];y=[int(mg[i]<0) for i in range(len(talk)) if q[i]]
else:
  for i,x in enumerate(c):
    m=(t>x-2)&(t<x+2)
    if m.sum()>=8 and S0[m].min()==S0[m].max():tr.append(i);y.append(S0[m][0])
tr=np.array(tr);y=np.array(y);X=E[tr]
for _ in range(4):
    lr=LogisticRegression(C=3,class_weight='balanced',max_iter=3000).fit(X,y);p=lr.predict_proba(E[tr])[:,1];keep=abs(p-y)<.5;print('clean windows',len(tr),'agree',keep.mean().round(3));X=E[tr[keep]];y2=y[keep];lr=LogisticRegression(C=3,class_weight='balanced',max_iter=3000).fit(X,y2);tr=tr[keep];y=y2
sc=lr.decision_function(E)/2
def em(a,b):
    j=np.arange(max(0,int((a-.3)/H)),min(len(E),int((b+.3)/H)+2));w=np.exp(-((c[j]-(a+b)/2)/.5)**2);return (sc[j]*w).sum()/w.sum()
e=np.clip([em(w[0],w[1]) for w in W],-3,3)
cost=np.zeros((len(W),2));bk=np.zeros((len(W),2),int);cost[0]=[-(-e[0]),-e[0]]
for i in range(1,len(W)):
    g=W[i][0]-W[i-1][1];q=W[i-1][2];sw=5.5
    if re.search(r'[.?!]$',q):sw=2
    elif re.search(r',$',q):sw=4
    if g>.35:sw-=1.5
    if g>.8:sw-=.5
    for s in(0,1):
        a,b=cost[i-1][s],cost[i-1][1-s]+max(sw,.5);bk[i][s]=s if a<=b else 1-s;cost[i][s]=min(a,b)+(-e[i] if s else e[i])*.5
S=[int(cost[-1].argmin())]
for i in range(len(W)-1,0,-1):S.append(int(bk[i][S[-1]]))
S=S[::-1]
# snap switch to nearest sentence end/pause within 2 words
for i in range(2,len(W)-2):
    if S[i]!=S[i-1]:
        def good(j):return bool(re.search(r'[.?!]$',W[j-1][2]))+ (W[j][0]-W[j-1][1]>.3)
        b=max(range(i-2,i+3),key=lambda j:(good(j),-abs(j-i)))
        if good(b)>good(i) and all(S[z]==S[i] for z in range(i,min(len(S),i+3))) and all(S[z]==S[i-1] for z in range(max(0,i-3),i)):
            for z in range(b,i):S[z]=S[i]
            old=S[i-1]
            for z in range(i,b):S[z]=old
print(k,'changed',sum(a!=b for a,b in zip(S,D['S'])),'jay',round(S.count(0)/len(S),2),'turns',sum(a!=b for a,b in zip(S,S[1:])))
for i,w in enumerate(W):
    if i and S[i]!=S[i-1]:
        if not re.search(r'[.?!]$',W[i-1][2]):W[i-1][2]=W[i-1][2].rstrip(',')+'.'
        w[2]=w[2][:1].upper()+w[2][1:]
D['S']=S;json.dump(D,open(k+'/words2.json','w'))
txt='';ls=None
for i,w in enumerate(W):
    if S[i]!=ls:txt+=f'\n[{int(w[0]//60)}:{int(w[0]%60):02d}] {"JG"[S[i]]}: ';ls=S[i]
    txt+=w[2]+' '
open(k+'/transcript.txt','w').write(txt)
