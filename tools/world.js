/* ---------------- seafloor + whale fall ----------------
   The finish line. A baleen whale skeleton you can swim through, with three places to flare (skull, ribs, tail). */
const FLOOR_D=6500, FLOOR_Y=-(FLOOR_D-400)/8;let WX=60;
const NODES=[new V3(-12.5,3.6,0),new V3(-1.5,3.4,0),new V3(11,2.8,0)],NODE_N=['skull','ribs','tail'];
const wakeU={uW:{value:new V3()},uWO:{value:new V3(WX,FLOOR_Y,0)},uT:{value:0}};
function floorH(x,z){const h=fbm(x*.05+40,z*.05+40,4)*3.2+fbm(x*.35,z*.35,2)*.5-1.8,m=1-sstep(19,34,Math.abs(x-WX));return h*(1-m*.82)}
const WAKE=`uniform vec3 uW,uWO;uniform float uT;varying vec3 vWP;
vec3 wakeAt(vec3 p){vec3 d=vec3(distance(p,vec3(${NODES.map(n=>n.toArray().map(v=>v.toFixed(2)).join(',')).join(')),distance(p,vec3(')})));vec3 lit=smoothstep(uW,uW-2.,d)*step(.05,uW),q=(d-uW)/.8,fr=exp(-q*q)*step(.05,uW)*(1.-smoothstep(10.,15.,uW));return vec3(max(lit.x,max(lit.y,lit.z)),max(fr.x,max(fr.y,fr.z)),min(d.x,min(d.y,d.z)));}
`;
const wpVert=sh=>{Object.assign(sh.uniforms,wakeU);sh.vertexShader='varying vec3 vWP;\n'+sh.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
  {vec4 w=vec4(transformed,1.);
  #ifdef USE_INSTANCING
  w=instanceMatrix*w;
  #endif
  vWP=(modelMatrix*w).xyz;}`)};
/* one bump+colour recipe, different height fields */
function groundShader(mat,height,color,bump){mat.onBeforeCompile=sh=>{wpVert(sh);sh.fragmentShader=WAKE+NOISE3+`float gH(vec3 p){${height}}\n`+sh.fragmentShader
  .replace('#include <map_fragment>',`#include <map_fragment>
  vec3 gp=vWP-uWO;float gh=gH(gp);vec3 gwn=inverseTransformDirection(normalize(vNormal),viewMatrix)*(gl_FrontFacing?1.:-1.);vec3 wk=wakeAt(gp);${color}`)
  .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
  {float e=.02;vec3 g=(vec3(gH(gp+vec3(e,0,0)),gH(gp+vec3(0,e,0)),gH(gp+vec3(0,0,e)))-gh)/e;vec3 gv=(viewMatrix*vec4(g,0.)).xyz;gv-=normal*dot(gv,normal);normal=normalize(normal-gv*${bump});}`)
  .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=gEm;')};mat.customProgramCacheKey=()=>height+color;return mat}
const WAKE_EM=(k)=>`float vn=1.-abs(2.*n3(gp*1.9+2.)-1.);vn=pow(vn,7.)+pow(n3(gp*7.),6.)*1.6;vec3 gEm=(vec3(.05,.62,.46)*vn+vec3(.03,.16,.24)*n3(gp*.9))*wk.x*(.75+.25*sin(uT*1.4+gp.x*.7))*${k}+vec3(.35,1.,.8)*wk.y*${k}*.9;`;
const sandM=groundShader(new THREE.MeshStandardMaterial({color:0xffffff,roughness:.96}),
  `float a=n3(p*.55),r=sin(p.x*3.4+a*9.+p.z*1.1);return a*.5+r*.05*n3(p*.3+7.)+n3(p*3.2)*.13+n3(p*11.)*.035-.3*smoothstep(.84,.97,n3(p*3.1+20.));`,
  `float hole=smoothstep(.85,.96,n3(gp*3.1+20.)),mt=smoothstep(.5,.72,n3(gp*vec3(.6,.6,.9)+4.))*smoothstep(20.,5.,abs(gp.x))*smoothstep(8.,2.,abs(gp.z));
  vec3 sc=mix(vec3(.2,.165,.125),vec3(.36,.31,.24),gh);sc=mix(sc,vec3(.13,.115,.1),smoothstep(.6,.8,n3(gp*.35+9.))*.6);sc=mix(sc,vec3(.62,.6,.48),mt*.7*(.5+n3(gp*6.)));sc*=1.-.6*hole;diffuseColor.rgb=sc;${WAKE_EM('.3')}
  gEm+=sc*vec3(.02,.05,.06)*smoothstep(34.,8.,abs(gp.x));`,'.55');
const boneM=groundShader(new THREE.MeshStandardMaterial({color:0xffffff,roughness:.78,side:THREE.DoubleSide}),
  `return n3(p*1.6)*.35+n3(p*vec3(5.,8.,8.))*.22+n3(p*22.)*.06-.3*pow(n3(p*9.+3.),5.);`,
  `vec3 sc=mix(vec3(.17,.125,.075),vec3(.5,.43,.31),smoothstep(.15,.5,gh));sc=mix(sc,vec3(.16,.13,.085),smoothstep(.6,.85,n3(gp*.8+5.))*.75);
  float mt=smoothstep(.52,.7,n3(gp*1.1+13.))*smoothstep(3.6,.4,gp.y);sc=mix(sc,vec3(.6,.57,.42)*(.6+.6*n3(gp*14.)),mt*.8);                 // bacterial mat
  sc=mix(sc,vec3(.27,.23,.17),smoothstep(.45,.95,gwn.y+gh*.3)*.7);sc*=.55+.45*smoothstep(-.6,.5,gwn.y);${WAKE_EM('1.')}
  float rf=pow(1.-saturate(abs(dot(normalize(vNormal),normalize(vViewPosition)))),2.);gEm+=sc*vec3(.03,.085,.1)*(.5+.5*gwn.y)+vec3(.02,.06,.07)*rf;`,'.22');
const floor={g:new THREE.PlaneGeometry(140,60,180,70),cell:20,cx:1e9};
floor.g.rotateX(-Math.PI/2);floor.base=Float32Array.from(floor.g.attributes.position.array);
floor.mesh=new THREE.Mesh(floor.g,sandM);floor.mesh.position.y=FLOOR_Y;scene.add(floor.mesh);
/* scatter: stones, sea pens and glass sponges, placed by a hash of the world cell so they stay put */
const life={};
const inst=(g,m,n,par=scene)=>{const im=new THREE.InstancedMesh(g,m,n);im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);im.frustumCulled=false;par.add(im);return im};
const sway=(k,extra='')=>sh=>{wpVert(sh);sh.vertexShader='uniform float uT;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
  #ifdef USE_INSTANCING
  float sd=instanceMatrix[3].x*1.3+instanceMatrix[3].z;${extra}
  transformed.x+=sin(uT*.8+sd)*position.y*position.y*${k};transformed.z+=cos(uT*.6+sd*1.7)*position.y*position.y*${k}*.6;
  #endif`)};
{ const st=new THREE.IcosahedronGeometry(1,2),P=st.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i),n=.75+.5*fbm(x*1.6+9,y*1.6+z*1.3+9,3);P.setXYZ(i,x*n,y*n*.62,z*n)}st.computeVertexNormals();
  life.stone=inst(st,new THREE.MeshStandardMaterial({color:0x2b2724,roughness:.8}),420);
  const pen=[];{const T=toothSet();T.add(new V3(0,-.1,0),new V3(0,1,0),new V3(1,0,0),2.3,.035,0,.05);const g=T.geo();for(const a of ['aJ','aFlex'])g.deleteAttribute(a);pen.push(tinted(g,.5,.3,.2));for(let i=0;i<22;i++){const y=.75+i*.066,l=.42*Math.sin((i+2)/25*Math.PI);for(const s of [1,-1])pen.push(flap([[0,y,0],[s*l*.55,y+.13,.05*s],[s*l,y+.3,0],[s*l*.5,y+.2,-.04*s]],[.75,.34,.22]))}}
  const penM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,side:THREE.DoubleSide,emissive:0x0b0302});penM.onBeforeCompile=sway('.05');penM.customProgramCacheKey=()=>'pen';life.pen=inst(mergeGeometries(pen),penM,46);
  const pr=[];for(let i=0;i<=16;i++){const t=i/16;pr.push(new THREE.Vector2(.05+.02*(t<.35)+.36*Math.pow(Math.max(0,(t-.3)/.7),.7)*(1-.18*Math.pow(t,6)),t*1.5-.08))}
  const spg=new THREE.LatheGeometry(pr,18),spM=new THREE.MeshPhysicalMaterial({color:0xcfd8cf,roughness:.5,transparent:true,opacity:.62,side:THREE.DoubleSide,emissive:0x040807});life.sponge=inst(spg,spM,24)}
function scatter(c){const E=new THREE.Euler(),Q=new THREE.Quaternion(),M=new THREE.Matrix4(),p=new V3(),s=new V3();
  const run=(im,cell,z0,z1,smin,smax,sd,near)=>{let n=0;for(let i=Math.floor((c-68)/cell);i<(c+68)/cell&&n<im.instanceMatrix.count;i++){const a=hash(i*1.13+sd,sd),b=hash(i*2.7+sd,sd+5.1),k=hash(i*3.9,sd+8.3);const x=(i+a)*cell,z=lerp(z0,z1,b);if(!near&&Math.abs(x-WX)<19&&Math.abs(z)<4.6)continue;const sc=lerp(smin,smax,k*k);p.set(x,FLOOR_Y+floorH(x,z)-(im===life.stone?sc*.15:0),z);Q.setFromEuler(E.set(im===life.stone?a*.5:0,b*6.28,im===life.stone?k*.4:(a-.5)*.2));M.compose(p,Q,s.setScalar(sc));im.setMatrixAt(n++,M)}im.count=n;im.instanceMatrix.needsUpdate=true};
  run(life.stone,.34,-22,5,.07,.6,3.1,true);run(life.pen,3.1,-13,-2.5,.7,1.35,7.7);run(life.sponge,6.1,-12,-3,.7,1.6,11.3)}
function updateFloor(cx,force){const c=Math.round(cx/floor.cell)*floor.cell;if(c===floor.cx&&!force)return;floor.cx=c;floor.mesh.position.x=c;const P=floor.g.attributes.position;for(let i=0;i<P.count;i++){const x=floor.base[i*3]+c,z=floor.base[i*3+2];P.setY(i,floorH(x,z))}P.needsUpdate=true;floor.g.computeVertexNormals();scatter(c)}

const whale=new THREE.Group();scene.add(whale);
function sculpt(f,lo,hi,h){const {pos,idx}=surfaceNets(f,lo,hi,h),n=pos.length/3,nor=new Float32Array(n*3),e=h*.4;for(let i=0;i<n;i++){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2],a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),c=f(x,y,z+e)-f(x,y,z-e),m=Math.hypot(a,b,c)||1;nor[i*3]=a/m;nor[i*3+1]=b/m;nor[i*3+2]=c/m}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setIndex(idx);return g}
const spineY=x=>{const K=[[-9,3.5],[-6,5.1],[-2.5,6.1],[2,5.7],[6,4.3],[10,2.5],[14,1.05],[18,.35]];let i=1;while(i<K.length-1&&x>K[i][0])i++;const a=K[i-1],b=K[i],m0=i>1?(b[1]-K[i-2][1])/(b[0]-K[i-2][0]):.5,m1=i<K.length-1?(K[i+1][1]-a[1])/(K[i+1][0]-a[0]):-.1,d=b[0]-a[0],t=clamp((x-a[0])/d,0,1),t2=t*t,t3=t2*t;return (2*t3-3*t2+1)*a[1]+(t3-2*t2+t)*d*m0+(3*t2-2*t3)*b[1]+(t3-t2)*d*m1};
{
  /* vertebra: waisted drum, neural arch and tall swept spine, wing-like side processes */
  const vert=(x,y,z)=>{z=Math.abs(z);const r=Math.hypot(y,z);let d=smax(r-(.5-.09*Math.cos(clamp(x/.36,-1,1)*Math.PI*.5)),Math.abs(x)-.36,.08);
    d=smin(d,seg(x,y,z,[.02,.38,.24],[.1,.85,.1],.12,.1),.1);
    {const px=x-.1-(y-.8)*.32,q=smax(smax(Math.abs(px)-(.24-.1*(y-.8)+.08*sstep(1.5,2,y)),y-2.05+px*px*2.4,.22),Math.max(Math.abs(z)-.075,.7-y),.09);d=smin(d,q,.1)}
    {const px=x-.02-z*.12,q=Math.max(Math.abs(px)-(.17+.07*z),Math.abs(y+.02+z*.12)-.075,.3-z,z-1.5);d=smin(d,q,.1)}
    return d+(fbm(x*3+4,y*3+z*2+4,2)-.4)*.05};
  const vg=sculpt(vert,[-.55,-.7,-1.68],[.95,2.25,1.68],.085);
  const vs=[];for(let x=-8.4,i=0;x<17.6;i++){const s=lerp(1,.3,sstep(3,18,x))*(x<-6.5?.8:1);vs.push([x,s]);x+=.86*s+.1}
  const vi=inst(vg,boneM,vs.length+3,whale),D=new THREE.Object3D();vs.forEach(([x,s],i)=>{const sl=Math.atan((spineY(x+.2)-spineY(x-.2))/.4);D.position.set(x,spineY(x),rnd(-.05,.05));D.rotation.set(rnd(-.06,.06)+(x>9?.25:0),rnd(-.04,.04),sl);D.scale.set(s,s*(x>7?.8:1),s*(x>7?.7:1));D.updateMatrix();vi.setMatrixAt(i,D.matrix)});
  [[3.6,.25,4.1,1.3,.4],[7.4,.2,3.3,-1.45,2],[-6.8,.3,5,1.5,1]].forEach((q,i)=>{D.position.set(q[0],q[1],q[2]);D.rotation.set(q[3],q[4],.2);D.scale.setScalar(.8);D.updateMatrix();vi.setMatrixAt(vs.length+i,D.matrix)});
  /* skull: broad braincase, long arched rostrum split by a groove, blowhole, flaring eye sockets */
  const skull=(x,y,z)=>{z=Math.abs(z);const t=clamp((-x-1.2)/9,0,1),hw=lerp(1.75,.2,Math.pow(t,.85)),th=lerp(.5,.16,t),yc=.75+.75*Math.sin(t*2.1)-2.35*t*t;
    let d=(Math.sqrt((z/hw)**2+((y-yc)/th)**2)-1)*th*.75;d=Math.max(d,x+.9,-10.3-x);
    d=smin(d,ell(x+.75,y-.45,z,1.15,.95,1.75),.4);d=smin(d,seg(x,y,z,[-1.6,.35,1.3],[-2.5,.1,2.55],.42,.3),.3);d=smin(d,seg(x,y,z,[-.5,.1,1.4],[-.9,-.75,2.15],.45,.35),.3);
    d=smax(d,-(Math.hypot((y-yc-th*1.1)*.8,z)-lerp(.32,.07,t)),.12);d=smax(d,-ell(x+2.4,y-1.5,z,.85,.5,.34),.15);d=smax(d,-ell(x+2.75,y+.25,z-2.1,.55,.42,.6),.1);
    return d+(fbm(x*1.3+8,y*2+z*1.5+8,3)-.42)*.14};
  const parts=[],put=(g,f)=>{for(const k of Object.keys(g.attributes))if(k!=='position'&&k!=='normal')g.deleteAttribute(k);f(D);D.updateMatrix();g.applyMatrix4(D.matrix);D.position.set(0,0,0);D.rotation.set(0,0,0);D.scale.setScalar(1);parts.push(g)};
  D.position.set(0,0,0);D.rotation.set(0,0,0);D.scale.setScalar(1);
  put(sculpt(skull,[-10.6,-1.6,-3],[.7,2.2,3],innerWidth<800?.17:.125),o=>{o.position.set(-9,3.0,0);o.rotation.set(.04,-.07,.09)});
  const tube=(pts,rf,rad=9)=>{const c=new THREE.CatmullRomCurve3(pts.map(p=>new V3(...p))),n=26,t=new Tube(n,rad,rf,boneM);t.update(c.getPoints(n-1));const g=t.mesh.geometry;g.computeVertexNormals();put(g,()=>{})};
  /* lower jaw: two great bowed bones; the near one has slipped down on to the sand */
  const jr=u=>.2+.3*Math.pow(1-u,1.5)+.1*Math.sin(u*Math.PI);
  tube([[-9.7,2.0,-2.2],[-12,1.35,-3.5],[-15.2,.75,-3.4],[-18.4,.5,-1.7],[-20,.55,-.2]],jr,12);tube([[-9.3,.7,2.6],[-11.8,.35,4.1],[-15,.2,4.2],[-18.2,.25,2.7],[-19.9,.3,1.2]],jr,12);
  /* ribs */
  for(let i=0;i<13;i++)for(const s of [1,-1]){const x=-6.6+i*.92,y=spineY(x),w=(2.75+.45*Math.sin(i/12*Math.PI))*(i>10?.8:1);const broken=s>0?[2,5,6,9].includes(i):[8].includes(i);const P=[[x,y-.15,.38*s],[x+.1,y-.1,w*.55*s],[x+.45,y-1.3,w*.97*s],[x+.95,y*.45,w*1.03*s],[x+1.35,.9,w*.86*s],[x+1.5,-.5,w*.66*s]];
    if(broken)P.length=i%2?3:4;tube(P,u=>(.11+.11*Math.sin(Math.min(1,u*1.15)*Math.PI*.9))*(broken?1:1-.25*u),8)}
  for(const q of [[-2.6,4.6,.5],[1.6,4.0,-.4],[4.4,-3.6,.7]]){const [x,z,a]=q,c=Math.cos(a),k=Math.sin(a);tube([[x-1.6*c,.1,z-1.6*k],[x-.6*c,.35,z-.6*k+.3],[x+.7*c,.3,z+.7*k+.3],[x+1.7*c,-.05,z+1.7*k-.1]],u=>.09+.09*Math.sin(u*Math.PI),7)}
  /* shoulder blade and flipper, folded on the sand */
  const sca=(x,y,z)=>{const r=Math.hypot(x,z*.8),a=Math.atan2(z,-x);let d=Math.max(r-1.35-.12*Math.sin(a*5),Math.abs(y-.1*r*r)-.09,x-.75);return smin(d,seg(x,y,z,[.5,.1,0],[1.05,.08,0],.3,.33),.25)*.8};
  put(sculpt(sca,[-1.6,-.4,-1.9],[1.5,.6,1.9],.09),o=>{o.position.set(-7.6,.45,4.3);o.rotation.set(.35,.5,.12)});
  tube([[-6.6,.4,4.0],[-6.1,.38,3.9],[-5.5,.34,3.8]],u=>.27-.12*Math.sin(u*Math.PI),9);tube([[-5.3,.3,3.6],[-4.3,.26,3.4],[-3.5,.2,3.3]],()=>.13,8);tube([[-5.3,.28,3.95],[-4.3,.22,3.9],[-3.5,.18,3.8]],()=>.11,8);
  for(let f=0;f<4;f++)for(let k=0;k<4-(f===0||f===3?1:0);k++){const a=-.32+f*.2,x0=-3.25+k*.5;tube([[x0,.16,3.35+f*.17+(x0+3.25)*a],[x0+.2,.18,3.36+f*.17+(x0+3.45)*a],[x0+.4,.15,3.37+f*.17+(x0+3.65)*a]],u=>.085-.03*Math.sin(u*Math.PI),7)}
  life.bones=mergeGeometries(parts);const bm=new THREE.Mesh(life.bones,boneM);bm.frustumCulled=false;whale.add(bm);

  /* bone-eating worms: red plumes rooted in the bone; they open where the skeleton is awake */
  const wg=[];{const T=toothSet();T.add(new V3(0,-.03,0),new V3(0,1,0),new V3(1,0,0),.2,.017,0,.1);const g=T.geo();g.deleteAttribute('aJ');g.deleteAttribute('aFlex');wg.push(tinted(g,.7,.3,.26));const P=toothSet();for(let i=0;i<7;i++){const a=i/7*TAU,c=Math.cos(a),s=Math.sin(a),k=i%2?.42:.8;P.add(new V3(c*.006,.13,s*.006),new V3(c*k,1,s*k).normalize(),new V3(c,-.2,s).normalize(),i%2?.2:.15,.028,0,.3)}const h=P.geo();h.deleteAttribute('aJ');h.deleteAttribute('aFlex');wg.push(tinted(h,.95,.1,.07));}
  const wm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.45,side:THREE.DoubleSide,emissive:0x8c1409});wm.onBeforeCompile=sh=>{sway('.5')(sh);sh.vertexShader=WAKE.replace('varying vec3 vWP;','').replace('uniform float uT;','')+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\ntransformed*=.6+.55*wakeAt(instanceMatrix[3].xyz).x;\n#endif')};wm.customProgramCacheKey=()=>'osedax';
  life.worm=inst(mergeGeometries(wg),wm,innerWidth<800?260:560,whale);
  {const P=life.bones.attributes.position,N=life.bones.attributes.normal,up=new V3(0,1,0),nn=new V3();let n=0,tries=0;while(n<life.worm.instanceMatrix.count&&tries++<9000){const i=Math.random()*P.count|0;if(P.getY(i)<.35||N.getY(i)<-.1||fbm(P.getX(i)*.6+30,P.getZ(i)*.6+P.getY(i)*.5+30,2)<.4)continue;D.position.set(P.getX(i),P.getY(i),P.getZ(i));nn.set(N.getX(i),N.getY(i)+.6,N.getZ(i)).normalize();D.quaternion.setFromUnitVectors(up,nn);D.scale.setScalar(rnd(.6,1.5));D.updateMatrix();life.worm.setMatrixAt(n++,D.matrix)}life.worm.count=n;D.rotation.set(0,0,0)}
  /* sea pigs: plump deep-sea cucumbers on stubby tube feet */
  const pig=(x,y,z)=>{z=Math.abs(z);let d=ell(x,y-.3,z,.46,.21,.23);for(let i=0;i<5;i++)d=smin(d,seg(x,y,z,[-.32+i*.16,.24,.14],[-.35+i*.17,.02,.25],.055,.035),.05);d=smin(d,seg(x,y,z,[.2,.42,.08],[.42,.85,.16],.045,.018),.06);d=smin(d,seg(x,y,z,[-.2,.42,.08],[-.34,.72,.15],.04,.016),.06);return smin(d,seg(x,y,z,[.4,.2,.05],[.56,.1,.12],.07,.05),.06)};
  life.pig=inst(sculpt(pig,[-.6,-.05,-.36],[.7,.95,.36],.042),new THREE.MeshPhysicalMaterial({color:0xe3a79c,roughness:.3,clearcoat:.6,transparent:true,opacity:.88,emissive:0x1a0806}),9,whale);
  life.pigs=Array.from({length:9},(_,i)=>({x:rnd(-17,17),z:i%3?rnd(2.6,5):rnd(-6,-3.6),a:rnd(0,TAU),s:rnd(.7,1.15)}));
  /* brittle stars and squat lobsters */
  const sg=[];{const d0=new THREE.SphereGeometry(.12,12,8);d0.scale(1,.45,1);sg.push(tinted(d0,.62,.3,.18));for(let i=0;i<5;i++){const T=toothSet(),a=i/5*TAU;T.add(new V3(Math.cos(a)*.08,.02,Math.sin(a)*.08),new V3(Math.cos(a),.05,Math.sin(a)),new V3(-Math.sin(a)*(i%2?1:-1),0,Math.cos(a)*(i%2?1:-1)),.75,.03,0,.45);const g=T.geo();g.deleteAttribute('aJ');g.deleteAttribute('aFlex');sg.push(tinted(g,.55,.28,.17))}}
  life.star=inst(mergeGeometries(sg),new THREE.MeshStandardMaterial({vertexColors:true,roughness:.6}),18,whale);
  const lg=[],LC=[.82,.72,.62];{lg.push(loft([[.2,.09,.005,.005],[.16,.09,.05,.05],[.05,.1,.075,.08],[-.08,.09,.07,.085],[-.16,.06,.055,.075],[-.18,.02,.03,.06],[-.12,-.0,.01,.04]],10,()=>LC));const add=(b,d,k,l,r,c)=>{const T=toothSet();T.add(new V3(...b),new V3(...d).normalize(),new V3(...k),l,r,0,c);const g=T.geo();g.deleteAttribute('aJ');g.deleteAttribute('aFlex');lg.push(tinted(g,...LC))};
    for(const s of [1,-1]){add([.12,.08,.05*s],[.7,.25,.6*s],[.2,0,-1*s],.55,.034,.35);add([.5,.17,.24*s],[1,0,-.1*s],[0,0,1*s],.16,.02,.3);for(let i=0;i<3;i++)add([.06-i*.07,.07,.07*s],[.15-i*.25,.55,1*s],[0,-1,0],.34,.014,.75)}}
  life.crab=inst(mergeGeometries(lg),new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.35,clearcoat:.5}),16,whale);
  /* hagfish */
  const hm=new THREE.MeshPhysicalMaterial({color:0x7d5a5c,roughness:.25,clearcoat:1});life.hag=[[-3,1.4,1.5],[2.8,1.1,-1.6],[-13.5,1.2,1.2]].map((c,i)=>{const t=new Tube(26,8,u=>.1*Math.pow(Math.sin(Math.PI*clamp(u*.93+.05,0,1)),.35),hm);whale.add(t.mesh);return {t,c,i,pts:Array.from({length:26},()=>new V3())}});
}
function dressWhale(){const D=dummy,at=(x,z)=>floorH(WX+x,z);D.rotation.set(0,0,0);
  for(let i=0;i<18;i++){const x=hash(i,1.7)*36-18,z=i%4?2+hash(i,2.9)*3.6:-3-hash(i,4.1)*4;D.position.set(x,at(x,z)+.05,z);D.rotation.set(0,i*2.1,0);D.scale.setScalar(.8+hash(i,6)*.8);D.updateMatrix();life.star.setMatrixAt(i,D.matrix)}
  for(let i=0;i<16;i++){const x=hash(i,11.3)*34-18,z=i%4?1.6+hash(i,12.9)*4:-2.6-hash(i,14.1)*4;D.position.set(x,at(x,z)+.02,z);D.rotation.set(0,hash(i,15)*TAU,0);D.scale.setScalar(.8+hash(i,16)*.7);D.updateMatrix();life.crab.setMatrixAt(i,D.matrix)}
  life.star.instanceMatrix.needsUpdate=life.crab.instanceMatrix.needsUpdate=true}
function placeWhale(x){WX=x;wakeU.uWO.value.set(WX,FLOOR_Y,0);whale.position.set(WX,FLOOR_Y,0);dressWhale();updateFloor(cam.x,true)}

/* the finish: three flares wake the bones */
const WK={on:[0,0,0],n:0,placed:false,winT:0,near:-1};
function wakeReset(){WK.on=[0,0,0];WK.n=0;WK.placed=false;WK.winT=0;WK.near=-1;G.won=false;wakeU.uW.value.set(0,0,0);document.body.classList.remove('won')}
const nodeW=i=>tmp2.copy(NODES[i]).add(whale.position);
function whaleFlare(){if(WK.near<0||G.won||WK.on[WK.near])return;const i=WK.near;WK.on[i]=.01;WK.n++;sfx.wake(WK.n);G.energy=Math.min(100,G.energy+35);G.score+=150;pop(`+150  ${WK.n} of 3 awake`,nodeW(i),false,true);cam.shake=RM?0:.2;
  for(let k=0;k<40;k++){const a=rnd(0,TAU),v=rnd(1,6);parts.push({p:nodeW(i).clone(),v:new V3(Math.cos(a)*v,Math.sin(a)*v,rnd(-2,2)),life:rnd(.7,1.8),c:[.3,1.3,1]})}
  if(WK.n===3){G.won=true;G.energy=100;WK.winT=0;goal('whale');for(const v of vipers){v.state='flee';v.t=0}danger=0;document.body.classList.add('won');sfx.finale()}}
function updateWhale(dt,t){
  wakeU.uT.value=t;const lg=life.hag,W3=wakeU.uW.value;
  for(let i=0;i<3;i++)if(WK.on[i]){WK.on[i]=Math.min(G.won?40:8.5,WK.on[i]+dt*(G.won?7:5));W3.setComponent(i,WK.on[i])}
  WK.near=-1;if(G.state==='play'){let bd=5.2;for(let i=0;i<3;i++){const d=Math.hypot(nodeW(i).x-A.esca.position.x,nodeW(i).y-A.esca.position.y);if(!WK.on[i]){const b=.5+.5*Math.sin(t*2.6+i),r=.7+.25*b;for(let k=0;k<9;k++){const a=k/9*TAU+t*.5;gp(nodeW(i).x+Math.cos(a)*r,nodeW(i).y+Math.sin(a)*r,1.2,.16+.1*b,.12,.75,.6)}if(d<bd){bd=d;WK.near=i}}}}
  for(const h of lg){const n=h.pts.length;for(let k=0;k<n;k++){const u=k/(n-1),q=t*.35+h.i*2-u*2.4;h.pts[k].set(h.c[0]+Math.sin(q)*1.7,h.c[1]+Math.sin(q*1.7+h.i)*.55,h.c[2]+Math.cos(q)*.8)}h.t.update(h.pts)}
  const D=dummy;life.pigs.forEach((p,i)=>{p.a+=Math.sin(t*.1+i*2)*dt*.1;p.x+=Math.cos(p.a)*dt*.06;p.z-=Math.sin(p.a)*dt*.06;D.position.set(p.x,floorH(WX+p.x,p.z)+.02,p.z);D.rotation.set(0,p.a,Math.sin(t*1.1+i)*.03);D.scale.set(p.s*(1+.04*Math.sin(t*1.1+i)),p.s,p.s);D.updateMatrix();life.pig.setMatrixAt(i,D.matrix)});life.pig.instanceMatrix.needsUpdate=true;
}
