import json,re,difflib,bisect,sys
old=json.load(open(sys.argv[1])); slug=sys.argv[2]
norm=lambda t: re.sub(r"[^a-z0-9]",'',t.lower())
ow=old['words']; OT=[];t=0
for d in ow['dt']: t+=d; OT.append(t/100)
on=[norm(x) for x in ow['w']]
W=json.load(open(slug+'/words.json'))['w']; nn=[norm(x[2]) for x in W]; NT=[x[0]/100 for x in W]
mp={}
for a,b,n in difflib.SequenceMatcher(None,on,nn,autojunk=False).get_matching_blocks():
  for k in range(n): mp[a+k]=b+k
keys=sorted(mp); PH=[];miss=[]
for t0,s,txt,key in old['phrases']:
  toks=[norm(x) for x in txt.replace('*','u').split() if norm(x)]
  i=bisect.bisect_left(OT,t0-0.005); k=min(bisect.bisect_left(keys,i),len(keys)-1)
  est=NT[mp[keys[k]]]+(t0-OT[keys[k]]); best=None
  for j in range(len(W)):
    if abs(NT[j]-est)>60: continue
    r=difflib.SequenceMatcher(None,toks,nn[j:j+len(toks)]).ratio()
    if best is None or r>best[0]: best=(r,j)
  if best and best[0]>=0.7: j=best[1]; PH.append((round(NT[j],1),' '.join(W[x][2] for x in range(j,j+len(toks)))))
  else: miss.append((round(t0),txt))
open(slug+'/picks.py','w').write('PH=[\n'+''.join(f'({t},{json.dumps(x)}),\n' for t,x in PH)+']\n')
print('mapped',len(PH),'missed',len(miss)); [print(m) for m in miss]
