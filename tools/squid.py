import sys
P=sys.argv[1]
s=open(P).read()
def rep(old,new):
    global s
    c=s.count(old)
    assert c==1,(c,old[:90])
    s=s.replace(old,new)

# meta
rep("""Dive deeper for more points, past jellyfish and a giant squid, down to a whale skeleton on the seafloor.""","""Dive deeper for more points and chain catches for combos. Below 3,000 m a giant squid hunts you in a cinematic boss fight: dodge its tentacle strikes, struggle free when grabbed, and flare into its huge eye until it flees in a cloud of glowing ink. Then dive on to a whale skeleton on the seafloor.""")

# CSS
rep(""":root{color-scheme:dark;--bg:#01060a;""",""":root{color-scheme:dark;--amber:#ffcf8a;--bg:#01060a;""")
rep("""@media(prefers-reduced-motion:reduce){#toast{transition:none}}""","""#lb i{position:fixed;left:0;right:0;height:9vh;background:#000;transform:scaleY(0);transition:transform 1.1s cubic-bezier(.2,.7,.2,1);pointer-events:none}
#lb i:first-child{top:0;transform-origin:top}#lb i:last-child{bottom:0;transform-origin:bottom}
body.cine #lb i{transform:scaleY(1)}
#boss{position:absolute;left:50%;top:max(14px,env(safe-area-inset-top));transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
#boss .bn{font:600 13px/1 Unbounded,system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--amber)}
.eyes{display:flex;gap:10px}
.eyes b{width:24px;height:13px;border-radius:50%;border:1.5px solid var(--amber);transition:background .3s,box-shadow .3s}
.eyes b.on{background:var(--amber);box-shadow:0 0 14px rgba(255,207,138,.8)}
#boss .hint{font-size:13px;color:#c4dcd6}
#strug{position:absolute;left:50%;top:64%;transform:translateX(-50%);width:min(380px,calc(100vw - 40px));text-align:center}
#strug strong{display:block;font:600 clamp(22px,3vw,30px)/1.1 Unbounded,system-ui,sans-serif;color:var(--warn);margin-bottom:10px;animation:throb .45s ease-in-out infinite alternate}
.sbar{height:12px;border-radius:12px;background:rgba(255,90,95,.18);overflow:hidden;margin-bottom:8px}
.sbar i{display:block;height:100%;background:linear-gradient(90deg,var(--warn),#ffd6d6);transform:scaleX(0);transform-origin:left}
#strug span{font-size:15px;color:var(--ink);font-weight:700}
@keyframes throb{to{transform:scale(1.06)}}
@media(max-width:700px){#boss{top:calc(max(14px,env(safe-area-inset-top)) + 100px)}}
.combo{min-height:20px;margin-top:2px;font-weight:700;font-size:14px;color:var(--amber);font-variant-numeric:tabular-nums}
.hp b.lost{animation:pipLost .8s ease-out}
@keyframes pipLost{0%{transform:scale(2.4);background:var(--warn);box-shadow:0 0 20px var(--warn)}100%{transform:scale(1)}}
.hp b.gain{animation:pipGain .8s ease-out}
@keyframes pipGain{0%{transform:scale(2.2);box-shadow:0 0 22px var(--lure)}100%{transform:scale(1)}}
#track{position:absolute;right:max(14px,env(safe-area-inset-right));top:26vh;height:46vh;width:2px;background:rgba(159,255,224,.14);border-radius:2px}
#track .tk{position:absolute;left:-4px;width:10px;height:1px;background:rgba(159,255,224,.35)}
#trNow{position:absolute;left:-5px;top:0;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:var(--lure);box-shadow:0 0 12px rgba(159,255,224,.8)}
#trBest{position:absolute;left:-7px;top:0;width:16px;height:2px;margin-top:-1px;background:var(--amber)}
.goals{list-style:none;margin:0 0 22px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:6px 18px;font-size:14px;color:var(--dim)}
.goals li{display:flex;align-items:center;gap:10px}
.goals li::before{content:'';flex:none;width:10px;height:10px;border-radius:50%;border:1.5px solid var(--mute)}
.goals li.done{color:var(--ink)}.goals li.done::before{background:var(--lure);border-color:var(--lure)}
.glab{font-size:13px;color:var(--dim);margin:0 0 8px;font-weight:700}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(prefers-reduced-motion:reduce){#toast{transition:none}#lb i{transition:none}#strug strong{animation:none}.hp b.lost,.hp b.gain{animation:none}}""")

# HTML
rep("""<div id="load">Loading the deep…</div>""","""<div id="load">Loading the deep…</div>
<div id="lb" aria-hidden="true"><i></i><i></i></div>""")
rep("""    <div class="row"><button class="go" id="bStart" type="button">Dive</button>""","""    <p class="glab" id="goalsTN"></p><ul class="goals" id="goalsT"></ul>
    <div class="row"><button class="go" id="bStart" type="button">Dive</button>""")
rep("""      <div><b class="num" id="oCatch">0</b><span>swallowed</span></div>
    </div>""","""      <div><b class="num" id="oCatch">0</b><span>swallowed</span></div>
    </div>
    <p class="glab" id="goalsON"></p><ul class="goals" id="goalsO"></ul>""")
rep("""<div class="score num" id="hScore">0</div><div class="lab">biomass</div>""","""<div class="score num" id="hScore">0</div><div class="lab">biomass</div><div class="combo" id="hCombo"></div>""")
rep("""  <div id="toast" role="status" aria-live="polite">""","""  <div id="track" aria-hidden="true"><span class="tk" style="top:9.8%"></span><span class="tk" style="top:59%"></span><span class="tk" style="top:91.8%"></span><b id="trBest"></b><b id="trNow"></b></div>
  <div id="boss" class="hide"><span class="bn">Giant squid</span><div class="eyes" id="bossEyes" role="img" aria-label="Eye hits: 0 of 3"><b></b><b></b><b></b></div><span class="hint">Flare into its eye</span></div>
  <div id="strug" class="hide"><strong>Grabbed</strong><div class="sbar"><i id="strugBar"></i></div><span class="mouseK">Click or press F fast to break free</span><span class="touchK">Tap Flare fast to break free</span></div>
  <div id="toast" role="status" aria-live="polite">""")

# iris: golden, no black centre (pupil is a separate disc now)
rep("""g.addColorStop(0,'#000');g.addColorStop(.32,'#000');g.addColorStop(.36,'#6b4a14');g.addColorStop(.7,'#a8782a');g.addColorStop(.95,'#3a2408');g.addColorStop(1,'#1a1006');""","""g.addColorStop(0,'#f0d48a');g.addColorStop(.4,'#c99a48');g.addColorStop(.72,'#7a5a22');g.addColorStop(.92,'#2a1c08');g.addColorStop(1,'#120a04');""")
rep("""x.moveTo(128+Math.cos(a)*48,128+Math.sin(a)*48)""","""x.moveTo(128+Math.cos(a)*20,128+Math.sin(a)*20)""")

# grade shader
rep("""uniforms:{tDiffuse:{value:null},uTime:{value:0},uDanger:{value:0},uHurt:{value:0},uAspect:{value:1}},""","""uniforms:{tDiffuse:{value:null},uTime:{value:0},uDanger:{value:0},uHurt:{value:0},uLow:{value:0},uAspect:{value:1}},""")
rep("""uniform float uTime,uDanger,uHurt,uAspect;varying""","""uniform float uTime,uDanger,uHurt,uLow,uAspect;varying""")
rep("""float ca=.004*r+uHurt*.012;""","""float ca=.004*r+uHurt*.024;""")
rep("""c+=vec3(.5,.02,.04)*(uDanger*.55+uHurt)*smoothstep(.25,.85,r);""","""c+=vec3(.5,.02,.04)*(uDanger*.55+uHurt)*smoothstep(.25,.85,r);
 c+=vec3(.45,0.,.03)*uLow*smoothstep(.35,.95,r);
 c=mix(c,vec3(dot(c,vec3(.3,.59,.11)))*vec3(1.4,.45,.45),min(1.,uHurt*.35));""")

# Tube with stored frames + uv
rep("""  constructor(n,radial,rf,mat){this.n=n;this.r=radial;this.rf=rf;const g=new THREE.BufferGeometry();this.p=new Float32Array(n*radial*3);this.no=new Float32Array(n*radial*3);const idx=[];""","""  constructor(n,radial,rf,mat){this.n=n;this.r=radial;this.rf=rf;const g=new THREE.BufferGeometry();this.p=new Float32Array(n*radial*3);this.no=new Float32Array(n*radial*3);this.Nv=new Float32Array(n*3);this.Bv=new Float32Array(n*3);this.rr=new Float32Array(n);this.P=null;const uv=new Float32Array(n*radial*2);for(let i=0;i<n;i++)for(let j=0;j<radial;j++){uv[(i*radial+j)*2]=j/radial;uv[(i*radial+j)*2+1]=i/(n-1)}g.setAttribute('uv',new THREE.BufferAttribute(uv,2));const idx=[];""")
rep("""  update(pts){const n=this.n,R=this.r,T=this._t,N=this._n,B=this._b;for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)];T.subVectors(b,a).normalize();N.crossVectors(T,this._z);if(N.lengthSq()<1e-4)N.set(0,1,0);N.normalize();B.crossVectors(T,N);const rr=this.rf(i/(n-1)),p=pts[i];""","""  update(pts){this.P=pts;const n=this.n,R=this.r,T=this._t,N=this._n,B=this._b;for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)];T.subVectors(b,a).normalize();N.crossVectors(T,this._z);if(N.lengthSq()<1e-4)N.set(0,1,0);N.normalize();B.crossVectors(T,N);const rr=this.rf(i/(n-1)),p=pts[i];this.Nv[i*3]=N.x;this.Nv[i*3+1]=N.y;this.Nv[i*3+2]=N.z;this.Bv[i*3]=B.x;this.Bv[i*3+1]=B.y;this.Bv[i*3+2]=B.z;this.rr[i]=rr;""")

# squid model
a=s.index("/* ---------------- giant squid (event) ---------------- */")
b=s.index("/* ---------------- seafloor + whale fall ---------------- */")
s=s[:a]+open(sys.argv[2]).read()+"\n"+s[b:]

# audio
rep("""let AC=null,master=null,muted=false;""","""let AC=null,master=null,muted=false;const AU={};let tension=null;""")
rep("""const lp=AC.createBiquadFilter();lp.type='lowpass';lp.frequency.value=280;lp.connect(master);""","""const lp=AC.createBiquadFilter();lp.type='lowpass';lp.frequency.value=280;lp.connect(master);AU.lp=lp;""")
rep("""  heal(){tone(523,.4,'sine',.08);tone(784,.6,'sine',.07,null,.1)}};""","""  heal(){tone(523,.4,'sine',.08);tone(784,.6,'sine',.07,null,.1)},
  growl(){noise(2.4,.9,110,.7);tone(46,2.6,'sawtooth',.1,29);tone(69,2,'sine',.22,41,.2)},
  click(){for(let i=0;i<5;i++)tone(rnd(1700,2600),.03,'square',.03,null,i*.055)},
  lock(){tone(880,.12,'square',.035);tone(880,.12,'square',.035,null,.13)},
  whoosh(){noise(.45,1,650,.5);tone(320,.3,'sine',.06,80)},
  grab(){noise(.5,1.2,260,.7);tone(80,.6,'sawtooth',.3,40);tone(50,.9,'sine',.45,26)},
  eyeHit(){tone(170,.7,'sawtooth',.14,60);noise(.45,.7,1400);tone(1250,.6,'sine',.05,480,.05)},
  parry(){tone(660,.25,'triangle',.09,330);noise(.22,.45,2600)},
  pulse(){tone(70+Math.random()*20,.12,'sine',.32,45);noise(.08,.3,1200)},
  free(){tone(392,.3,'sine',.1);tone(587,.45,'sine',.1,null,.08);noise(.35,.6,1800)},
  ink(){noise(1.8,.8,300,.5);tone(140,1.3,'sine',.16,48)},
  win(){[392,523,659,784,1046].forEach((f,i)=>tone(f,1.6-i*.12,'sine',.07,null,.25+i*.09))}};
function musicDrop(on){if(AU.lp)AU.lp.frequency.setTargetAtTime(on?115:280,AC.currentTime,1.5)}
function tensionOn(){if(!AC||tension)return;const g=AC.createGain();g.gain.value=0;g.gain.linearRampToValueAtTime(.055,AC.currentTime+4);const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.value=300;f.Q.value=5;f.connect(g).connect(master);
  const os=[41.2,41.7,61.8].map((fr,i)=>{const o=AC.createOscillator();o.type=i==2?'sine':'sawtooth';o.frequency.value=fr;o.connect(f);o.start();return o});
  const l=AC.createOscillator();l.frequency.value=.11;const lg=AC.createGain();lg.gain.value=170;l.connect(lg).connect(f.frequency);l.start();os.push(l);tension={g,os}}
function tensionOff(){if(!tension||!AC)return;const {g,os}=tension;tension=null;g.gain.cancelScheduledValues(AC.currentTime);g.gain.setTargetAtTime(0,AC.currentTime,.9);setTimeout(()=>os.forEach(o=>{try{o.stop()}catch(e){}}),5000)}""")

# save: goals + deepest
rep("""let save={best:0,seen:{}};
try{const s=JSON.parse(localStorage.getItem('angler3d')||'null');if(s&&typeof s=='object'){save.best=+s.best||0;save.seen=s.seen&&typeof s.seen=='object'?s.seen:{}}}catch(e){}
const hot=window.claude?.hot;if(hot?.data&&typeof hot.data=='object'){if(hot.data.best)save.best=Math.max(save.best,+hot.data.best||0);if(hot.data.seen)Object.assign(save.seen,hot.data.seen)}
hot?.snapshot?.(()=>({best:save.best,seen:save.seen}));""","""let save={best:0,seen:{},goals:{},deep:0};
try{const s=JSON.parse(localStorage.getItem('angler3d')||'null');if(s&&typeof s=='object'){save.best=+s.best||0;save.seen=s.seen&&typeof s.seen=='object'?s.seen:{};save.goals=s.goals&&typeof s.goals=='object'?s.goals:{};save.deep=+s.deep||0}}catch(e){}
const hot=window.claude?.hot;if(hot?.data&&typeof hot.data=='object'){if(hot.data.best)save.best=Math.max(save.best,+hot.data.best||0);if(hot.data.seen)Object.assign(save.seen,hot.data.seen);if(hot.data.goals)Object.assign(save.goals,hot.data.goals);if(hot.data.deep)save.deep=Math.max(save.deep,+hot.data.deep||0)}
hot?.snapshot?.(()=>({best:save.best,seen:save.seen,goals:save.goals,deep:save.deep}));
const GOALS=[{id:'midnight',t:'Reach the midnight zone'},{id:'chain',t:'Chain 5 catches'},{id:'squid',t:'Drive off the giant squid'},{id:'whale',t:'Find the whale fall'}];""")

rep("""const G={state:'title',score:0,catches:0,energy:100,hp:3,maxDepth:400,zone:0,t:0,healAt:12,seenRun:{}};
const F={pos:new V3(0,-6,0),vel:new V3(),yaw:0,pitch:0,bank:0,jaw:.1,chomp:0,phase:0,hurt:0,inv:0,dark:0,bright:1,cool:0,flare:9,size:1,dead:0};
const cam={x:0,y:-6,shake:0};""","""const G={state:'title',score:0,catches:0,energy:100,hp:3,maxDepth:400,zone:0,t:0,healAt:12,seenRun:{},combo:0,comboT:0,lowT:0,lowP:0,squidDone:false};
const F={pos:new V3(0,-6,0),vel:new V3(),yaw:0,pitch:0,bank:0,jaw:.1,chomp:0,phase:0,hurt:0,inv:0,dark:0,bright:1,cool:0,flare:9,size:1,dead:0,spin:0};
const cam={x:0,y:-6,shake:0,zoom:0,fx:0};
let TS=1,tsHold=0;function timeWarp(v,d){if(RM)v=Math.max(v,.35);TS=Math.min(TS,v);tsHold=Math.max(tsHold,d)}""")

# UI helpers: goals
rep("""let toastQ=[],toastT=0;""","""function renderGoals(){const n=GOALS.filter(g=>save.goals[g.id]).length,txt=`Dive goals: ${n} of ${GOALS.length}`,html=GOALS.map(g=>`<li class="${save.goals[g.id]?'done':''}"><span class="sr">${save.goals[g.id]?'Done: ':'Not done: '}</span>${g.t}</li>`).join('');for(const k of ['T','O']){$('goals'+k+'N').textContent=txt;$('goals'+k).innerHTML=html}}
function goal(id){if(G.state!=='play'||save.goals[id])return;save.goals[id]=1;persist();const g=GOALS.find(x=>x.id===id),n=GOALS.filter(x=>save.goals[x.id]).length;toast('Goal complete',g.t,`${n} of ${GOALS.length} dive goals done.`);sfx.heal()}
let toastQ=[],toastT=0;""")
rep("""function sighted(id){if(G.state!=='play'||G.seenRun[id])return;G.seenRun[id]=1;""","""function sighted(id){if(G.state!=='play'||G.seenRun[id])return;G.seenRun[id]=1;if(id==='whale')goal('whale');""")

# start / end dive
rep("""  G.state='play';G.score=0;G.catches=0;G.energy=100;G.hp=3;G.maxDepth=400;G.zone=0;G.t=0;G.healAt=12;G.seenRun={};
  F.pos.set(cam.x,Math.min(cam.y,-4),0);F.vel.set(0,0,0);F.dead=0;F.hurt=0;F.inv=0;F.size=1;F.cool=0;F.flare=9;""","""  if(SQ.on)squidEnd();SQ.eaten=false;SQ.held=false;SQ.slow=1;TS=1;tsHold=0;
  G.state='play';G.score=0;G.catches=0;G.energy=100;G.hp=3;G.maxDepth=400;G.zone=0;G.t=0;G.healAt=12;G.seenRun={};G.combo=0;G.comboT=0;G.lowT=0;G.lowP=0;G.squidDone=false;hudHp=3;
  F.pos.set(cam.x,Math.min(cam.y,-4),0);F.vel.set(0,0,0);F.dead=0;F.hurt=0;F.inv=0;F.size=1;F.cool=0;F.flare=9;F.spin=0;""")
rep("""  const newBest=G.score>save.best;if(newBest){save.best=Math.round(G.score);persist()}""","""  const newBest=G.score>save.best;if(newBest)save.best=Math.round(G.score);save.deep=Math.max(save.deep,Math.round(G.maxDepth));persist();renderGoals();""")

# input: no key-repeat flares
rep("""if(k=='f'||k=='e')doFlare();""","""if((k=='f'||k=='e')&&!e.repeat)doFlare();""")

# flare
rep("""function doFlare(){audioInit();if(G.state!=='play'||F.cool>0||F.dead)return;F.cool=2;F.flare=0;G.energy-=5;sfx.flare();""","""function doFlare(){audioInit();if(G.state!=='play'||F.dead)return;if(SQ.held){struggle();return}if(F.cool>0)return;F.cool=2;F.flare=0;G.energy-=5;sfx.flare();if(SQ.on)squidFlare();""")

# fish
rep("""function halfExt(){const hh=camDist*Math.tan(camera.fov*Math.PI/360);return [hh*camera.aspect,hh]}""","""function halfExt(){const hh=(camDist+cam.zoom)*Math.tan(camera.fov*Math.PI/360);return [hh*camera.aspect,hh]}""")
rep("""  if(F.dead)F.vel.y-=dt*.6;
  F.pos.addScaledVector(F.vel,dt);""","""  if(F.dead)F.vel.y-=dt*.6;
  const held=SQ.held||SQ.eaten;if(held)F.vel.set(0,0,0);
  F.pos.addScaledVector(F.vel,dt);""")
rep("""  A.root.rotation.set(F.bank,F.yaw,F.pitch);""","""  F.spin=Math.max(0,F.spin-dt*1.5);
  const thrash=SQ.held?Math.sin(t*24)*.55:0;
  A.root.rotation.set(F.bank+thrash+Math.sin(F.spin*15)*F.spin*.9,F.yaw,F.pitch+thrash*.5);
  A.model.visible=!(F.inv>0&&!F.dead&&Math.floor(F.inv*12)%2===0);""")

# plankton dim + prey flee
rep("""const b=.025+.02*Math.sin(t*2+p.ph*7)+p.g;gp(""","""const b=(.025+.02*Math.sin(t*2+p.ph*7)+p.g)*(1-.7*SQ.dread);gp(""")
rep("""    if(sp>8&&db<5){ax=(p.pos.x-bodyW.x)/db*4;ay=(p.pos.y-bodyW.y)/db*4;p.lured=0}""","""    if(sp>8&&db<5){ax=(p.pos.x-bodyW.x)/db*4;ay=(p.pos.y-bodyW.y)/db*4;p.lured=0}
    else if(SQ.dread>.55){const fx=p.pos.x-F.pos.x,fy=p.pos.y-F.pos.y,m=Math.hypot(fx,fy)||1;ax=fx/m*5;ay=fy/m*3;p.lured=0}""")
rep("""  if(prey.length<target)spawnPrey(false);""","""  if(prey.length<target*(1-.7*SQ.dread))spawnPrey(false);""")

# combo
rep("""  const m=mult(depthOf(F.pos.y)),pts=(p.kind=='lantern'?10:4)*m;G.score+=pts;""","""  if(G.comboT>0)G.combo++;else G.combo=1;G.comboT=2.6;if(G.combo>=5)goal('chain');
  const cm=1+Math.min(G.combo-1,8)*.25;
  const m=mult(depthOf(F.pos.y)),pts=(p.kind=='lantern'?10:4)*m*cm;G.score+=pts;""")
rep("""  pop('+'+Math.round(pts),mouthW);""","""  pop('+'+Math.round(pts)+(G.combo>1?'  ×'+G.combo:''),mouthW);if(G.combo>1)tone(500+G.combo*70,.25,'sine',.05,null,.05);""")

# jelly trigger
rep("""if(!SQ.on&&depthOf(F.pos.y)>1500&&Math.random()<.6)startSquid()}""","""if(depthOf(F.pos.y)>2200&&Math.random()<.5)squidStart()}""")

# vipers
rep("""const want=G.state!=='play'?0:d<1000""","""const want=G.state!=='play'||SQ.on?0:d<1000""")
rep("""  danger=damp(danger,closest<14?1-closest/14:0,3,dt);""","""  danger=damp(danger,Math.max(closest<14?1-closest/14:0,SQ.threat),3,dt);""")

# hurt
rep("""function hitPlayer(v){G.hp--;F.hurt=1.2;F.inv=1.5;sfx.bite();cam.shake=RM?0:.6;tmp.subVectors(bodyW,v.root.position).normalize();F.vel.addScaledVector(tmp,12);pop('Bitten',bodyW,true);
  if(G.hp<=0){F.dead=.001;endDive('Caught by a viperfish at '+fmt(depthOf(F.pos.y))+' m','Swallowed whole')}}""","""function hurt(src,cause,head){if(F.inv>0||F.dead||G.state!=='play')return false;G.hp--;F.hurt=1.2;F.inv=1.6;F.spin=1;sfx.bite();cam.shake=RM?0:.7;timeWarp(.04,.1);tmp.subVectors(bodyW,src);tmp.z=0;tmp.normalize();F.vel.addScaledVector(tmp,13);pop('Bitten  -1',bodyW,true);G.combo=0;G.comboT=0;
  for(let i=0;i<22;i++)parts.push({p:bodyW.clone(),v:new V3(rnd(-3,3),rnd(-3,3),rnd(-2,2)),life:rnd(.4,.9),c:[1.4,.15,.2]});
  if(G.hp<=0){F.dead=.001;endDive(cause+' at '+fmt(depthOf(F.pos.y))+' m',head)}return true}
function hitPlayer(v){hurt(v.root.position,'Caught by a viperfish','Swallowed whole')}""")

# old squid logic -> new
a=s.index("function startSquid(){")
b=s.index("function updateWorld(dt,t){")
s=s[:a]+open(sys.argv[3]).read()+"\n"+s[b:]

# env: thin the fog while the squid is on stage, rim light
rep("""scene.fog.color.copy(cBot).lerp(cTop,.35);scene.fog.density=lerp(.034,.05,k);""","""scene.fog.color.copy(cBot).lerp(cTop,.35);scene.fog.density=lerp(lerp(.034,.05,k),.02,SQ.vis);""")

# game: combo timer, low health, drain
rep("""  if(!F.dead){const drain=(1.7+sstep(400,6500,d)*1.2)*lerp(1,.4,F.dark);""","""  if(G.comboT>0){G.comboT-=dt;if(G.comboT<=0)G.combo=0}
  G.lowP=Math.max(0,G.lowP-dt*1.4);if(G.hp===1&&!F.dead){G.lowT-=dt;if(G.lowT<=0){G.lowT=1.05;G.lowP=1;sfx.beat(.9)}}
  if(!F.dead){const drain=(1.7+sstep(400,6500,d)*1.2)*lerp(1,.4,F.dark)*(SQ.on&&SQ.phase!=='omen'?.35:1);""")
rep("""  if(z>G.zone){G.zone=z;sfx.zone();""","""  if(z>G.zone){G.zone=z;sfx.zone();if(z>=1)goal('midnight');""")

# hud
rep("""let hudT=0;
function hud(dt){hudT-=dt;if(hudT>0||G.state!=='play')return;hudT=.1;const d=depthOf(F.pos.y);""","""let hudT=0,hudHp=3;const trk=d=>clamp((d-400)/6100,0,1)*100+'%';
function hud(dt){hudT-=dt;if(hudT>0||(G.state!=='play'&&G.state!=='over'))return;hudT=.1;const d=depthOf(F.pos.y);
  const pips=[...$('hp').children];if(G.hp!==hudHp){const lo=Math.min(G.hp,hudHp),hi=Math.max(G.hp,hudHp),c=G.hp<hudHp?'lost':'gain';for(let i=lo;i<hi&&i<3;i++){const b=pips[i];b.classList.remove('lost','gain');void b.offsetWidth;b.classList.add(c)}hudHp=G.hp}
  $('hCombo').textContent=G.combo>1?`Chain ×${G.combo} · +${Math.min(G.combo-1,8)*25}%`:'';
  $('trNow').style.top=trk(d);$('trBest').style.top=trk(Math.max(save.deep,G.maxDepth));""")

# frame
rep("""  const dt=Math.min(.05,(now-last)/1000);last=now;
  if(G.state!=='pause'){time+=dt;const t=time;""","""  const rdt=Math.min(.05,(now-last)/1000);last=now;
  if(G.state!=='pause'){if(tsHold>0)tsHold-=rdt;else TS=damp(TS,SQ.slow,5,rdt);const dt=rdt*TS;time+=dt;const t=time;""")
rep("""updateSquid(dt,t);updateWorld(dt,t);""","""updateSquid(dt,t);updateInk(dt);updateWorld(dt,t);""")
rep("""    cam.x=damp(cam.x,F.pos.x+F.vel.x*.35,1.8,dt);cam.y=damp(cam.y,F.pos.y+F.vel.y*.25,1.8,dt);cam.shake*=Math.exp(-dt*6);""","""    const zt=SQ.held?-6:SQ.eaten?-3:!SQ.on?0:SQ.phase==='omen'?2.5:SQ.phase==='retreat'?4:7;cam.zoom=damp(cam.zoom,zt,SQ.held?2.5:1.1,dt);
    cam.fx=damp(cam.fx,SQ.on&&SQ.phase==='engage'?(SQ.p.x-F.pos.x)*.3:0,1.2,dt);
    cam.x=damp(cam.x,F.pos.x+F.vel.x*.35+cam.fx,1.8,dt);cam.y=damp(cam.y,F.pos.y+F.vel.y*.25,1.8,dt);cam.shake*=Math.exp(-rdt*6);""")
rep("""camera.position.set(cam.x+sx+Math.sin(t*.2)*.3,cam.y+.8+sy+Math.cos(t*.17)*.2,camDist);camera.lookAt(cam.x+sx*.5,cam.y+sy*.5,0);""","""const cz=SQ.held||SQ.eaten?F.pos.z*.85:0;
    camera.position.set(cam.x+sx+Math.sin(t*.2)*.3,cam.y+.8+sy+Math.cos(t*.17)*.2,camDist+cam.zoom+cz);camera.lookAt(cam.x+sx*.5,cam.y+sy*.5,cz);""")
rep("""grade.uniforms.uHurt.value=Math.max(0,F.hurt-.4)*.9;
    toastTick(dt);popsTick(dt);hud(dt);""","""grade.uniforms.uHurt.value=Math.max(0,F.hurt-.4)*.9;
    grade.uniforms.uLow.value=G.state==='play'&&G.hp===1&&!F.dead?.3+.7*G.lowP:0;
    toastTick(rdt);popsTick(rdt);hud(rdt);""")
rep("""$('bestT').textContent=bestText();""","""$('bestT').textContent=bestText();renderGoals();
window.__dbg={G,F,SQ,cam,vipers,squidStart,go:m=>{F.pos.y=-(m-400)/8;cam.y=F.pos.y}};""")
open(P,'w').write(s)
print('ok',len(s))
