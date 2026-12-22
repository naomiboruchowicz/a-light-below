# ---- prey + viperfish
block("/* ---------------- prey (instanced) ---------------- */","for(const k in PREY){const p=PREY[k];p.mesh=",rd('tools/prey.js'))
block("/* ---------------- viperfish ---------------- */","const sqU=",rd('tools/creatures.js')+'\n')
rep("dummy.scale.setScalar(p.sz*(p.kind=='krill'?.7:1.15))","dummy.scale.setScalar(p.sz*(p.kind=='krill'?.85:1.2))")
block("    const P=v.geo.attributes.position,B=v.base","    v.root.updateMatrixWorld(true);","    v.jaw=damp(v.jaw,v.state==='hunt'?(dist<5?1:.45):v.state==='stun'?.8:.1,v.state==='hunt'?6:2.5,dt);v.u.uP.value=v.phase;v.u.uA.value=.09+s2*.03;v.u.uJ.value=lerp(.5,-.22,v.jaw);\n")
rep("v.vel.x<-.2?-Math.PI:v.vel.x>.2?0:v.yaw<-Math.PI/2?-Math.PI:0,4,dt)","(v.vel.x<-.2||(v.vel.x<=.2&&v.yaw<-Math.PI/2))?-Math.PI+.35:-.35,4,dt)")
rep("tmp2.set(1.6-n*.22,-.22,.12);v.model.localToWorld(tmp2)","{const lx=1.25-n*.215,w=clamp((1.5-lx)/3.8,0,1.2);tmp2.set(lx,-.2*(1-.7*Math.max(0,-lx)/2.2)+.02,.075+Math.sin(v.phase-lx*1.55)*v.u.uA.value*w*w*(3-2*Math.min(w,1))*1.5)}v.model.localToWorld(tmp2)")
rep("gp(tmp2.x,tmp2.y,tmp2.z,.1,.15*b,.35*b,1.3*b)","gp(tmp2.x,tmp2.y,tmp2.z,.075,.15*b,.4*b,1.3*b)")
rep("tmp2.set(.15,1.15,0);v.model","tmp2.set(.15,1.15,0);v.model",1)
rep("gp(tmp2.x,tmp2.y,tmp2.z,.35,.4,.7,1.5)","gp(tmp2.x,tmp2.y,tmp2.z,.2,.35,.65,1.4)")
rep("gp(tmp2.x,tmp2.y,tmp2.z,.22+lit*.3,(.6+lit*1.6)*stare,(.65+lit*1.6)*stare,(.5+lit*1.3)*stare)","gp(tmp2.x,tmp2.y,tmp2.z,.15+lit*.06,(.22+lit*.2)*stare,(.3+lit*.24)*stare,(.24+lit*.18)*stare)")
# ---- light: round, soft bloom; dimmer lure core, wide scatter glow instead
rep("composer.addPass(bloom);\n","composer.addPass(bloom);\nbloom.materialHighPassFilter.fragmentShader=bloom.materialHighPassFilter.fragmentShader.replace('vec4 texel = texture2D( tDiffuse, vUv );','vec4 texel = min(texture2D( tDiffuse, vUv ),vec4(5.));');bloom.materialHighPassFilter.needsUpdate=true;\n[6,10,14,18,22].forEach((k,i)=>{const o=bloom.separableBlurMaterials[i],m=bloom.getSeperableBlurMaterial(k);m.uniforms.invSize.value=o.uniforms.invSize.value;bloom.separableBlurMaterials[i]=m});\n")
rep("new THREE.Vector2(256,256),.75,.5,.3)","new THREE.Vector2(256,256),.5,.5,.45)")
block("const glowTex=","\n/* ---------------- renderer","const glowTex=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d'),im=x.createImageData(256,256);for(let j=0;j<256;j++)for(let i=0;i<256;i++){const r=Math.min(1,Math.hypot(i-127.5,j-127.5)/127.5),o=(j*256+i)*4,v=(Math.exp(-r*r*60)*.6+Math.exp(-r*7)*.55+.1*Math.exp(-r*r*5))*Math.pow(1-r,1.5);im.data[o]=im.data[o+1]=im.data[o+2]=255;im.data[o+3]=clamp(v*255+Math.random()-.5,0,255)}x.putImageData(im,0,0);return new THREE.CanvasTexture(c)})();\n")
rep("lureLight.intensity=32*F.bright*F.size+fl*420;","lureLight.intensity=26*F.bright*F.size+fl*300;")
rep("A.escaCore.material.emissiveIntensity=1+4*F.bright+fl*10;","A.escaCore.material.emissiveIntensity=.5+3*F.bright+fl*6;")
rep("A.halo.material.opacity=Math.min(.8,.08+F.bright*.4+fl*.6);A.halo.scale.setScalar(.9+.6*F.bright+fl*4);","A.halo.material.opacity=Math.min(.9,.05+F.bright*.5+fl*.4);A.halo.scale.setScalar(2+4.5*F.bright+fl*9);")
# ---- plankton: finer, uneven
rep("gp(q.x,q.y,q.z,.09+p.g*.2,.12*b,.45*b,1.1*b)","const pz=.45+.9*Math.abs(Math.sin(p.ph*13.7));gp(q.x,q.y,q.z,(.05+p.g*.13)*pz,.14*b,.55*b,1.05*b)")
# ---- jellies: glassy, edges brighter than the middle
rep("const combMat=new THREE.ShaderMaterial(","""for(const [m,lo,hi] of [[combBodyMat,.03,.42],[atollaMat,.5,1]])m.onBeforeCompile=sh=>{sh.uniforms.uLo={value:lo};sh.uniforms.uHi={value:hi};sh.fragmentShader='uniform float uLo,uHi;\\n'+sh.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
  {float fr=pow(1.-saturate(abs(dot(normal,normalize(vViewPosition)))),2.2);diffuseColor.a=mix(uLo,uHi,fr);reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(1.2));}`)};
const combMat=new THREE.ShaderMaterial(""")
rep("opacity:.14,roughness:.05,clearcoat:1,depthWrite:false,side:THREE.DoubleSide,emissive:0x0a1620","opacity:1,roughness:.3,depthWrite:false,side:THREE.DoubleSide,emissive:0x0a1620")
# ---- title: the fish is the hero shot
rep("if(G.state==='title'){tx=Math.sin(t*.25)*7;ty=-6+Math.sin(t*.4)*2.5}","if(G.state==='title'){tx=F.pos.x-.8;ty=-6+Math.sin(t*.35)*.8}")
rep("camera.lookAt(cam.x+sx*.5,cam.y+sy*.5,cz);","camera.lookAt(cam.x+sx*.5,cam.y+sy*.5,cz);\n    heroK=damp(heroK,G.state==='title'?1:0,1.6,rdt);if(heroK>.002){const wide=camera.aspect>1.05,d=wide?7.6:10.5,h=d*Math.tan(camera.fov*Math.PI/360),ox=wide?-h*camera.aspect*.44:0,oy=wide?.2:-h*.42,k=heroK*heroK*(3-2*heroK);\n      camera.position.lerp(tmp.set(F.pos.x+ox+Math.sin(t*.2)*.15,F.pos.y+oy+.25,d),k);camera.lookAt(lerp(cam.x,F.pos.x+ox,k),lerp(cam.y,F.pos.y+oy,k),0)}")
rep("let last=performance.now(),time=0;","let last=performance.now(),time=0,heroK=1;")
rep("camDist=clamp(16*Math.max(1,1.2/camera.aspect),16,23)","camDist=clamp(14.5*Math.max(1,1.2/camera.aspect),14.5,22)")
exec(rd('tools/ui.py')) if os.path.exists(os.path.join(R,'tools/ui.py')) else None
