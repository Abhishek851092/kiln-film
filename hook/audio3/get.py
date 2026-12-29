# saves the sounds generated for this mix (links come from this session's own tool results)
import re,glob,os,subprocess as sp,sys
N=dict(fojBsekY9251WrTbN4eQ='village',GOm8QLEIEyWVqC7vEiVM='leather',**{'9WOcgC64FUt2UkDpqaDy':'clay','8gzxDkJwm29J49VoIcmi':'crumbs','5fPCZCfpPue9xDkHzogM':'roof','6Y9igNAGQCw8YYlaRp8Q':'flamesout','0W19YGLofJY6QDK1wkl9':'drag','0caWsDKnMQnPlbsv8w1U':'titlehit'},NPdPAnhmpCuV38UVG5dj='horse2',kWbhFFxTnddEUsMbMgGp='murmur',KDCXeFZIDtxKwg9mZ5X9='whoa',nFbzgEFNK1OZRO9Xuo5h='armor',Zi9G6VQN9he86FDM5Gww='bigpunch',ZDpcXuWndwVs9hCxogwK='rush',clytZSEtvTGiaBkwmCPU='cloud',sgc8Lwws2RwsH2cDzhKB='peak',rN5T0adl9DCHemOh3GCd='sand',fKT57lUHNWXKEvmYtdTf='brazier',iRRQmNeEHgzNPseTOmv8='cloth',wOASAZ8r8plnFm5ALOkv='shoeturn',ge9sH8fl5sKZjvkRKDVv='stomp',KmgwDQ1Jq7kn6bjAZ4FR='snowwalk',afWGZPw3NnciSI8LkmDf='frozen',VggE0UnImoWGSBH2iXGF='n1',Knpcs5xaykODrbzfxPkV='n2',yb5juAzHgRZ3e0qS6YJl='n3')
t=open(sys.argv[1],encoding='utf8').read()
for g,n in N.items():
    o=f'hook/audio3/sfx/{n}.mp3'
    if os.path.exists(o):continue
    m=re.findall(r'https://elevenlabsusercontent\.com/[^"\\ ]*/'+g+r'/content\.mp3\?Expires[^"\\ ]*',t)
    if m:sp.run(['curl','-sf','-o',o,m[-1].replace('\\u0026','&')]);print(n,os.path.exists(o) and os.path.getsize(o))
    else:print(n,'no link yet')
