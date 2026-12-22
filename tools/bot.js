// dev only: plays the game with pointer + keys, like a person. window.bot() in ?test mode
window.bot=()=>{const T=__T,key=(k,on)=>{if(!!B.k[k]===on)return;B.k[k]=on;document.body.dispatchEvent(new KeyboardEvent(on?'keydown':'keyup',{key:k,bubbles:true}))},B={k:{},log:[],flares:0,last:-9,ph:''},v=T.F.pos.clone();
const aim=(x,y)=>{v.set(x,y,0).project(T.camera);dispatchEvent(new PointerEvent('pointermove',{clientX:Math.max(5,Math.min(innerWidth-5,(v.x+1)/2*innerWidth)),clientY:Math.max(5,Math.min(innerHeight-5,(1-v.y)/2*innerHeight)),pointerType:'mouse',movementX:9}))};
const flare=()=>{if(performance.now()-B.last<2150)return;B.last=performance.now();key('f',true);key('f',false);B.flares++};
B.id=setInterval(()=>{const F=T.F,G=T.G,f=T.friends.find(f=>f.m==='lost');if(G.state!=='play')return;const tag=T.ST.ph+T.ST.cp+(T.G.won?'W':'');if(tag!==B.ph){B.ph=tag;B.log.push([tag,+G.t.toFixed(0),Math.round(G.energy),G.hp,G.hits])}
 if(T.SQ.held){document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'f',bubbles:true}));if(!B.h||performance.now()-B.h>190){B.h=performance.now();document.body.dispatchEvent(new KeyboardEvent('keyup',{key:'f',bubbles:true}))}return}
 let dash=false,dark=false,x=F.pos.x,y=F.pos.y-9;
 if(T.ST.ph==='chase'){
  const hunt=T.vipers.find(q=>q.state==='hunt');
  if(f&&f.set){const d=Math.hypot(f.at.x-x,f.at.y-F.pos.y);
   if(f.i===0){const j=T.ENC.j.map(j=>[j,Math.hypot(j.g.position.x-F.pos.x,j.g.position.y-F.pos.y)]).sort((a,b)=>a[1]-b[1])[0];if(d>15||!j){x=f.at.x;y=f.at.y}else{const p=j[0].g.position;if(B.back>performance.now()){x=f.at.x+(p.x-f.at.x)*2.4;y=f.at.y+(p.y-f.at.y)*2.4}else{x=p.x;y=p.y;dash=j[1]<7.5}if(j[1]<2.2&&F.vel.length()<7)B.back=performance.now()+900}}
   else{x=f.at.x;y=f.at.y;dark=d<14.5||!!hunt}}
  else if(G.energy<60){const p=T.prey.map(p=>[p,Math.hypot(p.pos.x-x,p.pos.y-F.pos.y)]).sort((a,b)=>a[1]-b[1])[0];if(p&&p[1]<16){x=p[0].pos.x;y=p[0].pos.y-1}}
  if(hunt&&!f?.set){dark=true}}
 else if(T.ST.ph==='fight'&&!G.won&&T.SQ.phase==='engage'){const e=T.SQ.ball.getWorldPosition(v.clone());const aimT=T.SQ.tens.find(q=>(q.st==='aim'&&!q.dec&&q.tt/q.dur>.62)||q.st==='strike');x=e.x-T.SQ.face*4;y=e.y;if(aimT){if(B.last<performance.now()-2100)flare();else{dash=true;y+=9}}else if(Math.hypot(e.x-F.pos.x,e.y-F.pos.y)<7.5&&T.SQ.flinch<.2)flare()}
 key('Shift',dash);key(' ',dark);aim(x,y)},40);window.B=B;return B};
