// node mend/still.mjs name frames q n cols
import p from 'puppeteer-core';import fs from 'fs';import {execSync as x} from 'child_process';
const [,,name,fr,q='.45',n='.5',cols='4']=process.argv;x('python mend/build.py && npx esbuild src/mend.js --bundle --outfile=out/mend.bundle.js --log-level=error --loader:.json=json',{stdio:'inherit'});fs.writeFileSync('out/mend.html',fs.readFileSync('out/storm.html','utf8').replaceAll('storm.bundle','mend.bundle'));
const d0=`mend/test/${name}`;fs.rmSync(d0,{recursive:true,force:true});fs.mkdirSync(d0,{recursive:true});
const B=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',userDataDir:process.cwd()+'/mend/prof',protocolTimeout:100000,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const g=await B.newPage();let c=0;g.on('pageerror',e=>{console.log('ERR',e.message,(e.stack||'').slice(0,400));process.exit(1)});g.on('console',m=>{if(['error','warn'].includes(m.type())&&c++<3)console.log(m.text().slice(0,1200))});
await g.goto('file:///'+process.cwd().replaceAll('\\','/')+`/out/mend.html?q=${q}&n=${n}`);await g.waitForFunction('window.ready',{timeout:90000});const t0=Date.now();let k=0;
for(const f of fr.split(',')){const d=await g.evaluate(i=>{frame(i);return document.querySelector('canvas').toDataURL('image/jpeg',.93)},+f);fs.writeFileSync(`${d0}/${String(k++).padStart(3,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
console.log(k,'stills',Date.now()-t0,'ms');await B.close();x(`ffmpeg -v error -y -i ${d0}/%03d.jpg -frames:v 1 -vf "scale=${Math.floor(1920/cols)}:-1,tile=${cols}x${Math.ceil(k/cols)}" -q:v 3 mend/test/${name}.jpg`);
