# gen.py jobs.json : text-to-image / image-edit with FLUX.2 klein 4B on this CPU. jobs: [{id,prompt,w,h,seed,ref?}]
import torch,json,sys,time,os,gc
from diffusers import Flux2KleinPipeline
from PIL import Image
torch.set_num_threads(int(os.environ.get('TH','4'))); D='/root/paint/m/flux2'; J=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True); J=[j for j in J if not os.path.exists(f"{O}/{j['id']}.png")]
if not J: print('nothing to do'); sys.exit()
t=time.time(); P=Flux2KleinPipeline.from_pretrained(D,torch_dtype=torch.bfloat16,transformer=None,vae=None); E={}
with torch.inference_mode():
    for j in J: E[j['id']]=P.encode_prompt(prompt=j['prompt'],device='cpu',num_images_per_prompt=1,max_sequence_length=512)[0]
print('encoded %d in %.0f s'%(len(J),time.time()-t),flush=True); del P; gc.collect(); t=time.time()
P=Flux2KleinPipeline.from_pretrained(D,torch_dtype=torch.bfloat16,text_encoder=None,tokenizer=None); print('loaded %.0f s'%(time.time()-t),flush=True)
with torch.inference_mode():
    for j in J:
        t=time.time(); kw={}
        if j.get('ref'): kw['image']=[Image.open(r).convert('RGB') for r in (j['ref'] if isinstance(j['ref'],list) else [j['ref']])]
        im=P(prompt_embeds=E[j['id']],width=j.get('w',1344),height=j.get('h',768),num_inference_steps=j.get('steps',4),guidance_scale=1.0,generator=torch.Generator('cpu').manual_seed(j.get('seed',1)),**kw).images[0]; im.save(f"{O}/{j['id']}.png"); print(j['id'],im.size,'%.0f s'%(time.time()-t),flush=True)
print('ALLDONE')
