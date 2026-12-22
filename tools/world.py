# ---- seafloor, whale fall, win
block("/* ---------------- seafloor + whale fall ---------------- */","/* ---------------- plankton ---------------- */",rd('tools/world.js')+'\n')
block("  const wx=Math.round(F.pos.x/180)*180+40;","  for(let i=parts.length-1;","""  const nearFloor=F.pos.y-FLOOR_Y<34;
  if(nearFloor&&!WK.placed&&G.state==='play'){WK.placed=true;placeWhale(F.pos.x+(F.vel.x<-.5?-26:26))}
  whale.visible=floor.mesh.visible=life.stone.visible=life.pen.visible=life.sponge.visible=nearFloor;
  if(nearFloor){updateWhale(dt,t);if(Math.abs(F.pos.x-WX)<17)sighted('whale')}else WK.near=-1;
""")
rep("function updateWorld(dt,t){\n  updateFloor(cam.x);","function updateWorld(dt,t){\n  if(F.pos.y-FLOOR_Y<60)updateFloor(cam.x);")
rep("if(id==='whale')goal('whale');const first","const first")
rep("t:'Find the whale fall'","t:'Wake the whale fall'")
rep("fact:'A whale carcass on the seafloor can feed a whole community of deep-sea life for decades.'","fact:'One carcass can feed a whole community for decades. The red plumes are worms that eat bone.'")
rep("sfx.flare();coachNext(1);","sfx.flare();coachNext(1);whaleFlare();")
rep("  win(){[392","  wake(n){[262,330,392,523].forEach((f,i)=>tone(f*[1,1.125,1.333][n-1],2.4,'sine',.07,null,i*.09));noise(1.2,.2,900)},\n  finale(){[131,196,262,330,392,523,659,784].forEach((f,i)=>tone(f,5.5-i*.3,'sine',.07,null,.5+i*.22));tone(65,6,'sine',.25)},\n  win(){[392")
rep("  if(!F.dead){const drain","  if(G.won){WK.winT+=dt;G.energy=100;if(WK.winT>5.5)endDive('','Life in the dark',true)}\n  if(!F.dead&&!G.won){const drain")
rep("if(F.inv>0||F.dead||G.state!=='play')return false;","if(F.inv>0||F.dead||G.won||G.state!=='play')return false;")
s=s.replace("G.hp--;","G.hp--;G.hits++;")
rep("const want=G.state!=='play'||SQ.on?0:","const want=G.state!=='play'||SQ.on||G.won?0:")
rep("function squidStart(){if(SQ.on||","function squidStart(){if(SQ.on||WK.placed||")
rep("G.bestCombo=0;G.squidRes='Not met';","G.bestCombo=0;G.hits=0;wakeReset();G.squidRes='Not met';")
rep("coach:-1,coachD:0};","coach:-1,coachD:0,won:false,hits:0};")
rep("const zt=SQ.held?-6","const zt=G.won?(G.state==='over'?6:13):SQ.held?-6")
rep("Hunters wait below 1,000 m.');\n}","Hunters wait below 1,000 m.');\n}\nconst mmss=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');")
rep("You reached the seafloor. Something huge rests here.","The bones are close. Flare at the skull, ribs and tail to wake them.")
# winning: the fish circles the bones, the camera frames the whole skeleton and keeps it beside the results
rep("  if(G.state==='title'){tx=F.pos.x-.8;","  if(G.won){tx=WX+1+Math.cos(t*.4)*9;ty=FLOOR_Y+8.6+Math.sin(t*.7)*.8}\n  else if(G.state==='title'){tx=F.pos.x-.8;")
rep("cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt);cam.y=damp(cam.y,F.pos.y+F.vel.y*.25,1.8,dt);","if(G.won){const o=G.state==='over',wd=camera.aspect>1.05,hh=halfExt();cam.x=damp(cam.x,WX-(o&&wd?hh[0]*.5:0),1.3,dt);cam.y=damp(cam.y,FLOOR_Y+5-(o&&!wd?hh[1]*.5:0),1.3,dt)}else{cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt);cam.y=damp(cam.y,F.pos.y+F.vel.y*.25,1.8,dt)}")
# end screen
rep("function endDive(cause,head){\n  if(G.state!=='play')return;G.state='over';sfx.over();","function endDive(cause,head,win){\n  if(G.state!=='play')return;G.state='over';if(!win)sfx.over();")
rep("  $('cause').textContent=cause;","""  const pbT=win&&(!save.time||G.t<save.time);if(win){save.wins=(save.wins||0)+1;if(pbT)save.time=G.t;persist();renderGoals()}
  $('sOver').classList.toggle('win',!!win);$('cause').textContent=win?'You woke the whale fall in '+mmss(G.t):cause;
  const left=FLOOR_D-G.maxDepth;$('overP').textContent=win?'You carried the only light 6,500 m down, and the bones are alive with it.':WK.n?`${WK.n} of 3 lights awake. You were almost there.`:left>60?`The whale fall was ${fmt(left)} m further down.`:'The whale fall was right there.';
  show('tro',!!win);if(win)$('tro').innerHTML=[['Woke the whale fall',true],['Drove off the squid',G.squidRes==='Driven off'],['Never bitten',G.hits===0]].map(([n,ok])=>`<li class="${ok?'done':''}"><svg viewBox="0 0 18 30" aria-hidden="true"><path d="M2 2h14c.6 9-1.400 18.500-6.600 26C4.500 21 1.400 11 2 2z"/></svg><span><span class="sr">${ok?'Earned: ':'Not earned: '}</span>${n}</span></li>`).join('');
""")
rep("$('rec').classList.toggle('hide',!(pbS||pbD));","$('rec').classList.toggle('hide',!(pbS||pbD||(pbT&&save.wins>1)));")
rep("$('rec').textContent=pbS&&pbD?","$('rec').textContent=pbT&&save.wins>1?'New fastest dive':pbS&&pbD?")
rep("},1600);\n}","},win?300:1600);\n}")
rep('<p class="rec hide" id="rec">New record</p>','<p class="lede" id="overP"></p>\n    <ul class="tro hide" id="tro" aria-label="Fangs earned"></ul>\n    <p class="rec hide" id="rec">New record</p>')
rep("· deepest ${fmt(save.deep)} m`:''}`","· deepest ${fmt(save.deep)} m`:''}${save.time?` · fastest win ${mmss(save.time)}`:''}`")
# objective line
rep('  <div id="boss" class="hide">','  <div id="obj"><span id="objA" aria-hidden="true"></span><span id="objT"></span></div>\n  <div id="boss" class="hide">')
rep("  const pips=[...$('hp').children];","""  {let a='',tx;if(G.won)tx='';else if(!WK.placed)tx=`Whale fall ${fmt(Math.max(0,FLOOR_D-d))} m below`;else if(WK.near>=0)tx=`Flare to wake the ${NODE_N[WK.near]}`;else{let b=1e9;for(let i=0;i<3;i++)if(!WK.on[i]){const dx=nodeW(i).x-F.pos.x;if(Math.abs(dx)<Math.abs(b))b=dx}tx=`Wake the whale fall, ${WK.n} of 3`;a=Math.abs(b)<4?'↓':b<0?'←':'→'}
   if($('objT').textContent!==tx)$('objT').textContent=tx;$('objA').textContent=a;$('obj').classList.toggle('hot',WK.near>=0);$('act-flare').classList.toggle('call',WK.near>=0)}
  const pips=[...$('hp').children];""")
rep("Your lure is the only light down here. It brings prey to your jaws, and it brings hunters to you.","Carry your light 6,500 m down and wake the whale fall. Eat to keep it burning. It draws hunters too.")
rep("window.__T={G,","window.__T={WK,NODES,whale,placeWhale,endDive,get WX(){return WX},G,")
rep("/* ---------- first-dive coach ---------- */",""".tro{list-style:none;margin:0 0 var(--s5);padding:0;display:flex;flex-wrap:wrap;gap:var(--s3) var(--s5);font-size:var(--t2);font-weight:700;color:var(--dim)}
.tro li{display:flex;align-items:center;gap:var(--s2)}.tro svg{width:20px;height:33px;overflow:visible}.tro path{fill:none;stroke:var(--mute);stroke-width:1.5}
.tro .done{color:var(--ink)}.tro .done path{fill:#f1ead6;stroke:#f1ead6;filter:drop-shadow(0 0 8px rgba(159,255,224,.7))}
#sOver.win .cause{color:var(--lure)}
#sOver.win{background:linear-gradient(90deg,rgba(1,6,10,.93),rgba(1,6,10,.84) 44%,rgba(1,6,10,0) 72%)}
@media(max-aspect-ratio:1/1){#sOver.win{background:rgba(1,6,10,.82)}}
#obj{position:absolute;left:50%;top:calc(var(--top) + 6px);transform:translateX(-50%);display:flex;gap:var(--s2);font-weight:700;font-size:var(--t2);color:var(--ink2);text-shadow:var(--sh);white-space:nowrap;transition:color .2s}
#obj.hot{color:var(--lure)}#objA{color:var(--lure);font-weight:800}
#coach:not(.hide)~#toast{}#hud:has(#coach:not(.hide)) #obj,body.fight #obj,body.won #hud{visibility:hidden}
.act.call .disc{animation:throb .5s ease-in-out infinite alternate}
body[data-input=touch] #obj{left:var(--edge);top:calc(var(--top) + 152px);transform:none}
@media(max-width:900px){body:not([data-input=touch]) #obj{top:calc(var(--top) + 92px)}}

/* ---------- first-dive coach ---------- */""")
rep("body.rm .act.mash .disc,","body.rm .act.mash .disc,body.rm .act.call .disc,")
exec(rd('tools/look.py'))
exec(rd('tools/story.py'))
