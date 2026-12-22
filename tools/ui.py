# ---- controls + HUD
def css(a,z,b):
    global s
    i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
css("/* ---------- HUD ---------- */","#toast.on{",rd('tools/ui.css'))
css("/* ---------- touch controls ---------- */","/* ---------- reduced motion",rd('tools/ui_touch.css')+"\n")
rep('  <div class="badge" id="badge"><span class="lab">Biomass</span><b class="score num" id="hScore">0</b></div>','''  <div class="badge" id="badge"><div><span class="lab">Biomass</span><b class="score num" id="hScore">0</b></div>
    <div class="cmb" id="cmb" aria-hidden="true"><b class="num" id="hComboN">×2</b><div><span class="lab" id="hComboL">Chain</span><div class="cbar"><i id="hComboBar"></i></div></div></div></div>''')
rep('<b id="trBest"></b><b id="trNow"></b></div>','<b id="trBest"></b><span id="trNext"></span><div id="trNow"><i></i><div><b class="depth num" id="hDepth">400 m</b><span class="lab" id="hZone">Twilight zone</span><span class="lab" id="hMult">×1.0 points</span></div></div></div>')
i=s.index('  <div id="bar">');j=s.index('  <div id="stick"',i);FANG='<b><svg viewBox="0 0 18 30"><path d="M2 2h14c.6 9-1.4 18.500-6.600 26C4.500 21 1.400 11 2 2z"/></svg></b>'
s=s[:i]+f'''  <div class="vit">
    <div class="hp" id="hp" role="img" aria-label="Health 3 of 3">{FANG*3}</div>
    <div class="meter"><div class="mh"><span class="lab">Light</span><b class="num" id="enN">100</b></div><div class="ebar" id="enBar"><i id="en"></i></div></div>
  </div>
  <div id="acts" role="group" aria-label="Actions"></div>
'''+s[j:]
i=s.index('  <div id="tR"');j=s.index('\n',i);s=s[:i]+s[j+1:]
rep('<div class="ghost" id="ghost" aria-hidden="true"></div>','');
rep('<ul class="kc" aria-label="Controls"></ul>\n    <p class="glab" id="goalsTN">','<ul class="how" id="how" aria-label="Controls"></ul>\n    <p class="glab" id="goalsTN">')
css(".ghost{",".kc{","");rep(".ghost{top:max(6vh,16px);bottom:auto}","")
# JS
block("function renderGhost(){","\n/* first dive","""const ICON={
 swim:'<path d="M3 12c3-5 8-6.500 12-4 1.800 1.100 3.500 2.800 5.500 4-2 1.200-3.700 2.900-5.500 4-4 2.500-9 1-12-4z"/><path d="M3 12 1.500 8.500M3 12l-1.500 3.500"/><circle cx="15.500" cy="11" r=".6" fill="currentColor"/>',
 flare:'<circle cx="12" cy="12" r="3.600" fill="currentColor"/><path d="M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M18.700 5.300l-2.100 2.100M7.400 16.600l-2.100 2.100"/>',
 dark:'<path d="M2.500 10c2.600 3.600 5.800 5.400 9.500 5.400s6.900-1.800 9.500-5.400M12 15.400V19M6.700 13.900l-1.900 3M17.300 13.900l1.900 3"/>',
 dash:'<path d="M12.500 5l7 7-7 7M5.500 5l7 7-7 7"/>'};
const svgI=id=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[id]}</svg>`;
let btnDash=false;
""")
rep("  $('acts').innerHTML=","  $('how').innerHTML=['swim','flare','dark','dash'].map(id=>`<li>${svgI(id)}${CTRL.find(c=>c[0]===id)[1]}<span class=\"k\">${inMode==='touch'?'':kb(KEYS[id][inMode][0])}</span></li>`).join('');\n  if(!$('acts').firstChild)buildActs();for(const id of ['flare','dark','dash'])$('cap-'+id).innerHTML=inMode==='touch'?'':kb(KEYS[id][inMode][0]);}\nfunction buildActs(){$('acts').innerHTML=")
block("['flare','dark','dash'].filter(id=>KEYS[id][inMode]).map(","\nconst ICON","""['dark','flare','dash'].map(id=>`<button type="button" tabindex="-1" class="act${id==='flare'?' big':''}" id="act-${id}"><span class="disc">${svgI(id)}</span><span class="cap"><span id="cap-${id}"></span><span class="nm">${CTRL.find(c=>c[0]===id)[1]}</span></span></button>`).join('');
  const dn=(id,f)=>$('act-'+id).addEventListener('pointerdown',e=>{e.stopPropagation();e.preventDefault();if(e.pointerType==='touch')setMode('touch');f(e)});
  dn('flare',()=>doFlare());dn('dark',()=>{touchDark=!touchDark});dn('dash',e=>{btnDash=e.pointerId});
  for(const ev of ['pointerup','pointercancel'])addEventListener(ev,e=>{if(btnDash===e.pointerId)btnDash=false});
  $('acts').addEventListener('contextmenu',e=>e.preventDefault());
  $('act-flare').addEventListener('click',e=>{if(e.detail===0)doFlare()});$('act-dark').addEventListener('click',e=>{if(e.detail===0)touchDark=!touchDark})}""")
rep("dash:{mouse:['Shift'],pad","dash:{mouse:['Shift'],touch:['Hold Dash'],pad")
rep("touch:['Big button']","touch:['Flare']");rep("touch:['Small button']","touch:['Go dark']")
rep("(keys.Shift||pad.dash)","(keys.Shift||pad.dash||btnDash!==false)")
block("  const af=$('act-flare');if(af)","  const on=G.combo>1","""  const af=$('act-flare');af.style.setProperty('--p',p.toFixed(3));af.classList.toggle('ready',ready&&G.state==='play');
  const dk=F.dark>.5,ad=$('act-dark');if(ad.classList.contains('on')!==dk){ad.classList.toggle('on',dk);ad.setAttribute('aria-pressed',String(dk))}
  const da=$('act-dash');da.classList.toggle('on',(keys.Shift||pad.dash||btnDash!==false)&&G.energy>5);da.classList.toggle('no',G.energy<=5);
  document.body.classList.toggle('playing',G.state==='play'&&inMode==='mouse');
""")
block("$('tFlare').addEventListener","addEventListener('blur'","")
rep("addEventListener('blur',()=>pause(true));","addEventListener('blur',()=>{btnDash=false;for(const k in keys)keys[k]=false;pause(true)});")
rep("$('enBar').parentElement.classList","$('enN').textContent=Math.ceil(clamp(G.energy,0,100));$('enBar').parentElement.classList")
rep("$('hZone').textContent=ZONES[z][1];","$('hZone').textContent=ZONES[z][1];{const nz=ZONES[z+1],el=$('trNext');if(nz){const nt=clamp((nz[0]-400)/6100,0,1);el.style.top=nt*100+'%';el.style.opacity=nt-clamp((d-400)/6100,0,1)<.055?0:1;el.innerHTML=nz[1]+'<br>'+fmt(nz[0])+' m'}else el.textContent=''}")
rep("renderKeys();renderGhost();","renderKeys();")
rep("return save.best?`Best dive: ${fmt(save.best)}`:''","return save.best?`Best ${fmt(save.best)}${save.deep>400?` · deepest ${fmt(save.deep)} m`:''}`:''")
# soft fill so the belly keeps its shape in the dark
rep("const alarmLight=","const fillLight=new THREE.PointLight(0x7fb8b0,0,14,2);scene.add(fillLight);\nconst alarmLight=")
rep("  lightU.uLure.value.copy(","  fillLight.position.set(F.pos.x+(F.yaw<-1.5?-1:1)*1.5,F.pos.y-1.2,F.pos.z+5);fillLight.intensity=3+9*F.bright+fl*20;\n  lightU.uLure.value.copy(")
rep("ox=wide?-h*camera.aspect*.44:0","ox=wide?-h*camera.aspect*.5:0");rep("d=wide?7.6:10.5","d=wide?8.1:10.5")
rep(".mega{font:400 clamp(76px,11.5vw,176px)",".mega{font:400 clamp(76px,min(10vw,22vh),168px)")
rep("background:linear-gradient(90deg,rgba(1,6,10,.86),rgba(1,6,10,.42) 55%,rgba(1,6,10,0));overflow:auto}","background:linear-gradient(90deg,rgba(1,6,10,.88),rgba(1,6,10,.6) 38%,rgba(1,6,10,0) 60%);overflow:auto}")
# Tube triangles were wound inside out: every tube (squid arms, rod, ribs) was lit from the wrong side
rep("idx.push(a,c,b,b,c,d)}g.setIndex(idx)","idx.push(a,b,c,b,d,c)}g.setIndex(idx)")
rep("document.body.classList.toggle('playing',","document.body.classList.toggle('fight',SQ.on&&SQ.phase!=='omen');document.body.classList.toggle('playing',")
rep("#trNext{position:absolute;","#track{transition:opacity .5s}body.fight #track{opacity:0}\n#trNext{position:absolute;")
# squid eye: iris and pupil live on the ball surface (the old iris disc sat inside an opaque sphere)
rep("SQ.ball.add(new THREE.Mesh(new THREE.SphereGeometry(.95,40,28),new THREE.MeshPhysicalMaterial({color:0x07090b,roughness:.15,clearcoat:1})));","""const eyeM=new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.18,clearcoat:1,clearcoatRoughness:.04});SQ.uPup={value:1};
  eyeM.onBeforeCompile=sh=>{sh.uniforms.uPup=SQ.uPup;sh.vertexShader='varying vec3 vE;\\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvE=position;');
    sh.fragmentShader='uniform float uPup;varying vec3 vE;\\n'+NOISE3+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
    float er=length(vE.xy)/.95,ea=atan(vE.y,vE.x),pr=.4*uPup;if(vE.z<0.)er=2.-er;
    float fb=n3(vec3(cos(ea)*14.,sin(ea)*14.,er*3.))*.65+n3(vec3(cos(ea)*42.,sin(ea)*42.,er*5.))*.5;
    vec3 ic=mix(vec3(.62,.44,.16),vec3(.3,.13,.05),smoothstep(pr,.82,er))*(.45+fb);ic=mix(ic,vec3(.75,.68,.5),smoothstep(.07,.0,er-pr)*.7);
    diffuseColor.rgb=mix(vec3(.002),ic,smoothstep(pr-.012,pr+.012,er));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.05,.012,.012),smoothstep(.76,.86,er));`)
    .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\ntotalEmissiveRadiance+=diffuseColor.rgb*.16;')};
  SQ.ball.add(new THREE.Mesh(new THREE.SphereGeometry(.95,56,40),eyeM));
  {const cg=new THREE.SphereGeometry(1,40,28),P=cg.attributes.position;for(let i=0;i<P.count;i++){const a=Math.atan2(P.getZ(i),P.getY(i)),k=1+.07*Math.cos(a*8);P.setXYZ(i,P.getX(i)*1.05,P.getY(i)*1.3*k,P.getZ(i)*1.3*k)}cg.computeVertexNormals();const cm=new THREE.Mesh(cg,mat);cm.position.x=-1.0;body.add(cm)} // crown of muscle the arms grow from""")
rep("ir.position.z=.55;SQ.ball.add(ir);","ir.position.z=.55;")
rep("SQ.pup.position.z=.56;SQ.ball.add(SQ.pup);","SQ.pup.position.z=.56;")
rep("SQ.pup.scale.set(SQ.pupil*1.12,SQ.pupil,1);","SQ.uPup.value=SQ.pupil;")
rep("gp(eyeW.x,eyeW.y,eyeW.z+.9,1.3*SQ.pupil+.3,.55*shine,.5*shine,.28*shine);","if(SQ.phase==='omen')gp(eyeW.x,eyeW.y,eyeW.z+.9,1.3*SQ.pupil+.3,.55*shine,.5*shine,.28*shine);")
rep("_c.set(-3,9,10)","_c.set(-3,7,14)")
rep("af.classList.toggle('ready',ready&&G.state==='play');","af.classList.toggle('ready',(ready||SQ.held)&&G.state==='play');if(af.classList.contains('mash')!==SQ.held){af.classList.toggle('mash',SQ.held);af.querySelector('.nm').textContent=SQ.held?'Break free':'Flare'}")
rep(".act.no .disc{",".act.mash .disc{--rc:var(--warn);animation:throb .28s ease-in-out infinite alternate}.act.mash svg{color:#fff}\n.act.no .disc{")
rep("body.rm #strug strong,","body.rm .act.mash .disc,body.rm #strug strong,")
rep("d=wide?8.1:10.5","d=wide?8.1:13");rep("oy=wide?.2:-h*.42","oy=wide?.2:-h*.4");rep(":0,oy=wide",":-.75,oy=wide")
rep(".panel{position:relative;width:min(560px,100%)}",".panel{position:relative;width:min(640px,100%)}")
rep("minmax(120px,1fr));gap:var(--s4) var(--s5);margin","minmax(104px,auto));gap:var(--s4) var(--s5);margin")
rep(".stats .num{font-size:var(--t4);",".stats .num{white-space:nowrap;font-size:24px;")
rep("letter-spacing:.01em;margin:0 0 var(--s4)}","letter-spacing:.01em;margin:0 0 var(--s4);text-wrap:balance}")
rep("lastScore=0;stickEnd();","lastScore=0;touchDark=false;btnDash=false;stickEnd();")
exec(rd('tools/world.py'))
