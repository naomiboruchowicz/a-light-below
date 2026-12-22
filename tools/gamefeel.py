#!/usr/bin/env python3
"""Game-feel pass: HUD, controls, coach, pause menu, end screen, DOF, rays, caustics.
Applies to index.html in place (v3.html is the backup). Every target must match exactly once."""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'v3.html').read_text()
head = (root / 'tools' / 'ui_head.html').read_text()

lines = src.split('\n')
# lines 8..170 (1-indexed) = fonts/style/body markup up to the end of #hud
assert lines[7].startswith('<link rel="preconnect"'), lines[7]
assert lines[170].startswith('<script type="importmap">'), lines[170]
s = '\n'.join(lines[:7]) + '\n' + head + '\n'.join(lines[170:])

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), got {n}: {old[:90]!r}')
    s = s.replace(old, new)

def rep_re(pat, new):
    global s
    m = list(re.finditer(pat, s, re.S))
    if len(m) != 1:
        sys.exit(f'regex expected 1 match, got {len(m)}: {pat[:80]!r}')
    s = s[:m[0].start()] + new + s[m[0].end():]

# ---- imports, reduced motion, DOF pass ----
rep("import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';",
    "import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';\nimport {BokehPass} from 'three/addons/postprocessing/BokehPass.js';")
rep("const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;",
    "let RM=matchMedia('(prefers-reduced-motion: reduce)').matches;")
rep("composer.addPass(new RenderPass(scene,camera));",
    "composer.addPass(new RenderPass(scene,camera));\n"
    "const bokeh=new BokehPass(scene,camera,{focus:16,aperture:0,maxblur:.01});bokeh.enabled=false;composer.addPass(bokeh);let DOF_OK=true,dofK=0;")

# ---- world uniforms, caustics, light shafts, lure charge ring ----
WORLD = r"""/* ---------------- shallow light: caustics + shafts; lure charge ring ---------------- */
const worldU={uT:{value:0},uSun:{value:1}};
const CAUS=`float caus(vec2 p,float t){vec2 i=p;float c=1.;for(int n=0;n<3;n++){float tt=t*(1.-3.5/float(n+1));i=p+vec2(cos(tt-i.x)+sin(tt+i.y),sin(tt-i.y)+cos(tt+i.x));c+=1./length(vec2(p.x/(sin(i.x+tt)/.005),p.y/(cos(i.y+tt)/.005)));}c/=3.;c=1.17-pow(c,1.4);return pow(abs(c),8.);}`;
A.skin.onBeforeCompile=sh=>{sh.uniforms.uT=worldU.uT;sh.uniforms.uSun=worldU.uSun;
  sh.vertexShader='varying vec3 vCW;\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvCW=(modelMatrix*vec4(transformed,1.)).xyz;');
  sh.fragmentShader='uniform float uT,uSun;varying vec3 vCW;\n'+CAUS+'\n'+sh.fragmentShader.replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
  if(uSun>.01){float cz=caus(vec2(vCW.x*.8+vCW.y*.15,vCW.z*.8+vCW.y*.3)+3.,uT*.5);totalEmissiveRadiance+=vec3(.3,.7,.65)*min(cz,1.)*uSun*.22*smoothstep(.1,.9,normal.y);}`)};
const rayMat=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uT:worldU.uT,uSun:worldU.uSun,uK:{value:1}},
 vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform float uT,uSun,uK;varying vec2 vUv;
 float h1(float x){return fract(sin(x*91.7)*43758.5);}
 float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
 void main(){float x=vUv.x+(1.-vUv.y)*.32;
  float r=pow(n1(x*8.+uT*.07),3.)*.8+pow(n1(x*19.-uT*.045+7.),4.)*.55;
  r*=smoothstep(.05,1.,vUv.y)*smoothstep(0.,.12,vUv.x)*smoothstep(1.,.88,vUv.x);
  r*=.7+.3*sin(uT*.5+x*11.);
  gl_FragColor=vec4(vec3(.15,.4,.44)*r*uSun*uK,1.);}`});
const rays=[];
for(const [z,w,h,k] of [[-16,76,50,.6],[3.5,30,20,.22]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),rayMat.clone());const u=m.material.uniforms;u.uT=worldU.uT;u.uSun=worldU.uSun;u.uK={value:k};m.position.z=z;m.userData.h=h;m.renderOrder=4;m.frustumCulled=false;scene.add(m);rays.push(m)}
const lureRing=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{uP:{value:1},uA:{value:.3},uR:{value:0}},
 vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform float uP,uA,uR;varying vec2 vUv;void main(){vec2 p=vUv-.5;float r=length(p)*2.;float band=smoothstep(.8,.86,r)*smoothstep(1.,.94,r);
  float a=fract(atan(p.x,p.y)/6.2831853+1.);float on=step(a,uP);vec3 c=mix(vec3(.35,1.,.85),vec3(1.,.35,.37),uR);
  gl_FragColor=vec4(c*band*uA*(on+(1.-on)*.15),1.);}`}));
lureRing.renderOrder=8;lureRing.frustumCulled=false;lureRing.visible=false;scene.add(lureRing);let ringFlash=0,wasReady=true;
{const br=bokeh.render.bind(bokeh);bokeh.render=(...a)=>{const vis=rays.map(m=>m.visible),lv=lureRing.visible;bg.visible=false;lureRing.visible=false;for(const m of rays)m.visible=false;br(...a);bg.visible=true;lureRing.visible=lv;rays.forEach((m,i)=>m.visible=vis[i])}}

/* ---------------- prey (instanced) ---------------- */"""
rep("/* ---------------- prey (instanced) ---------------- */", WORLD)

PREYW = r"""for(const k in PREY){const kr=k==='krill';PREY[k].mat.onBeforeCompile=sh=>{sh.uniforms.uT=worldU.uT;sh.vertexShader='uniform float uT;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  #ifdef USE_INSTANCING
  float seed=instanceMatrix[3].x*1.7+instanceMatrix[3].y*2.3;
  #else
  float seed=0.;
  #endif
  float tw=smoothstep(${kr?'.1,-.3':'.12,-.38'},position.x);transformed.z+=sin(uT*${kr?'19.':'13.'}+seed-position.x*14.)*${kr?'.03':'.055'}*tw;`)}}
const dummy=new THREE.Object3D();"""
rep("const dummy=new THREE.Object3D();", PREYW)

# ---- save data ----
rep("let save={best:0,seen:{},goals:{},deep:0};", "let save={best:0,seen:{},goals:{},deep:0,tut:0};")
rep("save.deep=+s.deep||0}}catch(e){}", "save.deep=+s.deep||0;save.tut=s.tut?1:0;if(typeof s.rm==='boolean')save.rm=s.rm}}catch(e){}")
rep("hot?.snapshot?.(()=>({best:save.best,seen:save.seen,goals:save.goals,deep:save.deep}));",
    "if(hot?.data?.tut)save.tut=1;\nhot?.snapshot?.(()=>({best:save.best,seen:save.seen,goals:save.goals,deep:save.deep,tut:save.tut}));\n"
    "if(typeof save.rm==='boolean')RM=save.rm;document.body.classList.toggle('rm',RM);")
rep("lowP:0,squidDone:false};", "lowP:0,squidDone:false,bestCombo:0,squidRes:'Not met',coach:-1,coachD:0};")

# ---- UI: pops, input modes, keys, coach, stick, gamepad ----
UI = r"""function pop(text,wp,bad,big){const e=document.createElement('span');e.textContent=text;e.className=bad?'bad':big?'big':'';popsEl.appendChild(e);pops.push({e,p:wp.clone(),t:0})}
function popsTick(dt){for(let i=pops.length-1;i>=0;i--){const p=pops[i];p.t+=dt;p.p.y+=dt*.9;pv.copy(p.p).project(camera);
  const s=RM?1:p.t<.12?lerp(.4,1.25,p.t/.12):lerp(1.25,1,Math.min(1,(p.t-.12)/.25));
  p.e.style.transform=`translate(${(pv.x+1)/2*W}px,${(1-pv.y)/2*H}px) translate(-50%,-50%) scale(${s.toFixed(3)})`;p.e.style.opacity=String(clamp(1.7-p.t*1.2,0,1));if(p.t>1.45){p.e.remove();pops.splice(i,1)}}}

/* input mode: mouse+keyboard, touch, or gamepad. Prompts and layout follow whatever was used last. */
let inMode=matchMedia('(pointer:coarse)').matches?'touch':'mouse';document.body.dataset.input=inMode;
function setMode(m){if(m===inMode)return;inMode=m;document.body.dataset.input=m;renderKeys();if(G.coach>=0)renderCoach();if(m!=='touch')stickEnd()}
const KEYS={swim:{mouse:['Mouse'],touch:['Drag anywhere'],pad:['L stick']},flare:{mouse:['F','Click'],touch:['Big button'],pad:['A']},dark:{mouse:['Space'],touch:['Small button'],pad:['B']},dash:{mouse:['Shift'],pad:['RT']},pause:{mouse:['Esc'],pad:['Start']}};
const CTRL=[['swim','Swim',''],['flare','Flare','pulls prey in, stuns hunters'],['dark','Go dark','hide, but nothing comes'],['dash','Dash','burns light fast'],['pause','Pause','']];
const kb=k=>`<kbd${inMode==='pad'&&k.length===1?' class="pad"':''}>${k}</kbd>`;
function renderKeys(){const html=CTRL.filter(c=>KEYS[c[0]][inMode]).map(([id,n,d])=>`<li><span class="k">${KEYS[id][inMode].map(kb).join('<i>or</i>')}</span><span><b>${n}</b>${d}</span></li>`).join('');
  for(const el of document.querySelectorAll('.kc'))el.innerHTML=html;
  $('acts').innerHTML=['flare','dark','dash'].filter(id=>KEYS[id][inMode]).map(id=>`<span class="act" id="act-${id}">${kb(KEYS[id][inMode][0])}${CTRL.find(c=>c[0]===id)[1]}</span>`).join('')}
function renderGhost(){$('ghost').innerHTML=save.deep>400?`<span class="lab">Your deepest dive</span><b>${fmt(save.deep)} m</b>`:`<span class="lab">The seafloor is at</span><b>${fmt(FLOOR_D)} m</b>`}

/* first dive: three-step coach */
const COACH=[
 {t:{mouse:'Move the mouse to swim',touch:'Drag anywhere to swim',pad:'Tilt the left stick to swim'},b:'Your anglerfish follows. The lure on its head lights the way.'},
 {t:{mouse:'Press F or click to flare',touch:'Tap Flare',pad:'Press A to flare'},b:'A flare pulls prey toward your lure and stuns hunters. The ring around the lure shows it recharging.'},
 {t:{mouse:'Swim into the glowing prey',touch:'Swim into the glowing prey',pad:'Swim into the glowing prey'},b:'Your jaws snap shut on their own. Every catch refills your light.'}];
function coachArt(s){const L='#9fffe0',I='#e6f4f0';
  if(s===0)return inMode==='mouse'?`<svg viewBox="0 0 64 64"><path d="M10 32c0-9 14-9 22 0s22 9 22 0-14-9-22 0-22 9-22 0" fill="none" stroke="${L}" stroke-opacity=".4" stroke-width="2" stroke-dasharray="3 4"/><g class="ca-fig"><path d="M0 0v15l4-4 3 7 3-1.4-3-6.6h6z" fill="${I}" stroke="#01060a"/></g></svg>`
    :`<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="22" fill="none" stroke="${L}" stroke-opacity=".5" stroke-width="2"/><circle class="ca-nub" cx="32" cy="32" r="10" fill="${L}" fill-opacity=".45" stroke="${L}" stroke-width="2"/></svg>`;
  if(s===1){const k=inMode==='pad'?'A':inMode==='touch'?'TAP':'F',fs=k.length>1?10:15;return `<svg viewBox="0 0 64 64"><circle class="ca-ring" cx="32" cy="32" r="15" fill="none" stroke="${L}" stroke-width="2"/><circle class="ca-ring d2" cx="32" cy="32" r="15" fill="none" stroke="${L}" stroke-width="2"/>${inMode==='mouse'?`<rect x="20" y="20" width="24" height="24" rx="5" fill="#04161a" stroke="${L}" stroke-width="2"/>`:`<circle cx="32" cy="32" r="13" fill="#04161a" stroke="${L}" stroke-width="2"/>`}<text x="32" y="${32+fs*.36}" text-anchor="middle" font-family="Manrope,sans-serif" font-weight="800" font-size="${fs}" fill="${I}">${k}</text></svg>`}
  return `<svg viewBox="0 0 64 64"><path d="M44 19a18 18 0 1 0 0 26" fill="none" stroke="${I}" stroke-width="3" stroke-linecap="round"/><circle class="ca-prey" cx="54" cy="32" r="4" fill="${L}"/><circle cx="26" cy="32" r="2" fill="${L}" fill-opacity=".5"/></svg>`}
function renderCoach(){const c=COACH[G.coach];if(!c){show('coach',false);return}$('coachArt').innerHTML=coachArt(G.coach);$('coachN').textContent=`First dive · ${G.coach+1} of ${COACH.length}`;$('coachT').textContent=c.t[inMode];$('coachB').textContent=c.b;show('coach',true)}
function coachDone(){G.coach=-1;save.tut=1;persist();show('coach',false)}
function coachNext(step){if(G.coach!==step||G.state!=='play')return;G.coach++;tone(660+step*110,.25,'sine',.06);
  if(G.coach>=COACH.length){coachDone();toast('Ready','You know the basics','Dive deeper for bigger points. Hunters wait below 1,000 m.',true);return}
  if(G.coach===2)for(let i=0;i<2;i++)spawnPrey(true);
  renderCoach();const el=$('coach');el.style.animation='none';void el.offsetWidth;el.style.animation=''}
$('coachSkip').onclick=coachDone;

/* touch: floating thumbstick that appears under the thumb */
const stick={id:null,ox:0,oy:0,vx:0,vy:0,R:58};const stEl=$('stick'),stKnob=stEl.firstElementChild;
function stickRest(){const x=Math.max(96,W*.15),y=H-Math.max(112,H*.17);stEl.style.transform=`translate(${x}px,${y}px)`;stKnob.style.transform='';stEl.classList.remove('on')}
function stickEnd(){stick.id=null;stick.vx=stick.vy=0;stickRest()}
function stickStart(e){stick.id=e.pointerId;stick.ox=e.clientX;stick.oy=e.clientY;stick.vx=stick.vy=0;stEl.style.transform=`translate(${stick.ox}px,${stick.oy}px)`;stKnob.style.transform='';stEl.classList.add('on')}
function stickMove(e){let dx=e.clientX-stick.ox,dy=e.clientY-stick.oy;const m=Math.hypot(dx,dy),R=stick.R;
  if(m>R){stick.ox+=dx*(1-R/m);stick.oy+=dy*(1-R/m);dx*=R/m;dy*=R/m;stEl.style.transform=`translate(${stick.ox}px,${stick.oy}px)`}
  stick.vx=dx/R;stick.vy=dy/R;stKnob.style.transform=`translate(${dx}px,${dy}px)`}

/* gamepad (standard mapping) */
const pad={x:0,y:0,dark:false,dash:false,b:[]};
function pollPad(){const gs=navigator.getGamepads?navigator.getGamepads():[];let g0=null;for(const g of gs)if(g&&g.connected){g0=g;break}
  if(!g0){pad.x=pad.y=0;pad.dark=pad.dash=false;pad.b=[];return}
  const dz=v=>Math.abs(v)<.18?0:(v-Math.sign(v)*.18)/.82,bt=i=>!!(g0.buttons[i]&&g0.buttons[i].pressed);
  pad.x=dz(g0.axes[0]||0);pad.y=dz(g0.axes[1]||0);pad.dark=bt(1)||bt(6);pad.dash=bt(7)||bt(5);
  const now=[0,1,9,12,13].map(bt),was=pad.b;pad.b=now;const edge=i=>now[i]&&!was[i];
  if(pad.x||pad.y||pad.dark||pad.dash||now.some(Boolean))setMode('pad');
  if(edge(0)){if(G.state==='play')doFlare();else{const a=document.activeElement;if(a&&a.tagName==='BUTTON'&&a.offsetParent)a.click();else if(G.state==='title'||(G.state==='over'&&!$('sOver').classList.contains('hide')))startDive()}}
  if(edge(2)){if(G.state==='play')pause(true);else if(G.state==='pause')pause(false)}
  if(edge(1)&&G.state==='pause')pause(false);
  if(edge(3))menuNav(-1);if(edge(4))menuNav(1)}
function menuNav(d){const scr=[...document.querySelectorAll('.screen')].find(x=>!x.classList.contains('hide'));if(!scr)return;const bs=[...scr.querySelectorAll('button')].filter(b=>b.offsetParent);if(!bs.length)return;let i=bs.indexOf(document.activeElement);i=i<0?0:(i+d+bs.length)%bs.length;bs[i].focus()}

/* per-frame HUD bits that must not step at 10 Hz: flare charge, dark state, chain timer */
function uiTick(){const p=clamp(1-F.cool/2,0,1),ready=p>=1;
  const af=$('act-flare');if(af){af.style.setProperty('--p',p.toFixed(3));af.classList.toggle('ready',ready)}
  const ad=$('act-dark');if(ad)ad.classList.toggle('on',F.dark>.5);
  const tf=$('tFlare');tf.style.setProperty('--p',p.toFixed(3));tf.classList.toggle('ready',ready);
  const on=G.combo>1&&G.state==='play';$('cmb').classList.toggle('on',on);if(on)$('hComboBar').style.transform=`scaleX(${clamp(G.comboT/2.6,0,1).toFixed(3)})`}
"""
rep_re(r"function pop\(text,wp,bad\)\{.*?\n(?=\nfunction startDive)", UI)

# ---- dive start / end ----
rep("G.squidDone=false;hudHp=3;",
    "G.squidDone=false;hudHp=3;G.bestCombo=0;G.squidRes='Not met';G.coach=save.tut?-1:0;G.coachD=0;lastScore=0;stickEnd();")
rep("show('sTitle',false);show('sOver',false);show('sPause',false);show('hud',true);",
    "show('sTitle',false);show('sOver',false);show('sPause',false);show('hud',true);if(G.coach===0)renderCoach();else show('coach',false);")

END = r"""function endDive(cause,head){
  if(G.state!=='play')return;G.state='over';sfx.over();show('coach',false);
  const pbS=G.score>save.best&&save.best>0,pbD=G.maxDepth>save.deep+5&&save.deep>0;
  if(G.score>save.best)save.best=Math.round(G.score);save.deep=Math.max(save.deep,Math.round(G.maxDepth));persist();renderGoals();
  $('cause').textContent=cause;$('overH').textContent=head;
  $('rec').classList.toggle('hide',!(pbS||pbD));$('rec').textContent=pbS&&pbD?'New best score and depth':pbS?'New best score':'New deepest dive';
  $('stScore').classList.toggle('pb',pbS);$('stDepth').classList.toggle('pb',pbD);
  $('bestO').textContent=pbS?'':bestText();renderBook();
  const items=[[$('oScore'),G.score,v=>fmt(v)],[$('oDepth'),G.maxDepth,v=>fmt(v)+' m'],[$('oCatch'),G.catches,v=>fmt(v)],[$('oChain'),G.bestCombo,v=>'×'+Math.round(v)],[$('oSquid'),0,()=>G.squidRes]];
  for(const [el,,f] of items){el.textContent=f(0);el.parentElement.classList.remove('in')}
  setTimeout(()=>{if(G.state!=='over')return;show('hud',false);show('sOver',true);$('bAgain').focus();countUp(items)},1600);
}
function countUp(items){const t0=performance.now(),done=new Set();
  const step=now=>{if(G.state!=='over')return;let all=true;
    items.forEach(([el,v,f],i)=>{const s=(now-t0)/1000-i*.24;if(s<0){all=false;return}el.parentElement.classList.add('in');const k=RM?1:Math.min(1,s/.75),e=1-Math.pow(1-k,3);el.textContent=f(v*e);
      if(k<1)all=false;else if(!done.has(i)){done.add(i);tone(520+i*130,.14,'sine',.05)}});
    if(!all)requestAnimationFrame(step)};requestAnimationFrame(step)}
"""
rep_re(r"function endDive\(cause,head\)\{.*?\n\}\n", END)

CTL = r"""function pause(on){if(on&&G.state==='play'){G.state='pause';stickEnd();show('sPause',true);show('hud',false);$('bResume').focus()}else if(!on&&G.state==='pause'){G.state='play';show('sPause',false);show('hud',true)}}
$('bStart').onclick=startDive;$('bAgain').onclick=startDive;$('bResume').onclick=()=>pause(false);
$('bRestart').onclick=()=>{G.state='play';show('sPause',false);startDive()};
$('bQuit').onclick=()=>{G.state='play';show('sPause',false);endDive('You ended the dive at '+fmt(depthOf(F.pos.y))+' m','Dive over')};
$('bPause').onclick=()=>pause(true);
function setMuted(m){audioInit();muted=m;if(master)master.gain.setTargetAtTime(muted?0:.75,AC.currentTime,.1);for(const id of ['bSnd','bSnd2'])$(id).setAttribute('aria-checked',String(!muted));$('bSnd').classList.toggle('off',muted);$('bSnd2').lastElementChild.textContent=muted?'Off':'On'}
$('bSnd').onclick=()=>setMuted(!muted);$('bSnd2').onclick=()=>setMuted(!muted);
function syncRM(){document.body.classList.toggle('rm',RM);$('bRM').setAttribute('aria-checked',String(RM));$('bRM').lastElementChild.textContent=RM?'On':'Off'}
$('bRM').onclick=()=>{RM=!RM;save.rm=RM;persist();syncRM()};
$('tFlare').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();doFlare()});
$('tDark').addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();touchDark=!touchDark;e.currentTarget.setAttribute('aria-pressed',String(touchDark))});
addEventListener('blur',()=>pause(true));
canvas.addEventListener('contextmenu',e=>e.preventDefault());
addEventListener('pointermove',e=>{if(e.pointerId===stick.id){stickMove(e);return}if(e.pointerType==='mouse'&&inMode!=='mouse'&&Math.abs(e.movementX)+Math.abs(e.movementY)>4)setMode('mouse');ptr.x=e.clientX;ptr.y=e.clientY});
canvas.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'){setMode('touch');if(stick.id===null&&G.state==='play')stickStart(e);return}
  setMode('mouse');ptr.x=e.clientX;ptr.y=e.clientY;if(e.button===2){ptr.rdown=true;return}doFlare()});
addEventListener('pointerup',e=>{if(e.pointerId===stick.id)stickEnd();if(e.button===2)ptr.rdown=false});
addEventListener('pointercancel',e=>{if(e.pointerId===stick.id)stickEnd()});
addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('button')&&(e.key==' '||e.key=='Enter'))return;const k=e.key.length==1?e.key.toLowerCase():e.key;
  if(G.state!=='play'&&(k==='ArrowUp'||k==='ArrowDown')){e.preventDefault();menuNav(k==='ArrowUp'?-1:1);return}
  if(k!=='Escape'&&k!=='Tab')setMode('mouse');keys[k]=true;if(e.key==' ')e.preventDefault();if((k=='f'||k=='e')&&!e.repeat)doFlare();if(k=='Escape'||k=='p')pause(G.state==='play')});
addEventListener('keyup',e=>{const k=e.key.length==1?e.key.toLowerCase():e.key;keys[k]=false});
"""
rep_re(r"function pause\(on\)\{.*?addEventListener\('keyup'[^\n]*\n", CTL)

# ---- gameplay hooks ----
rep("F.cool=2;F.flare=0;G.energy-=5;sfx.flare();", "F.cool=2;F.flare=0;G.energy-=5;sfx.flare();coachNext(1);")
rep("if(kx||ky){tx=F.pos.x+kx*8;ty=F.pos.y+ky*8}else{const nx=ptr.x/W*2-1,ny=-(ptr.y/H*2-1);tx=cam.x+nx*hw;ty=cam.y+ny*hh}}",
    "if(kx||ky){tx=F.pos.x+kx*8;ty=F.pos.y+ky*8}\n"
    "    else if(inMode==='pad'){tx=F.pos.x+pad.x*8;ty=F.pos.y-pad.y*8}\n"
    "    else if(inMode==='touch'){tx=F.pos.x+stick.vx*8;ty=F.pos.y-stick.vy*8}\n"
    "    else{const nx=ptr.x/W*2-1,ny=-(ptr.y/H*2-1);tx=cam.x+nx*hw;ty=cam.y+ny*hh}}")
rep("const dash=playing&&keys.Shift&&G.energy>5;", "const dash=playing&&(keys.Shift||pad.dash)&&G.energy>5;")
rep("(keys[' ']||ptr.rdown||touchDark)", "(keys[' ']||ptr.rdown||touchDark||pad.dark)")
rep("F.bright=lerp(1,.06,F.dark)*(.55+.45*charge)*hurtFl*(.2+.8*energyK)*(F.dead?Math.max(0,1-F.dead):1);",
    "const stut=G.state==='play'&&G.energy<20&&!F.dead&&!RM&&Math.random()<.09?.3:1;\n"
    "  F.bright=lerp(1,.06,F.dark)*(.55+.45*charge)*hurtFl*stut*(.2+.8*energyK)*(F.dead?Math.max(0,1-F.dead):1);")
rep("for(const f of A.filaments)f.t.mesh.material.emissiveIntensity=.3+1.6*F.bright;",
    "for(const f of A.filaments)f.t.mesh.material.emissiveIntensity=.3+1.6*F.bright;\n"
    "  const hr=Math.min(1,F.hurt);A.escaCore.material.emissive.setRGB(lerp(.62,1,hr),lerp(1,.3,hr),lerp(.88,.32,hr));lureLight.color.setRGB(lerp(.56,1,hr*.7),lerp(1,.45,hr*.7),lerp(.84,.45,hr*.7));\n"
    "  const chg=clamp(1-F.cool/2,0,1),rdy=chg>=1;if(rdy&&!wasReady)ringFlash=1;wasReady=rdy;ringFlash=Math.max(0,ringFlash-dt*2.5);\n"
    "  const pl=G.state==='play'&&!F.dead;lureRing.visible=pl;\n"
    "  if(pl){lureRing.position.copy(A.esca.position);lureRing.quaternion.copy(camera.quaternion);lureRing.scale.setScalar((1.2+ringFlash*.7)*F.size);const u=lureRing.material.uniforms;u.uP.value=chg;u.uA.value=rdy?.12+ringFlash*1.4:.85;u.uR.value=G.energy<20?1:0}")
rep("if(G.comboT>0)G.combo++;else G.combo=1;G.comboT=2.6;if(G.combo>=5)goal('chain');",
    "if(G.comboT>0)G.combo++;else G.combo=1;G.comboT=2.6;G.bestCombo=Math.max(G.bestCombo,G.combo);if(G.combo>=5)goal('chain');coachNext(2);")
rep("pop('+'+Math.round(pts)+(G.combo>1?'  ×'+G.combo:''),mouthW);", "pop('+'+Math.round(pts)+(G.combo>1?'  ×'+G.combo:''),mouthW,false,G.combo>1);")
rep("G.squidDone=true;SQ.on=true;", "G.squidDone=true;G.squidRes='Survived';SQ.on=true;")
rep("toast('Driven off','The giant squid fled',", "G.squidRes='Driven off';toast('Driven off','The giant squid fled',")
rep("function squidDevour(){", "function squidDevour(){G.squidRes='Taken';")
rep("snowMat.uniforms.uAmb.value=.01+.04*sun;",
    "snowMat.uniforms.uAmb.value=.01+.04*sun;\n"
    "  worldU.uSun.value=sun;for(const m of rays){m.visible=sun>.01;m.position.x=cam.x;m.position.y=cam.y+m.userData.h*.18}")
rep("G.t+=dt;F.hurt=Math.max(0,F.hurt-dt);F.inv=Math.max(0,F.inv-dt);",
    "G.t+=dt;F.hurt=Math.max(0,F.hurt-dt);F.inv=Math.max(0,F.inv-dt);\n"
    "  if(G.coach===0&&!F.dead){G.coachD+=Math.hypot(F.vel.x,F.vel.y)*dt;if(G.coachD>9)coachNext(0)}")

HUD = r"""let hudT=0,hudHp=3,lastScore=0;const trk=d=>clamp((d-400)/6100,0,1)*100+'%';
function hud(dt){hudT-=dt;if(hudT>0||(G.state!=='play'&&G.state!=='over'))return;hudT=.1;const d=depthOf(F.pos.y);
  const pips=[...$('hp').children];if(G.hp!==hudHp){const lo=Math.min(G.hp,hudHp),hi=Math.max(G.hp,hudHp),c=G.hp<hudHp?'lost':'gain';for(let i=Math.max(0,lo);i<hi&&i<3;i++){const b=pips[i];b.classList.remove('lost','gain');void b.offsetWidth;b.classList.add(c)}hudHp=G.hp;$('hp').setAttribute('aria-label',`Health ${Math.max(0,G.hp)} of 3`)}
  pips.forEach((b,i)=>b.classList.toggle('off',i>=G.hp));
  const sc=Math.round(G.score);if(sc>lastScore){const b=$('badge');b.classList.remove('bump');void b.offsetWidth;b.classList.add('bump')}lastScore=sc;$('hScore').textContent=fmt(sc);
  $('en').style.transform=`scaleX(${clamp(G.energy/100,0,1)})`;$('enBar').parentElement.classList.toggle('low',G.energy<25);
  if(G.combo>1){$('hComboN').textContent='×'+G.combo;$('hComboL').textContent=`Chain +${Math.min(G.combo-1,8)*25}%`}
  $('trNow').style.top=trk(d);$('trBest').style.top=trk(Math.max(save.deep,G.maxDepth));
  $('hDepth').textContent=fmt(d)+' m';let z=0;for(let i=0;i<ZONES.length;i++)if(d>=ZONES[i][0])z=i;$('hZone').textContent=ZONES[z][1];$('hMult').textContent='×'+mult(d).toFixed(1)+' points'}
"""
rep_re(r"let hudT=0,hudHp=3;.*?\n(?=\nfunction resize)", HUD)

rep("combMat.uniforms.uScale.value=ps}",
    "combMat.uniforms.uScale.value=ps;DOF_OK=!matchMedia('(pointer:coarse)').matches&&W>=800;bokeh.uniforms.aspect.value=camera.aspect;stickRest()}")

# ---- frame loop ----
rep("const rdt=Math.min(.05,(now-last)/1000);last=now;", "const rdt=Math.min(.05,(now-last)/1000);last=now;pollPad();")
rep("toastTick(rdt);popsTick(rdt);hud(rdt);", "toastTick(rdt);popsTick(rdt);hud(rdt);uiTick();worldU.uT.value=t;")
rep("  composer.render();\n",
    "  // depth of field: cinematic moments only (omen, fly-by, grabbed, death, pause). Off on touch and small screens.\n"
    "  const wantD=(SQ.held||SQ.eaten||(SQ.on&&(SQ.phase==='omen'||SQ.phase==='pass'))||F.dead>0||G.state==='pause')?1:0;\n"
    "  dofK=damp(dofK,DOF_OK?wantD:0,3,rdt);bokeh.enabled=dofK>.02;\n"
    "  if(bokeh.enabled){bokeh.uniforms.focus.value=camera.position.distanceTo(A.root.position);bokeh.uniforms.aperture.value=dofK*.0016}\n"
    "  composer.render();\n")
rep("$('bestT').textContent=bestText();renderGoals();", "$('bestT').textContent=bestText();renderGoals();renderKeys();renderGhost();syncRM();\nif(/[?&]test\\b/.test(location.search))window.__T={G,F,SQ,squidStart,setMode,get dofK(){return dofK}};")

(root / 'index.html').write_text(s)
print('ok', len(s))
