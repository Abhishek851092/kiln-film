// live countdown: counts finished frames of the job in timer/job.json and estimates time left
import {fileURLToPath} from 'url';import path from 'path';process.chdir(path.join(path.dirname(fileURLToPath(import.meta.url)),'..'));
import http from 'http';import fs from 'fs';
const J=()=>JSON.parse(fs.readFileSync('timer/job60.json','utf8'));let H=[];
const count=d=>{try{return fs.readdirSync(d).filter(f=>f.endsWith('.jpg')).length}catch{return 0}};
function seed(){const j=J();H=[];try{const m=fs.readdirSync(j.dir).filter(f=>f.endsWith('.jpg')).slice(-400).map(f=>fs.statSync(j.dir+'/'+f).mtimeMs).sort((a,b)=>a-b);const n=count(j.dir);if(m.length>20)H.push([m[0],n-m.length+1])}catch{}}
seed();let key='';
function stat(){const j=J(),k=j.step+j.dir;if(key&&k!==key)seed();key=k;const now=Date.now();
 if(j.done)return{...j,n:j.total,left:0};
 if(j.endsAt)return{...j,left:Math.max(0,(j.endsAt-now)/1000)};
 const n=count(j.dir),l=H.at(-1);if(!l||now-l[0]>4000)H.push([now,n]);while(H.length>2&&now-H[0][0]>240000)H.shift();
 const [t0,n0]=H[0],r=(n-n0)/((now-t0)/1000);return{...j,n,rate:r,left:n>=j.total?j.after:r>0?(j.total-n)/r+j.after:null}}
http.createServer((q,s)=>{if(q.url.startsWith('/s')){s.setHeader('content-type','application/json');s.setHeader('cache-control','no-store');try{s.end(JSON.stringify(stat()))}catch(e){s.statusCode=500;s.end('{}')}}
 else{s.setHeader('content-type','text/html; charset=utf-8');s.end(fs.readFileSync('timer/index.html'))}}).listen(4318,'127.0.0.1',()=>console.log('timer on http://localhost:4318'));
