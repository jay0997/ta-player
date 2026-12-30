import json,sys,bisect
k=sys.argv[1];D=json.load(open(k+'/words2.json'));W,S=D['W'],D['S'];T=[w[0] for w in W];f=k+'/work2.json';J=json.load(open(f));n=0
for p in J['P']:
    j=bisect.bisect_left(T,p[0]-.06);m=S[j:j+len(p[2].split())]
    s=max(set(m),key=m.count) if m else p[1]
    if s!=p[1]:n+=1;print(round(p[0]),p[2],p[1],'->',s);p[1]=s
json.dump(J,open(f,'w'));print(n)
