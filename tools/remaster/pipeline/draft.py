import json,re,sys,collections
k=sys.argv[1];D=json.load(open(k+'/words2.json'));W,S=D['W'],D['S'];nz=lambda x:re.sub(r"[^a-z0-9']",'',x.lower().replace('’',"'"))
F=collections.Counter(nz(w[2]) for w in W)
STOP=set("a an the and so but or um uh like you know i mean yeah well right okay it's its is are was were be been to of in on at for with that this it he she they we me my your our their i'm that's there there's just really actually because cause as if then than do does did have has had will would can could not no what which who when where how all from by about up out into one some any those these them him her his".split())
LEAD=set("and so but or um uh like yeah well right okay oh cause because then actually just now".split())
C=[];c=[]
def flush():
    global c
    g=[i for i in c if nz(W[i][2]) not in('um','uh','')]
    h=[]
    for i in g:
        if h and nz(W[i][2])==nz(W[h[-1]][2]):h[-1]=i;continue
        h.append(i)
    while h and nz(W[h[0]][2]) in LEAD:h=h[1:]
    while len(h)>1 and [nz(W[q][2]) for q in h[:2]] in(['you','know'],['i','mean']):h=h[2:]
    while h and nz(W[h[-1]][2]) in STOP-{'you','it','me','not','no','all','about','out','up','that','this','them','him','her','one','know'}:h=h[:-1]
    if len(h)>1 and [nz(W[q][2]) for q in h[-2:]]==['you','know']:h=h[:-2]
    if 3<=len(h)<=10:
        sc=sum(min(3,3/(F[nz(W[i][2])]**.35)) for i in h if nz(W[i][2]) not in STOP)
        C.append((W[h[0]][0],S[h[0]],h,sc))
    elif len(h)>10:
        for a in range(0,len(h),8):
            q=h[a:a+8]
            while q and nz(W[q[0]][2]) in LEAD|{'of','to','that'}:q=q[1:]
            while q and nz(W[q[-1]][2]) in STOP-{'you','it','me','him','her','them'}:q=q[:-1]
            if len(q)>=4:C.append((W[q[0]][0],S[q[0]],q,sum(min(3,3/(F[nz(W[i][2])]**.35)) for i in q if nz(W[i][2]) not in STOP)*.8))
    c=[]
for i in range(len(W)):
    if c and (S[i]!=S[i-1] or W[i][0]-W[i-1][1]>.4):flush()
    c.append(i)
    if re.search(r'[.?!,]$',W[i][2]):flush()
flush()
def txt(h):return re.sub(r'(f)u(ck)|(sh)i(t)',lambda m:(m[1] or m[3])+'*'+(m[2] or m[4]),re.sub(r'[,.!"]+$','',' '.join(W[i][2] for i in h)).replace('"',''),flags=re.I).upper()
P=[p[:4] for p in json.load(open(k+'/oldp.json')) if p[0]>22];T=sorted(p[0] for p in P);out=[p+['o'] for p in P]
# greedy fill: best line first, none starting within 3.0 s of another
T=[p[0] for p in P]
for t,s,h,sc in sorted(C,key=lambda x:-x[3]):
    if t<22 or sc<2.2:continue
    if all(abs(t-x)>=2.9 for x in T):
        T.append(t);key=max(h,key=lambda i:(nz(W[i][2]) not in STOP,len(nz(W[i][2]))));out.append([t,s,txt(h),nz(W[key][2]),'d'])
out.sort();json.dump(out,open(k+'/draft.json','w'))
print(k,len(out),'every',round(D['DUR']/len(out),1),'biggest gap',sorted((round(b[0]-a[0]),round(a[0])) for a,b in zip(out,out[1:]))[-5:])
print('\n'.join(f"{i}{'JG'[p[1]]}{'' if p[4]=='d' else '~'} {p[2]}" for i,p in enumerate(out)))
