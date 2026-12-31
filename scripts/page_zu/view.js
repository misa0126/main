const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/view.html');await p.waitForTimeout(500);const n=await p.evaluate(()=>PG.length);
for(let i=0;i<n;i++){const last=process.argv[2]?+process.argv[2]:999;await p.evaluate(([i,l])=>show(i,l),[i,last]);await p.waitForTimeout(250);await p.screenshot({path:`${__dirname}/p${i}.png`})}await b.close()})()
