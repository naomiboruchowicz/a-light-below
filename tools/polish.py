# ---- fixes from playtests
# the tips card used to cover the rescue instructions
rep("const ob=objective(d);","const ob=objective(d);if(ob.hot&&G.coach>=0)coachDone();")
# running low is said out loud, once it matters
rep("else{tx=ob.tx;a=ob.a;hot=!!ob.hot}","else if(!ob.hot&&ST.ph==='chase'&&G.energy<30){tx='Low light. Eat the glowing prey';hot=true}else{tx=ob.tx;a=ob.a;hot=!!ob.hot}")
rep("'Twelve more catches and you heal again.'","''")
# the eye is always findable, even behind the bones or off the screen; solid when a flare will land
rep('  <div id="pops" aria-hidden="true"></div>','  <div id="eyeM" class="hide" aria-hidden="true"><i></i><b></b></div>\n  <div id="pops" aria-hidden="true"></div>')
rep("/* ---------- first-dive coach ---------- */","""#eyeM{position:absolute;left:0;top:0;width:0;height:0}#eyeM i{position:absolute;width:72px;height:72px;margin:-36px;border-radius:50%;border:3px dashed #ffcf8a;opacity:.75;transition:opacity .15s}
#eyeM.near i{border-style:solid;opacity:1;box-shadow:0 0 24px rgba(255,207,138,.7),inset 0 0 18px rgba(255,207,138,.4)}
#eyeM b{display:none;position:absolute;width:0;height:0;margin:-11px -4px;border:11px solid transparent;border-left:18px solid #ffcf8a;border-right:0;filter:drop-shadow(0 0 6px rgba(0,8,12,.9))}#eyeM.off b{display:block}#eyeM.off i{display:none}

/* ---------- first-dive coach ---------- */""")
rep("function uiTick(){","""function eyeMark(){const on=SQ.on&&SQ.phase==='engage'&&!SQ.held&&G.state==='play'&&!F.dead;show('eyeM',on);if(!on)return;
  pv.copy(eyeW).project(camera);const x=(pv.x+1)/2*W,y=(1-pv.y)/2*H,m=44,cx=clamp(x,m,W-m),cy=clamp(y,H*.16,H*.76),off=cx!==x||cy!==y,e=$('eyeM');
  e.classList.toggle('off',off);e.classList.toggle('near',Math.hypot(eyeW.x-bodyW.x,eyeW.y-bodyW.y)<8.5&&SQ.flinch<.25);e.style.transform=`translate(${cx.toFixed(0)}px,${cy.toFixed(0)}px)`+(off?` rotate(${Math.atan2(y-cy,x-cx).toFixed(2)}rad)`:'')}
function uiTick(){eyeMark();""")
# bones glow less during the fight, so the squid reads in front of them
rep("uniform vec3 uW,uWO;uniform float uT;","uniform vec3 uW,uWO;uniform float uT,uDim;");rep("uT:{value:0}};\nfunction floorH","uT:{value:0},uDim:{value:1}};\nfunction floorH")
rep("wk.y*${k}*.9;`;","wk.y*${k}*.9;gEm*=uDim;`;")
rep("wakeU.uT.value=t;","wakeU.uT.value=t;wakeU.uDim.value=damp(wakeU.uDim.value,ST.ph==='fight'&&!G.won?.38:1,1.5,dt);")
# instructions you cannot miss: only the "do this now" lines get big
rep("#obj.hot{color:var(--lure)}","#obj.hot{color:var(--lure);font:700 clamp(30px,3.6vw,46px)/1.05 var(--f-mega);white-space:normal;text-align:center;width:max-content;max-width:min(90vw,720px)}body[data-input=touch] #obj.hot{left:50%;transform:translateX(-50%)}#bossH{font-size:var(--t3)!important;font-weight:700}")
rep("G.energy=Math.min(100,G.energy+45);","G.energy=Math.min(100,G.energy+45);say(NAMES[f.i]+' is free!',3);")
rep("pop('-12 light',bodyW,true)","pop('Stung  -12 light',bodyW,true)");rep("pop('Parried',bodyW)","pop('Blocked',bodyW)")
# readable in daylight: outlines on you and on anything that can hurt you, and water that is dark blue instead of black
rep("rigU.uRim.value=RIM0*(1-.65*FACE.k);","rigU.uRim.value=RIM0*(1-.65*FACE.k)*(1+2.2*sstep(700,2200,depthOf(F.pos.y))*(1-FACE.k));")
rep("{uRim:{value:3.2}}","{uRim:{value:8}}");rep("emissive:0x2a0308,roughness:.25","emissive:0x7a0c1c,roughness:.25");rep("color:0xd06070,transparent:true,opacity:.45","color:0xff7a8c,transparent:true,opacity:.7")
rep("cBot.setRGB(lerp(.001,.0003,k),lerp(.006,.0012,k),lerp(.01,.0022,k));","cBot.setRGB(lerp(.001,.0003,k),lerp(.006,.0012,k),lerp(.01,.0022,k));{const l=1+2.6*k*(1-FACE.k);cTop.multiplyScalar(l);cBot.multiplyScalar(l)}")
rep("hemi.intensity=.03+.25*sun;","hemi.intensity=.03+.25*sun+.14*k*(1-FACE.k);")
# a held thumb stick wins over a stray mouse move
rep("if(e.pointerType==='mouse'&&inMode!=='mouse'&&","if(e.pointerType==='mouse'&&stick.id===null&&inMode!=='mouse'&&")
# the nest: viper eyes catch the light and the captive lights more of the water, most of all on tall screens
rep("color:0x7f9aa0,roughness:.12,metalness:.8,clearcoat:1})","color:0x7f9aa0,emissive:0xd8f4e0,emissiveIntensity:1.5,roughness:.12,metalness:.8,clearcoat:1})")
rep("capt?34+10*Math.sin(t*2.1)","capt?(34+10*Math.sin(t*2.1))*(camera.aspect<1?3.2:1.7)")
# big lines clear the thumb controls on phones and the buttons on small desktop windows
rep("#say.on{opacity:1;transform:translate(-50%,0)}","#say.on{opacity:1;transform:translate(-50%,0)}body[data-input=touch]:has(#hud:not(.hide)) #say{bottom:auto;top:27vh}@media (orientation:portrait){body[data-input=touch]:has(#hud:not(.hide)) #say{left:calc(50% - 56px);width:calc(100vw - 140px);font-size:32px}}body[data-input=mouse]:has(#hud:not(.hide)) #say{bottom:max(19vh,150px)}")

exec(rd('tools/hunt.py'))
exec(rd('tools/name.py'))
