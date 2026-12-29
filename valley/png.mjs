// node valley/png.mjs frame out.png "expr"  : lossless frame, optional page code first
import p from 'puppeteer-core';import fs from 'fs';const [,,f,o,x='0']=process.argv;
const b=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',userDataDir:process.cwd()+'/valley/prof1',protocolTimeout:100000,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--allow-file-access-from-files']});const g=await b.newPage();g.on('pageerror',e=>console.log('ERR',e.message));
await g.goto('file:///'+process.cwd().replaceAll('\\','/')+'/out/vfilm.html?q=1&n=2.67');await g.waitForFunction('window.ready',{timeout:100000});
for(const [i,e] of x.split('||').entries()){const d=await g.evaluate((f,e)=>{(0,eval)(e);shot(+f);return document.querySelector('canvas').toDataURL('image/png')},f,e);fs.writeFileSync(o.replace('.png',i+'.png'),Buffer.from(d.split(',')[1],'base64'))}await b.close();
