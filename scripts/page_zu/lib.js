// 部品。座標は 1920x1080。絵の枠は x211-1709 y0-775
const INK='#1a1a26',YE='#FFFF80',RE='#FF8082',BL='#80FFFF',WH='#fff';
const el=(n,a,c='')=>`<${n} ${Object.entries(a).map(([k,v])=>`${k}="${v}"`).join(' ')}>${c}</${n}>`;
const P=(d,f,e='')=>`<path d="${d}" fill="${f}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" ${e}/>`;
const PN=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const R=(x,y,w,h,f,r=0,e=`stroke="${INK}" stroke-width="5"`)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${e}/>`;
const RN=(x,y,w,h,f,r=0,e='')=>R(x,y,w,h,f,r,e);
const C=(x,y,r,f,e=`stroke="${INK}" stroke-width="5"`)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const E_=(x,y,a,b,f,e=`stroke="${INK}" stroke-width="5"`)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${e}/>`;
const L=(d,c,w,e='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const GR=(x,y,c,s=1,r=0,e='')=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" ${e}>${c}</g>`,
G=(x,y,c,s=1,r=0,e='')=>GR(x,y,c,s,Math.abs(r)>45?90:0,e);
// 画面の文字。いちばん小さくて 74px(字幕は 66px)
// 文字は、るーいのように詰める: カナのすき間を詰め(view.html の palt と letter-spacing)、ひらがなの後ろの空白は消す
const TS=s=>s.replace(/([ぁ-ん](?:\|[rby]\])?) /g,'$1');
const T=(x,y,s,z=80,c=WH,a='middle')=>{s=TS(s);if(z<74)throw 'small '+s;return `<text x="${x}" y="${y}" font-size="${z}" text-anchor="${a}" fill="${c}" stroke="#0c0c14" stroke-width="${z*.12}" paint-order="stroke" stroke-linejoin="round" filter="url(#ts)">${s.replace(/\[(.+?)\|(.+?)\]/g,(_,w,k)=>`<tspan fill="${({r:RE,y:YE,b:BL})[k]}">${w}</tspan>`)}</text>`};
// 物に書いてある字(絵の一部)
const t_=(x,y,s,z,c=INK,e='')=>`<text x="${x}" y="${y}" font-size="${z}" text-anchor="middle" fill="${c}" ${e}>${s}</text>`;
const lg=(id,...st)=>`<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${st.map(([o,c,a=1])=>`<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</linearGradient>`;
const lh=(id,...st)=>lg(id,...st).replace('x2="0" y2="1"','x2="1" y2="0"');
const rg=(id,...st)=>`<radialGradient id="${id}">${st.map(([o,c,a=1])=>`<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('')}</radialGradient>`;
const DEFS=`<defs>
<filter id="ts" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="#000" flood-opacity=".75"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity=".55"/></filter>
<filter id="wf" x="-15%" y="-15%" width="130%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="2.5" result="d"/><feFlood flood-color="#0c0c14"/><feComposite in2="d" operator="in" result="w"/><feGaussianBlur in="d" stdDeviation="7" result="b"/><feOffset in="b" dy="6" result="b2"/><feFlood flood-color="#000" flood-opacity=".55"/><feComposite in2="b2" operator="in" result="s"/><feMerge><feMergeNode in="s"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .22 -.02"/></filter>
<filter id="gray"><feColorMatrix type="saturate" values=".12"/><feComponentTransfer><feFuncR type="linear" slope=".72"/><feFuncG type="linear" slope=".72"/><feFuncB type="linear" slope=".76"/></feComponentTransfer></filter>
<clipPath id="fr"><rect x="211" y="0" width="1498" height="775"/></clipPath>
${lg('paper',[0,'#FBF3DC'],[1,'#E3D2A6'])}${lg('oldp',[0,'#D9C093'],[1,'#A98956'])}${lg('newp',[0,'#D8F5E6'],[1,'#94CFB4'])}
${lg('gold',[0,'#FFF3A6'],[.45,'#FFCF3D'],[1,'#C98512'])}${lg('iron',[0,'#C2C9D4'],[1,'#6E7683'])}
${lg('sky',[0,'#22346E'],[.55,'#8A5A8E'],[1,'#FFB26B'])}${lg('sea',[0,'#3FA9C4'],[.35,'#1A6A94'],[1,'#071F3F'])}
${lg('wood',[0,'#B77A45'],[1,'#7C4B26'])}${lg('wall',[0,'#F0DDB4'],[1,'#CDAE78'])}${lg('stone',[0,'#D9D3C4'],[1,'#847D70'])}
${lg('soil',[0,'#5B4435'],[1,'#2B1F1B'])}${lg('vault',[0,'#39435C'],[1,'#1C2233'])}${lg('day',[0,'#5FB4E0'],[1,'#D6EEF2'])}
${lg('roof',[0,'#6F8F8B'],[1,'#41615E'])}${lg('dark',[0,'#000',.72],[.3,'#000',.35],[1,'#000',.55])}
${rg('spot',[0,'#FFF6C8',.95],[.4,'#FFDf70',.45],[1,'#FFD050',0])}${rg('vig',[0,'#000',0],[.6,'#000',0],[1,'#000',.55])}
${lg('ray',[0,'#fff',.35],[1,'#fff',0])}${lg('leather',[0,'#8A4B2A'],[1,'#4C2412'])}${lh('sheen',[0,'#fff',0],[.5,'#fff',.45],[1,'#fff',0])}
${lg('red',[0,'#FF6A5E'],[1,'#B3202B'])}
</defs>`;
// 地紋(お札の細かい線)
const guil=(x,y,w,h,c,n=9)=>{let s='';for(let k=0;k<n;k++){let d='';for(let i=0;i<=60;i++){const u=i/60,a=h/2*(.35+.65*Math.abs(Math.sin(u*Math.PI*3+k*.12)));d+=(i?'L':'M')+(x+u*w).toFixed(1)+' '+(y+h/2+a*Math.sin(u*Math.PI*12+k*.35)*.95).toFixed(1)}s+=L(d,c,1.6,'opacity=".45"')}return s};
const ros=(x,y,r,c)=>{let s='';for(let k=0;k<12;k++)s+=`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r*.42}" fill="none" stroke="${c}" stroke-width="2" opacity=".55" transform="rotate(${k*15} ${x} ${y})"/>`;return s};
// 大きなお札 900x420(まん中が0,0)。本物には似せない
const bill=(o={})=>{const f=o.f||'url(#paper)',c=o.c||'#7A5A2C',n=o.n||'10000',k=o.k||'壱万円';
return `<g filter="url(#sh)">${R(-450,-210,900,420,f,10)}</g>${guil(-420,-180,840,360,c)}${R(-424,-184,848,368,'none',6,`stroke="${c}" stroke-width="5"`)}${R(-410,-170,820,340,'none',4,`stroke="${c}" stroke-width="2"`)}
${ros(-150,0,120,c)}${E_(245,0,118,150,'#ffffffaa',`stroke="${c}" stroke-width="6"`)}
<clipPath id="pc${n}"><ellipse cx="245" cy="0" rx="115" ry="147"/></clipPath><g clip-path="url(#pc${n})">${PN('M120 170Q125 62 245 58Q365 62 370 170Z',c)}${C(245,-22,62,'#F6E3C3',`stroke="${c}" stroke-width="5"`)}${PN('M178 -22Q172 -100 245 -100Q318 -100 312 -22Q300 -62 245 -64Q190 -62 178 -22Z',c)}${PN('M222 62L245 104L268 62Z','#fff')}${L('M226 -20h2M262 -20h2',c,9)}${L('M232 14Q245 22 258 14',c,5)}</g>
${t_(-150,38,k,k.length>3?84:112,c,`stroke="${f.includes('new')?'#E6FAF0':'#FBF3DC'}" stroke-width="12" paint-order="stroke"`)}${t_(-318,-112,n,58,c)}${t_(-150,142,o.b||'日本銀行券',46,c)}${o.x||''}`};
const oldbill=()=>bill({f:'url(#oldp)',c:'#5A3D1C',n:'25',k:'古いお札',b:' ',x:PN('M-450 -60L-405 -40L-450 -10ZM450 90L402 112L450 150ZM-120 -210L-104 -160L-84 -210Z','#33291d')+L('M-60 -205L-40 -40L-70 90L-50 205','#5A3D1C',4,'opacity=".5"')});
const newbill=()=>bill({f:'url(#newp)',c:'#1F6B50',n:'新',k:'新しいお札',b:' '});
const stamp=(s,z=150)=>`<g>${R(-320,-88,640,176,'#fffffff0',20,`stroke="#F0303C" stroke-width="16"`)}${`<text x="0" y="${z*.36}" font-size="${z*.86}" text-anchor="middle" fill="#F0303C">${s}</text>`}</g>`;
// 人。足もとが 0,0。背の高さは 300
const person=(o={})=>{const c=o.c||'#4C78B8',skin='#fff',a=o.arm||'down',fx=o.f||'smile';
const arms={down:'M-44 -150Q-74 -110 -62 -70|M44 -150Q74 -110 62 -70',give:'M-44 -150Q-74 -110 -62 -70|M40 -150Q80 -142 120 -156',both:'M-30 -146Q30 -130 100 -146|M40 -150Q80 -142 112 -160',up:'M-44 -150Q-84 -180 -78 -236|M44 -150Q84 -180 78 -236',carry:'M-40 -150Q-70 -190 -36 -236|M44 -150Q74 -190 40 -236',hip:'M-44 -150Q-92 -118 -50 -92|M44 -150Q92 -118 50 -92',chin:'M-44 -150Q-70 -100 -10 -110|M44 -146Q78 -120 34 -176'}[a].split('|');
const arm=d=>L(d,INK,34)+L(d,o.sl||c,24)+(()=>{const m=d.match(/(-?\d+) (-?\d+)$/);return C(m[1],m[2],15,skin,`stroke="${INK}" stroke-width="5"`)})();
const eyes=fx=='shock'?C(6,-232,7,INK,'')+C(38,-232,7,INK,'')+E_(22,-204,9,13,INK,''):fx=='sad'?C(6,-230,6,INK,'')+C(38,-230,6,INK,'')+L('M12 -200Q22 -210 32 -200',INK,5)+L('M-4 -248L10 -252M48 -248L34 -252',INK,5):fx=='closed'?L('M-2 -230Q6 -224 14 -230M30 -230Q38 -224 46 -230',INK,5)+L('M14 -206Q22 -200 30 -206',INK,5):C(6,-230,6,INK,'')+C(38,-230,6,INK,'')+L('M12 -208Q22 -198 32 -208',INK,5);
return `<g transform="scale(${o.flip?-1:1} 1)">${E_(0,2,70,12,'#0006','')}${L('M-22 -60V-8M22 -60V-8',INK,40)+L('M-22 -60V-8M22 -60V-8',o.leg||'#2B3348',28)}${a=='both'?'':arm(arms[0])}
${P(o.robe?'M-50 -160Q0 -178 50 -160L62 -28Q0 -14 -62 -28Z':'M-48 -160Q0 -178 48 -160L50 -56Q0 -44 -50 -56Z',c)}${o.robe?L('M-16 -168L14 -118L6 -24M22 -168L-6 -128','#fff',7)+R(-56,-104,112,16,o.belt||'#E8C14A',4):L('M0 -160V-54',INK,4)+PN('M-14 -168L0 -140L14 -168Z','#fff')}
${arm(arms[1])}${C(8,-232,62,skin)}${E_(-10,-212,11,6,'#FFB8B8','')}${E_(54,-212,9,6,'#FFB8B8','')}${eyes}${o.hat||''}</g>`};
const HAT={cn:P('M-54 -256Q-50 -312 8 -314Q66 -312 70 -256Q8 -276 -54 -256Z','#2D3142')+C(8,-318,10,'#D94040'),
bank:P('M-52 -258Q-46 -300 8 -302Q62 -300 68 -258Z','#26365E')+P('M20 -260Q70 -262 90 -246Q50 -240 14 -250Z','#1A2542'),
topknot:P('M-52 -248Q-46 -294 8 -294Q62 -294 68 -248Q40 -272 8 -272Q-24 -272 -52 -248Z','#2A2222')+P('M-6 -290Q-2 -324 26 -322Q34 -312 14 -290Z','#2A2222'),
felt:P('M-56 -262Q-46 -260 -44 -286Q-40 -316 8 -314Q56 -316 60 -286Q62 -260 72 -262Q100 -262 96 -250Q8 -236 -80 -250Q-84 -262 -56 -262Z','#6B4B33')+L('M-44 -272Q8 -258 60 -272','#2B1F18',10)};
const coat=()=>`${L('M0 -14V10','#C9CDD6',9)}${P('M0 6L66 32L104 168L62 180L50 122V270H-50V122L-62 180L-104 168L-66 32Z','#C9523A')}${PN('M-50 122V270H0V20L-60 40Z','#0002')}${L('M0 40V270',INK,5)}${[96,140,184,228].map(y=>C(18,y,7,YE,'')).join('')}${P('M-28 12L0 66L28 12L0 0Z','#F0A987')}`;
const hanger=()=>L('M0 -14Q24 -10 20 8Q12 22 0 26L-74 70H74L0 26','#C9CDD6',10);
const ticket=(n='38')=>`<g filter="url(#sh)">${P('M-95 -44Q-95 -62 -77 -62H77Q95 -62 95 -44V44Q95 62 77 62H-77Q-95 62 -95 44Z','#FFD94A')}${C(-68,0,12,INK,'')}${t_(16,34,n,96)}</g>`;
const ingot=()=>P('M-52 24L-34 -24H34L52 24Z','url(#gold)')+PN('M-28 -17H28L32 -8H-32Z','#fff8');
const ingots=(cols)=>{let s='';cols.forEach((n,i)=>{for(let k=0;k<n;k++)s+=G(i*112+(k%2?10:0),-k*50,ingot())});return s};
const arrow=(d,c=WH,w=20,m='e')=>L(d,INK,w+12)+L(d,c,w);
const head=(x,y,r,c=WH,s=1)=>GR(x,y,P('M-34 -34L30 0L-34 34Z',c),s,r);
const cloud=(s=1)=>PN('M-90 20Q-110 -14 -70 -24Q-60 -64 -14 -52Q14 -84 50 -50Q96 -54 90 -14Q112 10 80 22Z','#fff');
const shade=`<rect x="211" y="0" width="1498" height="775" fill="url(#vig)"/>`;
const photo=(f,dim=.5)=>`<image href="${f}" x="211" y="-34" width="1498" height="843" preserveAspectRatio="xMidYMid slice"/><rect x="211" y="0" width="1498" height="775" fill="#0a0c16" opacity="${dim}"/>${shade}`;
