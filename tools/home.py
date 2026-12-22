# ---- home: new opening, a rescue per button, final battle where it began
rep("const M_PER=14,","const M_PER=18,")
rep("/* ---------------- story: a squid steals your three friends;",rd('tools/home.js')+"\n/* ---------------- story: a squid steals your three friends;")
rep("save.story=s.story||s.home||s.wins?1:0;","save.story=s.story===2?2:0;if(!save.story)save.home=0;")
# start / checkpoints
i=s.index("function storyStart(ck,tale){");j=s.index("function takeStart()",i)
s=s[:i]+"""function storyStart(ck,tale){tale=tale||!save.story;ST.t=0;ST.sayT=0;$('say').classList.remove('on');encClear();SQ.rot=0;document.body.classList.remove('cine','cut','rise');CUT.held=false;CUT.home=false;
  if(!ck)ST.cp=0;ST.full=!ck;ST.glimpse=ST.cp>1?1:0;
  if(tale&&!ck){G.coach=-1;show('coach',false);cutStart();return}
  ST.ph='chase';for(const f of friends){f.m=f.i===2?'in':f.i<ST.cp?'with':'lost';f.tn=null;f.init=false}
  if(ck){const x=ST.cp===3?whale.position.x:0;F.pos.set(x,ST.cp===3?FLOOR_Y+20:LOST_Y[ST.cp-1],0);cam.x=x;cam.y=F.pos.y}
  if(!ck||ST.cp<3)say(ck?`Get ${NAMES[ST.cp]} back.`:'Get them back.',3)}
"""+s[j:]
i=s.index("function takeStart()");j=s.index("function squidGlimpse(",i);s=s[:i]+s[j:]
rep("const ST={ph:'title',","const ST={cp:0,ph:'title',")
i=s.index("  if(ST.ph==='together'){if(ST.re");j=s.index("\n",i);s=s[:i]+"  if(ST.ph==='take')cutUpdate(dt);"+s[j:]
i=s.index("    if(!SQ.on&&((ST.glimpse===0&&d>1700)");j=s.index("\n",i)
s=s[:i]+"""    encounter(dt);if(!SQ.on&&ST.glimpse===0&&ST.cp===1&&d>2700&&d<3400){ST.glimpse=1;sqInit('glimpse',Math.random()<.5?-1:1);SQ.p.set(F.pos.x+SQ.side*36,F.pos.y-6,-23);SQ.ax=F.pos.x;sfx.growl();friends[2].wait=2.2}"""+s[j:]
rep("else if(SQ.phase==='take'){dread=1;spr=T>7.6?0:.9;jet=T>7.6?6:2.2;squidTake(T,dt)}","else if(SQ.phase==='home'){dread=T<5?1:.3;spr=T>5?.05:.9;jet=T>5?7:2.2;squidHome(T,dt)}")
rep("SQ.phase==='take'||SQ.phase==='glimpse'))squidLeave","SQ.phase==='home'||SQ.phase==='glimpse'))squidLeave")
rep("SQ.g.rotation.set(0,0,Math.sin(T*.35)*.05);","SQ.g.rotation.set(0,0,Math.sin(T*.35)*.05+(SQ.rot||0)*Math.PI/2*SQ.faceV);")
rep("SQ.on&&(SQ.phase==='engage'||SQ.phase==='take'&&SQ.t<8)?","SQ.on&&SQ.phase==='engage'?")
rep("const zt=G.won?","const zt=ST.ph==='take'?CUT.z:G.won?")
rep("}else{cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt)","}else if(ST.ph==='take'&&G.state==='play')cutCam(dt);else{cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt)")
# the player is not in control during the opening
rep("  else{const kx=(keys.d","  else if(ST.ph==='take'){tx=CUT.x+(CUT.thrown?0:Math.sin(t*.6)*.6);ty=CUT.y+Math.sin(t*.9)*.35}\n  else{const kx=(keys.d")
rep("const held=SQ.held||SQ.eaten;if(held)","const held=SQ.held||SQ.eaten||CUT.held;if(held)")
rep("  if((ST.ph==='together'||ST.ph==='take')&&G.state==='play'&&F.pos.y<-24)F.vel.y+=dt*24;","")
rep("const playing=G.state==='play'&&!F.dead;","const playing=G.state==='play'&&!F.dead&&ST.ph!=='take';")
rep("const dark=(G.state==='play')&&(","const dark=(G.state==='play')&&ST.ph!=='take'&&(")
rep("const pl=G.state==='play'&&!F.dead;lureRing","const pl=G.state==='play'&&!F.dead&&ST.ph!=='take';lureRing")
rep("if(G.state!=='play'||F.dead)return;if(SQ.held){struggle()","if(G.state!=='play'||F.dead||ST.ph==='take')return;if(SQ.held){struggle()")
rep("  const d=depthOf(F.pos.y);G.maxDepth=","  if(ST.ph==='take')return;\n  const d=depthOf(F.pos.y);G.maxDepth=")
rep("const drain=ST.ph==='together'||ST.ph==='take'?0:(1.7","const drain=(1.7")
rep("const want=G.state!=='play'||SQ.on||G.won?0:","const want=G.state!=='play'||SQ.on||G.won||ST.ph==='take'||friends.some(f=>f.set)?0:")
# jellies holding Gold
rep("j.vel.x*=Math.exp(-dt*.4);g.position.addScaledVector(j.vel,dt);","j.vel.x*=Math.exp(-dt*.4);if(j.hold){const f=friends[0],a=j.hold.a+Math.sin(t*.35)*.25,q=1-Math.exp(-dt*3);j.vel.set(0,0,0);g.position.x+=(f.at.x+Math.cos(a)*4.4-g.position.x)*q;g.position.y+=(f.at.y+Math.sin(a)*4.4+pulse*.35-g.position.y)*q;g.position.z+=(-.4-g.position.z)*q}g.position.addScaledVector(j.vel,dt);")
rep("    if(d<R&&G.state==='play'&&!F.dead){tmp","    if(d<R&&j.hold&&G.state==='play'&&!F.dead&&F.dash)jellyCut(j);\n    else if(d<R&&G.state==='play'&&!F.dead&&ST.ph!=='take'&&j.alarm<4.9){tmp")
rep("if(Math.abs(g.position.x-F.pos.x)>36||Math.abs(g.position.y-F.pos.y)>28){killJelly","if(!j.hold&&(Math.abs(g.position.x-F.pos.x)>36||Math.abs(g.position.y-F.pos.y)>28)){killJelly")
# nest around Purple
rep("    if(v.state==='wander'){v.ph+=","    if(v.nest&&v.state==='wander')v.state='nest';\n    if(v.state==='nest'){v.a+=dt*.42;const c=friends[1].at;wx=clamp((c.x+Math.cos(v.a)*7-p.x)*1.6,-3.4,3.4);wy=clamp((c.y+Math.sin(v.a)*4.4-p.y)*1.6,-3,3);wz=-p.z*.3-.5}\n    else if(v.state==='wander'){v.ph+=")
rep("if(d<9){v.state='stun';v.t=0}else if(d<26&&v.state==='wander')","if(d<9&&v.state!=='nest'){v.state='stun';v.t=0}else if(d<(v.nest?14:26)&&(v.state==='wander'||v.state==='nest'))")
rep("if(Math.abs(p.x-F.pos.x)>48||","if(!v.nest&&(Math.abs(p.x-F.pos.x)>48||");rep("(want===0&&Math.abs(p.x-F.pos.x)>26)){killViper","(want===0&&Math.abs(p.x-F.pos.x)>26))){killViper")
# friends: lost on the way up, held somewhere, dim when you go dark, decoys in the fight
rep("f.g.visible=f.m!=='in'&&FACE.k<.4;","f.g.visible=f.m!=='in'&&FACE.k<.4&&(f.m!=='lost'||f.set||f.fall);if(f.m==='lost'&&!f.g.visible)continue;")
rep("    else{let max=F.vel.length()>7?12.5:8;const a=f.m==='free'","""    else if(f.m==='lost'){if(f.fall){f.vel.y-=dt*30;f.vel.multiplyScalar(Math.exp(-dt*.9));f.pos.addScaledVector(f.vel,dt);f.g.rotation.z+=dt*7}
      else{f.pos.set(f.at.x+Math.sin(t*2.3)*.12,f.at.y+Math.sin(t*1.3)*.18,f.at.z);f.yaw=damp(f.yaw,F.pos.x<f.pos.x?-Math.PI+YAW:-YAW,3,dt);f.g.rotation.set(0,f.yaw,Math.sin(t*3)*.12);gp(f.pos.x,f.pos.y,f.pos.z+.8,2.6,f.c[0]*.1,f.c[1]*.1,f.c[2]*.1)}}
    else{if(f.decoy>0)f.decoy-=dt;let max=f.decoy>0?15:F.vel.length()>7?12.5:8;const a=f.m==='with'&&f.decoy>0&&SQ.phase==='engage'?_c.set(SQ.p.x-SQ.face*(8+i),SQ.p.y+(i?-4.5:5)+Math.sin(t*5)*1.4,-3.5):f.m==='free'""")
rep(":G.won?_c.set(F.pos.x+",":G.won||CUT.home?_c.set(F.pos.x+")
rep("const gn=G.won?5.5:1.7;","const gn=G.won?5.5:CUT.home?4:f.m==='lost'?3.4:1.7;")
rep("const b=(.75+.15*Math.sin(t*1.7+i*2))*(f.m==='held'?.35+.65*Math.random():1);","const b=(.75+.15*Math.sin(t*1.7+i*2))*(f.m==='held'?.35+.65*Math.random():f.m==='with'?1-.93*F.dark:1);")
rep("f.halo.scale.setScalar(5*b+f.blink*8);","f.halo.scale.setScalar(5*b+f.blink*8);if(f.m==='lost')continue;")
rep("frLight.position.z+=G.won?4.5:1;","frLight.position.z+=G.won||CUT.home?4.5:1;")
rep("ln?(G.won?110:5+3*ln):0","ln?(CUT.home?26:G.won?110:(5+3*ln)*(1-.9*F.dark)):0")
rep("  if(ln){frLight","  tethers(t);\n  if(ln){frLight")
# the fight: three hits free Pink; the other two draw some of the strikes
rep("  SQ.hits=savedN();for(const f of friends)","  for(const f of friends)")
rep("ST.ph='fight';ST.ck=true;","ST.ph='fight';ST.cp=3;")
rep("WK.placed||F.pos.y-FLOOR_Y>=22)","WK.placed||ST.cp<2||F.pos.y-FLOOR_Y>=22)")
rep("cam.shake=RM?0:.5;freeFriend();\n","cam.shake=RM?0:.5;if(SQ.hits>=3)freeFriend();else pop(`${SQ.hits} of 3`,eyeW);bossHint();\n")
rep("function squidFlare(){","function bossHint(){$('bossH').textContent=SQ.hits?`Eye hit ${SQ.hits} of 3`:'Flare into its eye'}\nfunction squidFlare(){")
rep('<span class="hint">Flare into its eye</span>','<span class="hint" id="bossH">Flare into its eye</span>')
rep("SQ.next=2.2;show('boss',true);","SQ.next=2.2;SQ.atk=0;bossHint();show('boss',true);")
rep("tn.st='aim';tn.tt=0;tn.lock=false;","tn.st='aim';tn.tt=0;tn.lock=false;tn.dec=null;if(++SQ.atk%2===0){const h=friends.filter(f=>f.m==='with');if(h.length){tn.dec=h[(SQ.atk>>1)%h.length];tn.dec.decoy=3.4;tn.dec.blink=1.2;tone(FR_TONE[tn.dec.i],.5,'sine',.08)}}")
rep("if(ap<.7){tn.tgt.copy(F.pos).addScaledVector(F.vel,.3);if(F.dark>.5)tn.tgt.add(tn.miss);tn.tgt.z=F.pos.z}","if(ap<.7){if(tn.dec)tn.tgt.copy(tn.dec.pos);else{tn.tgt.copy(F.pos).addScaledVector(F.vel,.3);if(F.dark>.5)tn.tgt.add(tn.miss);tn.tgt.z=F.pos.z}}")
rep("if(ap>=1){tn.st='strike';","if(ap>=1){if(tn.dec){tn.dec.vel.set(-SQ.face*13,tn.dec.i?-9:9,2);tn.dec.decoy=0;tn.dec=null}tn.st='strike';")
rep("SQ.next=rnd(1.6,2.8)-SQ.hits*.25;","SQ.next=rnd(1.2,2.1)-SQ.hits*.2;")
# HUD
i=s.index("   if(ST.ph==='together'){if(ST.hello<0");j=s.index("\n",i)
s=s[:i]+"   const ob=objective(d);if(hunted&&!ob.hot){tx='Go dark to hide';hot=true}else{tx=ob.tx;a=ob.a;hot=!!ob.hot}"+s[j:]
rep("$('act-flare').classList.toggle('call',hot&&!hunted);$('act-dark').classList.toggle('call',hunted)","$('act-dash').classList.toggle('call',ob.hot==='dash');$('act-dark').classList.toggle('call',hunted||ob.hot==='dark')")
rep("b.classList.toggle('on',friends[i].m==='in'))","{const m=friends[i].m;b.classList.toggle('on',m==='lost'||m==='in'&&ST.ph!=='take');b.style.top=trk(i<2?depthOf(LOST_Y[i]):FLOOR_D)})")
i=s.index("#trFr{position:absolute");j=s.index("\n",i)
s=s[:i]+"#trFr{position:absolute;inset:0}#trFr b{position:absolute;right:-14px;width:30px;margin-top:-13px;opacity:0;transition:opacity .3s}#trFr b.on{opacity:1}#trNow{z-index:1}"+s[j:]
rep("#say.on~#toast{opacity:0!important}","""#say.on~#toast{opacity:0!important}
#fade{position:fixed;inset:0;z-index:4;background:#000305;opacity:0;pointer-events:none;transition:opacity 1.3s ease}#fade.on{opacity:1;transition:none}
#bSkip{display:none;position:absolute;right:var(--edgeR);bottom:max(9vh,28px);pointer-events:auto;z-index:6}body.cut #bSkip{display:block}
body.cut #fr,body.cut #obj{opacity:0}body.rise #track{opacity:1!important}""")
rep('  <div id="acts" role="group"','  <button type="button" id="bSkip">Skip</button>\n  <div id="acts" role="group"')
rep('<div id="hud" class="hide">','<div id="fade" aria-hidden="true"></div>\n<div id="hud" class="hide">')
rep("$('coachSkip').onclick=coachDone;","$('coachSkip').onclick=coachDone;$('bSkip').onclick=()=>cutEnd(true);addEventListener('keydown',e=>{if(e.key==='Enter'&&ST.ph==='take'&&G.state==='play'){e.preventDefault();cutEnd(true)}});")
s=s.replace("b:'Your friends follow you.'","b:'Your friends are below you.'").replace("b:'Say hello. They will flash back.'","b:'A flash stuns hunters and draws food in.'")
# words
i=s.index("function storyUI(){");j=s.index("\n",i);s=s[:i]+"function storyUI(){show('bTale',!!save.story)}"+s[j:]
rep("A giant squid steals your friends. Swim down and get them back.</p>","A giant squid took your home and your friends. Go and get them back.</p>")
i=s.index("const N_LEFT=");j=s.index("\n",i)+1;s=s[:i]+s[j:]
rep("win?'Together again':fight?N_LEFT[3-n]:ST.ph==='chase'?'You didn’t reach them':'Dive over'","win?'Together again':lost0?'Dive over':n===0?'You didn’t reach them':n===1?'Two are still down there':'Pink is still down there'")
rep("fight=ST.ph==='fight',","fight=ST.ph==='fight',lost0=ST.ph==='take',")
rep("m from your friends`","m from home`")
rep("const lost=ST.ph==='together'||ST.ph==='take';","const lost=lost0;")
rep("fight?(n===2?'Go back for the last one':'Go back for them'):'Try again';ST.again=fight&&!win;","ST.cp?`Go back for ${ST.cp===1?'Purple':'Pink'}`:'Try again';ST.again=ST.cp>0&&!win;")
rep("function endDive(why,win){\n  if(G.state!=='play')return;","function endDive(why,win){\n  if(G.state!=='play')return;document.body.classList.remove('cut','rise');CUT.held=false;")
s=_re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1A 3D deep-sea game: a giant squid takes your whale-skeleton home and scatters your three anglerfish friends. Free each one on the way down, then win your home back.',s)
rep("window.__T={FACE,","window.__T={CUT,ENC,LOST_Y,cutEnd,encounter,FACE,")
s=s.replace("SQ.rim.intensity=SQ.vis*2.6;","SQ.rim.intensity=SQ.vis*(SQ.phase!=='home'?2.6:SQ.p.y-FLOOR_Y<42?.6:5);")
rep("cam.zoom=damp(cam.zoom,zt,SQ.held?2.5:1.1,dt)","cam.zoom=damp(cam.zoom,zt,SQ.held||CUT.lift&&ST.ph==='take'?2.5:1.1,dt)")
rep("  if(dash)G.energy-=dt*3.5;","  F.dash=dash&&F.vel.length()>2.5;if(dash)G.energy-=dt*3.5;")
rep("cam.fx=damp(cam.fx,","encCam(dt);cam.fx=damp(cam.fx,")
rep("cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt);cam.y=damp(cam.y,F.pos.y+F.vel.y*.25,1.8,dt)","cam.x=damp(cam.x,lerp(F.pos.x+F.vel.x*.35+cam.fx,(F.pos.x+encP.x)/2,encK*.9),1.8,dt);cam.y=damp(cam.y,lerp(F.pos.y+F.vel.y*.25,(F.pos.y+encP.y)/2-1,encK*.9),1.8,dt)")
rep(":!SQ.on?0:SQ.phase==='omen'",":!SQ.on?encK*(camera.aspect<1?9:7):SQ.phase==='omen'")
rep("  F.dash=dash&&","  homeWalls(dt);\n  F.dash=dash&&")
rep("if(f.m==='lost')continue;\n    f.esca","if(f.m==='lost'){if(f.set){frLight.position.copy(f.pos);frLight.position.z+=3.4;frLight.position.y+=1.5;frLight.color.setRGB(...f.c);capt=true}continue}\n    f.esca")
rep("  tethers(t);\n  if(ln){","  tethers(t);\n  if(ln&&!capt){")
rep("ln?(CUT.home?26","capt?34+10*Math.sin(t*2.1):ln?(CUT.home?26")
rep("let ln=0;tmp2.set(0,0,0);","let ln=0,capt=false;tmp2.set(0,0,0);")
rep("(1.-smoothstep(10.,15.,uW))","(1.-smoothstep(6.,8.3,uW))")
rep("SQ.p.x=damp(SQ.p.x,F.pos.x+SQ.face*(camera.aspect<1?7.5:14),.8,dt)","SQ.p.x=damp(SQ.p.x,clamp(F.pos.x+SQ.face*(camera.aspect<1?7.5:14),WX-19,WX+19),.8,dt)")
rep("toast(ZONES[z][1],fmt(ZONES[z][0])+' m','')","0")
rep("Math.max(SQ.vis,FACE.k));","Math.max(SQ.vis,FACE.k,CUT.home?1:0));")

exec(rd('tools/polish.py'))
