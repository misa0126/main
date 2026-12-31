// ページの絵を、行ごとの透明なPNG(1920x1080)に書き出し、区切り表の行も作る。文字どうし・霊夢と魔理沙の場所との重なりも調べる
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,out,sc]=process.argv;fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+__dirname+'/view.html');await p.waitForTimeout(500);
const pgs=await p.evaluate(()=>PG.map(g=>({row:g.row,name:g.name,bg:g.bg,col:g.col,op:g.op,rows:[...new Set(g.e.map(x=>x.row))].sort((a,b)=>a-b)})));
let lines=[];const warn=[];
for(let i=0;i<pgs.length;i++){const g=pgs[i];
 const w=await p.evaluate(i=>{const g=PG[i],W=[];v.innerHTML=DEFS+g.e.map((x,j)=>`<g class="E" data-j="${j}">${x.m}</g>`).join('');
  const ts=[...v.querySelectorAll('.E')].map(e=>({e,t:e.firstElementChild.tagName=='text',s:e.textContent.slice(0,12),b:e.getBBox(),r:g.e[e.dataset.j].row}));
  for(const x of ts){const L=x.b.x,R=L+x.b.width,T=x.b.y+(x.t?x.b.height*.18:0),B=x.b.y+x.b.height*(x.t?.86:1);x.q=[L,T,R,B];if(x.t&&((L<317&&B>500)||(R>1526&&B>468)||B>775||T<0||L<211||R>1709))W.push(`${x.r}行「${x.s}」が場所の外 ${x.q.map(Math.round)}`)}
  for(let a=0;a<ts.length;a++)for(let c=a+1;c<ts.length;c++)if(ts[a].t&&ts[c].t&&!g.e.some((x,j)=>j>+ts[a].e.dataset.j&&j<+ts[c].e.dataset.j&&/^<rect x="(290|1010)"/.test(x.m)&&x.row==84)){const A=ts[a].q,C=ts[c].q,w=Math.min(A[2],C[2])-Math.max(A[0],C[0]),h=Math.min(A[3],C[3])-Math.max(A[1],C[1]);if(w>2&&h>2)W.push(`「${ts[a].s}」と「${ts[c].s}」が重なる ${Math.round(w)}x${Math.round(h)}`)}return W},i);
 warn.push(...w.map(x=>g.name+': '+x));
 await p.evaluate(i=>{const g=PG[i];document.body.style.background='#000';document.querySelectorAll('img,#bar').forEach(x=>x.style.display='none');v.innerHTML=DEFS+`<defs><filter id="bl"><feGaussianBlur stdDeviation="3"/></filter></defs><image href="${g.bg}" x="191" y="-40" width="1538" height="860" preserveAspectRatio="xMidYMid slice" filter="url(#bl)"/><rect x="211" width="1498" height="775" fill="${g.col}" opacity="${g.op*.42}"/><rect x="211" width="1498" height="775" fill="#07080f" opacity=".34"/>`},i);await p.waitForTimeout(150);
 await p.screenshot({path:`${out}/000_図解の背景_${g.name}.jpg`,type:'jpeg',quality:88,clip:{x:211,y:0,width:1498,height:775}});
 lines.push(`${g.row}: 図解の背景 ${g.name}=page background @-`);
 for(const r of g.rows){await p.evaluate(([i,r])=>{document.documentElement.style.background=document.body.style.background='transparent';v.innerHTML=DEFS+`<g clip-path="url(#fr)">`+PG[i].e.filter(x=>x.row==r).map(x=>x.m).join('')+'</g>'},[i,r]);await p.waitForTimeout(80);
  await p.screenshot({path:`${out}/000_ページ_${g.name}${r}.png`,omitBackground:true});lines.push(`~${r}: 絵 ページ ${g.name}${r}=page ${i+1}-${r} 位置=50,50 @-`)}
 if(g.name=='てんびん')lines.push('~16: 印「なぜただの紙切れで\\n1万円の物が買えるのか？」 @-')}
fs.writeFileSync(sc,lines.join('\n')+'\n');console.log(lines.length,'行',warn.join('\n')||'重なり0件');await b.close()})()
