const eyeW=new V3(),beakW=new V3(),_tl=new V3(),_c=new V3(),_q=new THREE.Quaternion(),_zA=new V3(0,0,1);
function squidStart(){if(SQ.on||G.squidDone||G.state!=='play')return;G.squidDone=true;SQ.on=true;SQ.phase='omen';SQ.t=0;SQ.side=Math.random()<.5?-1:1;SQ.hits=0;SQ.held=false;SQ.eaten=false;SQ.str=0;SQ.flinch=0;SQ.pale=0;SQ.chrom=0;SQ.lid=0;SQ.knock.set(0,0,0);SQ.face=SQ.faceV=SQ.side;
  SQ.p.set(F.pos.x+SQ.side*18,F.pos.y-4,-42);SQ.g.visible=true;for(const tn of SQ.tens){tn.st='rest';tn.s=0;tn.tt=0;tn.ring.visible=false}
  sfx.squid();tensionOn();musicDrop(true);document.body.classList.add('cine');
  toast('Something is watching','A light in the dark','The prey are fleeing. Something huge has noticed your lure.')}
function squidEnd(){SQ.on=false;SQ.phase='';SQ.g.visible=false;SQ.held=false;SQ.slow=1;SQ.threat=0;for(const tn of SQ.tens)tn.ring.visible=false;tensionOff();musicDrop(false);document.body.classList.remove('cine');show('boss',false);show('strug',false)}
function updBoss(){[...$('bossEyes').children].forEach((b,i)=>b.classList.toggle('on',i<SQ.hits));$('bossEyes').setAttribute('aria-label',`Eye hits: ${SQ.hits} of 3`)}
function squidLeave(msg){SQ.phase='leave';SQ.t=0;SQ.held=false;SQ.slow=1;show('boss',false);show('strug',false);for(const tn of SQ.tens)if(tn.st!=='rest'){tn.st='ret';tn.tt=0}
  if(msg)toast('Gone','The giant squid sank away','It lost interest in you. Maybe on another dive.')}
function squidGrab(tn){SQ.held=true;tn.st='grab';tn.ring.visible=false;SQ.str=0;SQ.grabG=0;SQ.holdA.copy(F.pos);SQ.slow=.55;sfx.grab();timeWarp(.04,.16);cam.shake=RM?0:.9;F.hurt=1.2;F.spin=1;G.combo=0;G.comboT=0;
  if(G.hp>1){G.hp--;pop('Grabbed  -1',bodyW,true)}else pop('Grabbed',bodyW,true);
  show('strug',true);$('strugBar').style.transform='scaleX(0)'}
function struggle(){SQ.str=Math.min(1,SQ.str+.13);F.flare=.4;sfx.pulse();cam.shake=RM?0:Math.max(cam.shake,.25);SQ.chrom=Math.max(SQ.chrom,.5);$('strugBar').style.transform=`scaleX(${SQ.str})`}
function squidFree(){const tn=SQ.tens.find(x=>x.st==='grab');if(tn){tn.st='ret';tn.tt=0}SQ.held=false;SQ.slow=1;show('strug',false);
  const v=_tl.subVectors(F.pos,beakW);v.z=0;if(v.lengthSq()<.01)v.set(-SQ.face,0,0);v.normalize();F.vel.copy(v).multiplyScalar(15);F.inv=1.8;F.flare=0;G.energy=Math.max(5,G.energy-8);
  SQ.pale=1;SQ.chrom=1;SQ.next=3;SQ.knock.set(SQ.face*2,0,-2);sfx.free();sfx.flare();timeWarp(.15,.2);cam.shake=RM?0:.5;pop('Broke free',bodyW)}
function squidDevour(){SQ.held=false;SQ.eaten=true;SQ.slow=1;SQ.phase='devour';SQ.t=0;show('strug',false);show('boss',false);G.hp=0;F.dead=.001;sfx.grab();cam.shake=RM?0:1;
  endDive('Taken by a giant squid at '+fmt(depthOf(F.pos.y))+' m','Pulled into the dark')}
function inkBurst(p){for(const k of SQ.ink){k.sp.visible=true;k.sp.position.copy(p).add(_tl.set(rnd(-1.5,1.5),rnd(-1.5,1.5),rnd(-1,1)));k.v.set(-SQ.face*rnd(2,10)+rnd(-3,3),rnd(-3.5,3.5),rnd(-1,5));k.life=1;k.s=rnd(1.5,3.2);k.sp.material.color.setRGB(rnd(.02,.08),rnd(.18,.4),rnd(.7,1.2))}}
function updateInk(dt){for(const k of SQ.ink){if(k.life<=0)continue;k.life-=dt/5;if(k.life<=0){k.sp.visible=false;continue}k.sp.position.addScaledVector(k.v,dt);k.v.multiplyScalar(Math.exp(-dt*1.4));k.s+=dt*2.4;k.sp.scale.setScalar(k.s);k.sp.material.opacity=Math.min(1,k.life*1.6)*.34;
  if(Math.random()<.6){const p=k.sp.position;gp(p.x+rnd(-1,1)*k.s*.4,p.y+rnd(-1,1)*k.s*.4,p.z+rnd(-.5,.5),.12,.3*k.life,.9*k.life,2.2*k.life)}}}
function squidRetreat(){SQ.phase='retreat';SQ.t=0;show('boss',false);for(const tn of SQ.tens){tn.st='ret';tn.tt=0;tn.ring.visible=false}
  inkBurst(_c.copy(SQ.g.position).add(_tl.set(-SQ.face*2,0,1.5)));sfx.ink();sfx.win();timeWarp(.2,.45);SQ.pale=1;
  const pts=Math.round(500*mult(depthOf(F.pos.y)));G.score+=pts;G.hp=3;G.energy=100;F.hurt=0;pop('+'+fmt(pts),eyeW);
  toast('Driven off','The giant squid fled',`It jetted into the dark behind a cloud of glowing ink. +${fmt(pts)} biomass, health and light restored.`);goal('squid')}
function squidFlare(){if(SQ.phase!=='engage')return;
  let parried=false;for(const tn of SQ.tens)if((tn.st==='aim'&&tn.tt/tn.dur>.5)||tn.st==='strike'){tn.st='ret';tn.tt=0;tn.ring.visible=false;parried=true}
  if(parried){sfx.parry();pop('Parried',bodyW);SQ.pale=Math.max(SQ.pale,.6);SQ.next=Math.max(SQ.next,1.4)}
  const d=Math.hypot(eyeW.x-bodyW.x,eyeW.y-bodyW.y);
  if(d<7.5&&SQ.flinch<.25&&SQ.lid>.4){SQ.hits++;SQ.flinch=1;SQ.pale=1;SQ.chrom=1;SQ.knock.set(SQ.face*3.5,1,-3);sfx.eyeHit();timeWarp(.06,.14);cam.shake=RM?0:.5;pop(`Eye hit ${SQ.hits} of 3`,eyeW);updBoss();
    if(SQ.hits>=3)squidRetreat();else for(const tn of SQ.tens)if(tn.st!=='grab'&&tn.st!=='rest'){tn.st='ret';tn.tt=0;tn.ring.visible=false}}
  else if(!parried&&d<17)pop('Closer to the eye',eyeW,true)}
function squidPose(dt,t){
  const SPR=SQ.spread;
  for(const a of SQ.arms){const ca=Math.cos(a.a),sa=Math.sin(a.a),n=a.pts.length;
    for(let k=0;k<n;k++){const u=k/(n-1),L=a.len*u;
      const w1=Math.sin(t*1.25*a.sp+a.ph-u*4.6)*u*1.25,w2=Math.cos(t*a.sp+a.ph*1.7-u*3.7)*u*1.05,curl=u*u*u*1.6*Math.sin(t*.7+a.ph);
      const rad=.78+L*(.12+.3*SPR)+w1+curl;
      a.pts[k].set(-1.35-L*(1-.18*Math.max(0,SPR-.6)*u),ca*rad-sa*w2-u*u*.5,sa*rad+ca*w2)}
    a.t.update(a.pts)}
  for(const tn of SQ.tens){const ca=Math.cos(tn.a),sa=Math.sin(tn.a),n=tn.pts.length;
    _tl.copy(tn.tgt);SQ.body.worldToLocal(_tl);
    const rx=-1.35,ry=ca*.55,rz=sa*.55;_c.set((rx+_tl.x)*.5,(ry+_tl.y)*.5+1.8,(rz+_tl.z)*.5);
    let mode=0,ap=0;if(tn.st==='aim'){ap=Math.min(1,tn.tt/tn.dur);mode=1}else if(tn.st!=='rest')mode=2;
    for(let k=0;k<n;k++){const u=k/(n-1),L=12.5*u;
      const w1=Math.sin(t*.9+tn.ph-u*3.4)*u*1.4,w2=Math.cos(t*.75+tn.ph-u*2.9)*u*1.1,rad=.55+u*1.1+w1;
      let x=rx-L,y=ca*rad-sa*w2-u*u*2.4,z=sa*rad+ca*w2;
      if(mode){const w=mode===1?-.22*sstep(0,1,ap)*u:tn.st==='strike'?clamp(tn.s*1.7-u*.7,0,1):tn.s;
        if(w!==0){const iu=1-u,bx=iu*iu*rx+2*u*iu*_c.x+u*u*_tl.x,by=iu*iu*ry+2*u*iu*_c.y+u*u*_tl.y,bz=iu*iu*rz+2*u*iu*_c.z+u*u*_tl.z;x+=(bx-x)*w;y+=(by-y)*w;z+=(bz-z)*w}}
      tn.pts[k].set(x,y,z)}
    tn.t.update(tn.pts)}
  let si=0;
  const put=(tb,i,th,sc)=>{const o=i*3,c=Math.cos(th),s=Math.sin(th),dx=tb.Nv[o]*c+tb.Bv[o]*s,dy=tb.Nv[o+1]*c+tb.Bv[o+1]*s,dz=tb.Nv[o+2]*c+tb.Bv[o+2]*s,r=tb.rr[i],p=tb.P[i];
    dummy.position.set(p.x+dx*r*.9,p.y+dy*r*.9,p.z+dz*r*.9);_tl.set(dummy.position.x+dx,dummy.position.y+dy,dummy.position.z+dz);dummy.scale.setScalar(r*sc);dummy.lookAt(_tl);dummy.updateMatrix();SQ.suck.setMatrixAt(si++,dummy.matrix)};
  for(const a of SQ.arms)for(let i=4;i<26;i+=2)put(a.t,i,Math.PI,.42);
  for(const tn of SQ.tens)for(let i=37;i<47;i++){put(tn.t,i,Math.PI-.5,.36);put(tn.t,i,Math.PI+.5,.36)}
  SQ.suck.count=si;SQ.suck.instanceMatrix.needsUpdate=true}
function updateSquid(dt,t){
  if(!SQ.on){SQ.vis=damp(SQ.vis,0,1.2,dt);SQ.dread=damp(SQ.dread,0,1,dt);SQ.rim.intensity=SQ.vis*1.1;SQ.threat=0;
    if(G.state==='play'&&!F.dead&&!G.squidDone){const d=depthOf(F.pos.y);if(d>3000&&(Math.random()<dt/9||d>3800))squidStart()}
    return}
  SQ.t+=dt;const T=SQ.t;
  if(G.state!=='play'&&!SQ.eaten&&(SQ.phase==='omen'||SQ.phase==='pass'||SQ.phase==='engage'))squidLeave(false);
  let open=1,spr=.4+.12*Math.sin(t*.5),dread=.35,jet=1.2;
  const fy=FLOOR_Y+floorH(SQ.p.x,0)+4.5;
  if(SQ.phase==='omen'){SQ.p.x=damp(SQ.p.x,F.pos.x+SQ.side*18,.5,dt);SQ.p.y=damp(SQ.p.y,F.pos.y-4,.5,dt);open=T>1.2&&T<4?1:0;dread=1;
    if(T>5){SQ.phase='pass';SQ.t=0;SQ.ax=F.pos.x;SQ.p.set(F.pos.x+SQ.side*32,F.pos.y-1.5,-16);SQ.face=SQ.faceV=SQ.side;sfx.growl()}}
  else if(SQ.phase==='pass'){SQ.p.x=SQ.ax+SQ.side*lerp(32,-28,T/7.5);SQ.p.y=damp(SQ.p.y,Math.max(fy,F.pos.y-1.5+Math.sin(T*.6)*1.2),1,dt);dread=1;jet=2.4;sighted('squid');
    if(T>7.5){SQ.phase='engage';SQ.t=0;SQ.next=2.2;show('boss',true);updBoss();sfx.growl();cam.shake=RM?0:.3;for(const v of vipers){v.state='flee';v.t=0}
      toast('Giant squid','It is hunting you','Flare straight into its eye three times. Dodge when the red ring locks. Going dark spoils its aim.')}}
  else if(SQ.phase==='engage'){const dx=SQ.p.x-F.pos.x;if(dx*SQ.face<-1.5)SQ.face=-SQ.face;
    SQ.p.x=damp(SQ.p.x,F.pos.x+SQ.face*10.5,.8,dt);SQ.p.y=damp(SQ.p.y,Math.max(fy,F.pos.y+1+Math.sin(T*.5)*1.3),.8,dt);SQ.p.z=damp(SQ.p.z,-8,.9,dt);
    if(!SQ.held&&G.state==='play'&&!F.dead){const busy=SQ.tens.some(x=>x.st!=='rest');if(!busy)SQ.next-=dt;
      if(SQ.next<=0&&!busy&&T>2.5){const close=Math.hypot(eyeW.x-F.pos.x,eyeW.y-F.pos.y)<8.5;SQ.alt=(SQ.alt+1)%2;const tn=SQ.tens[SQ.alt];tn.st='aim';tn.tt=0;tn.lock=false;tn.dur=(close?.8:1.25)*(1-.1*SQ.hits);
        tn.miss.set(rnd(-1,1),rnd(-1,1),0).normalize().multiplyScalar(rnd(2.8,4));SQ.next=rnd(1.6,2.8)-SQ.hits*.25;SQ.chrom=Math.max(SQ.chrom,.7);sfx.click()}}
    if(T>55)squidLeave(true)}
  else if(SQ.phase==='retreat'){const sp=24*Math.exp(-T*.9)+2;SQ.p.x+=SQ.face*sp*dt;SQ.p.z-=sp*.55*dt;SQ.p.y-=sp*.1*dt;jet=6;spr=0;dread=0;if(T>6)squidEnd()}
  else if(SQ.phase==='leave'){SQ.p.z-=6*dt;SQ.p.y-=1.2*dt;dread=0;if(T>6)squidEnd()}
  else if(SQ.phase==='devour'){SQ.p.z-=2.2*dt;SQ.p.y-=.5*dt;spr=-.3;dread=0;if(T>9)squidEnd()}
  if(!SQ.on)return;
  SQ.dread=damp(SQ.dread,dread,1.5,dt);
  SQ.vis=damp(SQ.vis,SQ.phase==='omen'?0:1,1,dt);SQ.rim.intensity=SQ.vis*1.1;
  SQ.flinch=Math.max(0,SQ.flinch-dt*.8);SQ.pale=Math.max(0,SQ.pale-dt*.5);
  SQ.chrom=Math.max(SQ.phase==='engage'?.15+.25*SQ.hits/3:0,SQ.chrom-dt*.7);
  if(SQ.held)spr=1.7;
  SQ.spread=damp(SQ.spread,spr,2.5,dt);
  SQ.knock.multiplyScalar(Math.exp(-dt*1.6));
  SQ.faceV=damp(SQ.faceV,SQ.face,2.2,dt);
  SQ.jp+=dt*jet;const pulse=Math.pow(Math.max(0,Math.sin(SQ.jp)),3);SQ.mantle.scale.set(1,1-pulse*.12,1-pulse*.12);SQ.fin.rotation.x=Math.sin(t*1.6)*.28;
  SQ.g.position.copy(SQ.p).add(SQ.knock);SQ.g.scale.set(SQ.faceV,1,1);SQ.g.rotation.set(0,0,Math.sin(T*.35)*.05);
  SQ.g.updateMatrixWorld(true);
  sqU.uTime.value=t;sqU.uChrom.value=SQ.chrom;sqU.uPale.value=SQ.pale;
  // eye: lids, pupil, gaze, eyeshine
  const blink=(T%7.3)<.18?1:0;
  SQ.lid=damp(SQ.lid,open*(1-SQ.flinch)*(1-blink),SQ.flinch>.5?25:9,dt);
  const lo=.08+1.12*SQ.lid;SQ.lidT.rotation.x=-lo;SQ.lidB.rotation.x=lo;
  SQ.ball.getWorldPosition(eyeW);const lit=Math.min(1,lightAt(eyeW)*1.5);
  SQ.pupil=damp(SQ.pupil,SQ.flinch>.15?.3:lerp(1.2,.45,lit),4,dt);SQ.pup.scale.set(SQ.pupil*1.12,SQ.pupil,1);
  _tl.copy(bodyW);SQ.sock.worldToLocal(_tl);_tl.normalize();if(_tl.z<.5){_tl.z=.5;_tl.normalize()}_q.setFromUnitVectors(_zA,_tl);SQ.ball.quaternion.slerp(_q,1-Math.exp(-dt*4));
  const dz=camera.position.z-eyeW.z,shine=SQ.lid*(.35+lit*1.6)*(SQ.phase==='omen'?Math.min(20,Math.exp(.0009*dz*dz))*.5:1);
  if(shine>.01){gp(eyeW.x,eyeW.y,eyeW.z+.9,1.3*SQ.pupil+.3,.55*shine,.5*shine,.28*shine);gp(eyeW.x-.25,eyeW.y+.3,eyeW.z+1.1,.25,.8*shine,.8*shine,.7*shine)}
  if(SQ.phase==='engage'&&lit>.2)sighted('squid');
  // tentacles
  for(const tn of SQ.tens){tn.tt+=dt;
    if(tn.st==='aim'){if(SQ.phase!=='engage'){tn.st='rest';tn.ring.visible=false;continue}const ap=tn.tt/tn.dur;
      if(ap<.7){tn.tgt.copy(F.pos).addScaledVector(F.vel,.3);if(F.dark>.5)tn.tgt.add(tn.miss);tn.tgt.z=F.pos.z}else if(!tn.lock){tn.lock=true;sfx.lock()}
      const r=tn.ring;r.visible=true;r.position.copy(tn.tgt);r.scale.setScalar(lerp(3.4,1.05,sstep(0,.7,ap)));r.material.opacity=.3+.6*ap;
      if(tn.lock){const f=.5+.5*Math.sin(t*45);r.material.color.setRGB(1,.35+.5*f,.37+.4*f)}else r.material.color.setRGB(1,.35,.37);
      gp(tn.tgt.x,tn.tgt.y,tn.tgt.z,.5+ap*.6,.6*ap,.05,.06);
      if(ap>=1){tn.st='strike';tn.tt=0;tn.s=0;sfx.whoosh()}}
    else if(tn.st==='strike'){tn.s=Math.min(1,tn.tt/.18);if(tn.s>=1){tn.ring.visible=false;
        if(tn.tgt.distanceTo(bodyW)<1.25*F.size+.45&&F.inv<=0&&!F.dead&&G.state==='play'&&!SQ.held)squidGrab(tn);
        else{tn.st='hold';tn.tt=0;cam.shake=RM?0:Math.max(cam.shake,.25);for(let i=0;i<14;i++)parts.push({p:tn.tgt.clone(),v:new V3(rnd(-3,3),rnd(-3,3),rnd(-2,2)),life:rnd(.3,.7),c:[.4,.9,1.2]})}}}
    else if(tn.st==='hold'){if(tn.tt>.35){tn.st='ret';tn.tt=0}}
    else if(tn.st==='ret'){tn.s=Math.max(0,tn.s-dt/.7);if(tn.s<=0)tn.st='rest'}
    else if(tn.st==='grab'){tn.s=1;tn.tgt.copy(F.pos)}
    if(tn.st!=='aim')tn.ring.visible=false}
  SQ.threat=SQ.held?1:SQ.phase==='engage'?(SQ.tens.some(x=>x.st==='aim'||x.st==='strike')?.85:.3):0;
  squidPose(dt,t);
  SQ.beak.getWorldPosition(beakW);
  if(SQ.held){SQ.grabG+=dt/3.6;SQ.str=Math.max(0,SQ.str-dt*.17);$('strugBar').style.transform=`scaleX(${SQ.str})`;
    F.pos.lerpVectors(SQ.holdA,beakW,SQ.grabG*SQ.grabG);F.pos.x+=Math.sin(t*23)*.12;F.pos.y+=Math.cos(t*19)*.1;F.hurt=Math.max(F.hurt,.5);
    if(SQ.str>=1)squidFree();else if(SQ.grabG>=1)squidDevour()}
  if(SQ.eaten&&SQ.phase==='devour')F.pos.copy(beakW);
}
