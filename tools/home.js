/* ---------------- home: the squid takes the whale skeleton, scatters everyone, and is waiting there at the end ---------------- */
const yOf=d=>-(d-400)/M_PER,LOST_Y=[yOf(1700),yOf(4000)],NAMES=['Gold','Purple','Pink'];
const CUT={t:0,sq:false,held:false,w:0,z:0,x:0,y:0,oy:0,y0:0,home:false,thrown:false,n:0,tn:null,lift:false};
const tetherM=new THREE.MeshStandardMaterial({color:0x5a0a12,emissive:0xff2a3c,emissiveIntensity:.55,roughness:.4});
const ENC={wake:0,j:[],teth:[0,1,2].map(()=>{const t=new Tube(22,6,u=>.085-.045*u,tetherM);t.mesh.frustumCulled=false;t.mesh.visible=false;scene.add(t.mesh);return {t,pts:Array.from({length:22},()=>new V3())}})};
function encClear(){for(const j of [...jellies])if(j.hold)killJelly(j);ENC.j=[];ENC.wake=0;for(const q of ENC.teth)q.t.mesh.visible=false;for(const f of friends){f.set=false;f.fall=false;f.decoy=0}}
function cutStart(){ST.ph='take';Object.assign(CUT,{t:0,sq:false,held:false,w:14,z:camera.aspect<1?14:6,home:true,thrown:false,n:0,tn:null,lift:false});
  placeWhale(0);CUT.x=WX-1;CUT.y=FLOOR_Y+9.6;F.pos.set(CUT.x,CUT.y,0);F.yaw=-YAW;cam.x=WX+(camera.aspect<1?-1:1);cam.y=FLOOR_Y+8;cam.zoom=CUT.z;updateFloor(cam.x,true);
  for(const f of friends){f.m='with';f.init=false}
  document.body.classList.add('cine','cut');$('fade').classList.add('on');requestAnimationFrame(()=>requestAnimationFrame(()=>$('fade').classList.remove('on')))}
function cutUpdate(dt){const c=CUT;c.t+=dt;
  if(c.t>.9&&c.t-dt<=.9)say('Home',1.9);
  if(!c.sq&&c.t>3.1){c.sq=true;sqInit('home',1);SQ.p.set(F.pos.x+36,F.pos.y+3,-28);sfx.squid();tensionOn();musicDrop(true)}
  wakeU.uW.value.setScalar(c.w)}
function squidHome(T,dt){const c=CUT,P=SQ.p;
  if(T<5){P.x=damp(P.x,c.x+(camera.aspect<1?8.5:13),1.6,dt);P.y=damp(P.y,c.y+.8,1.3,dt);P.z=damp(P.z,-9,1.5,dt);
    if(c.n<3&&T>1.7+c.n*.8){const tn=SQ.tens[c.n%2];tn.fr=friends[c.n];tn.st='strike';tn.tt=0;tn.s=0;c.n++;SQ.chrom=1;sfx.whoosh()}
    if(!c.tn&&T>4.1){c.tn=SQ.tens[1];c.tn.fr=null;c.tn.st='strike';c.tn.tt=0;c.tn.s=0;c.tn.tgt.copy(F.pos);sfx.whoosh()}
    if(c.tn&&!c.held&&T>4.25){c.tn.st='grab';c.held=true;F.hurt=1;sfx.grab();cam.shake=RM?0:.7}
    if(T>4.4)c.w=!RM&&T>4.56&&T<4.68?14:0}
  else if(T<10){ // straight up, everyone in its arms
    if(!c.lift){c.lift=true;SQ.vis=1;c.home=false;c.y0=P.y;c.oy=cam.y-P.y;c.z=camera.aspect<1?20:17;sfx.growl();document.body.classList.add('rise');cam.shake=RM?0:.6}
    c.w=0;SQ.rot=damp(SQ.rot,1,4,dt);const u=(T-5)/5,e=u*u*(3-2*u);P.y=lerp(c.y0,-7,e);P.z=damp(P.z,-10,2,dt);
    if(!RM)cam.shake=Math.max(cam.shake,.16*Math.sin(Math.PI*u));
    for(const i of [1,0]){const f=friends[i];if(f.m==='in'&&P.y>LOST_Y[i]){f.m='lost';f.fall=true;f.init=true;f.pos.copy(f.in||P);f.pos.z=-3;f.vel.set(i?7:-7,(i?.86:.62)*60,3);f.blink=1.5;tone(FR_TONE[i],1.1,'triangle',.12,FR_TONE[i]*.35)}}}
  else{if(!c.thrown){c.thrown=true;c.held=false;c.tn.st='ret';c.tn.tt=0;F.vel.set(-15,3,0);F.spin=1;F.hurt=.8;cam.shake=RM?0:.6;sfx.whoosh();SQ.chrom=1;c.z=3;c.x=F.pos.x-9;c.y=-9}
    SQ.rot=damp(SQ.rot,-1,3.2,dt);const k=T-10;P.x+=3*dt;P.y-=(k<.7?0:(k-.7)*26)*dt;if(k>2.7)cutEnd()}
  if(c.held){const g=sstep(5,6,T);_c.set(P.x-2.5,P.y-12,-2.5);if(T<5)_c.copy(F.pos).setZ(-1);F.pos.lerp(_c,T<5?0:1-Math.exp(-dt*(4+40*g)));if(g>=1)F.pos.copy(_c);F.pos.x+=Math.sin(T*17)*.05;F.spin=Math.max(F.spin,.25)}}
function cutCam(dt){const c=CUT;if(c.lift&&!c.thrown){c.oy=damp(c.oy,-4,2.6,dt);cam.x=damp(cam.x,SQ.p.x-1.5,2,dt);cam.y=SQ.p.y+c.oy}
  else if(c.thrown){cam.x=damp(cam.x,F.pos.x+3,1.6,dt);cam.y=damp(cam.y,F.pos.y-1,1.8,dt)}
  else{cam.x=damp(cam.x,WX+(camera.aspect<1?(c.sq?2:-1):c.sq?4.5:1),.9,dt);cam.y=damp(cam.y,FLOOR_Y+8.4,1,dt)}}
function cutEnd(skip){if(ST.ph!=='take')return;Object.assign(CUT,{held:false,home:false,w:0});SQ.rot=0;if(SQ.on)squidEnd();wakeReset();document.body.classList.remove('cine','cut','rise');$('fade').classList.remove('on');$('say').classList.remove('on');
  if(skip){F.pos.set(0,-8,0);F.vel.set(0,0,0);cam.x=0;cam.y=-8;cam.zoom=0;F.hurt=0;F.spin=0}
  for(const f of friends){f.m=f.i===2?'in':'lost';f.fall=false;f.set=false;f.tn=null}
  ST.ph='chase';G.t=0;G.energy=100;G.hp=3;save.story=2;persist();storyUI();say('Get them back.',3.4);
  if(!save.tut){G.coach=0;G.coachD=0;renderCoach()}}
/* two rescues on the way down, one button each */
function lostNow(){return ST.ph==='chase'?friends.find(f=>f.m==='lost'):null}
function encounter(dt){const f=lostNow();if(!f)return;const y=LOST_Y[f.i];
  if(F.pos.y<y-8)F.vel.y+=dt*Math.min(90,(y-8-F.pos.y)*30); // never swim past a friend
  if(!f.set){if(F.pos.y-y>34)return;f.set=true;f.init=true;f.at=new V3(F.pos.x+(F.vel.x<0?-3:3),y,-.6);f.pos.copy(f.at);f.vel.set(0,0,0);
    if(f.i===0)for(let k=0;k<3;k++){const a=Math.PI/2+k*TAU/3,j=makeJelly('atolla',f.at.x+Math.cos(a)*4.4,f.at.y+Math.sin(a)*4.4);j.s=1.55;j.g.scale.setScalar(1.55);j.hold={a,k};ENC.j.push(j)}
    else for(let k=0;k<4;k++){const a=k*TAU/4;const v=makeViper(f.at.x+Math.cos(a)*7,f.at.y+Math.sin(a)*4.5);v.nest=true;v.state='nest';v.a=a}}
  const d=Math.hypot(F.pos.x-f.at.x,F.pos.y-f.at.y);
  if(f.i===0){if(!ENC.j.length)friendSaved(f)}
  else{if(d<11.5&&F.bright>.3&&!F.dead)ENC.wake+=dt;else ENC.wake=Math.max(0,ENC.wake-dt*2);
    if(ENC.wake>.45){const n=vipers.filter(v=>v.nest&&v.state==='nest').sort((a,b)=>a.root.position.distanceTo(F.pos)-b.root.position.distanceTo(F.pos)),h=vipers.filter(v=>v.nest&&v.state==='hunt').length;if(h<2&&n[0]){n[0].state='hunt';n[0].t=0;n[0].lost=0;sfx.growl();ENC.wake=0}}
    if(d<2.3&&!F.dead)friendSaved(f)}}
function jellyCut(j){ENC.j.splice(ENC.j.indexOf(j),1);const k=j.hold.k;j.hold=null;ENC.teth[k].t.mesh.visible=false;j.alarm=3;j.vel.subVectors(j.g.position,bodyW).setZ(0).normalize().multiplyScalar(11);sfx.free();timeWarp(.05,.1);cam.shake=RM?0:.4;friends[0].blink=1.2;tone(FR_TONE[0]*(1+.12*(3-ENC.j.length)),.6,'sine',.09);
  for(let i=0;i<30;i++)parts.push({p:j.g.position.clone().lerp(friends[0].pos,Math.random()),v:new V3(rnd(-4,4),rnd(-4,4),rnd(-2,2)),life:rnd(.4,1.1),c:[1.5,.2,.3]})}
function friendSaved(f){f.m='with';f.set=false;f.blink=1.6;ST.cp=f.i+1;G.energy=100;G.hp=3;say(NAMES[f.i]+' is free!',2.6);tone(FR_TONE[f.i],1.2,'sine',.12);tone(FR_TONE[f.i]*1.5,1.1,'sine',.07,null,.14);tone(FR_TONE[f.i]*2,1,'sine',.05,null,.28);
  for(let k=0;k<44;k++)parts.push({p:f.pos.clone(),v:new V3(rnd(-7,7),rnd(-7,7),rnd(-2,3)),life:rnd(.6,1.6),c:f.c.map(v=>v*1.4)});
  for(const o of friends)if(o!==f&&o.m==='with')o.wait=.4;for(const v of vipers)if(v.nest){v.nest=false;v.state='flee';v.t=0}}
function tethers(t){for(const j of ENC.j){const q=ENC.teth[j.hold.k],a=j.g.position,b=friends[0].pos,n=q.pts.length;q.t.mesh.visible=true;
  for(let i=0;i<n;i++){const u=i/(n-1),w=Math.sin(u*Math.PI),r=j.hold.a+t*.3;let x=lerp(a.x,b.x,Math.min(1,u*1.45)),y=lerp(a.y,b.y,Math.min(1,u*1.45)),z=lerp(a.z,b.z,Math.min(1,u*1.45));if(u>.62){const g=(u-.62)/.38*TAU*.9+j.hold.a;x+=Math.cos(g)*.85*sstep(.62,.75,u);y+=Math.sin(g*1.0)*.75*sstep(.62,.75,u);z+=.9*Math.sin(g*.5)}
    q.pts[i].set(x+Math.sin(t*2+u*6+j.hold.k)*.22*w,y+Math.cos(t*1.7+u*5+j.hold.k)*.22*w,z)}q.t.update(q.pts)}}
/* one line of help, only when it is needed */
function objective(d){const f=lostNow(),r={tx:'',a:'',hot:''};if(ST.ph!=='chase'||SQ.on)return r;
  if(!f){r.tx=F.pos.y-FLOOR_Y>34?`Pink is at home, ${fmt(Math.max(0,FLOOR_D-d))} m below`:'Pink is close';r.a=F.pos.y-FLOOR_Y>34?'↓':'';return r}
  const y=LOST_Y[f.i],n=NAMES[f.i];if(!f.set){r.tx=`${n} is ${fmt(Math.max(0,depthOf(y)-d))} m below`;r.a='↓';return r}
  const dx=f.at.x-F.pos.x,dy=y-F.pos.y,far=Math.hypot(dx,dy);
  if(far<(f.i?17:13)){r.hot=f.i?'dark':'dash';r.tx=f.i?'Go dark and sneak in':'Dash into the jellyfish'}
  else{r.a=Math.abs(dx)>Math.abs(dy)?(dx<0?'←':'→'):(dy<0?'↓':'↑');r.tx=`${n} is ${r.a==='←'?'to the left':r.a==='→'?'to the right':r.a==='↑'?'above you':'just below'}`}
  return r}
/* keep a rescue in view: the camera sits between you and your friend, and pulls back */
let encK=0;const encP=new V3();
function encCam(dt){const f=ST.ph==='chase'?friends.find(f=>f.set):null,near=f?1-sstep(20,31,Math.hypot(f.at.x-F.pos.x,f.at.y-F.pos.y)):0;encK=damp(encK,near,1.6,dt);if(f)encP.copy(f.at)}
/* the battle stays at home */
function homeWalls(dt){if(ST.ph!=='fight'||G.won)return;const x=F.pos.x-WX,o=Math.abs(x)-13;if(o>0)F.vel.x-=Math.sign(x)*dt*Math.min(110,o*45);const h=F.pos.y-FLOOR_Y-19;if(h>0)F.vel.y-=dt*Math.min(90,h*30)}
