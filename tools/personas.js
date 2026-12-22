// dev only: scripted players with human limits. persona({delay,noise,touch,dashy,ignore}) in ?test mode
window.persona=o=>{const T=__T,Q=[],P={k:{},log:[],stings:0,wrong:0},v=T.F.pos.clone();const cv=document.getElementById('c');
const key=(k,on)=>{if(!!P.k[k]===on)return;P.k[k]=on;document.body.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{key:k,bubbles:true}))};
const btn=(id,on)=>{if(!!P.k[id]===on)return;P.k[id]=on;const b=document.getElementById('act-'+id);b.dispatchEvent(new PointerEvent(on?'pointerdown':'pointerup',{pointerId:id==='dash'?7:8,pointerType:'touch',bubbles:true,cancelable:true}));if(!on)dispatchEvent(new PointerEvent('pointerup',{pointerId:id==='dash'?7:8,pointerType:'touch',bubbles:true}))};
let down=false;const cx=110,cy=innerHeight-190;
const act=a=>{if(o.touch){if(!down||!/ on/.test(' '+document.getElementById('stick').className)){if(down)P.lost=(P.lost||0)+1;down=true;cv.dispatchEvent(new PointerEvent('pointerdown',{pointerId:3,pointerType:'touch',clientX:cx,clientY:cy,bubbles:true,cancelable:true}))}
  const dx=a.x-T.F.pos.x,dy=a.y-T.F.pos.y,m=Math.hypot(dx,dy)||1,r=Math.min(60,m*14);dispatchEvent(new PointerEvent('pointermove',{pointerId:3,pointerType:'touch',clientX:cx+dx/m*r,clientY:cy-dy/m*r,bubbles:true}));btn('dash',a.dash);btn('dark',a.dark);if(a.flare){btn('flare',true);btn('flare',false)}}
 else{v.set(a.x,a.y,0).project(T.camera);dispatchEvent(new PointerEvent('pointermove',{clientX:Math.max(5,Math.min(innerWidth-5,(v.x+1)/2*innerWidth)),clientY:Math.max(5,Math.min(innerHeight-5,(1-v.y)/2*innerHeight)),pointerType:'mouse',movementX:9}));key('Shift',a.dash);key(' ',a.dark);if(a.flare){key('f',true);key('f',false)}}};
let nx=0,ny=0,nt=0,fl=0,seen=0,txt='',frames=0,t0=performance.now();const raf=()=>{frames++;requestAnimationFrame(raf)};raf();
P.fps=()=>frames/((performance.now()-t0)/1000);
P.id=setInterval(()=>{const now=performance.now(),F=T.F,G=T.G;if(G.state!=='play'||T.ST.ph==='take')return;
 if(now>nt){nt=now+700;nx=(Math.random()-.5)*2*o.noise;ny=(Math.random()-.5)*2*o.noise}
 const h=document.getElementById('objT').textContent;if(h!==txt){if(!/^Stay/.test(h))seen=now;txt=h}const read=now-seen>(o.ignore?9000:1300); // time to notice and read the line
 const a={x:F.pos.x,y:F.pos.y-9,dash:!!o.dashy,dark:false,flare:false};const f=T.friends.find(f=>f.m==='lost');
 if(T.SQ.held){a.flare=now-fl>(o.touch?260:210);if(a.flare)fl=now}
 else if(T.ST.ph==='chase'&&f&&f.set){a.x=f.at.x;a.y=f.at.y;const d=Math.hypot(a.x-F.pos.x,a.y-F.pos.y);
  if(f.i===0){const j=T.ENC.j.map(j=>[j,Math.hypot(j.g.position.x-F.pos.x,j.g.position.y-F.pos.y)]).sort((p,q)=>p[1]-q[1])[0];if(j&&read){a.x=j[0].g.position.x;a.y=j[0].g.position.y;a.dash=true}}
  else a.dark=read&&/dark/i.test(h)&&!o.dashy||read&&o.dashy&&G.hp<3}
 else if(T.SQ.phase==='hide')a.dark=read||/Stay/.test(h);
 else if(T.SQ.phase==='run')a.dash=read;
 else if(T.ST.ph==='chase'&&G.energy<50){const p=T.prey.map(p=>[p,Math.hypot(p.pos.x-F.pos.x,p.pos.y-F.pos.y)]).sort((p,q)=>p[1]-q[1])[0];if(p&&p[1]<14){a.x=p[0].pos.x;a.y=p[0].pos.y}if(G.energy<30)a.dash=false}
 else if(T.ST.ph==='fight'&&T.SQ.phase==='engage'){const e=T.SQ.ball.getWorldPosition(v.clone());a.x=e.x-T.SQ.face*4;a.y=e.y;const d=Math.hypot(e.x-F.pos.x,e.y-F.pos.y);if(d<8.5&&now-fl>2300){a.flare=true;fl=now}}
 a.x+=nx;a.y+=ny;Q.push([now+o.delay,a]);while(Q.length&&Q[0][0]<=now)act(Q.shift()[1])},50);
return window.P=P};
