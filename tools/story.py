# ---- the story: friends, theft, chase, rescue. Also strips everything on screen that isn't about them.
import re as _re
rep("function updateWorld(dt,t){",rd('tools/story.js')+"function updateWorld(dt,t){")
rep("updateSquid(dt,t);updateInk(dt);updateWorld(dt,t);","updateStory(dt);updateSquid(dt,t);updateFriends(dt,t);updateInk(dt);updateWorld(dt,t);")
# squid: shared reset, two new phases, fight only at the bottom
i=s.index("function squidStart(){");j=s.index("function squidEnd(){",i)
s=s[:i]+"""function sqInit(phase,side){SQ.on=true;SQ.phase=phase;SQ.t=0;SQ.side=side;SQ.hits=0;SQ.held=false;SQ.eaten=false;SQ.str=0;SQ.flinch=0;SQ.pale=0;SQ.chrom=0;SQ.lid=0;SQ.knock.set(0,0,0);SQ.face=SQ.faceV=side;SQ.g.visible=true;for(const tn of SQ.tens){tn.st='rest';tn.s=0;tn.tt=0;tn.fr=null;tn.ring.visible=false}}
function squidStart(){if(SQ.on||G.squidDone||G.state!=='play'||ST.ph!=='chase'||!WK.placed||F.pos.y-FLOOR_Y>=22)return;G.squidDone=true;ST.ph='fight';ST.ck=true;G.energy=100;G.hp=3;sqInit('omen',Math.random()<.5?-1:1);
  SQ.hits=savedN();for(const f of friends)if(f.m==='with'&&!WK.on[f.i])f.m='free';
  SQ.p.set(F.pos.x+SQ.side*18,F.pos.y-4,-42);sfx.squid();tensionOn();musicDrop(true);document.body.classList.add('cine')}
"""+s[j:]
rep("if(G.state==='play'&&!F.dead&&!G.squidDone){const d=depthOf(F.pos.y);if(d>3000&&(Math.random()<dt/9||d>3800))squidStart()}\n","")
rep("SQ.phase==='pass'||SQ.phase==='engage'))squidLeave(false);","SQ.phase==='pass'||SQ.phase==='engage'||SQ.phase==='take'||SQ.phase==='glimpse'))squidLeave(false);")
rep("  else if(SQ.phase==='pass'){","  else if(SQ.phase==='take'){dread=1;spr=T>7.6?0:.9;jet=T>7.6?6:2.2;squidTake(T,dt)}\n  else if(SQ.phase==='glimpse'){dread=.8;jet=2.4;squidGlimpse(T,dt)}\n  else if(SQ.phase==='pass'){")
rep("if(T>5){SQ.phase='pass'","if(T>2.8){SQ.phase='pass'")
rep("open=T>1.2&&T<4?1:0","open=T>.7&&T<2.5?1:0")
rep("tn.s=Math.min(1,tn.tt/.18);if(tn.s>=1){","if(tn.fr)tn.tgt.copy(tn.fr.pos);tn.s=Math.min(1,tn.tt/.18);if(tn.s>=1&&tn.fr){seize(tn);tn.fr=null}else if(tn.s>=1){")
rep("if(T>55)squidLeave(true)","if(T>110)squidLeave(false)")
i=s.index("\n      toast('Giant squid','It is hunting you'");j=s.index("true)",i)+5;s=s[:i]+s[j:]
i=s.index("\n  if(msg)toast('Gone'");j=s.index("}",i);s=s[:i]+s[j:]
rep("pop(`Eye hit ${SQ.hits} of 3`,eyeW);updBoss();","freeFriend();updBoss();")
i=s.index("  const pts=Math.round(500*mult");j=s.index("function squidFlare()",i);s=s[:i]+"  G.hp=3;G.energy=100;F.hurt=0}\n"+s[j:]
rep("`Eye hits: ${SQ.hits} of 3`","`Friends freed: ${SQ.hits} of 3`");rep('aria-label="Eye hits: 0 of 3"','aria-label="Friends freed: 0 of 3"')
rep("b.classList.toggle('on',i<SQ.hits))","b.classList.toggle('on',friends[i].m==='with'||friends[i].m==='free'))")
s=s.replace("G.squidRes='Taken';","").replace("G.squidRes='Not met';","").replace(",squidRes:'Not met'","")
rep("SQ.on&&SQ.phase!=='omen');document.body.classList.toggle('playing'","SQ.on&&(SQ.phase==='engage'||SQ.phase==='pass'));document.body.classList.toggle('playing'")
rep("SQ.phase==='omen'?2.5:","SQ.phase==='omen'?2.5:SQ.phase==='glimpse'?3:")
rep("SQ.on&&SQ.phase==='engage'?(SQ.p.x","SQ.on&&(SQ.phase==='engage'||SQ.phase==='take'&&SQ.t<8)?(SQ.p.x")
# whale: directly below, lit by friends instead of by flares
rep("placeWhale(F.pos.x+(F.vel.x<-.5?-26:26))","placeWhale(F.pos.x+(F.vel.x<0?-3:3))")
i=s.index("function whaleFlare(){");j=s.index("function updateWhale(",i);s=s[:i]+s[j:]
i=s.index("  WK.near=-1;if(G.state==='play'){let bd=5.2;");j=s.index("\n",i)+1;s=s[:i]+s[j:]
rep("else WK.near=-1;","");s=s.replace("WK.near=-1;","").replace(",near:-1}","}")
rep("whaleFlare();if(SQ.on)","storyFlare();if(SQ.on)")
i=s.index(",NODE_N=[");j=s.index("]",i)+1;s=s[:i]+s[j:]
# rules
rep("const drain=(1.7","const drain=ST.ph==='together'||ST.ph==='take'?0:(1.7")
rep("if(WK.winT>5.5)endDive('','Life in the dark',true)","if(WK.winT>7)endDive('',true)")
rep("  if(F.pos.y>-1)F.vel.y-=dt*12;","  if(F.pos.y>-1)F.vel.y-=dt*12;\n  if((ST.ph==='together'||ST.ph==='take')&&G.state==='play'&&F.pos.y<-24)F.vel.y+=dt*24;")
rep("endDive('Out of light at '+fmt(d)+' m','Your light went out')","endDive('light')")
rep("endDive(cause+' at '+fmt(depthOf(F.pos.y))+' m',head)","endDive('viper')")
rep("function hurt(src,cause,head){","function hurt(src){");rep("hurt(v.root.position,'Caught by a viperfish','Swallowed whole')","hurt(v.root.position)")
rep("endDive('Taken by a giant squid at '+fmt(depthOf(F.pos.y))+' m','Pulled into the dark')","endDive('squid')")
rep("endDive('You ended the dive at '+fmt(depthOf(F.pos.y))+' m','Dive over')","endDive('quit')")
i=s.index("const notes=['','Viperfish");j=s.index("}",s.index("notes[z])",i))
s=s[:i]+"toast(ZONES[z][1],fmt(ZONES[z][0])+' m','')"+s[j:]
s=_re.sub(r"if\(z>=1\)goal\('midnight'\);","",s);s=_re.sub(r"if\(G\.combo>=5\)goal\('chain'\);","",s)
i=s.index("function goal(id){");j=s.index("\n",i)+1;s=s[:i]+s[j:]
i=s.index("function renderGoals(){");j=s.index("\n",i)+1;s=s[:i]+s[j:]
i=s.index("const GOALS=[");j=s.index("\n",i)+1;s=s[:i]+s[j:]
s=s.replace("renderGoals();","").replace("goal('squid')","").replace("goal('whale');","")
assert "goal('" not in s
rep("const s=SPECIES.find(x=>x.id==id);if(first){toast('New sighting',s.name,s.fact);sfx.sight()}}","if(first)sfx.sight()}")
rep("function pop(text,wp,bad,big){","function pop(text,wp,bad,big){if(text[0]==='+')return;")
# start, end
rep("function startDive(){","function startDive(ck){ck=ck===true;")
rep("  toast('Twilight zone','400 m','Faint daylight still reaches here. Hunters wait below 1,000 m.');\n","  storyStart(ck);\n")
rep("G.coach=save.tut?-1:0;","G.coach=save.tut||ck?-1:0;")
i=s.index("function endDive(");j=s.index("function pause(on)",i)
s=s[:i]+"""const N_LEFT=['','One is still down there','Two are still down there','They’re still down there'];
function endDive(why,win){
  if(G.state!=='play')return;G.state='over';if(!win)sfx.over();show('coach',false);$('say').classList.remove('on');
  const got=friends.map(f=>f.m==='with'||f.m==='free'),n=got.filter(Boolean).length,fight=ST.ph==='fight',d=FLOOR_D-depthOf(F.pos.y);
  save.deep=Math.max(save.deep,Math.round(G.maxDepth));const pb=win&&ST.full&&(!save.home||G.t<save.home);if(pb)save.home=G.t;persist();
  $('sOver').classList.toggle('win',!!win);
  $('overH').textContent=win?'Together again':fight?N_LEFT[3-n]:ST.ph==='chase'?'You didn’t reach them':'Dive over';
  const far=ST.ph==='chase'&&d>60?`, ${fmt(d)} m from your friends`:'';
  $('overP').textContent=win?(ST.full?`You brought everyone home in ${mmss(G.t)}.${pb&&save.wins?' Your fastest yet.':''}`:'You brought everyone home.')
    :why==='viper'?`A viperfish caught you${far}.`:why==='light'?`Your light ran out${far}.`:why==='squid'?'The squid caught you.':why==='away'?'The squid got away.':`You stopped${far}.`;
  if(win){save.wins=(save.wins||0)+1;persist()}
  const lost=ST.ph==='together'||ST.ph==='take';show('frO',!lost);$('frO').innerHTML=got.map((g,i)=>`<li class="${g?'got':''}" style="--c:${frCss(i)}"><i></i><span class="sr">Friend ${i+1}: ${g?'saved':'still missing'}</span></li>`).join('');
  $('bAgain').textContent=win?'Play again':fight?(n===2?'Go back for the last one':'Go back for them'):'Try again';ST.again=fight&&!win;show('bTop',ST.again);
  setTimeout(()=>{if(G.state!=='over')return;show('hud',false);show('sOver',true);$('sOver').scrollTop=0;$('bAgain').focus({preventScroll:true});
    [...$('frO').children].forEach((el,i)=>setTimeout(()=>{if(G.state!=='over')return;el.classList.add('in');if(got[i])tone(FR_TONE[i],.9,'sine',.09)},500+i*420))},win?300:1600);
}
const frCss=i=>['#ffb84d','#b69aff','#ff8fb5'][i];
"""+s[j:]
rep("$('bAgain').onclick=startDive;","$('bAgain').onclick=()=>startDive(ST.again);$('bTop').onclick=()=>startDive();$('bBook').onclick=()=>{renderBook();show('sTitle',false);show('sBook',true);$('bBack').focus()};$('bBack').onclick=()=>{show('sBook',false);show('sTitle',true);$('bBook').focus()};")
rep("  if(k!=='Escape'&&k!=='Tab')setMode('mouse');","  if(k==='Escape'&&!$('sBook').classList.contains('hide')){$('bBack').click();return}\n  if(k!=='Escape'&&k!=='Tab')setMode('mouse');")
# save
rep("save.tut=s.tut?1:0;","save.tut=s.tut?1:0;save.dark=s.dark?1:0;save.home=+s.home||0;save.wins=+s.wins||0;")
i=s.index("function bestText(){");j=s.index("\n",i);s=s[:i]+"function bestText(){return save.home?`Fastest rescue ${mmss(save.home)}`:''}"+s[j:]
i=s.index("function renderBook(){");j=s.index("\n",i);s=s[:i]+"function renderBook(){$('book').innerHTML=SPECIES.map(s=>save.seen[s.id]?`<li>${s.name}<small>${s.fact}</small></li>`:`<li class=\"no\">Not found yet</li>`).join('')}"+s[j:]
# HUD: friends, light, health, depth. No score, chain, multiplier or records.
i=s.index('  <div class="badge" id="badge">');j=s.index('  <div class="tr">',i)
s=s[:i]+'  <div class="badge" id="fr" role="img" aria-label="Friends with you: 3 of 3"><b></b><b></b><b></b></div>\n'+s[j:]
rep('<b id="trBest"></b><span id="trNext"></span>','<span id="trFr"><b></b><b></b><b></b></span>')
rep('<span class="lab" id="hMult">×1.0 points</span>','')
rep('  <div id="toast" role','  <p id="say" role="status" aria-live="polite"></p>\n  <div id="toast" role')
i=s.index("  const sc=Math.round(G.score);if(sc>lastScore)");j=s.index("\n",i);s=s[:i]+"  {const k=friends.map(f=>f.m==='with'||f.m==='free'),n=k.filter(Boolean).length;[...$('fr').children].forEach((b,i)=>b.classList.toggle('on',k[i]));$('fr').setAttribute('aria-label',`Friends with you: ${n} of 3`);[...$('trFr').children].forEach((b,i)=>b.classList.toggle('on',friends[i].m==='in'))}"+s[j:]
i=s.index("  if(G.combo>1){$('hComboN')");j=s.index("\n",i)+1;s=s[:i]+s[j:]
rep("$('trBest').style.top=trk(Math.max(save.deep,G.maxDepth));","")
i=s.index("{const nz=ZONES[z+1],el=$('trNext')");j=s.index("}\n",s.index("$('hMult')",i));s=s[:i]+s[j:]
i=s.index("\n  const on=G.combo>1&&G.state==='play';$('cmb')");j=s.index("\n",i+1);s=s[:i]+"}"+s[j:]
i=s.index("  {let a='',tx;if(G.won)tx='';");j=s.index("  const pips=",i)
s=s[:i]+"""  {let a='',tx='',hot=false;const hunted=!save.dark&&d>900&&vipers.some(v=>v.state==='hunt');if(hunted&&F.dark>.5){save.dark=1;persist()}
   if(ST.ph==='together'){if(ST.hello<0){tx='Flare to say hello';hot=true}}else if(hunted){tx='Go dark to hide';hot=true}else if(ST.ph==='chase'&&!SQ.on){tx=`Your friends are ${fmt(Math.max(0,FLOOR_D-d))} m below`;a='↓'}
   if($('objT').textContent!==tx)$('objT').textContent=tx;$('objA').textContent=a;$('obj').classList.toggle('hot',hot);$('act-flare').classList.toggle('call',hot&&!hunted);$('act-dark').classList.toggle('call',hunted)}
"""+s[j:]
# coach: one line each
rep("b:'Your anglerfish follows. The lure on its head lights the way.'","b:'Your friends follow you.'")
rep("b:'A flare pulls prey toward your lure and stuns hunters. The ring around the lure shows it recharging.'","b:'Say hello. They will flash back.'")
rep("b:'Your jaws snap shut on their own. Every catch refills your light.'","b:'Eating keeps your light on.'")
i=s.index("coachDone();toast('Ready'");j=s.index("return}",i);s=s[:i]+"coachDone();ST.hello=0;"+s[j:]
rep("function coachDone(){","function coachDone(){ST.hello=Math.max(ST.hello,0);")
# screens
i=s.index('    <p class="lede">Carry your light');j=s.index("  </div>\n</section>",i)
s=s[:i]+"""    <p class="lede">A giant squid steals your friends. Swim down and get them back.</p>
    <div class="row"><button class="go" id="bStart" type="button">Dive</button><button id="bBook" type="button">Logbook</button><span class="best" id="bestT"></span></div>
"""+s[j:]
i=s.index('    <p class="cause" id="cause">');j=s.index("  </div>\n</section>",i)
s=s[:i]+"""    <ul id="frO" aria-label="Your friends"></ul>
    <h2 id="overH">Together again</h2>
    <p class="lede" id="overP"></p>
    <div class="row"><button class="go" id="bAgain" type="button">Try again</button><button id="bTop" class="hide" type="button">Start from the top</button></div>
"""+s[j:]
rep('<section id="sPause"','''<section id="sBook" class="screen hide" aria-label="Logbook">
  <div class="panel">
    <h2>Logbook</h2>
    <ul class="book" id="book"></ul>
    <button id="bBack" type="button">Back</button>
  </div>
</section>

<section id="sPause"''')
i=s.index("  $('how').innerHTML=");j=s.index("\n",i)+1;s=s[:i]+s[j:]
rep("/* ---------- first-dive coach ---------- */","""/* friends: one lure light each, the only score in the game */
:root{--f1:#ffb84d;--f2:#b69aff;--f3:#ff8fb5}
#fr{gap:var(--s3);align-items:center;height:44px}
#fr b,#trFr b,#frO i{border-radius:50%;box-sizing:border-box;border:2px solid var(--c);opacity:.55;transition:background .3s,box-shadow .3s,opacity .3s}
#fr b{width:20px;height:20px}#fr b.on{background:radial-gradient(#fff 12%,var(--c) 62%);opacity:1;box-shadow:0 0 18px var(--c)}
#fr b:nth-child(1),#trFr b:nth-child(1){--c:var(--f1)}#fr b:nth-child(2),#trFr b:nth-child(2){--c:var(--f2)}#fr b:nth-child(3),#trFr b:nth-child(3){--c:var(--f3)}
#trFr{position:absolute;right:-6px;top:calc(100% + 14px);display:flex;gap:6px}
#trFr b{display:block;width:12px;height:12px;border:0;opacity:0;background:var(--c);box-shadow:0 0 12px var(--c)}#trFr b.on{opacity:1}
.eyes b:nth-child(1){--c:var(--f1)}.eyes b:nth-child(2){--c:var(--f2)}.eyes b:nth-child(3){--c:var(--f3)}.eyes b{border-color:var(--c)}.eyes b.on{background:var(--c);box-shadow:0 0 14px var(--c)}
#say{position:absolute;left:50%;bottom:19vh;transform:translate(-50%,10px);margin:0;width:min(900px,calc(100vw - 40px));text-align:center;font:700 clamp(36px,5vw,68px)/1.05 var(--f-mega);text-wrap:balance;text-shadow:0 2px 24px rgba(0,8,12,.95),0 0 4px rgba(0,8,12,.9);opacity:0;transition:opacity .6s,transform .6s}
#say.on{opacity:1;transform:translate(-50%,0)}
body.cine #acts,body.cine .vit,body.cine #track,body.cine #stick{opacity:0}#acts,.vit{transition:opacity .4s}body.fight #acts,body.fight .vit{opacity:1!important}
body[data-input=touch].fight #stick{opacity:.6}
#frO{list-style:none;display:flex;gap:var(--s5);margin:0 0 var(--s6);padding:0}
#frO i{display:block;width:44px;height:44px;border-width:2.5px}
#frO li{opacity:0;transform:scale(.3)}#frO li.in{opacity:1;transform:none;transition:opacity .2s,transform .5s var(--ease-pop)}
#frO .got i{opacity:1;background:radial-gradient(#fff 10%,var(--c) 60%);box-shadow:0 0 36px var(--c)}
body.rm #frO li,body.rm #say{transition:none;transform:none}body.rm #say{transform:translate(-50%,0)}
#sBook .panel{width:min(760px,100%)}#sBook{background:rgba(1,6,10,.86)}#sBook .book{grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:var(--s4) var(--s5)}#sBook .book li{font-size:var(--t2);font-weight:700}#sBook .book small{font-weight:500;margin-top:2px}

/* ---------- first-dive coach ---------- */""")
rep("window.__T={WK,","window.__T={ST,friends,startDive,WK,")
# one friend counter, always top left
i=s.index('<div class="eyes" id="bossEyes"');j=s.index('</div>',i)+6;s=s[:i]+s[j:]
i=s.index("function updBoss(){");j=s.index("\n",i)+1;s=s[:i]+s[j:]
s=s.replace("updBoss();","")
s=_re.sub(r"\.eyes b:nth-child\(1\)\{--c.*?\n","\n",s)
rep("if(G.won){tx=WX+1+Math.cos(t*.4)*9;ty=FLOOR_Y+8.6+Math.sin(t*.7)*.8}","if(G.won){const o=G.state==='over'&&camera.aspect>1.05;tx=WX+(o?.6:0)+Math.sin(t*.35)*(o?1.8:5);ty=FLOOR_Y+(o?8.4:9)+Math.sin(t*.7)*.5}")
# portrait screens: the squid comes closer to centre and the camera backs off, so its eye is always in view
rep("SQ.p.x=damp(SQ.p.x,F.pos.x+SQ.face*14,.8,dt)","SQ.p.x=damp(SQ.p.x,F.pos.x+SQ.face*(camera.aspect<1?8.5:14),.8,dt)")
rep("(SQ.p.x-F.pos.x)*.3:0,1.2,dt)","(SQ.p.x-F.pos.x)*(camera.aspect<1?.37:.3):0,1.2,dt)")
rep("SQ.phase==='retreat'?4:7;","SQ.phase==='retreat'?4:camera.aspect<1?13:7;")
rep("#sOver.win{background:rgba(1,6,10,.82)}}","#sOver.win{background:linear-gradient(0deg,rgba(1,6,10,.95) 30%,rgba(1,6,10,.5) 48%,rgba(1,6,10,0) 64%)}}")
rep("Your fastest yet.","Fastest yet.")
# break free the moment the bar fills (it used to decay below full before the check, so it never fired)
rep("$('strugBar').style.transform=`scaleX(${SQ.str})`}\nfunction squidFree","$('strugBar').style.transform=`scaleX(${SQ.str})`;if(SQ.str>=1)squidFree()}\nfunction squidFree")
# portrait: keep fish and eye both comfortably inside the frame
rep("camera.aspect<1?.37:.3","camera.aspect<1?.24:.3");rep("camera.aspect<1?8.5:14","camera.aspect<1?7.5:14")
rep("FLOOR_Y+5-(o&&!wd?hh[1]*.5:0)","FLOOR_Y+5+(o&&!wd?3.5-hh[1]*.5:0)")
# pace: same depths on the dial, a little over half the swim
rep("Math.max(0,-y)*8","Math.max(0,-y)*M_PER");rep("(FLOOR_D-400)/8","(FLOOR_D-400)/M_PER");rep("const FLOOR_D=6500,","const M_PER=14,FLOOR_D=6500,")
# drop styles for screens that no longer exist
s='\n'.join(l for l in s.split('\n') if not _re.match(r"^(\.goals|\.cause|\.rec\{|@keyframes recIn|\.stats|\.tro|\.cmb|\.cbar|\.score|\.badge\.bump|@keyframes bump|#hMult|#trNext|#trBest|\.eyes|\.how|#sOver\.win \.cause)",l))
s=_re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1A 3D deep-sea game: a giant squid steals your three anglerfish friends. Swim to the bottom of the sea, flare your lure into its eye and bring them home.',s)
# friends are drawn as little anglerfish in their own colour: solid with a lit lure = with you, faint outline with a dead lure = missing
AF='<svg class="af" viewBox="0 0 48 42" aria-hidden="true"><use href="#afi"/></svg>'
rep('<section id="sTitle"','''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="afi" viewBox="0 0 48 42">
<path class="b" d="M9.500 27 1.500 19.500C3.800 24.500 3.800 30 1.500 36l9-4.700C13.500 37.800 20 41.300 27.500 40.800 38 40 45.500 33 46.500 20.500L43.300 23.300 41.700 16.500 39.300 25.500 36.300 19.500 34.500 28 31.500 24 29.500 30.200 22.500 31.500 26.500 25.500 30.800 26 28.700 21.500 34.300 21.800 31.300 16.800 37.200 16.200 33.300 12C30 9.800 26 9.800 22.500 11.200L21 7.500 19 12.800 15.500 10 15 15.300 11.500 14 12.300 18.800C10.800 21.200 9.900 24 9.500 27z"/>
<path class="r" d="M28.500 11C29 4.500 34.500 1 40.500 4.500"/><circle class="l" cx="43" cy="7" r="3.700"/><circle class="e" cx="24.500" cy="18" r="1.900"/></symbol></svg>
<section id="sTitle"''')
rep('aria-label="Friends with you: 3 of 3"><b></b><b></b><b></b></div>','aria-label="Friends with you: 3 of 3">'+f'<b>{AF}</b>'*3+'</div>')
rep('<span id="trFr"><b></b><b></b><b></b></span>','<span id="trFr">'+f'<b>{AF}</b>'*3+'</span>')
rep('style="--c:${frCss(i)}"><i></i>','style="--c:${frCss(i)}">'+AF)
i=s.index("#fr b,#trFr b,#frO i{");j=s.index("#say{position",i)
s=s[:i]+"""#fr b:nth-child(1),#trFr b:nth-child(1){--c:var(--f1)}#fr b:nth-child(2),#trFr b:nth-child(2){--c:var(--f2)}#fr b:nth-child(3),#trFr b:nth-child(3){--c:var(--f3)}
.af{display:block;width:100%;height:auto;overflow:visible;color:var(--c);--fill:currentColor;--lure:none;--eye:#04161a;opacity:.4;transition:opacity .3s,filter .3s}
#afi .b{fill:var(--fill)}
#afi .r{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round}
#afi .l{fill:var(--lure);stroke:currentColor;stroke-width:1.6}#afi .e{fill:var(--eye)}
.on>.af,.got>.af{--lure:#fff;opacity:1;filter:drop-shadow(0 0 7px var(--c))}
#fr{gap:var(--s2)}#fr b{width:46px}
#trFr{position:absolute;right:-8px;top:calc(100% + 12px);display:flex;gap:var(--s1)}#trFr b{width:26px;opacity:0;transition:opacity .3s}#trFr b.on{opacity:1}
"""+s[j:]
rep("#frO i{display:block;width:44px;height:44px;border-width:2.5px}\n","#frO li{width:clamp(76px,8vw,104px)}\n")
i=s.index("#frO .got i{");j=s.index("\n",i)+1;s=s[:i]+"#frO .got .af{filter:drop-shadow(0 0 16px var(--c))}\n"+s[j:]

exec(rd('tools/face.py'))
