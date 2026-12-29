# several acted takes of every line; resumable. usage: takes.py <characters>
import sys,os,time,torch,soundfile as sf
torch.set_num_threads(7)
from chatterbox.tts import ChatterboxTTS as C
J=[('q1','q_b q_c',"Who threw you here? Answer me. Who threw you?",.6,.45),('q2','q_b q_c',"No... no, it can't be. It's still alive.",.75,.4),('q3','q_b q_c',"Look at me. What is its name? What is its name?",.8,.4),
('q4','q_b q_c',"There is only one I can call. Nobody! Nobody!",.9,.35),('q5','q_b q_c',"Go, and ask. Go and ask.",.55,.4),
('p1','p_a',"A child... It was just a child. A child.",.65,.4),('p2','p_a',"I... I don't know. Nobody knows.",.8,.4),('r1','p_a',"How dare you. Do you know who I am?",.7,.45),('r2','p_a',"Kneel, boy. I said kneel! Kneel!",.8,.4),
('k1','k',"You hit children. That is who you are.",.6,.45),('k2','k',"No. No, you kneel.",.6,.45)]
L=[(i+'_'+r[-1],r,t,e,c) for i,R,t,e,c in J for r in R.split()]
import gc,torch.nn as nn
m=C.from_local('voicebox/cb','cpu');gc.collect();print('loaded',flush=True);NT=int(sys.argv[1]);w=sorted({l[1] for l in L})
Q=[];real=m.s3gen.inference;wm=m.watermarker.apply_watermark;got={}
def hold(**k):got.update(k);return torch.zeros(1,2400),None
m.s3gen.inference=hold;m.watermarker.apply_watermark=lambda y,**k:y
for ch in w:
    todo=[(n,)+l for n in range(NT) for l in L if l[1]==ch and not os.path.exists(f'hook/audio3/takes/{l[0]}_{n}.wav')]
    if not todo:continue
    m.prepare_conditionals('hook/ref/k.wav' if ch=='k' else f'hook/audio3/ref/{ch}.wav',exaggeration=.5)
    for n,i,s,t,ex,cf in todo:
        torch.manual_seed(100+n*7);t0=time.time();got.clear();m.generate(t,exaggeration=ex*[1,1.25,.8,1.1][n],cfg_weight=cf,temperature=[.7,.8,.75,.9][n]);Q.append((f'hook/audio3/takes/{i}_{n}.wav',dict(got)));print('acted',i,n,round(time.time()-t0),flush=True)
del m.t3;gc.collect();print('now the voice',flush=True)
for f,k in Q:                                   # same voice stage and same inaudible AI watermark as the normal path
    t0=time.time()
    with torch.inference_mode():y=real(**k)[0].squeeze(0).detach().cpu().numpy()
    y=wm(y,sample_rate=m.sr);sf.write(f,y,m.sr);print(f,round(len(y)/m.sr,2),'s took',round(time.time()-t0),flush=True)
print('done')
