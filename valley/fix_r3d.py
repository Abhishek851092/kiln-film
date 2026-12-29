def ed(p,R):
    s=open(p,encoding='utf8').read()
    for a,b in R:
        assert s.count(a)>=1,(p,a[:100]); s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
ed('src/v_cast.js',[("if(B[i+1]>.095)B[i+1]=.095+(B[i+1]-.095)*.12;","if(B[i+1]>.125)B[i+1]=.125+(B[i+1]-.125)*.40;")])
ed('src/valley2.js',[("vn(vec2(y*24.-sp*5.,sd+9.))","vn(vec2(y*9.-sp*3.,sd+9.))"),("vn(vec2(y*24.-sp*5.,sd+13.))","vn(vec2(y*9.-sp*3.,sd+13.))"),
 ("v.x-.22*r1*bw-.012","v.x-.13*r1*bw-.012"),("1.-v.x-.22*r2*bw-.012","1.-v.x-.13*r2*bw-.012"),("wd=mix(.05,.20,bw)","wd=mix(.05,.26,bw)")])
