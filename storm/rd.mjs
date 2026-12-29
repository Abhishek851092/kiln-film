// node render.mjs outdir q n worker workers [from] [to]  : frames f where f%workers==worker (blocks of 1), skips existing
import p from 'puppeteer-core';import fs from 'fs';
const [,,dir,q,n,w,W,a='0',b='2730']=process.argv;fs.mkdirSync(dir,{recursive:true});
const B=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',protocolTimeout:240000,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-timer-throttling']});
const g=await B.newPage();g.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});
await g.goto('file:///'+process.cwd().replaceAll('\\','/')+`/out/storm.html?q=${q}&n=${n}`);await g.waitForFunction('window.ready',{timeout:120000});
g.on('console',m=>{if(['error','warn'].includes(m.type()))console.log('page:',m.text().slice(0,200))});await g.evaluate(()=>document.querySelector('canvas').addEventListener('webglcontextlost',()=>console.error('CONTEXT LOST')));let c=0,t0=Date.now();for(let f=+a;f<+b;f++){if(f%+W!==+w)continue;const o=`${dir}/${String(f).padStart(5,'0')}.jpg`;if(fs.existsSync(o)&&fs.statSync(o).size>2000)continue;const d=await g.evaluate(i=>{frame(i);return document.querySelector('canvas').toDataURL('image/jpeg',.95)},f);if(d.length<+(process.env.MINB||140000)){console.log('BLACK FRAME',f,d.length,c);await B.close();process.exit(2)}fs.writeFileSync(o+'.tmp',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(o+'.tmp',o);if(++c%50==0)console.log(w,f,((Date.now()-t0)/c|0)+' ms/f')}
await B.close();console.log('done',w,c);
