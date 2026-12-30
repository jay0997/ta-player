import json,sys,time,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2)
for n in sys.argv[1:]:
    a=np.fromfile(n+'.f32',dtype=np.float32);t0=time.time()
    segs,_=m.transcribe(a,language='en',word_timestamps=True,beam_size=5,vad_filter=False,condition_on_previous_text=False)
    out=[]
    for s in segs:
        out.append([[w.start,w.end,w.word] for w in s.words])
        if len(out)%40==0: print(n,round(s.end),round(time.time()-t0),flush=True)
    json.dump(out,open(n+'.words.json','w'));print(n,'DONE',flush=True)
