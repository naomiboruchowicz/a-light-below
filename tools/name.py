# ---- the name
rep('<title>Anglerfish abyss</title>','<title>A Light Below</title>\n<meta name="description" content="You are an anglerfish. A giant squid took your home and your friends. Go and get them back.">')
rep('id="ttl">Anglerfish</h1>','id="ttl">A Light<br> Below</h1>')
rep('A giant squid took your home and your friends. Go and get them back.</p>','You’re an anglerfish. A giant squid took your home and your friends. Go and get them back.</p>')
# ---- controls: the button you need grows and glows, the others step back
rep(".act.call .disc{animation:throb .5s ease-in-out infinite alternate}",""".act.call .disc{animation:throb .5s ease-in-out infinite alternate}
#ttl{font-size:clamp(52px,min(17vw,21vh),168px);line-height:.88}
.act{transition:opacity .25s}.act .disc{scale:1;transition:transform .12s,box-shadow .2s,scale .25s cubic-bezier(.3,1.5,.5,1)}
.act.call{z-index:1}.act.call .disc{scale:1.32;--rc:var(--lure)}.act.call:not(.on) .disc{box-shadow:inset 0 1px 0 rgba(200,255,240,.4),inset 0 -8px 16px rgba(0,0,0,.35),0 0 34px 4px rgba(159,255,224,.6)}.act.call .disc::before{opacity:1}.act.call:not(.on) svg{color:var(--lure)}.act.call .cap{color:var(--lure);margin-top:10px}
.act.big.call .disc{scale:1.14}#acts:has(.call) .act:not(.call){opacity:.5}#acts:has(.call) .act.big:not(.call) .disc{scale:.8}
body.rm .act,body.rm .act .disc{transition:none}""")
# ---- smaller thumb controls on phones; the stick steps back until you touch it
rep("width:128px;height:128px;margin:-64px 0 0 -64px;","width:104px;height:104px;margin:-52px 0 0 -52px;")
rep("opacity:.6;transition:opacity .2s}\n#stick::before","opacity:.24;transition:opacity .4s}body:has(#coach:not(.hide)) #stick:not(.on){opacity:.75}\n#stick::before")
rep("#stick.on{opacity:1;transition:none}","#stick.on{opacity:.8;transition:none}")
rep("body[data-input=touch].fight #stick{opacity:.6}","body[data-input=touch].fight #stick{opacity:.24}body[data-input=touch].fight #stick.on{opacity:.8}")
rep("width:56px;height:56px;margin:-28px;border-radius:50%;","width:44px;height:44px;margin:-22px;border-radius:50%;")
rep("vx:0,vy:0,R:58}","vx:0,vy:0,R:48}")
rep("y=H-Math.max(112,H*.17)","y=H-Math.max(96,H*.13)")
rep("width:196px;height:196px;display:block}","width:168px;height:176px;display:block}")
rep("body[data-input=touch] .act.big .disc{--d:96px}","body[data-input=touch] .act.big .disc{--d:78px}body[data-input=touch] .act .disc{--d:54px}")
rep("#act-dark{right:120px;bottom:0}body[data-input=touch] #act-dash{right:16px;bottom:128px}","#act-dark{right:98px;bottom:0}body[data-input=touch] #act-dash{right:7px;bottom:124px}")
# flare gets the same call when a flash will land, or to break free
rep("$('act-dash').classList.toggle('call',ob.hot==='dash');","$('act-dash').classList.toggle('call',ob.hot==='dash');$('act-flare').classList.toggle('call',SQ.held||G.coach===1||SQ.on&&SQ.phase==='engage'&&F.cool<=0&&$('eyeM').classList.contains('near'));")
# any touch, anywhere, means phone controls and phone wording from the first screen on
rep("canvas.addEventListener('contextmenu',e=>e.preventDefault());","canvas.addEventListener('contextmenu',e=>e.preventDefault());\naddEventListener('pointerdown',e=>{if(e.pointerType==='touch')setMode('touch')},true);")
# big lines never cover the tips card, the fish or each other
rep("body.rm .act,body.rm .act .disc{transition:none}","""body.rm .act,body.rm .act .disc{transition:none}
body[data-input=touch]:has(#coach:not(.hide)):has(#hud:not(.hide)) #say{top:40vh!important}
@media(max-height:520px){body[data-input=touch] #obj.hot{top:var(--top)}body[data-input=touch]:has(#hud:not(.hide)) #say{top:calc(var(--top) + 52px)}}
#trNow div{transition:opacity .2s}@media(orientation:portrait){body[data-input=touch]:has(#obj.hot) #trNow div{opacity:0}}""")
