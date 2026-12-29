import p from 'puppeteer-core';import fs from 'fs';
const b=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--allow-file-access-from-files']});const g=await b.newPage();
await g.goto('file:///'+process.cwd().replaceAll('\\','/')+'/out/film.html?q=.3');await g.waitForFunction('window.SHOTS&&window.ready',{timeout:90000});
const s=await g.evaluate(()=>window.SHOTS);fs.writeFileSync('shots.json',JSON.stringify(s));console.log(s.length,JSON.stringify(s.slice(60,72)));await b.close();
