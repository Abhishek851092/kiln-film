import p from 'puppeteer-core';import fs from 'fs';const O=JSON.parse(fs.readFileSync('thumb/opt.json','utf8'));
const b=await p.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:'new',args:['--allow-file-access-from-files']});const g=await b.newPage();g.on('pageerror',e=>console.log('ERR',e.message));await g.goto('file:///'+process.cwd().replaceAll('\\','/')+'/thumb/comp.html');
const d=await g.evaluate((t,o)=>go(t,o),process.argv[2],O);fs.writeFileSync('thumb/out.png',Buffer.from(d.split(',')[1],'base64'));await b.close();
