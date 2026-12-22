# ---- type: hooked, barbed letters lit by the lure; a warm readable text face
import re as _re
i=s.index('<link href="https://fonts.googleapis.com/css2?family=Unbounded');j=s.index('<style>',i)
s=s[:i]+'<link href="https://fonts.googleapis.com/css2?family=Almendra:wght@700&family=Alegreya+Sans:wght@500;700;800&display=swap" rel="stylesheet">\n'+s[j:]
rep("--f-ui:Manrope,system-ui,sans-serif;--f-num:Unbounded,system-ui,sans-serif;--f-mega:Anton,Impact,'Arial Narrow',sans-serif;","--f-ui:'Alegreya Sans',system-ui,sans-serif;--f-num:'Alegreya Sans',system-ui,sans-serif;--f-mega:Almendra,Georgia,serif;")
rep("--t0:12px;--t1:13px;--t2:15px;--t3:18px;--t4:28px;","--t0:14px;--t1:15px;--t2:17px;--t3:20px;--t4:30px;")
rep("font:16px/1.5 var(--f-ui)","font:500 17px/1.45 var(--f-ui);font-variant-numeric:lining-nums")
rep(".num{font-family:var(--f-num);font-weight:600;font-variant-numeric:tabular-nums}",".num{font-family:var(--f-num);font-weight:800;font-variant-numeric:lining-nums tabular-nums}")
rep("letter-spacing:.12em;text-transform:uppercase;color:var(--dim)}","font-weight:700;color:var(--dim)}")
i=s.index(".mega{");j=s.index("}",i)+1
s=s[:i]+""".mega{font:700 clamp(52px,max(min(18vw,80px),min(9.7vw,25vh)),176px)/.95 var(--f-mega);margin:0 0 var(--s4) -.02em;padding:0 .06em .12em 0;width:max-content;white-space:nowrap}
.lit{--lx:80%;--ly:0%;color:transparent;background:radial-gradient(circle at var(--lx) var(--ly),#fff 0,#dcfff5 90px,#8fd9c4 260px,#5d998b 620px,#527f75 100%);-webkit-background-clip:text;background-clip:text}
@media(forced-colors:active){.lit{color:CanvasText;background:none}}"""+s[j:]
rep(".screen h2{font:400 clamp(48px,6.6vw,84px)/.9 var(--f-mega);text-transform:uppercase;letter-spacing:.01em;",".screen h2{font:700 clamp(48px,6.4vw,88px)/.98 var(--f-mega);")
rep('<h1 class="mega">Anglerfish</h1>','<h1 class="mega lit" id="ttl">Anglerfish</h1>')
rep('    <p class="kick">Deep-sea survival</p>\n','');rep('    <p class="kick">The deep will wait</p>\n','')
i=s.index(".kick{");j=s.index("}",i)+1;s=s[:i]+s[j:]
rep("#boss .bn{font:600 var(--t1)/1 var(--f-num);letter-spacing:.18em;text-transform:uppercase;","#boss .bn{font:700 26px/1 var(--f-mega);")
rep("#toast strong{display:block;font:600 clamp(20px,2.6vw,28px)/1.15 var(--f-num);","#toast strong{display:block;font:700 clamp(26px,3vw,38px)/1.05 var(--f-mega);")
rep("#strug strong{display:block;font:600 clamp(22px,3vw,30px)/1.1 var(--f-num);","#strug strong{display:block;font:700 clamp(32px,4vw,48px)/1 var(--f-mega);")
rep("#coach strong{display:block;font:600 var(--t3)/1.25 var(--f-num);","#coach strong{display:block;font:800 22px/1.2 var(--f-ui);")
rep("#pops span{position:absolute;left:0;top:0;font:600 17px var(--f-num);","#pops span{position:absolute;left:0;top:0;font:800 21px var(--f-num);")
rep("font-size:21px;text-shadow:0 0 16px rgba(255,207,138","font-size:26px;text-shadow:0 0 16px rgba(255,207,138")
i=s.index(".rec{");j=s.index("}",i)+1;s=s[:i]+s[i:j].replace("letter-spacing:.16em;","").replace("text-transform:uppercase;","")+s[j:]
s=s.replace("font-family=\"Manrope,sans-serif\"","font-family=\"Alegreya Sans,sans-serif\"")
# title letters follow the lure
rep("function uiTick(){","""let ttlR=null;addEventListener('resize',()=>ttlR=null);
function lightTitle(){const el=$('ttl');if(!ttlR){const r=el.getBoundingClientRect();if(!r.width)return;ttlR=[r.left,r.top]}pv.copy(A.esca.position).project(camera);el.style.setProperty('--lx',((pv.x+1)/2*W-ttlR[0]).toFixed(0)+'px');el.style.setProperty('--ly',((1-pv.y)/2*H-ttlR[1]).toFixed(0)+'px')}
function uiTick(){if(G.state==='title')lightTitle();""")
# ---- loading: one light in the dark, and what is behind it
i=s.index("#load{");j=s.index("}",i)+1
s=s[:i]+"""#load{position:fixed;inset:0;z-index:20;display:grid;place-content:center;justify-items:center;background:#000305;color:var(--ink2);font:500 var(--t3)/1.4 var(--f-ui);text-align:center;transition:opacity .9s ease .25s}
#load .maw{position:relative;width:min(480px,88vw);aspect-ratio:480/400}
#load svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#load .bulb{position:absolute;left:50%;top:47%;width:22px;height:26px;margin:-13px -11px;border-radius:50% 50% 46% 46%;background:radial-gradient(#fff 30%,#b8ffe9);box-shadow:0 0 18px 6px rgba(159,255,224,.75),0 0 70px 26px rgba(80,220,180,.35);animation:bob 3.4s ease-in-out infinite alternate}
#load .bulb::after{content:'';position:absolute;left:50%;top:50%;width:560px;height:560px;margin:-280px;border-radius:50%;background:radial-gradient(rgba(80,220,180,.2),rgba(50,150,130,.07) 38%,transparent 68%)}
@keyframes bob{from{transform:translate(-7px,-5px)}to{transform:translate(8px,6px)}}
#load .f{opacity:0;transition:opacity .7s}#load .f.on{opacity:1}
#load .ju,#load .jl{transition:transform .8s cubic-bezier(.5,0,.8,.4)}
#load.out{opacity:0;pointer-events:none}#load.out .ju{transform:translateY(-130px)}#load.out .jl{transform:translateY(150px)}
#load p{margin:0;min-height:1.4em}
#load.err .bulb{animation:none;opacity:.35}
body.rm #load .bulb{animation:none}body.rm #load .ju,body.rm #load .jl{transition:none;transform:none}
@media(prefers-reduced-motion:reduce){#load .bulb{animation:none}#load .ju,#load .jl{transition:none!important;transform:none!important}}"""+s[j:]
def fang(x,y,w,h,lean,up):
    d=-1 if up else 1   # up=True: grows upward (lower jaw)
    tx=x+lean;ty=y+d*h
    return f'<path class="f" mask="url(#m{int(up)})" d="M{x-w/2:.0f} {y:.0f}C{x-w*.42+lean*.2:.0f} {y+d*h*.45:.0f} {tx-w*.1:.0f} {ty-d*h*.2:.0f} {tx:.0f} {ty:.0f}C{tx+w*.16:.0f} {ty-d*h*.25:.0f} {x+w*.5+lean*.2:.0f} {y+d*h*.4:.0f} {x+w/2:.0f} {y:.0f}z"/>'
U=[(92,96,20,58,8),(140,70,24,96,8),(192,56,20,66,4),(240,50,26,112,0),(290,56,20,60,-4),(340,70,24,92,-8),(388,96,20,54,-8)]
L=[(112,300,22,86,10),(166,326,26,128,8),(216,338,20,78,3),(266,338,24,112,-3),(318,326,22,84,-8),(368,300,24,108,-10)]
ju=''.join(fang(*q,False) for q in U);jl=''.join(fang(*q,True) for q in L)
rep('<div id="load">Loading the deep…</div>',f'''<div id="load" role="status"><div class="maw"><svg viewBox="0 0 480 400" aria-hidden="true"><defs><radialGradient id="fg" gradientUnits="userSpaceOnUse" cx="240" cy="188" r="215"><stop offset=".12" stop-color="#f3fff9"/><stop offset=".45" stop-color="#8fbfae"/><stop offset=".8" stop-color="#2c4a44"/><stop offset="1" stop-color="#0a1a1a"/></radialGradient>'''+''.join(f'<linearGradient id="g{k}" x1="0" x2="0" y1="{k}" y2="{1-k}"><stop stop-color="#000"/><stop offset=".6" stop-color="#fff"/></linearGradient><mask id="m{k}" maskContentUnits="objectBoundingBox"><rect width="1" height="1" fill="url(#g{k})"/></mask>' for k in (0,1))+f'''</defs><g class="ju" fill="url(#fg)">{ju}</g><g class="jl" fill="url(#fg)">{jl}</g></svg><i class="bulb"></i></div><p id="ldT">Something is glowing down there</p></div>
<script>(()=>{{const f=[...document.querySelectorAll('#load .f')],o=[3,8,10,1,5,12,7,0,6,9,11,2,4];let n=0;window.ldSet=p=>{{const k=Math.round(p*f.length);while(n<k)f[o[n++]].classList.add('on')}};window.ldFail=()=>{{const l=document.getElementById('load');if(!l||l.classList.contains('out'))return;l.classList.add('err');document.getElementById('ldT').textContent='The game could not start. It needs WebGL 2 and an internet connection.'}};addEventListener('error',ldFail);addEventListener('unhandledrejection',ldFail);requestAnimationFrame(()=>ldSet(.16))}})()</script>''')
# real progress: yield to the browser between build stages so each fang can appear
rep("const V3=THREE.Vector3,","const ld=p=>{window.ldSet(p);return new Promise(r=>{const c=new MessageChannel();c.port1.onmessage=()=>setTimeout(r,24);c.port2.postMessage(0)})};\nawait ld(.3);\nconst V3=THREE.Vector3,")
for a,p in [("/* ---------------- the anglerfish: Melanocetus",.45),("/* ---------------- prey (instanced)",.62),("/* ---------------- seafloor + whale fall",.74),("/* ---------------- audio ----------------",.88)]:
    rep(a,f"await ld({p});\n{a}")
i=s.index("$('load').remove();show('sTitle',true);");j=s.index("</script>",i)
s=s[:i]+"""updateFloor(0,true);renderer.setRenderTarget(rt);await Promise.race([renderer.compileAsync(scene,camera),new Promise(r=>setTimeout(r,5000))]).catch(()=>{});renderer.setRenderTarget(null);
await ld(1);
show('sTitle',true);last=performance.now();frame(last); // first frame is drawn behind the cover before it lifts
setTimeout(()=>{$('load').classList.add('out');setTimeout(()=>$('load').remove(),1300)},420);
"""+s[j:]
rep("import * as THREE from 'three';","import * as THREE from 'three';")
rep("$('bAgain').focus();countUp(items)","$('bAgain').focus({preventScroll:true});for(const e of [$('sOver'),...$('sOver').querySelectorAll('*')])if(e.scrollTop)e.scrollTop=0;countUp(items)")
# centred / bottom-aligned with auto margins, so tall content scrolls instead of being cut off at the top
rep("/* ---------- first-dive coach ---------- */",".screen{align-items:flex-start}.screen>.panel{margin-block:auto}\n@media(max-width:600px){.screen>.panel{margin-block:auto 0}}\n\n/* ---------- first-dive coach ---------- */")
