const {chromium}=require('playwright'),fs=require('fs');const [k,n]=process.argv.slice(2).map(Number);(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);const N=Math.floor(await p.evaluate(()=>END)*30);const a=Math.floor(N*k/n),z=Math.floor(N*(k+1)/n);let last;
for(let i=a;i<z;i++){const f=`f/${String(i).padStart(5,'0')}.jpg`;if(last&&!(await p.evaluate(t=>moving(t),i/30))){fs.linkSync(last,f);continue}
await p.evaluate(async t=>{seek(t);await Promise.all([...document.images].map(m=>m.decode().catch(()=>0)))},i/30);await p.screenshot({path:f,type:'jpeg',quality:92});last=f}await b.close()})()
