import json,sys,os,shutil
k,eid=sys.argv[1:3];d=json.load(open(k+'/data.json'));F=json.load(open(k+'/full.json'))
o=dict(v=1,ep=k,title=F['title']+': '+F['subtitle']+' with '+F['guest'],guest=F['guest'],host='Jay',speakers=F['speakers'],guestShort=F['guestShort'],duration=d['duration'],eq=dict(file='eq.bin',fps=15,bands=20),words=d['words'],phrases=d['phrases'],source=d['source'])
R='/home/user/ta-player/archive/'+eid;os.makedirs(R,exist_ok=True);json.dump(o,open(R+'/data.json','w'),separators=(',',':'),ensure_ascii=False);shutil.copy(k+'/eq.bin',R)
