# ---- the theft plays once, then only when asked for. Loading screen: the real fish, head on, coming out of the dark.
import base64 as _b64
# story once
rep("save.wins=+s.wins||0;","save.wins=+s.wins||0;save.story=s.story||s.home||s.wins?1:0;")
rep("function storyStart(ck){","function storyStart(ck,tale){tale=tale||!save.story;ST.re=!!(tale&&save.story);")
rep("  else{ST.ph='together';ST.full=true;ST.ck=false;for(const f of friends){f.m='with';f.tn=null}}}","""  else{ST.ph=tale?'together':'chase';ST.full=true;ST.ck=false;ST.told=false;for(const f of friends){f.m=tale?'with':'in';f.tn=null;f.init=false}if(!tale)say('Get them back.',3.6)}}""")
rep("if(ST.ph==='together'){if(ST.hello>=0)ST.hello+=dt;","if(ST.ph==='together'){if(ST.re&&ST.hello<0&&ST.t>1.6)storyFlare();if(ST.hello>=0)ST.hello+=dt;")
rep("squidEnd();ST.ph='chase';","squidEnd();ST.ph='chase';G.t=0;save.story=1;persist();storyUI();")
rep("if(ST.ph==='together'){if(ST.hello<0)","if(ST.ph==='together'){if(ST.hello<0&&!ST.re)")
rep("function startDive(ck){ck=ck===true;","""function storyUI(){show('bTale',!!save.story);$('ledeT').textContent=save.story?'A giant squid has your friends. Swim down and get them back.':'A giant squid steals your friends. Swim down and get them back.'}
function startDive(ck,tale){ck=ck===true;if(!ck)cam.y=-6;""")
rep("  storyStart(ck);\n","  storyStart(ck,tale===true);\n")
rep('<p class="lede">A giant squid steals','<p class="lede" id="ledeT">A giant squid steals')
rep('<button id="bBook" type="button">Logbook</button>','<button id="bTale" class="hide" type="button">Watch the story</button><button id="bBook" type="button">Logbook</button>')
rep('type="button">Start from the top</button>','type="button">Start from the top</button><button id="bTale2" type="button">Watch the story</button>')
rep("show('bTop',ST.again);","show('bTop',ST.again);show('bTale2',!ST.again&&!!save.story);")
rep("$('bTop').onclick=()=>startDive();","$('bTop').onclick=()=>startDive();$('bTale').onclick=$('bTale2').onclick=()=>startDive(false,true);")
rep("$('bestT').textContent=bestText();renderKeys();","$('bestT').textContent=bestText();storyUI();if(save.story)for(const f of friends)f.m='in';renderKeys();")
# the face: k=1 head on in the dark, k=0 the normal title view
rep("function updateFish(dt,t){","""const FACE={k:1,t:-1,jaw:.72,push:0,hold:false};
function updateFace(dt){if(FACE.k<=0||FACE.hold||FACE.t<0)return;const T=FACE.t+=dt;
  FACE.jaw=T<.7?.72:T<1.25?lerp(.72,1.12,sstep(.7,1.2,T)):T<1.36?lerp(1.12,.2,(T-1.25)/.11):.2; // stare, gape, snap
  FACE.push=sstep(.6,1.3,T)*(1-sstep(1.5,2.4,T));FACE.k=1-sstep(1.5,2.9,T);
  if(T>2.05&&!FACE.ui){FACE.ui=true;show('sTitle',true)}
  if(FACE.k<=0)faceEnd()}
function faceEnd(){FACE.k=0;FACE.push=0;if(!FACE.ui){FACE.ui=true;show('sTitle',true)}A.model.scale.z=1;A.eyes.forEach((l,i)=>{const e=l.parent;e.scale.setScalar(1);e.position.copy(A.eye0[i].p);e.quaternion.copy(A.eye0[i].q)});A.iris.emissive.setRGB(0,0,0);camera.zoom=1;camera.updateProjectionMatrix();for(const k in PREY)PREY[k].mesh.visible=true}
function faceEyes(){const k=FACE.k;A.iris.emissive.setRGB(.035*k,.05*k,.03*k);A.eyes.forEach((l,i)=>{const e=l.parent,o=A.eye0[i],s=i?-1:1;e.position.copy(o.p);e.position.x+=.07*k;e.position.y+=.03*k;e.position.z+=.015*s*k;e.scale.setScalar(1+.35*k);A.model.updateMatrixWorld();e.lookAt(camera.position);const q=_fq.copy(e.quaternion);e.quaternion.copy(o.q).slerp(q,k)})}
const _fq=new THREE.Quaternion(),_fp=new V3();
function faceCam(){const k=FACE.k;_fq.copy(camera.quaternion);_fp.copy(camera.position);camera.position.set(F.pos.x,F.pos.y+.1,6.2-1.5*FACE.push);camera.lookAt(F.pos.x,F.pos.y+.05,0);camera.quaternion.slerp(_fq,1-k);camera.position.lerp(_fp,1-k);
  camera.zoom=lerp(1,FACE_Z*Math.min(1,1.5*W/H),k);camera.updateProjectionMatrix();for(const m in PREY)PREY[m].mesh.visible=k<.4;faceEyes()}
const FACE_Z=1.12;
function updateFish(dt,t){updateFace(dt);""")
rep("  F.phase+=dt*(2.4+spd*.9);","  if(FACE.k>0){const k=FACE.k;F.yaw=lerp(-Math.PI+YAW,-Math.PI/2,k);F.pitch=lerp(F.pitch,-.7,k);F.bank=0;A.model.scale.z=1+.4*k}\n  F.phase+=dt*(2.4+spd*.9);")
rep("tmp2.y+=Math.sin(t*2+i*.8)*.04*i;","tmp2.y+=Math.sin(t*2+i*.8)*.04*i*(1-.7*FACE.k)+.07*i*FACE.k;tmp2.x-=.1*i*FACE.k;")
rep("rigU.uJaw.value=lerp(.44,-.26,F.jaw);","rigU.uJaw.value=lerp(.44,-.26,lerp(F.jaw,FACE.jaw,FACE.k));")
rep("  lureLight.intensity=26*F.bright*F.size+fl*300;","  lureLight.intensity=(26*F.bright*F.size+fl*300)*(1-.35*FACE.k);")
rep("A.halo.scale.setScalar(2+4.5*F.bright+fl*9);","A.halo.scale.setScalar((2+4.5*F.bright+fl*9)*(1-.8*FACE.k));")
rep("A.halo.material.opacity=Math.min(.9,.05+F.bright*.5+fl*.4);","A.halo.material.opacity=Math.min(.9,.05+F.bright*.5+fl*.4)*(1-.5*FACE.k);")
rep("A.escaCore.material.emissiveIntensity=.5+3*F.bright+fl*6;A.bulb.material.emissiveIntensity=.2+.9*F.bright;","A.escaCore.material.emissiveIntensity=(.5+3*F.bright+fl*6)*(1-.45*FACE.k);A.bulb.material.emissiveIntensity=(.2+.9*F.bright)*(1-.75*FACE.k);")
rep("{tx=F.pos.x-.8;ty=-6+Math.sin(t*.35)*.8}","{tx=F.pos.x-.8*(1-FACE.k);ty=-6+Math.sin(t*.35)*.8*(1-FACE.k)}")
rep("scene.fog.density=lerp(lerp(.034,.05,k),.02,SQ.vis);","scene.fog.density=lerp(lerp(.034,.05,k),.02,Math.max(SQ.vis,FACE.k));")
rep("k=sstep(400,3500,d),sun=1-sstep(450,1100,d);","k=Math.max(FACE.k,sstep(400,3500,d)),sun=(1-sstep(450,1100,d))*(1-FACE.k);")
rep("f.g.visible=f.m!=='in';","f.g.visible=f.m!=='in'&&FACE.k<.4;")
rep("l.position.z=.022;G0.add(b,l);model.add(G0);A.eyes.push(l)}","l.position.z=.022;G0.add(b,l);model.add(G0);A.eyes.push(l)}\n  A.iris=irisM;A.eye0=A.eyes.map(l=>({p:l.parent.position.clone(),q:l.parent.quaternion.clone()}));")
rep("    snowMat.uniforms.uCenter.value.set(cam.x,cam.y,-3);","    if(FACE.k>0)faceCam();\n    snowMat.uniforms.uCenter.value.set(cam.x,cam.y,-3);")
rep("window.__T={ST,","window.__T={FACE,snowMat,ST,")
rep("updatePrey(dt,t);updateJellies(dt,t);updateVipers(dt,t);","gpOff=FACE.k>.4;updatePrey(dt,t);updateJellies(dt,t);updateVipers(dt,t);gpOff=false;")
i=s.index("function gp(");j=s.index("{",i)+1;s=s[:i]+"let gpOff=false;"+s[i:j]+"if(gpOff)return;"+s[j:]
rep("rigU.uPh.value=F.phase;rigU.uAmp","rigU.uRim.value=RIM0*(1-.65*FACE.k);rigU.uPh.value=F.phase;rigU.uAmp")
rep("const FACE={","const RIM0=rigU.uRim.value,FACE={")
rep("gpOff=FACE.k>.4;updatePrey","updatePrey");rep("updatePlankton(dt,t);updatePrey(dt,t);","gpOff=FACE.k>.4;updatePlankton(dt,t);updatePrey(dt,t);")
# same teeth every load, so the picture and the live fish are the same animal
rep("const A={};\n{","const A={},mathRnd=Math.random;{let q=7;Math.random=()=>{q=q+0x6D2B79F5|0;let r=Math.imul(q^q>>>15,1|q);r=r+Math.imul(r^r>>>7,61|r)^r;return((r^r>>>14)>>>0)/4294967296}}\n{")
rep("A.skinCompile=sh=>{rig(sh);","Math.random=mathRnd;\nA.skinCompile=sh=>{rig(sh);")
# loader
def _img(n):
    p=os.path.join(R,'tools',n);return 'data:image/webp;base64,'+_b64.b64encode(open(p,'rb').read()).decode() if os.path.exists(p) else ''
i=s.index("#load .maw{");j=s.index("#load p{",i)
s=s[:i]+"""#load{--s:min(100vh,150vw)}
#load .face{position:absolute;left:50%;top:50%;width:var(--s);height:var(--s);margin:calc(var(--s)/-2);transform:scale(.8);transition:transform 1.1s cubic-bezier(.3,.6,.3,1)}
#load .face img{position:absolute;inset:0;width:100%;height:100%;display:block;-webkit-mask:radial-gradient(closest-side,#000 76%,transparent);mask:radial-gradient(closest-side,#000 76%,transparent)}
#load .face .hi{opacity:0;transition:opacity .9s}
#load.out{opacity:0;pointer-events:none}
#load p{position:absolute;left:var(--s5);right:var(--s5);bottom:max(5vh,24px)}
#load.err .face{opacity:.35}
body.rm #load .face{transform:none;transition:none}
@media(prefers-reduced-motion:reduce){#load .face{transform:none!important;transition:none}}
"""+s[j:]
s=_re.sub(r"(?m)^#load\.err \.bulb.*\n|^body\.rm #load \.bulb.*\n|^@media\(prefers-reduced-motion:reduce\)\{#load \.bulb.*\n","",s)
rep("transition:opacity .9s ease .25s}","transition:opacity .45s ease}")
i=s.index('<div class="maw">');j=s.index("window.ldFail=",i)
s=s[:i]+f'''<div class="face" id="ldF"><img alt="" src="{_img('face-dark.webp')}"><img class="hi" id="ldH" alt="" src="{_img('face-lit.webp')}"></div><p id="ldT">Loading</p></div>
<script>(()=>{{window.ldSet=p=>{{document.getElementById('ldH').style.opacity=Math.max(0,(p-.2)/.8);document.getElementById('ldF').style.transform='scale('+(.8+.2*p)+')'}};'''+s[j:]
i=s.index("requestAnimationFrame(()=>ldSet(.16))")
s=s[:i]+"requestAnimationFrame(()=>ldSet(.12))"+s[i+len("requestAnimationFrame(()=>ldSet(.16))"):]
i=s.index("show('sTitle',true);last=performance.now();frame(last);");j=s.index("</script>",i)
s=s[:i]+"""if(RM)faceEnd();last=performance.now();frame(last); // the live fish takes the same pose behind the picture, then the picture fades
setTimeout(()=>{$('load').classList.add('out');FACE.t=0;setTimeout(()=>$('load').remove(),600)},RM?200:1100);
"""+s[j:]
rep("body.rm #load .face{transform:none","#say.on~#toast{opacity:0!important}\nbody.rm #load .face{transform:none")
rep("const _fq=new THREE.Quaternion()","for(const e of ['pointerdown','keydown'])addEventListener(e,()=>{if(FACE.t>=0&&FACE.k>0)FACE.t=Math.max(FACE.t,2)});\nconst _fq=new THREE.Quaternion()")

exec(rd('tools/home.py'))
