import sys,glob,torch,numpy as np,soundfile as sf,parselmouth,librosa
torch.set_num_threads(2)
from faster_whisper import WhisperModel
import distillmos
w=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2); mos=distillmos.ConvTransformerSQAModel(); mos.eval()
for f in sys.argv[1:]:
    x,s=sf.read(f); x=x if x.ndim==1 else x.mean(1); y=librosa.resample(x.astype(np.float32),orig_sr=s,target_sr=16000)
    with torch.no_grad(): q=float(mos(torch.tensor(y)[None]))
    p=parselmouth.Sound(x,s).to_pitch(pitch_floor=55,pitch_ceiling=350).selected_array['frequency']; p=p[p>0]
    lang=('en',); t=[' '.join(z.text for z in w.transcribe(y,language=l,beam_size=5)[0]) for l in lang]
    print(f.split('/')[-1],'mos %.2f f0 %d (%d-%d) dur %.1f'%(q,np.median(p),*np.percentile(p,[10,90]),len(x)/s),'|',' || '.join(t),flush=True)
