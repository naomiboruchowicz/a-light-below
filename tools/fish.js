/* ---------------- the anglerfish: Melanocetus johnsonii (female) ----------------
   Skin is one surface sculpted from a distance field and meshed at load (surface nets), so jaw, cheek and belly are
   continuous. Jaw, body wave and fins all deform in the vertex shader. Model faces +x; about 3.3 units snout to tail base. */
const HX=.2,HY=-.46,JAU=.88,JAL=.34;                                    // jaw hinge; upper and lower jaw line angles, as sculpted
const JU=[Math.cos(JAU),Math.sin(JAU)],JL=[Math.cos(JAL),Math.sin(JAL)];
const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25},smax=(a,b,k)=>-smin(-a,-b,k);
const ell=(px,py,pz,rx,ry,rz)=>{const a=px/rx,b=py/ry,c=pz/rz,k0=Math.sqrt(a*a+b*b+c*c),d=a/rx,e=b/ry,f=c/rz,k1=Math.sqrt(d*d+e*e+f*f);return k1<1e-6?-Math.min(rx,ry,rz):k0*(k0-1)/k1};
const seg=(x,y,z,a,b,ra,rb)=>{const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],px=x-a[0],py=y-a[1],pz=z-a[2];const h=clamp((px*dx+py*dy+pz*dz)/(dx*dx+dy*dy+dz*dz),0,1);const qx=px-dx*h,qy=py-dy*h,qz=pz-dz*h;return Math.sqrt(qx*qx+qy*qy+qz*qz)-lerp(ra,rb,h)};
const lipPt=(J,L,W,s,off=0)=>{const c=Math.cos(s),f=L*Math.pow(Math.max(0,c),.72);return [HX+J[0]*f-J[1]*off,HY+J[1]*f+J[0]*off,W*Math.sin(s)]};
const LU=1.08,WU=.56,LL=1.5,WL=.57;
const lipU=[],lipL=[];for(let i=0;i<=8;i++){const s=i/8*Math.PI/2;lipU.push(lipPt(JU,LU,WU,s,.05));lipL.push(lipPt(JL,LL,WL,s,-.06))}
function cavity(x,y,z){const m=(JAU+JAL)/2,c=Math.cos(m),s=Math.sin(m),dx=x-HX,dy=y-HY,u=dx*c+dy*s,v=-dx*s+dy*c;return smin(ell(u-.62,v,z,.72,.36,.44),ell(u+.05,v-.02,z,.34,.24,.3),.15)}
let eyeP=null;
function fishSDF(x,y,z){z=Math.abs(z);
  let d=ell(x+.0,y-.42,z,.93,.8,.66);                                 // cranium and hump
  d=smin(d,ell(x+.22,y+.42,z,.86,.8,.68),.35);                          // belly
  d=smin(d,seg(x,y,z/.82,[-.5,.1,0],[-1.78,.1,0],.55,.17),.45);         // trunk to peduncle
  d=smin(d,ell(x-.62,y-.42,z,.4,.4,.46),.22);                           // snout
  {const dx=x-HX,dy=y-HY,u=dx*JL[0]+dy*JL[1],v=-dx*JL[1]+dy*JL[0];d=smin(d,ell(u-.62,v+.27,z,.92,.33,.54),.22)} // chin scoop
  {const dx=x-HX,dy=y-HY,dl=-dx*JL[1]+dy*JL[0],du=-dx*JU[1]+dy*JU[0];const gap=Math.max(-dl,du);d=smax(d,-gap,.05)} // the gape
  let lu=9,ll=9;for(let i=0;i<8;i++){const t=i/8;lu=Math.min(lu,seg(x,y,z,lipU[i],lipU[i+1],lerp(.075,.05,t),lerp(.075,.05,t)));ll=Math.min(ll,seg(x,y,z,lipL[i],lipL[i+1],lerp(.075,.055,t),lerp(.075,.055,t)))}
  d=smin(d,lu,.14);d=smin(d,ll,.2);
  d=smax(d,-cavity(x,y,z),.06);
  if(d<.16&&d>-.16){
    // loose skin: folds sweeping from the jaw joint round the cheek, a gill slit, lumps
    const dx=x-HX,dy=y-HY,r=Math.sqrt(dx*dx+dy*dy),a=Math.atan2(dy,dx);
    const mk=sstep(.22,.4,r)*sstep(1.15,.6,r)*(a<.2||a>2.2?1:0)*sstep(.15,.35,z);
    d+=Math.sin(r*21+Math.sin(a*3)*1.3)*.026*mk;
    d+=(fbm(x*2.4+5,y*2.4+z*1.9+5,3)-.45)*.07+(fbm(x*7+2,y*7+z*6,2)-.4)*.018;
    d+=.05*Math.exp(-(Math.pow((x+.44-(y+.3)*(y+.3)*.5)/.035,2)+Math.pow((y+.32)/.2,2)))*(z>.2?1:0);
    if(eyeP){const ex=x-eyeP[0],ey=y-eyeP[1],ez=z-eyeP[2],e=Math.sqrt(ex*ex+ey*ey+ez*ez);d=smin(d,Math.sqrt(ex*ex+(ey-.05)*(ey-.05)+(ez+.02)*(ez+.02))-.085,.1);d=smax(d,-(e-.064),.03)}
    d=smin(d,Math.sqrt((x-.83)**2+(y-.62)**2+(z-.2)**2)-.035,.06);      // nostril papilla
  }
  return d}
const march=(x,y,z,dx,dy,dz)=>{for(let i=0;i<70;i++){const d=fishSDF(x,y,z);if(d<.002)break;x+=dx*d*.8;y+=dy*d*.8;z+=dz*d*.8}return new V3(x,y,z)};
{const e=march(.63,.7,1.2,0,0,-1);eyeP=[e.x,e.y,e.z-.015]}
function surfaceNets(f,lo,hi,h){
  const nx=Math.ceil((hi[0]-lo[0])/h)+1,ny=Math.ceil((hi[1]-lo[1])/h)+1,nz=Math.ceil((hi[2]-lo[2])/h)+1,V=new Float32Array(nx*ny*nz),id=(i,j,k)=>i+nx*(j+ny*k);
  for(let k=0;k<nz;k++){const mk=nz-1-k;for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)V[id(i,j,k)]=k>mk?V[id(i,j,mk)]:f(lo[0]+i*h,lo[1]+j*h,lo[2]+k*h)}
  const cell=new Int32Array(nx*ny*nz).fill(-1),pos=[],idx=[];const E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];const v=new Float32Array(8);
  for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){let m=0;for(let c=0;c<8;c++){v[c]=V[id(i+(c&1),j+(c>>1&1),k+(c>>2))];if(v[c]<0)m|=1<<c}if(m===0||m===255)continue;
    let x=0,y=0,z=0,n=0;for(const [a,b] of E){if((v[a]<0)===(v[b]<0))continue;const t=v[a]/(v[a]-v[b]);x+=lerp(a&1,b&1,t);y+=lerp(a>>1&1,b>>1&1,t);z+=lerp(a>>2,b>>2,t);n++}
    cell[id(i,j,k)]=pos.length/3;pos.push(lo[0]+(i+x/n)*h,lo[1]+(j+y/n)*h,lo[2]+(k+z/n)*h)}
  const quad=(a,b,c,d,fl)=>{if(a<0||b<0||c<0||d<0)return;fl?idx.push(a,c,b,a,d,c):idx.push(a,b,c,a,c,d)};
  for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const s=V[id(i,j,k)]<0;
    if(s!==V[id(i+1,j,k)]<0)quad(cell[id(i,j-1,k-1)],cell[id(i,j,k-1)],cell[id(i,j,k)],cell[id(i,j-1,k)],!s);
    if(s!==V[id(i,j+1,k)]<0)quad(cell[id(i-1,j,k-1)],cell[id(i-1,j,k)],cell[id(i,j,k)],cell[id(i,j,k-1)],!s);
    if(s!==V[id(i,j,k+1)]<0)quad(cell[id(i-1,j-1,k)],cell[id(i,j-1,k)],cell[id(i,j,k)],cell[id(i-1,j,k)],!s)}
  return {pos,idx}}

/* shared rig: jaw hinge, travelling body wave, fin ripple */
const rigU={uJaw:{value:0},uPh:{value:0},uAmp:{value:.05},uRim:{value:1}};
const RIG_V=`attribute float aJ,aFlex;uniform float uJaw,uPh,uAmp;varying vec3 vR;
vec2 rotJ(vec2 p,float a){float c=cos(a),s=sin(a);return vec2(c*p.x-s*p.y,s*p.x+c*p.y);}
float wvK(float x){float w=clamp((.35-x)/2.15,0.,1.5);return w*w*1.7;}
float wv(float x){return sin(uPh-x*1.7)*uAmp*wvK(x);}
`;
function rig(sh){Object.assign(sh.uniforms,rigU);sh.vertexShader=RIG_V+sh.vertexShader
  .replace('#include <beginnormal_vertex>',`#include <beginnormal_vertex>
  objectNormal.xy=rotJ(objectNormal.xy,uJaw*aJ);
  {float sl=(wv(position.x+.05)-wv(position.x-.05))*10.;objectNormal=normalize(vec3(objectNormal.x-objectNormal.z*sl,objectNormal.y,objectNormal.z));}`)
  .replace('#include <begin_vertex>',`#include <begin_vertex>
  vR=position;transformed.xy=rotJ(transformed.xy-vec2(${HX},${HY}),uJaw*aJ)+vec2(${HX},${HY});
  transformed.z+=wv(transformed.x)+sin(uPh*1.3-position.x*3.2+position.y*4.)*aFlex*aFlex*(.035+uAmp*.55);`)}
const NOISE3=`float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
/* fins: separate bony rays with dark webbing scalloped between them */
function finGeo(o){const M0=o.mc||[.05,.036,.03],R0=o.rc||[.42,.32,.21],n=o.n,S=9,A=5,ray=[];for(let i=0;i<n;i++){const u=i/(n-1);ray.push({b:o.base(u),d:o.dir(u).normalize(),l:o.len(u)*rnd(.92,1.06),j:rnd(-.03,.03)})}
  const at=(r,s,out)=>out.copy(r.b).addScaledVector(r.d,r.l*s).addScaledVector(o.bend,r.l*s*s).add(tmpF.set(0,0,r.j*s*s));const tmpF=new V3(),p=new V3(),q=new V3();
  const mp=[],mc=[],mf=[],mi=[];const cols=(n-1)*A+1;
  for(let c=0;c<cols;c++){const a=c/A,i=Math.min(n-2,Math.floor(a)),f=a-i,cut=1-o.notch*Math.pow(Math.sin(Math.PI*f),.7)-.04;
    for(let k=0;k<S;k++){const s=k/(S-1)*cut;at(ray[i],s,p);at(ray[i+1],s,q);p.lerp(q,f);p.z+=Math.sin(Math.PI*f)*.012*(i%2?1:-1);mp.push(p.x,p.y,p.z);const e=k/(S-1),w=rnd(.85,1.15);mc.push(M0[0]*w,M0[1]*w,M0[2]*w,lerp(.97,.62,e*e));mf.push(s);if(c<cols-1&&k<S-1){const m=c*S+k;mi.push(m,m+1,m+S,m+1,m+S+1,m+S)}}}
  const mem=new THREE.BufferGeometry();mem.setAttribute('position',new THREE.Float32BufferAttribute(mp,3));mem.setAttribute('color',new THREE.Float32BufferAttribute(mc,4));mem.setAttribute('aFlex',new THREE.Float32BufferAttribute(mf,1));mem.setAttribute('aJ',new THREE.Float32BufferAttribute(new Float32Array(mf.length),1));mem.setIndex(mi);mem.computeVertexNormals();
  const rp=[],rn=[],rc=[],rf=[],ri=[],T=new V3(),N=new V3(),B=new V3(),R=5;
  for(const r of ray){const o0=rp.length/3;for(let k=0;k<S;k++){const s=k/(S-1);at(r,s,p);T.copy(r.d).addScaledVector(o.bend,2*s).normalize();N.set(0,0,1);B.crossVectors(T,N).normalize();N.crossVectors(B,T);const rad=lerp(o.r||.024,.006,Math.pow(s,.8))*(1+.12*Math.cos(k*3));
      for(let j=0;j<R;j++){const an=j/R*TAU,c=Math.cos(an),z=Math.sin(an);rp.push(p.x+(B.x*c+N.x*z)*rad,p.y+(B.y*c+N.y*z)*rad,p.z+(B.z*c+N.z*z)*rad);rn.push(B.x*c+N.x*z,B.y*c+N.y*z,B.z*c+N.z*z);const t=sstep(.05,.6,s);rc.push(lerp(M0[0],R0[0],t),lerp(M0[1],R0[1],t),lerp(M0[2],R0[2],t));rf.push(s);if(k<S-1){const a=o0+k*R+j,b=o0+k*R+(j+1)%R;ri.push(a,a+R,b,b,a+R,b+R)}}}}
  const rays=new THREE.BufferGeometry();rays.setAttribute('position',new THREE.Float32BufferAttribute(rp,3));rays.setAttribute('normal',new THREE.Float32BufferAttribute(rn,3));rays.setAttribute('color',new THREE.Float32BufferAttribute(rc,3));rays.setAttribute('aFlex',new THREE.Float32BufferAttribute(rf,1));rays.setAttribute('aJ',new THREE.Float32BufferAttribute(new Float32Array(rf.length),1));rays.setIndex(ri);
  return {mem,rays}}
function toothSet(){const tp=[],tn=[],tc=[],tj=[],ti=[],T=new V3(),N=new V3(),B=new V3(),p=new V3();
  return {add(b,d,back,len,rad,jw,curl=.34){const o0=tp.length/3,K=7,R=6;for(let k=0;k<=K;k++){const s=k/K;p.copy(b).addScaledVector(d,len*s).addScaledVector(back,len*curl*s*s);T.copy(d).addScaledVector(back,curl*2*s).normalize();N.crossVectors(T,back);if(N.lengthSq()<1e-5)N.set(0,0,1);N.normalize();B.crossVectors(T,N);const rr=rad*Math.pow(1-s,.75)+.0008;
      for(let j=0;j<R;j++){const an=j/R*TAU,c=Math.cos(an),z=Math.sin(an),nx=N.x*c+B.x*z,ny=N.y*c+B.y*z,nz=N.z*c+B.z*z;tp.push(p.x+nx*rr,p.y+ny*rr,p.z+nz*rr);tn.push(nx,ny,nz);const w=sstep(-.05,.35,s);tc.push(lerp(.09,.33,w),lerp(.045,.29,w),lerp(.035,.2,w));tj.push(jw);if(k<K){const a=o0+k*R+j,q=o0+k*R+(j+1)%R;ti.push(a,q,a+R,q,q+R,a+R)}}}},
    geo(){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(tp,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(tn,3));g.setAttribute('color',new THREE.Float32BufferAttribute(tc,3));g.setAttribute('aJ',new THREE.Float32BufferAttribute(tj,1));g.setAttribute('aFlex',new THREE.Float32BufferAttribute(new Float32Array(tj.length),1));g.setIndex(ti);return g}}}
const A={};
{
  const root=new THREE.Group(),model=new THREE.Group();root.add(model);scene.add(root);A.root=root;A.model=model;
  /* skin */
  const {pos,idx}=surfaceNets(fishSDF,[-2.1,-1.45,-.96],[1.96,1.3,.96],innerWidth<800?.046:.036);
  const n=pos.length/3,nor=new Float32Array(n*3),aJ=new Float32Array(n),aIn=new Float32Array(n),e=.012;
  for(let i=0;i<n;i++){let x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2];for(let it=0;it<2;it++){const d=fishSDF(x,y,z);const gx=(fishSDF(x+e,y,z)-fishSDF(x-e,y,z)),gy=(fishSDF(x,y+e,z)-fishSDF(x,y-e,z)),gz=(fishSDF(x,y,z+e)-fishSDF(x,y,z-e)),m=Math.hypot(gx,gy,gz)||1;
      nor[i*3]=gx/m;nor[i*3+1]=gy/m;nor[i*3+2]=gz/m;if(!it){const s=clamp(d,-.018,.018);x-=gx/m*s;y-=gy/m*s;z-=gz/m*s}}
    pos[i*3]=x;pos[i*3+1]=y;pos[i*3+2]=z;
    const dx=x-HX,dy=y-HY,a=Math.atan2(dy,dx),r=Math.hypot(dx,dy),mid=(JAU+JAL)/2;
    aJ[i]=(1-sstep(mid-.16,mid+.16,a))*sstep(-2.5,-1.15,a)*sstep(.02,.36,r);
    aIn[i]=sstep(.05,-.015,cavity(x,y,z))}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('aJ',new THREE.BufferAttribute(aJ,1));g.setAttribute('aIn',new THREE.BufferAttribute(aIn,1));g.setAttribute('aFlex',new THREE.BufferAttribute(new Float32Array(n),1));g.setIndex(idx);
  A.skin=new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.5,specularIntensity:.55,clearcoat:.22,clearcoatRoughness:.28});
  A.body=new THREE.Mesh(g,A.skin);A.body.frustumCulled=false;model.add(A.body);
  /* teeth: curved, hinged inward, very uneven, in two loose rows */
  const TB=toothSet(),tooth=TB.add;
  const row=(J,L,W,off,sg,cnt,lo,hi,jw,inset)=>{for(let i=0;i<cnt;i++){const s=lerp(-1.32,1.32,(i+.5)/cnt)+rnd(-.03,.03),q=lipPt(J,L-inset,W-inset*.7,Math.abs(s),off);const b=new V3(q[0],q[1],s<0?-q[2]:q[2]);const up=new V3(-J[1]*sg,J[0]*sg,0),inw=new V3(-J[0]*Math.cos(s),-J[1]*Math.cos(s),-Math.sin(s));
      const front=Math.pow(Math.cos(s),.5),big=i%3===1?1:rnd(.3,.62),len=lerp(lo,hi,big)*lerp(.55,1,front);tooth(b,up.addScaledVector(inw,rnd(-.12,.16)).add(new V3(0,0,rnd(-.08,.08))).normalize(),inw,len,.013+len*.05,jw)}};
  row(JL,LL,WL,-.02,1,25,.12,.54,1,.02);row(JL,LL,WL,-.01,1,18,.06,.2,1,.09);
  row(JU,LU,WU,.02,-1,25,.1,.42,0,.02);row(JU,LU,WU,.01,-1,16,.05,.17,0,.08);
  const tg=TB.geo();
  const toothMat=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.22,clearcoat:.8,clearcoatRoughness:.15,side:THREE.DoubleSide,emissive:0x0c0b08});toothMat.onBeforeCompile=rig;
  const teeth=new THREE.Mesh(tg,toothMat);teeth.frustumCulled=false;model.add(teeth);
  /* fins */
  const memMat=new THREE.MeshPhysicalMaterial({vertexColors:true,transparent:true,side:THREE.DoubleSide,roughness:.5,clearcoat:.4,depthWrite:false});memMat.onBeforeCompile=rig;
  const rayMatF=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.5,clearcoat:.3});rayMatF.onBeforeCompile=rig;
  const addFin=(o,par=model)=>{const f=finGeo(o);const m=new THREE.Mesh(f.mem,memMat),r=new THREE.Mesh(f.rays,rayMatF);m.frustumCulled=r.frustumCulled=false;m.renderOrder=1;par.add(r,m)};
  const top=x=>march(x,1.6,0,0,-1,0).y,bot=x=>march(x,-1.6,0,0,1,0).y;
  addFin({n:8,r:.03,notch:.3,bend:new V3(-.05,0,0),base:u=>new V3(-1.8-.05*Math.sin(u*Math.PI),lerp(.25,-.05,u),0),dir:u=>{const a=lerp(2.5,3.78,u);return new V3(Math.cos(a),Math.sin(a),0)},len:u=>.86+.16*Math.sin(u*Math.PI)});
  addFin({n:14,r:.022,notch:.34,bend:new V3(-.22,-.05,0),base:u=>{const x=lerp(-.62,-1.6,u);return new V3(x,top(x)-.04,0)},dir:u=>new V3(lerp(-.25,-.95,u),lerp(1,.62,u),0),len:u=>.34+.22*Math.sin(Math.pow(u,.8)*Math.PI*.9)});
  addFin({n:4,r:.022,notch:.32,bend:new V3(-.2,.05,0),base:u=>{const x=lerp(-1.28,-1.6,u);return new V3(x,bot(x)+.04,0)},dir:u=>new V3(lerp(-.5,-1,u),lerp(-1,-.55,u),0),len:()=>.42});
  A.pecs=[];for(const s of [1,-1]){const c=march(-.56,-.12,1.4,0,0,-1),piv=new THREE.Group();piv.position.set(c.x,c.y,(c.z-.03)*s);model.add(piv);
    addFin({n:15,r:.013,notch:.2,bend:new V3(-.1,-.04,0),base:u=>new V3(-.02,lerp(.11,-.11,u),0),dir:u=>{const a=lerp(2.45,3.95,u);return new V3(Math.cos(a),Math.sin(a),0)},len:u=>.3+.14*Math.sin(u*Math.PI)},piv);A.pecs.push([piv,s])}
  /* eyes: tiny, sunken, mostly lens */
  const eyeMat=new THREE.MeshPhysicalMaterial({color:0x04070a,roughness:.04,clearcoat:1,emissive:0x02080a});const irisM=new THREE.MeshPhysicalMaterial({color:0x4b5a55,roughness:.25,metalness:.6,clearcoat:1});
  A.eyes=[];for(const s of [1,-1]){const G0=new THREE.Group();G0.position.set(eyeP[0],eyeP[1],(eyeP[2]+.002)*s);G0.lookAt(eyeP[0]+.35,eyeP[1]+.12,(eyeP[2]+1)*s);const b=new THREE.Mesh(new THREE.SphereGeometry(.056,24,16),irisM),l=new THREE.Mesh(new THREE.SphereGeometry(.043,24,16),eyeMat);l.position.z=.022;G0.add(b,l);model.add(G0);A.eyes.push(l)}
  /* illicium (the rod) and esca (the light organ). Rod is about 55% of body length: the species runs 32 to 61% */
  A.illBase=new V3(.6,top(.6)-.05,0);const iy=A.illBase.y;
  A.rest=[A.illBase.clone(),new V3(.74,iy+.4,0),new V3(.98,iy+.78,0),new V3(1.3,iy+1.04,0),new V3(1.66,iy+1.12,0),new V3(1.98,iy+1.0,0)];
  A.chain=A.rest.map(()=>({p:new V3(),init:false}));
  A.rodMat=new THREE.MeshPhysicalMaterial({color:0x2a1f19,roughness:.42,clearcoat:.5});
  A.rod=new Tube(28,8,u=>.05,A.rodMat);scene.add(A.rod.mesh);
  A.curve=new THREE.CatmullRomCurve3(A.chain.map(c=>c.p));A.rodPts=Array.from({length:28},()=>new V3());
  A.esca=new THREE.Group();scene.add(A.esca);
  const pr=[];for(let i=0;i<=20;i++){const t=i/20;pr.push(new THREE.Vector2(Math.max(.001,.022*(1-t)+.135*Math.pow(Math.sin(Math.PI*Math.pow(t,1.35)),.8)),t*.34-.17))}
  A.escaCore=new THREE.Mesh(new THREE.SphereGeometry(.07,24,16),new THREE.MeshStandardMaterial({color:0x223330,emissive:0x9fffe0,emissiveIntensity:6}));A.escaCore.position.y=.03;A.escaCore.scale.y=1.2;A.esca.add(A.escaCore);
  A.bulb=new THREE.Mesh(new THREE.LatheGeometry(pr,28),new THREE.MeshPhysicalMaterial({color:0x2c6a5c,transparent:true,opacity:.42,roughness:.12,clearcoat:1,emissive:0x2f9f80,emissiveIntensity:.8,depthWrite:false,side:THREE.DoubleSide}));A.esca.add(A.bulb);
  const cr=new THREE.SphereGeometry(1,12,8),crM=new THREE.MeshPhysicalMaterial({color:0x2a1f19,roughness:.4,clearcoat:.6});
  for(const [x,y,sx,sy,rz] of [[.1,.1,.035,.1,-.35],[-.1,.09,.05,.12,.4],[0,-.15,.055,.05,0],[0,.18,.03,.05,0]]){const m=new THREE.Mesh(cr,crM);m.scale.set(sx,sy,.03);m.position.set(x,y,0);m.rotation.z=rz;A.esca.add(m)}
  A.halo=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:0x8fffd6,blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));A.halo.scale.set(2.4,2.4,1);A.esca.add(A.halo);
}
A.skinCompile=sh=>{rig(sh);
  sh.vertexShader='attribute float aIn;varying float vIn;varying vec3 vCW;\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvIn=aIn;vCW=(modelMatrix*vec4(transformed,1.)).xyz;');
  sh.fragmentShader='uniform mat3 normalMatrix;uniform float uRim;varying vec3 vR;varying float vIn;\n'+NOISE3+`
  float skH(vec3 p){float a=n3(p*vec3(6.,11.,11.)),b=n3(p*vec3(15.,27.,27.)+a*2.),c=n3(p*64.);float cr=1.-abs(2.*n3(p*vec3(8.,15.,15.)+4.)-1.);return a*.5+b*.3+c*.09-pow(cr,14.)*.05+pow(n3(p*36.+9.),8.)*.5;}
  `+sh.fragmentShader
  .replace('#include <map_fragment>',`#include <map_fragment>
  float sk=skH(vR),m1=n3(vR*2.3+3.),m2=n3(vR*5.1+11.);
  vec3 sc=mix(vec3(.026,.018,.014),vec3(.105,.068,.047),smoothstep(.25,.95,sk*.75+m2*.45));
  sc=mix(sc,vec3(.032,.031,.036),smoothstep(.45,.75,m1)*.7);                       // cooler black patches
  sc*=mix(1.,.62,smoothstep(.1,-.9,vR.y));sc+=vec3(.12,.09,.065)*pow(n3(vR*36.+9.),9.)*2.; // spinules
  vec3 fl=mix(vec3(.15,.03,.028),vec3(.012,.002,.003),smoothstep(1.05,.25,vR.x))*(.7+.5*m2);  // gum to throat
  diffuseColor.rgb=mix(sc,fl,vIn);`)
  .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
  roughnessFactor=mix(.42+.3*(1.-sk),.22,vIn);`)
  .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
  {float ee=.006;vec3 gr=vec3(skH(vR+vec3(ee,0,0)),skH(vR+vec3(0,ee,0)),skH(vR+vec3(0,0,ee)))-sk;vec3 gv=normalMatrix*(gr/ee);gv-=normal*dot(gv,normal);normal=normalize(normal-gv*.021*mix(1.,.45,vIn));}`)
  .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
  {float fr=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);totalEmissiveRadiance+=vec3(.05,.13,.15)*fr*uRim*(1.-vIn)*(.4+.6*smoothstep(-.6,.8,normal.y));}`)};
