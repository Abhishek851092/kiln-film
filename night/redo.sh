cd /c/Users/abhis/Videos/Captures/kiln_film
mkdir -p night/vo/old; mv night/vo/c2_*.wav night/vo/k1_*.wav night/vo/old/
sed -i "s/('c2','c','That.',.45,.5)/('c2','c','That noise!',.6,.45)/;s/('k1','k','Hear... what?',.65,.4)/('k1','k','Hear what?',.7,.4)/" night/takes.py
sed -i "s/('c2','c','That.',.8,9.0)/('c2','c','That noise!',.86,8.95)/" night/lines.py
(python night/lines.py > night/ref/log.txt 2>&1) &
voicebox/env/Scripts/python night/takes.py kc 3 > night/vo/log2.txt 2>&1; wait
python - <<'P'
import json,os
p='night/vo/pick.json'
if os.path.exists(p):
    d=json.load(open(p));json.dump({k:v for k,v in d.items() if k[:2] not in('c2','k1')},open(p,'w'))
P
python night/pick.py > night/vo/pick2.txt 2>&1; echo redo done
