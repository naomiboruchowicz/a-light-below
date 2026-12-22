// dev only: contact sheet of the live scene from several camera angles. usage in console: await sheet([[az,el,dist,jaw?],...])
window.sheet=async(views,tgt=()=>__T.A.root.position,off=[0,0,0],yawOf=()=>__T.F.yaw)=>{const T=__T,c=document.getElementById('c');let o=document.getElementById('sheet');if(o)o.remove();o=document.createElement('canvas');o.id='sheet';o.width=innerWidth;o.height=innerHeight;o.style.cssText='position:fixed;inset:0;z-index:99;width:100%;height:100%';const x=o.getContext('2d');const n=views.length,cols=n>1?2:1,rows=Math.ceil(n/cols);const w=o.width/cols,h=o.height/rows;
 for(let i=0;i<n;i++){const [az,el,d]=views[i];T.look=cam=>{const p=tgt(),a=-yawOf()+az;const q=[p.x+off[0],p.y+off[1],p.z+off[2]];cam.position.set(q[0]+Math.cos(a)*Math.cos(el)*d,q[1]+Math.sin(el)*d,q[2]+Math.sin(a)*Math.cos(el)*d);cam.lookAt(...q)};
  if(views[i][3]!==undefined){const J=views[i][3];const id=setInterval(()=>T.F.jaw=J,1);await new Promise(r=>setTimeout(r,250));clearInterval(id)}else await new Promise(r=>setTimeout(r,200));
  await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const s=Math.max(w/c.width,h/c.height),sw=w/s,sh=h/s;x.drawImage(c,(c.width-sw)/2,(c.height-sh)/2,sw,sh,(i%cols)*w,Math.floor(i/cols)*h,w,h)}
 document.body.appendChild(o);return 'ok'};
window.W=ms=>new Promise(r=>setTimeout(r,ms));
window.go=async(y,z)=>{document.getElementById('bStart').click();const T=__T;if(y<-300)T.G.squidDone=true;T.F.pos.y=y;T.cam.y=y;T.G.zone=z;clearInterval(T.keep);T.keep=setInterval(()=>{T.G.energy=Math.max(T.G.energy,60);T.G.hp=Math.max(2,T.G.hp)},5);await W(200)};
window.aim=(x,y)=>dispatchEvent(new PointerEvent('pointermove',{clientX:x,clientY:y,pointerType:'mouse',movementX:9}));
window.key=(k,t='keydown')=>document.body.dispatchEvent(new KeyboardEvent(t,{key:k,bubbles:true}));
