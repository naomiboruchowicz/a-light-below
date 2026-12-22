/* ---------------- giant squid (boss encounter) ---------------- */
const sqU={uTime:{value:0},uChrom:{value:0},uPale:{value:0}};
const SQ={on:false,phase:'',t:0,side:1,face:1,faceV:1,p:new V3(),knock:new V3(),vis:0,dread:0,threat:0,hits:0,held:false,eaten:false,str:0,grabG:0,holdA:new V3(),next:0,alt:0,flinch:0,pale:0,chrom:0,jp:0,spread:.4,lid:0,pupil:1,ax:0,slow:1,g:new THREE.Group(),arms:[],tens:[],ink:[]};
{
  const g=SQ.g;g.visible=false;scene.add(g);
  const body=new THREE.Group();body.rotation.x=.42;g.add(body);SQ.body=body;
  const sqTex=canvasTex(512,256,(u,v)=>{const n=fbm(u*10,v*5,4),s=fbm(u*48,v*24,2),dot=hash(u*230|0,v*115|0);let k=.55+.6*n;let r=150*k,gg=40*k,b=38*k;if(dot>.82){r*=.42;gg*=.45;b*=.5}if(s>.62){r*=.72;gg*=.7}if(s<.3){r+=34;gg+=20;b+=18}return [r,gg,b]});
  const mat=SQ.skinMat=new THREE.MeshPhysicalMaterial({map:sqTex,bumpMap:bumpTex,bumpScale:1.4,roughness:.38,clearcoat:.9,clearcoatRoughness:.22,sheen:.7,sheenRoughness:.4,sheenColor:new THREE.Color(0xff9a80),emissive:new THREE.Color(0x0a0203),side:THREE.DoubleSide});
  mat.onBeforeCompile=sh=>{Object.assign(sh.uniforms,sqU);sh.fragmentShader='uniform float uTime,uChrom,uPale;\n'+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  float sqW=.5+.5*sin(vMapUv.y*44.-uTime*7.+sin(vMapUv.x*12.57)*1.6);
  diffuseColor.rgb*=mix(vec3(1.),mix(vec3(.3,.07,.07),vec3(2.,.75,.6),sqW),uChrom);
  diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.78,.72),uPale);`)};
  // mantle: lathe, axis along +x
  const prof=[];for(let i=0;i<=32;i++){const t=i/32;const r=t<.1?lerp(1.6,2.05,sstep(0,.1,t)):2.05*Math.pow(Math.max(0,1-(t-.1)/.9),.85);prof.push(new THREE.Vector2(Math.max(.02,r),1.05+t*9.4))}
  const mg=new THREE.LatheGeometry(prof,44);mg.rotateZ(-Math.PI/2);
  {const P=mg.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=1+(fbm(x*.6+3,y*.9+z*.9+3,3)-.5)*.1;P.setXYZ(i,x,y*n,z*n*.92)}mg.computeVertexNormals()}
  SQ.mantle=new THREE.Mesh(mg,mat);body.add(SQ.mantle);
  // rhombic fins at the tip
  const fs=new THREE.Shape();fs.moveTo(0,0);fs.quadraticCurveTo(1.2,2.3,2.9,2.7);fs.quadraticCurveTo(3.8,1.5,4.3,0);fs.quadraticCurveTo(3.8,-1.5,2.9,-2.7);fs.quadraticCurveTo(1.2,-2.3,0,0);
  const fg=new THREE.ShapeGeometry(fs,16);fg.rotateX(Math.PI/2);
  SQ.fin=new THREE.Mesh(fg,mat);SQ.fin.position.x=7;body.add(SQ.fin);
  // head
  const hg=new THREE.SphereGeometry(1,48,32);{const P=hg.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=1+(fbm(x*2+7,y*2+z*2,3)-.5)*.08;P.setXYZ(i,x*1.75*n,y*1.55*n,z*1.6*n)}hg.computeVertexNormals()}
  body.add(new THREE.Mesh(hg,mat));
  // the eye: socket (fixed lids) + ball (turns to track you)
  SQ.sock=new THREE.Group();SQ.sock.position.set(.15,.25,1.2);body.add(SQ.sock);
  SQ.ball=new THREE.Group();SQ.sock.add(SQ.ball);
  SQ.ball.add(new THREE.Mesh(new THREE.SphereGeometry(.95,40,28),new THREE.MeshPhysicalMaterial({color:0x07090b,roughness:.15,clearcoat:1})));
  const ir=new THREE.Mesh(new THREE.CircleGeometry(.8,56),new THREE.MeshPhysicalMaterial({map:irisTex,roughness:.3,clearcoat:1,emissive:0x0c0904}));ir.position.z=.55;SQ.ball.add(ir);
  SQ.pup=new THREE.Mesh(new THREE.CircleGeometry(.44,48),new THREE.MeshBasicMaterial({color:0x000000}));SQ.pup.position.z=.56;SQ.ball.add(SQ.pup);
  const co=new THREE.Mesh(new THREE.SphereGeometry(.99,40,20,0,TAU,0,Math.PI*.36),new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:0,clearcoat:1,transparent:true,opacity:.14,depthWrite:false}));co.rotation.x=Math.PI/2;SQ.ball.add(co);
  SQ.lidT=new THREE.Mesh(new THREE.SphereGeometry(1.07,40,20,0,TAU,0,Math.PI/2),mat);SQ.lidB=new THREE.Mesh(new THREE.SphereGeometry(1.07,40,20,0,TAU,Math.PI/2,Math.PI/2),mat);SQ.sock.add(SQ.lidT,SQ.lidB);
  const rim=new THREE.Mesh(new THREE.TorusGeometry(1.02,.16,10,44),mat);rim.position.z=.2;SQ.sock.add(rim);
  // siphon + beak
  const sip=new THREE.Mesh(new THREE.CylinderGeometry(.22,.42,1.5,16,1,true),mat);sip.rotation.z=Math.PI/2;sip.position.set(.4,-1.25,0);body.add(sip);
  const bkMat=new THREE.MeshPhysicalMaterial({color:0x1a0c06,roughness:.2,clearcoat:1,emissive:0x050201});
  SQ.beak=new THREE.Group();SQ.beak.position.set(-1.95,0,0);body.add(SQ.beak);
  for(const sg of [1,-1]){const c=new THREE.Mesh(new THREE.ConeGeometry(.3,.85,14),bkMat);c.rotation.z=Math.PI/2+sg*.35;c.position.set(-.1,sg*.16,0);SQ.beak.add(c)}
  const bm=new THREE.Mesh(new THREE.SphereGeometry(.55,24,16),new THREE.MeshStandardMaterial({color:0x5a1014,roughness:.4}));bm.position.x=.35;SQ.beak.add(bm);
  // eight arms, two feeding tentacles with clubs
  const armRf=u=>.44*Math.pow(1-u,1.15)+.035;
  for(let i=0;i<8;i++){const t=new Tube(28,9,armRf,mat);body.add(t.mesh);SQ.arms.push({t,a:i/8*TAU+.2,len:rnd(7,8.6),ph:rnd(0,TAU),sp:rnd(.8,1.2),pts:Array.from({length:28},()=>new V3())})}
  const tenRf=u=>{const club=sstep(.8,.87,u)*sstep(1,.95,u);return .19-.07*u+club*.2};
  for(const a of [-Math.PI/2-.45,-Math.PI/2+.45]){const t=new Tube(48,9,tenRf,mat);body.add(t.mesh);
    const ring=new THREE.Mesh(new THREE.RingGeometry(.82,1,56),new THREE.MeshBasicMaterial({color:0xff5a5f,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}));ring.visible=false;ring.renderOrder=6;scene.add(ring);
    SQ.tens.push({t,a,ph:rnd(0,TAU),pts:Array.from({length:48},()=>new V3()),st:'rest',tt:0,s:0,dur:1,tgt:new V3(),miss:new V3(),lock:false,ring})}
  SQ.suck=new THREE.InstancedMesh(new THREE.TorusGeometry(1,.34,6,14),new THREE.MeshPhysicalMaterial({color:0xead2c2,roughness:.35,clearcoat:.8,emissive:0x140806}),8*11+2*20);SQ.suck.frustumCulled=false;SQ.suck.instanceMatrix.setUsage(THREE.DynamicDrawUsage);body.add(SQ.suck);
  for(let i=0;i<44;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:0x1a5cff,blending:THREE.AdditiveBlending,transparent:true,depthWrite:false,opacity:0}));sp.visible=false;scene.add(sp);SQ.ink.push({sp,v:new V3(),life:0,s:1})}
  SQ.rim=new THREE.DirectionalLight(0x7fb4e0,0);scene.add(SQ.rim);SQ.rim.target=SQ.g;
}
