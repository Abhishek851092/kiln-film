import os,time,torch,soundfile as sf
torch.set_num_threads(6)
from chatterbox.tts_turbo import ChatterboxTurboTTS as C
m=C.from_local('voicebox/turbo','cpu')
for ch,L in [('q',[('ql','[laugh] Ha ha ha ha ha!'),('ql2','[chuckle] Hm hm. Ha ha ha.'),('qg','[gasp] Ah!')]),('p',[('pg','[gasp] Oh!'),('py','Aaaaaah!'),('pn','[groan] Ugh.')])]:
    m.prepare_conditionals(f'hook/ref/{ch}.wav',exaggeration=0)
    for i,t in L:
        for n in range(3):
            f=f'hook/vo/{i}_{n}.wav'
            if os.path.exists(f):continue
            torch.manual_seed(5+n*11);y=m.generate(t,temperature=[.8,.95,.7][n]).squeeze().numpy();sf.write(f,y,m.sr);print(f,round(len(y)/m.sr,2),flush=True)
print('done')
