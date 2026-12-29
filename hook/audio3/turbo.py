# laughs, breaths, gasps and whispers in the characters' own voices (Chatterbox Turbo)
import os,sys,time,torch,soundfile as sf
torch.set_num_threads(8)
from chatterbox.tts_turbo import ChatterboxTurboTTS as C
m=C.from_local('voicebox/turbo','cpu');print('loaded',flush=True)
R={'qe':'hook/audio3/ref/q_e.wav','p':'hook/audio3/ref/p_a.wav','k':'hook/ref/k.wav'}
Q=[('ca','[chuckle] Mm hm hm hm.'),('cb','[chuckle] Heh... heh heh. A child.'),('la','[laugh] Ha ha ha ha ha! A child! Ha ha ha ha!'),('lb','[laugh] Ha ha ha ha ha ha ha!'),('ga','[gasp] Hhh!'),('br','[sigh] Hhh... [sigh] hhh...'),('wh','[whispering] Come closer. I know your name.')]
L=[(c,i,t) for c in('qe',) for i,t in Q]+[('p','br','[groan] Uhh... [sigh] hhh... hhh...'),('p','ga','[gasp] Ah!'),('p','cr','[cough] Hh... [sigh] hhh...'),('p','wh','[whispering] Do you know who I am? Kneel.'),('p','ye','[surprised] AAAAAH!'),
('k','br','[sigh] Hhh... hhh...'),('k','ga','[gasp] Hh!'),('k','kh','[angry] Hraaah!'),('k','wh','[whispering] You kneel. You kneel. Who are you?')]
last=None
for c,i,t in L:
    for n in range(3):
        f=f'hook/audio3/takes/t_{c}_{i}_{n}.wav'
        if os.path.exists(f):continue
        if c!=last:m.prepare_conditionals(R[c],exaggeration=0);last=c
        torch.manual_seed(17+n*29);t0=time.time();y=m.generate(t,temperature=[.8,1.0,.9,1.1][n]).squeeze().numpy();sf.write(f,y,m.sr);print(f,round(len(y)/m.sr,2),round(time.time()-t0),flush=True)
print('done')
