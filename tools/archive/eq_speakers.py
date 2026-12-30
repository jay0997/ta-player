"""eq_speakers.py <data.json> <eq.bin>: write who is talking into byte 0 of every eq frame (1 Jay, 2 guest, 3 both)"""
import json,sys,numpy as np
W=json.load(open(sys.argv[1]))['words'];a=np.fromfile(sys.argv[2],np.uint8).reshape(-1,21);a[:,0]=0;t=0
for i,(dt,d,s) in enumerate(zip(W['dt'],W['d'],W['s'])):
    t+=dt;e=t+d
    if i+1<len(W['dt']) and W['s'][i+1]==s and W['dt'][i+1]-d<40:e=t+W['dt'][i+1]   # carry over short pauses
    a[int(t*.15):max(int(e*.15),int(t*.15)+1),0]|=s+1
a.tofile(sys.argv[2]);print('frames by speaker',np.bincount(a[:,0]))
