import json,re,sys
slug=sys.argv[1]; S=json.load(open(f'{slug}/rv.json'))['sentences']
STOP=set("a an the and but or so to of in on at for with is are was were be been am i you he she it we they me him her us them my your his our their this that these those just like yeah um uh oh okay ok right really very kind sort know mean think gonna wanna got get go going do does did have has had not no yes there here what when where how why who which if then than as about from up out all can could would should will one thing things stuff lot little bit too also even well because cause".split())
out=[]
for s in S:
    t0=s['playableStartMs']/1000; t1=s['playableEndMs']/1000; words=s['text'].replace('~','').split(); n=len(words)
    if not n: continue
    # split into clauses at punctuation
    cl=[];cur=[];idx=0
    for i,w in enumerate(words):
        cur.append((i,w))
        if re.search(r'[.,?!;:]$',w): cl.append(cur);cur=[]
    if cur: cl.append(cur)
    for c in cl:
        if not 4<=len(c)<=10: continue
        toks=[re.sub(r"[^a-z']","",w.lower()) for _,w in c]
        content=[x for x in toks if x and x not in STOP and len(x)>2]
        if len(content)<2: continue
        if sum(1 for x in toks if x in('um','uh','like','yeah'))>1: continue
        score=len(content)/len(c)+0.05*len(content)
        t=t0+(t1-t0)*c[0][0]/n
        txt=' '.join(w for _,w in c).strip(' ,;:')
        out.append((t,score,s['speaker'],txt))
out.sort()
pick=[];W=11
i=0
while i<len(out):
    win=[o for o in out if out[i][0]<=o[0]<out[i][0]+W]
    b=max(win,key=lambda o:o[1]); pick.append(b)
    i=next((k for k,o in enumerate(out) if o[0]>=b[0]+W*0.6),len(out))
for t,sc,sp,txt in pick: print(f"{t:.0f}|{'J' if sp=='speaker-0' else 'G'}|{txt}")
