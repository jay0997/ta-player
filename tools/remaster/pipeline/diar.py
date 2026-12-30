import warnings;warnings.filterwarnings("ignore")
import sys,json,re,numpy as np,sherpa_onnx
n,k=sys.argv[1:3];A=np.fromfile(f'/tmp/a/{n}.f32',np.float32);H=.4;Wn=1.6
ex=sherpa_onnx.SpeakerEmbeddingExtractor(sherpa_onnx.SpeakerEmbeddingExtractorConfig(model='/tmp/a/spk.onnx',num_threads=2))
E=[]
for c in np.arange(0,len(A)/16000,H):
    x=A[int(max(0,c-Wn/2)*16000):int((c+Wn/2)*16000)];s=ex.create_stream();s.accept_waveform(16000,x);s.input_finished();e=np.array(ex.compute(s));E.append(e/(np.linalg.norm(e)+1e-9))
np.save(k+'/emb.npy',np.array(E))
