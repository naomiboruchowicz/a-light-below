# ---- the last swim home: the squid hunts you. First hide (go dark), then run (dash).
rep("/* ---------------- home: the squid takes the whale skeleton,","""/* ---------------- the hunt, between Purple and home: hide from its eye, then outrun it ---------------- */
const HU={n:0,al:0,h:0,gap:0,late:0};
function huntStart(ph){HU.n++;HU.al=HU.h=HU.late=0;sqInit(ph,F.vel.x<0?-1:1);for(const v of vipers){v.state='flee';v.t=0}
  for(const j of [...jellies])if(!j.hold&&j.g.position.distanceTo(F.pos)>11)killJelly(j);touchDark=false;
  if(ph==='hide')SQ.p.set(F.pos.x+SQ.side*34,F.pos.y+1,-15);
  else{SQ.rot=1;HU.gap=20;SQ.p.set(F.pos.x,F.pos.y+HU.gap,-7);SQ.vis=.6;G.energy=Math.max(G.energy,45);cam.shake=RM?0:.5;sfx.growl()}
  sfx.squid();tensionOn();musicDrop(true)}
function huntAim(dur){const tn=SQ.tens[SQ.alt=(SQ.alt+1)%2];tn.st='aim';tn.tt=0;tn.lock=false;tn.dec=null;tn.dur=dur;tn.miss.set(rnd(-1,1),rnd(-1,1),0).normalize().multiplyScalar(rnd(3,4));SQ.chrom=1;sfx.click()}
const huntBusy=()=>SQ.held||SQ.tens.some(x=>x.st!=='rest');
function huntHide(T,dt){if(SQ.held){HU.h=9;return}
  // the eye, not the body, settles over you
  const ex=eyeW.x-SQ.p.x,k=sstep(0,2.4,T);SQ.p.x=damp(SQ.p.x,F.pos.x-(T>.1?clamp(ex,-9,9):0)+SQ.side*(lerp(26,1.5,k)+Math.sin(T*.9)*1.6*k),2.2,dt);SQ.p.y=damp(SQ.p.y,F.pos.y+2.2,2,dt);SQ.p.z=damp(SQ.p.z,-9,1,dt);
  if(F.dead||G.state!=='play')return;
  if(T>2.3&&HU.h<9){const lit=F.bright>.3;if(lit)HU.al=Math.min(1,HU.al+dt/1.1);else{HU.al=Math.max(0,HU.al-dt);HU.h+=dt}
    if(HU.al>=1&&!huntBusy()){HU.al=.35;sfx.growl();huntAim(.9)}}
  if((HU.h>3||T>16)&&!huntBusy()){if(HU.h<9)pop('It lost you',bodyW,false,true);friends[2].wait=.8;squidLeave()}}
function huntRun(T,dt){if(SQ.held){HU.gap=20;return}
  HU.gap=clamp(HU.gap+(-F.vel.y-8.2)*dt,7,21);SQ.p.x=damp(SQ.p.x,F.pos.x,1.6,dt);SQ.p.y=damp(SQ.p.y,F.pos.y+HU.gap,6,dt);SQ.p.z=damp(SQ.p.z,-4,.8,dt);
  if(F.dead||G.state!=='play')return;if(!RM)cam.shake=Math.max(cam.shake,.12*(1-sstep(9,18,HU.gap)));
  if(HU.gap<11&&!huntBusy()&&T>HU.late){HU.late=T+1.6;huntAim(.7)}
  if(F.pos.y-FLOOR_Y<30)squidLeave()}

/* ---------------- home: the squid takes the whale skeleton,""")
rep("  else if(SQ.phase==='glimpse'){dread=.8;","  else if(SQ.phase==='hide'){dread=.7;jet=1.6;spr=.25+.5*HU.al;huntHide(T,dt)}\n  else if(SQ.phase==='run'){dread=.5;jet=7;spr=HU.gap<13?1.1:.35;huntRun(T,dt)}\n  else if(SQ.phase==='glimpse'){dread=.8;")
rep("SQ.phase==='home'||SQ.phase==='glimpse'))squidLeave(false);","SQ.phase==='home'||SQ.phase==='glimpse'||SQ.phase==='hide'||SQ.phase==='run'))squidLeave(false);")
# it slips away fast between beats, so the next one is never late
rep("else if(SQ.phase==='leave'){","else if(SQ.phase==='leave'&&ST.ph==='chase'){SQ.p.z-=(6+T*14)*dt;SQ.p.x-=SQ.rot?0:SQ.face*9*dt;SQ.p.y+=SQ.rot?9*dt:0;dread=0;jet=6;spr=0;if(T>2.2)squidEnd()}\n  else if(SQ.phase==='leave'){")
rep("SQ.lid=0;SQ.knock.set(0,0,0);","SQ.lid=0;SQ.rot=0;SQ.knock.set(0,0,0);")
# the eye searches while it cannot see you, and locks on when it can
rep("_tl.copy(bodyW);SQ.sock.worldToLocal(_tl);","_tl.copy(bodyW);if(SQ.phase==='hide'){const w=1-HU.al;_tl.x+=Math.sin(T*1.7)*11*w;_tl.y+=Math.sin(T*1.1+1)*6*w}SQ.sock.worldToLocal(_tl);")
rep("*.5:1);\n  if(shine>.01)","*.5:SQ.phase==='hide'?2.2+3*HU.al:1);\n  if(shine>.01)")
rep("if(tn.st==='aim'){if(SQ.phase!=='engage'){","if(tn.st==='aim'){if(SQ.phase!=='engage'&&SQ.phase!=='hide'&&SQ.phase!=='run'){")
rep("(SQ.tens.some(x=>x.st==='aim'||x.st==='strike')?.85:.3):0;","(SQ.tens.some(x=>x.st==='aim'||x.st==='strike')?.85:.3):SQ.phase==='hide'?.15+.75*HU.al:SQ.phase==='run'?1-sstep(9,20,HU.gap):0;")
# a flare gives you away when hiding, and buys a moment when running
rep("function squidFlare(){if(SQ.phase!=='engage')return;","function squidFlare(){if(SQ.phase==='hide'&&SQ.t>1.5){HU.al=1;return}if(SQ.phase==='run'&&HU.gap<16){HU.gap=Math.min(21,HU.gap+5);SQ.flinch=1;SQ.pale=1;for(const tn of SQ.tens)if(tn.st==='aim'){tn.st='rest';tn.ring.visible=false}pop('It flinched',bodyW);sfx.eyeHit();return}if(SQ.phase!=='engage')return;")
rep("if(ST.ph!=='chase'||SQ.on)return r;","if(ST.ph!=='chase')return r;if(SQ.on){if(!SQ.held&&SQ.phase==='hide'){r.hot='dark';r.tx=F.dark>.5?'Stay dark':'Go dark! It’s close'}else if(!SQ.held&&SQ.phase==='run'){r.hot='dash';r.tx='Dash! It’s behind you'}return r}")
rep("    if(WK.placed&&F.pos.y-FLOOR_Y<22&&!SQ.on)squidStart()}","    if(ST.cp===2&&!SQ.on){if(HU.n===0&&d>4300)huntStart('hide');else if(HU.n===1&&d>5300&&F.pos.y-FLOOR_Y>40)huntStart('run')}\n    if(WK.placed&&F.pos.y-FLOOR_Y<22&&!SQ.on)squidStart()}")
rep("encClear();SQ.rot=0;","encClear();SQ.rot=0;HU.n=0;")
# framing: close and still for the eye, wide and looking up for the chase
rep("SQ.phase==='glimpse'?3:SQ.phase==='retreat'","SQ.phase==='glimpse'?3:SQ.phase==='hide'?(camera.aspect<1?6:3):SQ.phase==='run'?(camera.aspect<1?10:9):SQ.phase==='retreat'")
rep("lerp(F.pos.y+F.vel.y*.25,(F.pos.y+encP.y)/2-1,encK*.9),1.8,dt)","lerp(F.pos.y+F.vel.y*.25+(SQ.phase==='run'&&!SQ.held&&camera.aspect>1?3.4+F.vel.y*.3:0),(F.pos.y+encP.y)/2-1,encK*.9),SQ.phase==='run'?3:1.8,dt)")
rep("window.__T={CUT,","window.__T={HU,CUT,")
# nothing else gets in the way of the hunt
rep("if(jellies.length<5)spawnJelly(false);","if(jellies.length<5&&SQ.phase!=='hide'&&SQ.phase!=='run')spawnJelly(false);")
