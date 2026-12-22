/* ---------------- viperfish: Chauliodus, sculpted the same way ---------------- */
const VX=1.42,VY=-.06,VUA=.1,VLA=-.5;const vU=[Math.cos(VUA),Math.sin(VUA)],vL=[Math.cos(VLA),Math.sin(VLA)];
const VP=[[-2.32,.04,.02],[-1.9,.075,.02],[-1.3,.125,.02],[-.6,.18,.02],[.1,.222,.03],[.8,.238,.035],[1.4,.232,.045],[1.75,.205,.07],[2.0,.14,.07],[2.16,.05,.05]]; // [x, half-depth, centre line]
function viperSDF(x,y,z){z=Math.abs(z);const zf=z/.72;
  let i=1;while(i<VP.length-1&&x>VP[i][0])i++;const A0=VP[i-1],B0=VP[i],k=clamp((x-A0[0])/(B0[0]-A0[0]),0,1),k2=k*k*(3-2*k)*.35+k*.65,yc=lerp(A0[2],B0[2],k2);
  let d=Math.max(Math.hypot(y-yc,zf)-lerp(A0[1],B0[1],k2),x-2.16,-2.32-x)*.85;
  const dx=x-VX,dy=y-VY,dl=-dx*vL[1]+dy*vL[0],du=-dx*vU[1]+dy*vU[0];d=smax(d,-Math.max(-dl,du),.03);
  d=smin(d,seg(x,y,z,[VX-.05,VY-.04,.12],[VX+.8*vL[0],VY+.8*vL[1]-.03,.02],.06,.04),.06);   // lower jaw, long and thin
  d=smin(d,ell(x-1.45,y+.17,z,.28,.1,.1),.1);
  const e=Math.hypot(x-1.78,y-.115,z-.15);d=smin(d,e-.1,.05);d=smax(d,-(e-.082),.02);
  d+=.011*Math.exp(-Math.pow((x-1.33+(y*y)*1.2)/.03,2))*(z>.06?1:0);
  return d}
const viperParts=(()=>{const {pos,idx}=surfaceNets(viperSDF,[-2.45,-.62,-.33],[2.3,.42,.33],.033);const n=pos.length/3,nor=new Float32Array(n*3),aJ=new Float32Array(n),e=.008;
  for(let i=0;i<n;i++){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2];const a=viperSDF(x+e,y,z)-viperSDF(x-e,y,z),b=viperSDF(x,y+e,z)-viperSDF(x,y-e,z),c=viperSDF(x,y,z+e)-viperSDF(x,y,z-e),m=Math.hypot(a,b,c)||1;nor[i*3]=a/m;nor[i*3+1]=b/m;nor[i*3+2]=c/m;
    const an=Math.atan2(y-VY,x-VX);aJ[i]=(1-sstep(-.32,-.12,an))*sstep(-2.3,-1.2,an)*sstep(.02,.2,Math.hypot(x-VX,y-VY))}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('aJ',new THREE.BufferAttribute(aJ,1));g.setAttribute('aFlex',new THREE.BufferAttribute(new Float32Array(n),1));g.setIndex(idx);
  const T=toothSet(),lo=(f,z,L,r,c)=>T.add(new V3(VX+f*vL[0],VY+f*vL[1]-.01,z),new V3(.42,.9,z*.6).normalize(),new V3(-1,.1,0),L,r,1,c),up=(f,z,L,r)=>T.add(new V3(VX+f*vU[0],VY+f*vU[1]+.02,z),new V3(.12,-1,z*.4).normalize(),new V3(-1,0,0),L,r,0,.25);
  for(const s of [1,-1]){lo(.77,.05*s,.6,.021,.42);lo(.66,.07*s,.36,.016,.3);lo(.52,.09*s,.2,.012,.3);lo(.38,.105*s,.15,.01,.3);lo(.25,.11*s,.11,.009,.3);up(.72,.045*s,.32,.016);up(.58,.08*s,.4,.017);up(.42,.1*s,.2,.012);up(.3,.11*s,.13,.01);up(.18,.115*s,.09,.008)}
  const mc=[.03,.04,.055],rc=[.14,.19,.24],fin=o=>finGeo({mc,rc,bend:new V3(-.2,0,0),notch:.22,...o});
  const fins=[fin({n:12,r:.012,notch:.12,base:u=>new V3(-2.28,lerp(.05,-.05,u),0),dir:u=>{const a=lerp(2.42,3.86,u);return new V3(Math.cos(a),Math.sin(a),0)},len:u=>.3+.42*Math.pow(Math.abs(u-.5)*2,1.4)}),
    fin({n:6,r:.012,base:u=>new V3(lerp(1.0,.72,u),.255,0),dir:u=>new V3(lerp(-.2,-.8,u),1,0),len:u=>.5-.2*u}),
    fin({n:9,r:.01,base:u=>new V3(lerp(-1.55,-2.05,u),lerp(-.09,-.05,u),0),dir:u=>new V3(-.6,-1,0),len:u=>.3-.12*u}),
    fin({n:5,r:.01,base:u=>new V3(lerp(-1.75,-1.95,u),.09,0),dir:u=>new V3(-1,.7,0),len:u=>.2})];
  for(const s of [1,-1]){fins.push(fin({n:7,r:.009,base:u=>new V3(lerp(.1,-.04,u),-.17,.1*s),dir:u=>new V3(lerp(-.4,-1,u),-1,.45*s),len:()=>.48}));fins.push(fin({n:9,r:.009,base:u=>new V3(1.22-.03*u,lerp(-.02,-.14,u),.16*s),dir:u=>new V3(-1,lerp(.3,-.5,u),.7*s),len:()=>.36}))}
  return {g,teeth:T.geo(),mem:mergeGeometries(fins.map(f=>f.mem)),rays:mergeGeometries(fins.map(f=>f.rays))}})();
const VIPER_V=`attribute float aJ,aFlex;uniform float uJ,uP,uA;varying vec3 vR;float vk(float x){float w=clamp((1.5-x)/3.8,0.,1.2);return w*w*(3.-2.*min(w,1.))*1.5;}float vw(float x){return sin(uP-x*1.55)*uA*vk(x);}
vec2 rj(vec2 p,float a){float c=cos(a),s=sin(a);return vec2(c*p.x-s*p.y,s*p.x+c*p.y);}
`;
const viperRig=(u,skin)=>sh=>{Object.assign(sh.uniforms,u,{uRim:{value:3.2}});sh.vertexShader=VIPER_V+sh.vertexShader.replace('#include <beginnormal_vertex>',`#include <beginnormal_vertex>
  objectNormal.xy=rj(objectNormal.xy,uJ*aJ);{float sl=(vw(position.x+.05)-vw(position.x-.05))*10.;objectNormal=normalize(vec3(objectNormal.x-objectNormal.z*sl,objectNormal.y,objectNormal.z));}`)
  .replace('#include <begin_vertex>',`#include <begin_vertex>
  vR=position;transformed.xy=rj(transformed.xy-vec2(${VX},${VY}),uJ*aJ)+vec2(${VX},${VY});transformed.z+=vw(transformed.x)+sin(uP*1.4-position.x*4.+position.y*5.)*aFlex*aFlex*.06;`);
  if(skin)sh.fragmentShader='uniform float uRim;varying vec3 vR;\n'+NOISE3+sh.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  float an=atan(vR.z*sign(vR.z)*1.4,vR.y+.0001);vec2 hx=vec2(vR.x*9.,an*3.2);hx.x+=.5*mod(floor(hx.y),2.);vec2 hf=fract(hx)-.5;float ed=smoothstep(.5,.34,max(abs(hf.x),abs(hf.y)));   // big hexagonal scales
  float bodyM=smoothstep(1.4,1.15,vR.x);float side=smoothstep(.2,-.12,vR.y);vec3 vc=mix(vec3(.03,.045,.065),vec3(.2,.28,.33),side);vc*=mix(1.,.45+.75*ed+.25*h3(vec3(floor(hx),1.)),bodyM);vc*=.75+.5*n3(vR*9.);diffuseColor.rgb=vc;`)
  .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>
  {float fr=pow(1.-saturate(dot(normal,normalize(vViewPosition))),3.);totalEmissiveRadiance+=vec3(.04,.1,.15)*fr*uRim;}`)};
const viperSkinM=new THREE.MeshPhysicalMaterial({roughness:.42,metalness:.5,clearcoat:.35,clearcoatRoughness:.35,iridescence:.8,iridescenceIOR:1.5}),
  viperToothM=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.12,clearcoat:1,transparent:true,opacity:.86,emissive:0x0a0e10,side:THREE.DoubleSide}),
  viperMemM=new THREE.MeshPhysicalMaterial({vertexColors:true,transparent:true,side:THREE.DoubleSide,roughness:.4,clearcoat:.5,depthWrite:false}),viperRayM=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.4});
const viperEyeM=new THREE.MeshPhysicalMaterial({color:0x7f9aa0,roughness:.12,metalness:.8,clearcoat:1}),viperPupM=new THREE.MeshPhysicalMaterial({color:0x020406,roughness:.03,clearcoat:1});
const vipers=[];
function makeViper(x,y){
  const root=new THREE.Group(),model=new THREE.Group();root.add(model);root.position.set(x,y,rnd(-1,.5));scene.add(root);
  const u={uJ:{value:.4},uP:{value:0},uA:{value:.06}},mats=[];
  for(const [g,m0,skin] of [[viperParts.g,viperSkinM,true],[viperParts.teeth,viperToothM],[viperParts.rays,viperRayM],[viperParts.mem,viperMemM]]){const m=m0.clone();m.onBeforeCompile=viperRig(u,skin);m.customProgramCacheKey=()=>'viper'+(skin?1:0);mats.push(m);const me=new THREE.Mesh(g,m);me.frustumCulled=false;model.add(me)}
  const eyes=[];for(const s of [1,-1]){const e=new THREE.Mesh(new THREE.SphereGeometry(.082,20,14),viperEyeM);e.position.set(1.78,.115,.15*s);model.add(e);const p=new THREE.Mesh(new THREE.SphereGeometry(.052,18,12),viperPupM);p.position.set(.008,0,.045*s);e.add(p);eyes.push(e)}
  const fil=new Tube(12,5,u=>.012*(1-u)+.004,viperRayM);fil.update(Array.from({length:12},(_,i)=>{const q=i/11;return new V3(1.0-q*.15-q*q*.7,.3+q*1.05-q*q*.2,0)}));model.add(fil.mesh);
  const v={root,model,u,mats,fil,eyes,vel:new V3(rnd(-1,1),0,0),yaw:0,pitch:0,phase:rnd(0,TAU),state:'wander',t:0,ph:rnd(0,TAU),bite:0,stun:0,lost:0,jaw:0};
  vipers.push(v);return v}
function killViper(v){scene.remove(v.root);v.fil.mesh.geometry.dispose();for(const m of v.mats)m.dispose();vipers.splice(vipers.indexOf(v),1)}
