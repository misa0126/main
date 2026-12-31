const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message||e));
await p.goto('file://'+__dirname+'/viewT.html');await p.waitForTimeout(500);const n=await p.evaluate(()=>PG.length);
for(let i=0;i<n;i++){await p.evaluate(i=>show(i,Math.min(91,PG[i+1]?PG[i+1].row-1:91)),i);await p.waitForTimeout(150);await p.screenshot({path:`${__dirname}/T${String(i).padStart(2,'0')}.png`})}console.log(n);await b.close()})()
