/* ---------------- prey (instanced): lanternfish and krill, lofted with vertex colour ---------------- */
function loft(P,R,col){const p=[],c=[],ix=[],n=P.length;for(let i=0;i<n;i++){const [x,y,ry,rz]=P[i];for(let j=0;j<=R;j++){const a=j/R*TAU,cy=Math.cos(a),cz=Math.sin(a);p.push(x,y+cy*ry,cz*rz);c.push(...col(i/(n-1),cy,cz,x))}}
  for(let i=0;i<n-1;i++)for(let j=0;j<R;j++){const a=i*(R+1)+j,b=a+R+1;ix.push(a,a+1,b,b,a+1,b+1)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));g.setIndex(ix);g.computeVertexNormals();return g}
function tinted(g,r,gg,b){g=g.clone();if(g.attributes.uv)g.deleteAttribute('uv');const n=g.attributes.position.count,c=new Float32Array(n*3);for(let i=0;i<n;i++){c[i*3]=r;c[i*3+1]=gg;c[i*3+2]=b}g.setAttribute('color',new THREE.BufferAttribute(c,3));if(!g.index)g.setIndex([...Array(n).keys()]);return g}
function flap(pts,col,z=0){const p=[],ix=[];for(const q of pts)p.push(q[0],q[1],q[2]||z);for(let i=1;i<pts.length-1;i++)ix.push(0,i,i+1);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();return tinted(g,...col)}
function preyGeo(kind){const parts=[];
  if(kind=='lantern'){ // Myctophid: blunt head, huge eye, forked tail
    const pr=[[.27,.0,.002,.002],[.262,.0,.03,.022],[.24,.0,.05,.036],[.2,.0,.066,.046],[.14,.0,.078,.052],[.06,.0,.08,.052],[-.03,0,.072,.045],[-.12,.002,.052,.032],[-.2,.004,.032,.018],[-.26,.004,.023,.011],[-.28,.004,.02,.004]];
    parts.push(loft(pr,14,(u,cy)=>{const t=sstep(-.2,.75,cy);return [lerp(.62,.05,t),lerp(.72,.1,t),lerp(.76,.16,t)]}));
    const F=[.13,.18,.2];
    parts.push(flap([[-.27,.004],[-.39,.115],[-.43,.12],[-.365,.03],[-.345,.004]],F),flap([[-.27,.004],[-.345,.004],[-.365,-.03],[-.43,-.115],[-.39,-.11]],F));
    parts.push(flap([[.05,.075],[.0,.15],[-.05,.13],[-.08,.055]],F),flap([[-.04,-.065],[-.08,-.125],[-.14,-.1],[-.17,-.035]],F),flap([[-.17,.035],[-.2,.066],[-.215,.03]],F));
    for(const s of [1,-1]){parts.push(flap([[.1,-.03,.048*s],[-.02,-.055,.085*s],[-.03,-.03,.075*s]],F));const e=new THREE.SphereGeometry(.032,12,8);e.scale(1,1,.6);e.translate(.2,.016,.036*s);parts.push(tinted(e,.75,.8,.7));const q=new THREE.SphereGeometry(.021,10,8);q.scale(1,1,.6);q.translate(.203,.016,.045*s);parts.push(tinted(q,.005,.008,.012))}
  }else{ // Euphausiid: carapace, six ringed segments curling down, swimming legs, tail fan
    const pr=[];const N=40;for(let i=0;i<=N;i++){const u=i/N,x=.21-u*.44,car=u<.4;const y=u<.4?0:-.055*Math.pow((u-.4)/.6,1.8);let r=car?.047*Math.pow(Math.sin(Math.min(1,u/.26)*Math.PI/2),.6):lerp(.043,.015,(u-.4)/.6);if(!car)r*=.86+.16*Math.abs(Math.sin((u-.4)/.6*Math.PI*6));if(i==N)r=.003;pr.push([x,y,r,r*.82])}
    parts.push(loft(pr,10,(u,cy)=>{const k=u>.4?.75+.35*Math.abs(Math.sin((u-.4)/.6*Math.PI*6)):1;const t=sstep(-1,.6,cy);return [lerp(.62,.72,t)*k,lerp(.3,.13,t)*k,lerp(.24,.07,t)*k]}));
    const L=[.6,.24,.17];for(let i=0;i<6;i++){const x=.15-i*.028;for(const s of [1,-1])parts.push(flap([[x,-.03,.02*s],[x+.05,-.1,.03*s],[x+.028,-.135,.026*s],[x+.036,-.1,.028*s]],L))}
    for(let i=0;i<5;i++){const x=.02-i*.043;for(const s of [1,-1])parts.push(flap([[x,-.03-i*.007,.016*s],[x-.035,-.095-i*.008,.024*s],[x-.05,-.085-i*.008,.022*s],[x-.02,-.03-i*.007,.016*s]],L))}
    for(const s of [1,0,-1])parts.push(flap([[-.225,-.055,0],[-.3,-.065+.012*Math.abs(s),.035*s],[-.31,-.085,.02*s],[-.23,-.066,0]],L));
    for(const s of [1,-1]){const e=new THREE.SphereGeometry(.018,10,8);e.translate(.205,.018,.032*s);parts.push(tinted(e,.01,.006,.01));for(const [l,h] of [[.3,.06],[.24,-.03]])parts.push(flap([[.2,.005,.012*s],[.2+l*.55,h*.8,.04*s],[.2+l,h*.4,.075*s],[.2+l*.55,h*.8-.004,.04*s]],[.7,.3,.22]))}
  }
  return mergeGeometries(parts)}
const PREY={lantern:{cap:90,geo:preyGeo('lantern'),mat:new THREE.MeshPhysicalMaterial({vertexColors:true,metalness:.55,roughness:.28,clearcoat:.7,iridescence:.6,side:THREE.DoubleSide})},
            krill:{cap:160,geo:preyGeo('krill'),mat:new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.32,clearcoat:.8,emissive:0x120302,transparent:true,opacity:.9,side:THREE.DoubleSide})}};
