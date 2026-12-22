"""v4.html (game-feel build) + fish.js + creatures.js + controls -> index.html. Every replacement must match exactly once."""
import re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');rd=lambda p:open(os.path.join(R,p)).read()
s=rd('v4.html')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def block(a,z,b):
    global s
    assert s.count(a)==1,a; i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
# ---- fish
block('/* ---------------- the anglerfish ---------------- */','/* ---------------- shallow light',rd('tools/fish.js')+'\n')
rep("A.skin.onBeforeCompile=sh=>{sh.uniforms.uT","A.skin.onBeforeCompile=sh=>{A.skinCompile(sh);sh.uniforms.uT")
rep("  sh.vertexShader='varying vec3 vCW;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\nvCW=(modelMatrix*vec4(transformed,1.)).xyz;');\n","")
rep("const wantYaw=F.vel.x<-.3?-Math.PI:F.vel.x>.3?0:F.yaw<-Math.PI/2?-Math.PI:0;","const wantYaw=(F.vel.x<-.3||(F.vel.x<=.3&&F.yaw<-Math.PI/2))?-Math.PI+YAW:-YAW;")
rep("function updateFish(dt,t){","const YAW=.42; // always a little three-quarter to camera, so depth, teeth and eyes read\nfunction updateFish(dt,t){")
block("  const P=A.bodyGeo.attributes.position,B=A.base","  A.root.updateMatrixWorld(true);","""  rigU.uPh.value=F.phase;rigU.uAmp.value=.045+spd*.013;rigU.uJaw.value=lerp(.44,-.26,F.jaw);
  for(const [f,sg] of A.pecs){f.rotation.y=sg*(.75+Math.sin(F.phase*.8+sg)*.35);f.rotation.x=Math.sin(F.phase*.8)*.25}
""")
rep("A.rod.rf=u=>(.06-.036*u)*s","A.rod.rf=u=>(.05-.03*Math.pow(u,.6))*s")
rep("A.esca.scale.setScalar(s);","A.esca.scale.setScalar(s);A.esca.rotation.set(0,F.yaw,-.5+Math.sin(t*1.7)*.08);")
block("  for(const f of A.filaments){for(let k","  mouthW.set","")
rep("mouthW.set(1.55,-.35,0)","mouthW.set(1.2,.12,0)")
rep("  for(const f of A.filaments)f.t.mesh.material.emissiveIntensity=.3+1.6*F.bright;\n","")
rep(":near?1:.14+Math.sin(t*1.1)*.06",":near?1:.3+Math.sin(t*1.1)*.07")
# ---- test hook
rep("window.__T={G,F,SQ,","window.__T={G,F,SQ,A,scene,camera,save,cam,vipers,prey,jellies,makeViper,makeJelly,spawnPrey,spawnViper,rigU,lureLight,renderer,bloom,")
rep("  composer.render();\n","  if(window.__T&&__T.look)__T.look(camera);\n  composer.render();\n")
exec(rd('tools/real_more.py')) if os.path.exists(os.path.join(R,'tools/real_more.py')) else None
open(os.path.join(R,'index.html'),'w').write(s)
m=re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1)
open('/tmp/angler_chk.mjs','w').write(re.sub(r"^import .*$","",m,flags=re.M))
