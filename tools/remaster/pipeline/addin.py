import json,sys
k=sys.argv[1];drop=set(map(int,open(k+'/adddrop.txt').read().split()));ed={int(a):b for a,b in (l.split(' ',1) for l in open(k+'/added.txt').read().splitlines() if l)}
D=json.load(open(k+'/work2.json'));A=json.load(open(k+'/add.json'))
for i,p in enumerate(A):
    if i in drop:continue
    p[2]=ed.get(i,p[2]);D['P'].append(p)
D['P'].sort();json.dump(D,open(k+'/work2.json','w'));print(k,len(D['P']))
