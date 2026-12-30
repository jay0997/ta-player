import json,sys,re
k=sys.argv[1];D=json.load(open(k+'/words2.json'));W,S=D['W'],D['S'];nz=lambda x:re.sub(r"[^a-z0-9&]",'',x.lower())
for L in open(k+'/fix2.txt').read().splitlines():
    a,b=L.split('|');A=a.split();B=b.split();assert len(A)==len(B),L;c=0
    for i in range(len(W)-len(A)+1):
        if all(nz(W[i+j][2])==nz(A[j]) for j in range(len(A))):
            c+=1
            for j in range(len(A)):
                p=re.search(r'[.,?!]*$',W[i+j][2]).group(0);forced=nz(A[j])==nz(B[j]) or re.search(r'[.,?!]$',B[j]);W[i+j][2]=B[j] if re.search(r'[.,?!]$',B[j]) or re.search(r'[.,?!]$',A[j]) else B[j]+p
    if not c:print('  no match:',a)
i=0
while i<len(W):
    if W[i][2].startswith('~'):
        W[i-1][1]=W[i][1];W[i-1][2]=W[i-1][2].rstrip('.,?!')+(re.search(r'[.,?!]*$',W[i][2]).group(0));del W[i];del S[i]
    else:i+=1
if k=='tapanga':
    for i,w in enumerate(W):
        if 32.5<w[0]<35.6 and nz(w[2]) in('i','am','great','how','are','you'):S[i]=1
        if 30<w[0]<32.8 and nz(w[2])in('how','you','doing','are'):S[i]=0
for i,w in enumerate(W): w[2]=re.sub(r'\bUm\b(?=$)','Um,',w[2])
w0=W[0][0]
P=[p for p in json.load(open(k+'/work2.json'))['P'] if p[0]>21.5];T=[w[0] for w in W]
import bisect
for t,txt,key in json.load(open(k+'/fix.json'))['adds']:
    f=nz(txt.split()[0]);c=[i for i,w in enumerate(W) if nz(w[2])==f and abs(w[0]-t)<4]
    if not c:print('  NO',txt);continue
    P.append([W[min(c,key=lambda i:abs(W[i][0]-t))][0],0,txt,key])
for p in P:
    i=min(range(max(0,bisect.bisect(T,p[0])-2),min(len(T),bisect.bisect(T,p[0])+2)),key=lambda i:abs(T[i]-p[0]));j=S[i:i+max(1,len(p[2].split())//2+1)];p[1]=int(sum(j)*2>len(j))
ix=lambda word:next(w[0] for w in W[:30] if nz(w[2]).startswith(word))
P+=[[w0,0,'WELCOME TO THE TRAGEDY ACADEMY','welcome'],[ix('created'),0,'CREATED TO BRIDGE SOCIETAL DIVIDES','bridge'],[ix('judgment'),0,'JUDGMENT FREE ZONE','judgment'],[ix('candor'),0,'CANDOR AND HUMOR','candor']]
for p in P:p[2]=p[2].replace('JUST JAZ ','JUST JAZZ ').replace('ASSHOLE','A*SHOLE')
P.sort();q=[]
for p in P:
    if q and p[0]-q[-1][0]<.9 and len(p)<5:continue
    q.append([round(p[0],2)]+p[1:])
P=q;dt=[];last=0;d=[]
for a,b,w in W:x=round(a*100);dt.append(x-last);last=x;d.append(max(4,round((b-a)*100)))
F=json.load(open(k+'/full.json'))
json.dump(dict(speakers=F['speakers'],duration=round(D['DUR'],3),words=dict(dt=dt,d=d,s=S,w=[w[2] for w in W]),phrases=P,source='release Dec 2026: Whisper large-v3-turbo word timings on the published full-quality episode audio; speakers matched by voice'),open(k+'/data.json','w'),ensure_ascii=False,separators=(',',':'))
g=[(round(b[0]-a[0]),round(a[0])) for a,b in zip(P,P[1:])]
print(k,'words',len(W),'phrases',len(P),'every',round(D['DUR']/len(P),1),'highlighted',[p[2] for p in P if len(p)>4],'gaps',sorted(g)[-4:],'max word gap',max((round(W[i][0]-W[i-1][1]),round(W[i][0])) for i in range(1,len(W))))
open(k+'/phrases.txt','w').write('\n'.join(f'{p[0]:.1f} {"JG"[p[1]]} {p[2]}{" *" if len(p)>4 else ""}' for p in P))
