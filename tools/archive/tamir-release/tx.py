import json, sys, time
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4)
import numpy as np
audio = np.fromfile(sys.argv[1], dtype=np.float32)
segs, info = m.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
out = []; t0 = time.time()
for s in segs:
    out.append({'start': s.start, 'end': s.end, 'text': s.text, 'words': [[w.start, w.end, w.word] for w in s.words]})
    if len(out) % 50 == 0:
        print(f'{s.end:.0f}s done, {time.time()-t0:.0f}s elapsed', flush=True)
        json.dump(out, open(sys.argv[2] + '.part', 'w'))
json.dump(out, open(sys.argv[2], 'w')); print('DONE', len(out), flush=True)
