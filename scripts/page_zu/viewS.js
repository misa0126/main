const {chromium}=require('playwright');(async()=>{const [,,a=0,z=99]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message||e));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/viewS.html');await p.waitForTimeout(500);const n=await p.evaluate(()=>PG.length);
for(let i=+a;i<Math.min(n,z);i++){await p.evaluate(i=>show(i,999),i);await p.waitForTimeout(200);await p.screenshot({path:`${__dirname}/S${i}.png`})}console.log(n);await b.close()})()
