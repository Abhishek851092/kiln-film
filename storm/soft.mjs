import p from 'puppeteer-core';import fs from 'fs';
const [,,frames,...V]=process.argv;fs.mkdirSync('storm/soft',{recursive:true});
const B=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',protocolTimeout:240000,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--allow-file-access-from-files']});
for(const v of V){const[n,sz]=v.split('_');const g=await B.newPage();g.on('pageerror',e=>{console.log('ERR',e.message);process.exit(1)});await g.goto('file:///'+process.cwd().replaceAll('\\','/')+`/out/storm_soft.html?q=1&n=${n}&sz=${sz}`);await g.waitForFunction('window.ready',{timeout:90000});
for(const f of frames.split(',')){const t=Date.now();const d=await g.evaluate(i=>{frame(i);return document.querySelector('canvas').toDataURL('image/jpeg',.95)},+f);fs.writeFileSync(`storm/soft/${v}_${f}.jpg`,Buffer.from(d.split(',')[1],'base64'));console.log(v,f,Date.now()-t)}await g.close()}
await B.close();
