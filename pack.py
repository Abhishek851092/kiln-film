import json,os,zipfile,subprocess,sys
C='..';shots=json.load(open('shots.json'));T=json.load(open('tr/times.json'));N={'n':'Narrator','d':'Duke','k':'Kiln','t':'Tam','q':'Queen','c':'Cinder'}
tc=lambda t:f'{int(t//60)}:{t%60:05.2f}'
notes=open(C+'/KILN_comparison_notes.md',encoding='utf8').read().split('\n',3)[3].replace('## ','### ')
s=['## 12. Every shot (%d, average %.1f s)\n'%(len(shots),249/len(shots)),'| # | Start | Length | Code name | Keyframe |','|---|---|---|---|---|'];os.makedirs('keyframes',exist_ok=True);K=[]
for i,(a,n) in enumerate(shots):
    b=shots[i+1][0] if i+1<len(shots) else 249;f=min(7469,int((a+(b-a)*.55)*30));k=f'{i+1:03d}_{int(a//60)}m{a%60:05.2f}s_{n}.jpg';K.append((f'frames/hd2/{f:05d}.jpg',k));s.append(f'| {i+1} | {tc(a)} | {b-a:.2f} s | {n} | {k} |')
s+=['','## 13. Every spoken line (%d)\n'%len(T),'| Start | End | Who | Line | id |','|---|---|---|---|---|']+[f'| {tc(a)} | {tc(b)} | {N[w]} | {x} | {i} |' for a,b,i,w,x in T]
G=open('handoff_top.md',encoding='utf8').read()+notes+open('handoff_end.md',encoding='utf8').read()+'\n'.join(s)+'\n';open(C+'/KILN_HANDOFF.md','w',encoding='utf8').write(G)
prompt='''Is zip mein mere KILN project ka poora kaam hai. Pehle KILN_HANDOFF.md poora padho, phir KEYFRAMES aur KILN_Characters dekho, phir kiln_film/src ka code. Characters, look, voice aur sound rules wahi rakhna. Section 8 mein reference se jo kami likhi hai, use naye kaam mein theek karna. Padhne ke baad mujhe chhota sa batao ki kya samjha, phir mere agle instruction ka intezaar karo.
'''
job=json.dumps(dict(title='KILN',step='Render',dir='../frames/hd2',total=7470,after=0,done=True))
SK={'node_modules','frames','cmp','keyframes','__pycache__'};OWN={'pack.py','handoff_top.md','handoff_end.md'}
def files(full):
    for r,ds,fs in os.walk('.'):
        ds[:]=[d for d in ds if d not in SK]
        for f in fs:
            p=os.path.join(r,f).replace('\\','/')[2:];e=f.rsplit('.',1)[-1].lower()
            if p in OWN or p=='timer/job.json' or p.startswith('out/') and e=='mp4':continue
            if not full and (e in('wav','npy','mp3','mp4','jpg','png') or p.startswith('out/')):continue
            yield p
full=sys.argv[1]=='full';out=C+('/KILN_FULL_Project.zip' if full else '/KILN_for_Chat.zip')
with zipfile.ZipFile(out+'.tmp','w',zipfile.ZIP_DEFLATED,compresslevel=1 if full else 9) as z:
    def add(p,a):z.write(p,a,zipfile.ZIP_STORED if p.lower().endswith(('mp4','jpg','png','mp3','ogg')) else None)
    z.writestr('KILN_HANDOFF.md',G);z.writestr('PASTE_THIS_IN_NEW_CHAT.txt',prompt);z.writestr('kiln_film/timer/job.json',job)
    for f in files(full):add(f,'kiln_film/'+f)
    for f in('fr.py','m.py'):add('cmp/'+f,'kiln_film/cmp/'+f)
    for f in sorted(os.listdir(C+'/KILN_Characters')):add(C+'/KILN_Characters/'+f,'KILN_Characters/'+f)
    for f in('KILN_Trailer_Thumbnail.jpg','KILN_Trailer_captions_en.srt','KILN_captions_en.srt','KILN_comparison_notes.md'):add(C+'/'+f,f)
    for p,k in K:
        if full:add(p,'KEYFRAMES/'+k)
        else:
            from PIL import Image
            o='keyframes/'+k;Image.open(p).resize((960,540),Image.LANCZOS).save(o,quality=84);add(o,'KEYFRAMES/'+k)
    if full:
        for f in('KILN_Trailer_1080p_v2.mp4','KILN_Trailer_share_v2.mp4','KILN_1080p.mp4'):add(C+'/'+f,f)
        L='C:/Users/abhis/.claude/skills/vox-doc-sound/sfx'
        for r,_,fs in os.walk(L):
            for f in fs:p=os.path.join(r,f);add(p,'sfx_library/'+os.path.relpath(p,L))
    else:
        subprocess.run(['ffmpeg','-v','error','-y','-i','tr/master3.wav','-b:a','128k','keyframes/m.mp3'],check=True);add('keyframes/m.mp3','KILN_Trailer_final_sound.mp3')
os.replace(out+'.tmp',out);z=zipfile.ZipFile(out);print(out,round(os.path.getsize(out)/1e6,1),'MB',len(z.namelist()),'files','| secrets/ref:',[n for n in z.namelist() if 'E SE' in n or 'ref.wav' in n])
