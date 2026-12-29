# laughs, breaths, gasps and whispers in the characters' own voices (Chatterbox Turbo)
import os,sys,time,torch,soundfile as sf
torch.set_num_threads(8)
from chatterbox.tts_turbo import ChatterboxTurboTTS as C
m=C.from_local('voicebox/turbo','cpu');print('loaded',flush=True)
R={'qe':'hook/audio3/ref/q_e.wav','p':'hook/audio3/ref/p_a.wav','k':'hook/ref/k.wav'}
Q=[('lx','[happy] [laugh] Ah ha ha ha ha! Ha ha ha ha ha!'),('ly','[laugh] Oh... ha ha ha ha! [laugh] HA HA HA HA!'),('cx','[chuckle] Hm hm hm hm hm.'),('bx','[fear] [gasp] Hhh... [sigh] hhh...')]
L=[(c,i,t) for i,t in Q for c in ('qe',)]+[('k','bx','[sniff] [sigh] Hhh...'),('p','bx','[angry] [sigh] Hhh! Hmph.'),('p','yx','[fear] AAAH! AAAAH! No!'),(
'k','kx','[angry] YAAAH!')]
last=None
for c,i,t in L:
    for n in range(4):
        f=f'hook/audio3/takes/t_{c}_{i}_{n}.wav'
        if os.path.exists(f):continue
        if c!=last:m.prepare_conditionals(R[c],exaggeration=0);last=c
        torch.manual_seed(17+n*29);t0=time.time();y=m.generate(t,temperature=[.8,1.0,.9,1.1][n]).squeeze().numpy();sf.write(f,y,m.sr);print(f,round(len(y)/m.sr,2),round(time.time()-t0),flush=True)
print('done')
