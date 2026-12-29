import os,torch,soundfile as sf
torch.set_num_threads(7)
from chatterbox.tts_turbo import ChatterboxTurboTTS as C
m=C.from_local('voicebox/turbo','cpu')
for ch,L in [('q',[('la','[chuckle] Heh... heh heh heh heh.'),('lb','[laugh] HA HA HA HA HA! HA HA HA HA HA!'),('lc','[laugh] A child?! Ha ha ha ha ha ha ha ha!')]),('k',[('kh','[grunt] HAAAH!')])]:
    m.prepare_conditionals(f'hook/ref/{ch}.wav',exaggeration=0)
    for i,t in L:
        for n in range(4):
            torch.manual_seed(31+n*13);y=m.generate(t,temperature=[.8,1.0,.9,1.1][n]).squeeze().numpy();sf.write(f'hook/vo2/{i}_{n}.wav',y,m.sr);print(i,n,round(len(y)/m.sr,2),flush=True)
