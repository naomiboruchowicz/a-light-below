/* ---------------- story: a squid steals your three friends; swim down and get them back ----------------
   together -> take -> chase -> fight -> (won) */
const FR_COL=[[1,.62,.2],[.62,.42,1],[1,.4,.6]],FR_TONE=[523,659,784],FR_OFF=[[-3.1,1.9,-3],[-2.3,-2.5,-3.8],[2.5,2.7,-5]];
const ST={ph:'title',t:0,hello:-1,glimpse:0,sayT:0,ck:false,full:true};
const frLight=new THREE.PointLight(0xffffff,0,0,2);scene.add(frLight);
const friends=FR_COL.map((c,i)=>{
  const f={i,c,m:'with',pos:new V3(),vel:new V3(),yaw:0,pitch:0,ph:i*2.1,blink:0,wait:-1,init:false,tn:null,g:new THREE.Group(),u:{uPh:{value:0},uAmp:{value:.05},uJaw:{value:.2},uRim:{value:1.8},uGain:{value:new V3(1,1,1)}}};
  const col=new THREE.Color(...c),body=A.model.clone(true),mats=new Map();
  body.traverse(o=>{if(!o.isMesh||!Object.hasOwn(o.material,'onBeforeCompile'))return;const b=o.material;
    if(!mats.has(b)){const m=b.clone(),n='friend'+mats.size;m.onBeforeCompile=sh=>{b.onBeforeCompile(sh);Object.assign(sh.uniforms,f.u);sh.fragmentShader='uniform vec3 uGain;\n'+sh.fragmentShader.replace('#include <lights_physical_fragment>','diffuseColor.rgb*=uGain;\n#include <lights_physical_fragment>')};m.customProgramCacheKey=()=>n;mats.set(b,m)}
    o.material=mats.get(b)});
  f.g.add(body);
  const rod=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(A.rest),24,.045,7),A.rodMat);f.g.add(rod);
  f.esca=A.esca.clone(true);f.esca.position.copy(A.rest[A.rest.length-1]);f.g.add(f.esca);
  f.esca.traverse(o=>{if(!o.material)return;const src=o.material===A.escaCore.material?'core':o.material===A.bulb.material?'bulb':o.material===A.halo.material?'halo':'';if(!src)return;
    o.material=o.material.clone();f[src]=o;(src==='halo'?o.material.color:o.material.emissive).copy(col)});
  f.g.scale.setScalar(.7);f.g.traverse(o=>{o.frustumCulled=false});scene.add(f.g);return f});
const savedN=()=>friends.filter(f=>f.m==='with'||f.m==='free').length;
function say(text,d=3.2){$('say').textContent=text;$('say').classList.add('on');ST.sayT=d}
function storyFlare(){let k=0;for(const f of friends)if(f.m==='with'||f.m==='in'&&SQ.on)f.wait=.35+.28*k++;if(ST.ph==='together'&&ST.hello<0)ST.hello=0}
function storyStart(ck){ST.t=0;ST.hello=-1;ST.sayT=0;$('say').classList.remove('on');ST.glimpse=0;
  if(ck){ST.ph='chase';ST.full=false;ST.glimpse=2;const x=whale.position.x;F.pos.set(x,FLOOR_Y+20,0);cam.x=x;cam.y=F.pos.y;for(const f of friends){f.m=f.m==='with'||f.m==='free'?'with':'in';f.init=false}}
  else{ST.ph='together';ST.full=true;ST.ck=false;for(const f of friends){f.m='with';f.tn=null}}}
function takeStart(){ST.ph='take';sqInit('take',1);SQ.p.set(F.pos.x+34,F.pos.y-3,-26);SQ.ax=F.pos.x;SQ.n=0;sfx.squid();tensionOn();musicDrop(true);document.body.classList.add('cine')}
/* the theft: one tentacle strike per friend, then it dives */
function squidTake(T,dt){
  if(T<7.8){SQ.p.x=damp(SQ.p.x,F.pos.x+(camera.aspect<1?8:12.5),1.15,dt);SQ.p.y=damp(SQ.p.y,F.pos.y+.4,1,dt);SQ.p.z=damp(SQ.p.z,-9,1.1,dt);
    if(SQ.n<3&&T>3.5+SQ.n*1.25){const tn=SQ.tens[SQ.n%2];tn.fr=friends[SQ.n];tn.st='strike';tn.tt=0;tn.s=0;SQ.n++;SQ.chrom=1;sfx.whoosh()}
    if(T>6.9&&!ST.told){ST.told=true;say('It took your friends.')}}
  else{const k=T-7.8;SQ.p.y-=(3+k*9)*dt;SQ.p.x+=5*dt;SQ.p.z-=5*dt;if(T>11){ST.told=false;squidEnd();ST.ph='chase';say('Get them back.',3.6)}}}
function squidGlimpse(T,dt){SQ.p.x=SQ.ax+SQ.side*lerp(36,-36,T/8.5);SQ.p.y=damp(SQ.p.y,F.pos.y-3.5,.8,dt);if(T>8.5)squidEnd()}
function seize(tn){const f=tn.fr;f.m='held';f.tn=tn;tn.st='ret';tn.tt=0;sfx.grab();tone(FR_TONE[f.i],.9,'triangle',.09,FR_TONE[f.i]*.4);cam.shake=RM?0:.45;
  for(let k=0;k<16;k++)parts.push({p:f.pos.clone(),v:new V3(rnd(-3,3),rnd(-3,3),rnd(-2,2)),life:rnd(.4,1),c:f.c})}
function freeFriend(){const f=friends.find(x=>x.m==='in');if(!f)return;f.m='free';f.init=true;f.pos.copy(f.in||SQ.p);f.pos.z=-5;f.vel.set(-SQ.face*9,6,5);f.blink=1.4;tone(FR_TONE[f.i],1.2,'sine',.12);tone(FR_TONE[f.i]*2,1,'sine',.05,null,.12);G.energy=Math.min(100,G.energy+45);
  for(let k=0;k<34;k++)parts.push({p:f.pos.clone(),v:new V3(rnd(-6,6),rnd(-6,6),rnd(-2,3)),life:rnd(.6,1.5),c:f.c.map(v=>v*1.3)})}
/* each friend that reaches the bones lights its part of the skeleton */
function lightBones(i){WK.on[i]=.01;WK.n++;sfx.wake(WK.n);const p=nodeW(i).clone();
  for(let k=0;k<40;k++){const a=rnd(0,TAU),v=rnd(1,6);parts.push({p:p.clone(),v:new V3(Math.cos(a)*v,Math.sin(a)*v,rnd(-2,2)),life:rnd(.7,1.8),c:friends[i].c.map(v=>v*1.2)})}}
function updateStory(dt){
  if(ST.sayT>0&&(ST.sayT-=dt)<=0)$('say').classList.remove('on');
  if(G.state!=='play'||F.dead)return;ST.t+=dt;
  if(ST.ph==='together'){if(ST.hello>=0)ST.hello+=dt;if(G.coach<0&&(ST.hello>2.8||ST.t>14))takeStart()}
  else if(ST.ph==='chase'){const d=depthOf(F.pos.y);
    if(!SQ.on&&((ST.glimpse===0&&d>1700)||(ST.glimpse===1&&d>4000))){ST.glimpse++;sqInit('glimpse',Math.random()<.5?-1:1);SQ.p.set(F.pos.x+SQ.side*36,F.pos.y-6,-23);SQ.ax=F.pos.x;sfx.growl();for(const f of friends)f.wait=1.8+f.i*.5;if(ST.glimpse===1)say('There they are.',2.6)}
    if(WK.placed&&F.pos.y-FLOOR_Y<22&&!SQ.on)squidStart()}
  else if(ST.ph==='fight'&&!G.won){
    if(WK.n===3){G.won=true;G.energy=100;WK.winT=0;for(const v of vipers){v.state='flee';v.t=0}danger=0;document.body.classList.add('won');sfx.finale();for(const f of friends)f.wait=.6+f.i*.4}
    else if(!SQ.on&&savedN()<3)endDive('away')}}
function updateFriends(dt,t){
  const dir=F.yaw<-Math.PI/2?-1:1;let ln=0;tmp2.set(0,0,0);frLight.color.setRGB(0,0,0);
  for(const f of friends){const i=f.i;
    f.blink=Math.max(0,f.blink-dt*1.1);if(f.wait>0&&(f.wait-=dt)<=0){f.blink=1;if(G.state==='play')tone(FR_TONE[i],.7,'sine',f.m==='in'?.035:.08)}
    f.g.visible=f.m!=='in';
    if(f.m==='in'){if(SQ.on&&SQ.phase!=='omen'){ // three small lights glowing through the squid's side
        const w=(f.in||(f.in=new V3())).set(1.7+i*1.15,.1+.22*Math.sin(t*1.1+i*2),0);SQ.mantle.localToWorld(w);w.z+=3.4;const b=.55+.25*Math.sin(t*2+i*1.7)+f.blink*1.6;const gs=SQ.phase==='glimpse'?1.9:1;gp(w.x,w.y,w.z,(1.1+f.blink*.8)*gs,f.c[0]*b*.55,f.c[1]*b*.55,f.c[2]*b*.55);gp(w.x,w.y,w.z+.05,.3*gs,f.c[0]*b*1.6,f.c[1]*b*1.6,f.c[2]*b*1.6)}continue}
    if(f.m==='held'){const tn=f.tn,tip=_c.copy(tn.pts[tn.pts.length-1]);SQ.body.localToWorld(tip);f.pos.copy(tip);f.vel.set(0,0,0);f.g.rotation.z+=dt*5;if(tn.s<.2){f.m='in';f.tn=null;continue}}
    else{let max=F.vel.length()>7?12.5:8;const a=f.m==='free'?_c.copy(NODES[i]).add(whale.position).setZ(2.2)
        :G.won?_c.set(F.pos.x+[-3.5,3.6,.3][i]+Math.sin(t*.5+i*2)*.5,F.pos.y+[-.3,.3,3][i]+Math.sin(t*.8+i*1.3)*.4,[.4,-.6,-1.6][i])
        :_c.set(F.pos.x+dir*FR_OFF[i][0]+Math.sin(t*.5+i*2)*.7,F.pos.y+FR_OFF[i][1]+Math.sin(t*.7+i*1.3)*.45,FR_OFF[i][2]);
      if(f.m==='free')max=12;if(!G.won&&f.m==='with')a.y=Math.max(a.y,FLOOR_Y+2.2);
      if(!f.init){f.init=true;f.pos.copy(a);f.yaw=F.yaw}
      const to=_tl.subVectors(a,f.pos),L=to.length();if(f.m==='free'&&L<1.4){f.m='with';lightBones(i)}
      if(L>.001)to.multiplyScalar(Math.min(L*1.5,max)/L);const k=f.m==='free'?1.8:2.2;f.vel.x=damp(f.vel.x,to.x,k,dt);f.vel.y=damp(f.vel.y,to.y,k,dt);f.vel.z=damp(f.vel.z,to.z,k,dt);f.pos.addScaledVector(f.vel,dt);
      const wy=f.vel.x<-.5||(f.vel.x<=.5&&dir<0)?-Math.PI+YAW:-YAW;f.yaw=damp(f.yaw,wy,4,dt);f.pitch=damp(f.pitch,clamp(Math.atan2(f.vel.y,Math.abs(f.vel.x)+1.5)*.7,-.6,.6),4,dt);f.g.rotation.set(0,f.yaw,f.pitch)}
    f.g.position.copy(f.pos);const sp=f.vel.length();f.ph+=dt*(2.6+sp*.9);f.u.uPh.value=f.ph;f.u.uAmp.value=.045+sp*.013;f.u.uRim.value=damp(f.u.uRim.value,G.won?3:2.2,1.5,dt);{const gn=G.won?5.5:1.7;f.u.uGain.value.set(gn*(.55+.45*f.c[0]),gn*(.55+.45*f.c[1]),gn*(.55+.45*f.c[2]))}f.u.uJaw.value=f.m==='held'?-.2:.3+.08*Math.sin(t*.9+i*2);
    const b=(.75+.15*Math.sin(t*1.7+i*2))*(f.m==='held'?.35+.65*Math.random():1);
    f.core.material.emissiveIntensity=5*b+f.blink*9;f.bulb.material.emissiveIntensity=1.6*b+f.blink*3;f.halo.material.opacity=Math.min(.95,.72*b+f.blink*.4);f.halo.scale.setScalar(5*b+f.blink*8);
    f.esca.getWorldPosition(_tl);tmp2.add(_tl);ln++;frLight.color.r+=f.c[0];frLight.color.g+=f.c[1];frLight.color.b+=f.c[2]}
  if(ln){frLight.position.copy(tmp2).multiplyScalar(1/ln);frLight.position.z+=G.won?4.5:1;frLight.color.multiplyScalar(1/ln)}
  frLight.intensity=damp(frLight.intensity,ln?(G.won?110:5+3*ln):0,3,dt)}

