import numpy as np, sys, gzip, base64
pcm = np.fromfile(sys.argv[1], dtype=np.float32); SR=16000; N=1024; hop=SR/15; F=int(len(pcm)//hop); B=20; G=1.7
edges=[round(60*(7500/60)**(b/B)*N/SR) for b in range(B+1)]
win=0.5-0.5*np.cos(2*np.pi*np.arange(N)/N)
pad=np.concatenate([pcm,np.zeros(N,np.float32)])
idx=(np.floor(np.arange(F)*hop).astype(int))[:,None]+np.arange(N)[None,:]
db=np.zeros((F,B))
for s in range(0,F,4000):
    X=np.fft.fft(pad[idx[s:s+4000]]*win,axis=1); P=np.abs(X)**2
    for b in range(B):
        lo=edges[b]; hi=max(edges[b+1],lo+1); db[s:s+4000,b]=10*np.log10(P[:,lo:hi].sum(1)/(hi-lo)+1e-10)
out=np.zeros((F,21),np.uint8)
for b in range(B):
    col=db[:,b]; srt=np.sort(col); lo=srt[int(F*0.05)]; hi=srt[int(F*0.99)]
    out[:,1+b]=np.clip(np.round(255*np.clip((col-lo)/((hi-lo) or 1),0,1)**G),0,255)
open(sys.argv[2],'w').write(base64.b64encode(gzip.compress(out.tobytes())).decode()); print('frames',F)
