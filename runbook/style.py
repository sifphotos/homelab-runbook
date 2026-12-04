h=open('/home/claude/runbook/index.html').read()
a=h.index('<link rel="preconnect"'); b=h.index('<script>')
NEW=r'''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,100..900;1,62..125,100..900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>
/* chad lawson studio look: near-black ground, warm off-white type, rust accents, film grain.
   headings: Archivo black italic, wide, lowercase, tight. labels and code: JetBrains Mono caps. */
:root{color-scheme:dark;--bg:#0b0b0b;--panel:#131110;--panel2:#1a1714;--ink:#f2efea;--body:#d9d5ce;--mut:#9a9690;--line:#2a2622;--rust:#b3381f;--rust2:#a8341c;--glow:#e06a52;--mono:"JetBrains Mono",ui-monospace,Menlo,monospace;--wide:"Archivo",system-ui,sans-serif}
*{box-sizing:border-box;min-width:0}
html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--body);font:16px/1.6 var(--wide);font-stretch:100%;overflow-x:clip;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:50;opacity:.07;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
h1,h2{font-family:var(--wide);font-style:italic;font-weight:900;font-stretch:125%;text-transform:lowercase;letter-spacing:-.03em;line-height:.95;margin:0;color:var(--ink);text-wrap:balance}
h1{font-size:clamp(46px,8vw,104px)}h2{font-size:clamp(32px,4.4vw,56px)}
button,input,textarea{font:inherit;color:inherit}
button{cursor:pointer}
:focus-visible{outline:2px solid var(--glow);outline-offset:3px}
::selection{background:var(--rust);color:var(--ink)}
.kick{font:500 12px/1.4 var(--mono);text-transform:uppercase;letter-spacing:.14em;color:var(--glow)}
.top{position:relative;padding:clamp(28px,5vw,64px) max(5vw,18px) 24px;max-width:1320px;margin:0 auto}
.top::after{content:"";position:absolute;right:-10%;top:-40%;width:60%;height:140%;background:radial-gradient(closest-side,rgba(179,56,31,.28),transparent);pointer-events:none;z-index:-1}
.headrow{display:flex;flex-wrap:wrap;gap:20px 48px;align-items:end;justify-content:space-between}
.lede{color:var(--mut);margin:16px 0 0;max-width:58ch;font-size:16px}
.count{text-align:right}
.count b{display:block;font:900 italic clamp(64px,9vw,120px)/.85 var(--wide);font-stretch:125%;color:transparent;-webkit-text-stroke:1.5px var(--rust);letter-spacing:-.04em}
.count span{display:block;font:500 12px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:var(--mut);margin-top:10px}
.rail{display:flex;gap:3px;margin:32px 0 10px}
.seg{flex:var(--n) 1 0;border:0;padding:0;background:none;text-align:left}
.seg i{display:block;height:6px;background:var(--line);overflow:hidden}
.seg i em{display:block;height:100%;background:var(--rust);width:0;transition:width .4s}
.seg:hover i{background:#3a342f}
.seg small{display:block;font:500 10px var(--mono);text-transform:uppercase;letter-spacing:.1em;color:var(--mut);margin-top:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.seg.on small{color:var(--ink)}.seg.on i{outline:1px solid var(--glow);outline-offset:2px}
.status{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin-top:22px}
.next{display:grid;gap:2px;text-align:left;border:0;padding:14px 22px;min-height:56px;color:var(--ink);background:linear-gradient(135deg,var(--rust) 0%,var(--rust2) 60%,#3a120a 100%);box-shadow:0 0 0 1px rgba(224,106,82,.35),0 10px 40px -12px rgba(224,106,82,.45);max-width:100%}
.next::before{content:"next up";font:500 11px var(--mono);text-transform:uppercase;letter-spacing:.16em;color:rgba(242,239,234,.75)}
.next span,.next{font-weight:700;font-size:17px}
.next:disabled{opacity:.5}
#sync{font:500 12px var(--mono);color:var(--mut);letter-spacing:.06em}
.wrap{max-width:1320px;margin:0 auto;padding:20px max(5vw,18px) 56px;display:grid;grid-template-columns:290px minmax(0,1fr);gap:48px;align-items:start}
nav{position:sticky;top:18px;display:grid;gap:2px;max-height:calc(100vh - 36px);overflow:auto;padding-right:4px}
nav button{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:2px 12px;text-align:left;border:0;background:none;padding:10px 12px 10px 10px;min-height:48px;border-left:2px solid transparent;color:var(--body)}
nav button:hover{background:var(--panel)}
nav button.on{background:var(--panel2);border-left-color:var(--rust);color:var(--ink)}
nav .no{font:900 italic 22px/1 var(--wide);font-stretch:125%;color:transparent;-webkit-text-stroke:1px var(--rust);width:2.1em}
nav button.on .no{color:var(--rust);-webkit-text-stroke:0}
nav .nm{font-weight:600;font-size:14px;line-height:1.25;text-transform:lowercase}
nav .ct{font:500 11px var(--mono);color:var(--mut)}
nav .bar{grid-column:2/-1;height:2px;background:var(--line);overflow:hidden}
nav .bar em{display:block;height:100%;background:var(--rust)}
.phase .kick{display:block;margin-bottom:12px}
.phase .goal{font-size:19px;line-height:1.5;color:var(--ink);margin:18px 0 0;max-width:62ch}
.facts{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;margin:22px 0 0;max-width:900px}
.facts>div{border:1px solid var(--line);background:var(--panel);padding:14px 16px;font-size:14px;color:var(--body)}
.facts b{display:block;font:500 11px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:var(--glow);margin-bottom:6px}
.gate{margin:16px 0 0;padding:14px 16px;border:1px solid var(--rust);background:rgba(179,56,31,.12);font-size:15px;color:var(--ink)}
.gate b{font:700 12px var(--mono);text-transform:uppercase;letter-spacing:.12em;color:var(--glow);margin-right:6px}
ol.steps{list-style:none;margin:30px 0 0;padding:0;border-bottom:1px solid var(--line)}
.step{border-top:1px solid var(--line);padding:8px 0;transition:background .2s}
.step:hover{background:rgba(255,255,255,.015)}
.row{display:grid;grid-template-columns:48px minmax(0,1fr);align-items:start}
.chk{width:48px;height:48px;display:grid;place-items:center;cursor:pointer}
.chk input{appearance:none;width:22px;height:22px;margin:0;border:1.5px solid var(--mut);display:grid;place-items:center;cursor:pointer;background:transparent}
.chk input:hover{border-color:var(--glow)}
.chk input:checked{background:var(--rust);border-color:var(--rust)}
.chk input:checked::after{content:"";width:5px;height:11px;border:solid var(--ink);border-width:0 2px 2px 0;transform:translateY(-2px) rotate(45deg)}
.tt{border:0;background:none;text-align:left;padding:12px 0;min-height:48px;display:block;width:100%;color:var(--ink)}
.tt strong{font-weight:650;font-size:17px;line-height:1.35}
.tt .n{font:500 12px var(--mono);color:var(--mut);margin-right:10px;letter-spacing:.06em}
.tt .d{display:block;color:var(--mut);font-size:15px;margin-top:4px;max-width:78ch}
.tag{display:inline-block;vertical-align:middle;font:500 10px/1 var(--mono);text-transform:uppercase;letter-spacing:.12em;color:var(--glow);border:1px solid var(--rust);border-radius:999px;padding:5px 9px;margin-left:10px}
.step.done .tt strong{color:var(--mut);text-decoration:line-through;text-decoration-color:var(--rust);text-decoration-thickness:1.5px}
.has-note{font:500 10px var(--mono);text-transform:uppercase;letter-spacing:.12em;color:var(--mut);margin-left:10px;border:1px solid var(--line);border-radius:999px;padding:4px 8px}
.more{margin:2px 0 18px 48px;display:grid;gap:16px}
.code{position:relative;background:#0f0e0d;border:1px solid var(--line);border-left:2px solid var(--rust);padding:14px 16px;font:13px/1.65 var(--mono);color:#e8e3dc}
.code pre{margin:0;white-space:pre;overflow-x:auto}
.lbl{display:flex;justify-content:space-between;gap:12px;font:500 11px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:var(--mut);margin-bottom:6px}
.lbl span{color:var(--glow)}
textarea{width:100%;min-height:96px;font-size:15px;padding:12px 14px;border:1px solid var(--line);background:var(--panel);color:var(--ink);resize:vertical}
textarea:focus{border-color:var(--rust);outline:none}
.acts{display:flex;flex-wrap:wrap;gap:8px}
.btn{border:1px solid rgba(242,239,234,.5);background:none;border-radius:999px;padding:9px 18px;min-height:44px;font:600 14px var(--wide);text-decoration:none;display:inline-flex;align-items:center;color:var(--ink);text-transform:lowercase}
.btn:hover{border-color:var(--ink);background:rgba(242,239,234,.06)}
.btn.pri{background:var(--rust);border-color:var(--rust)}
.btn.pri:hover{background:var(--glow);border-color:var(--glow)}
.btn.sm{min-height:36px;padding:6px 14px;font-size:13px}
.ask[hidden]{display:none}
.ask{border:1px solid var(--line);background:var(--panel);padding:16px;display:grid;gap:12px}
.msg{white-space:pre-wrap;font-size:15px;color:var(--body)}
.msg.me{color:var(--mut)}
.msg.me::before{content:"you  ";font:500 11px var(--mono);text-transform:uppercase;letter-spacing:.14em;color:var(--glow)}
.askrow{display:flex;gap:8px}
.askrow input{flex:1;font-size:15px;padding:10px 12px;border:1px solid var(--line);background:var(--bg);min-height:44px;color:var(--ink)}
.note{font:500 12px var(--mono);color:var(--mut)}
.foot{border-top:1px solid var(--line);max-width:1320px;margin:0 auto;padding:40px max(5vw,18px) 64px;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:48px}
.foot h2{font-size:clamp(28px,3vw,40px);margin-bottom:18px}
.foot ol{margin:0;padding:0;list-style:none;counter-reset:r}
.foot li{counter-increment:r;display:grid;grid-template-columns:2.4em 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--line);color:var(--body)}
.foot li::before{content:counter(r,decimal-leading-zero);font:900 italic 18px/1.4 var(--wide);font-stretch:125%;color:transparent;-webkit-text-stroke:1px var(--rust)}
.foot p{color:var(--body);max-width:52ch}.foot p b{color:var(--ink)}
@media(max-width:900px){.wrap{grid-template-columns:minmax(0,1fr);gap:18px}nav{position:static;display:flex;overflow-x:auto;gap:6px;padding-bottom:8px;max-height:none}nav button{flex:none;min-width:170px;border-left:0;border-bottom:2px solid transparent}nav button.on{border-bottom-color:var(--rust)}.foot,.facts{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.seg small{display:none}.count{text-align:left}.more{margin-left:0}.next{width:100%}}
@media(prefers-reduced-motion:reduce){.seg i em{transition:none}}
</style>
</head>
<body>
<header class="top">
  <div class="headrow">
    <div>
      <span class="kick">studio-hub &middot; homelab runbook</span>
      <h1>the build</h1>
      <p class="lede">From the first Micro Center run to the AI layer, one step at a time. Tick steps off, keep notes, and ask Claude when you get stuck. Your progress saves to your Claude account.</p>
    </div>
    <div class="count"><b id="cnt">0</b><span id="cntl">of 0 steps done</span></div>
  </div>
  <div class="rail" id="rail"></div>
  <div class="status"><button class="next" id="next">Next up</button><button class="btn sm" id="report">copy progress report</button><span id="repmsg" class="note"></span><span id="sync">Loading your progress…</span></div>
</header>
<main class="wrap">
  <nav id="nav" aria-label="Phases"></nav>
  <section class="phase" id="phase" aria-live="polite"></section>
</main>
<footer class="foot">
  <div><h2>rules that never change</h2><ol id="rules"></ol></div>
  <div><h2>the claude buttons</h2>
    <p><b>Ask Claude</b> answers right inside the step. It already knows your setup, the step, your notes and how far along you are.</p>
    <p><b>Open in a new Claude chat</b> starts a full conversation with the same context filled in. If it opens empty, use <b>Copy prompt</b> and paste it.</p>
    <p class="note">Plan updated Dec 4, 2026.</p></div>
</footer>
'''
h=h[:a]+NEW+h[b:]
reps=[
("$(\"#nav\").innerHTML=PH.map(p=>'<button data-ph=\"'+p.id+'\" class=\"'+(p.id===cur?\"on\":\"\")+'\"><span class=\"nm\">'",
 "$(\"#nav\").innerHTML=PH.map((p,i)=>'<button data-ph=\"'+p.id+'\" class=\"'+(p.id===cur?\"on\":\"\")+'\"><span class=\"no\">'+String(i+1).padStart(2,\"0\")+'</span><span class=\"nm\">'"),
("let h='<h2>'+esc(p.name)+'</h2>","const pi=PH.indexOf(p)+1;let h='<span class=\"kick\">'+String(pi).padStart(2,\"0\")+' / '+String(PH.length).padStart(2,\"0\")+' &middot; '+esc(p.short)+'</span><h2>'+esc(p.name.replace(/^[^:]*:\\s*/,\"\"))+'</h2>"),
("<div class=\"facts\"><div><b>Done when:</b> '+esc(p.done)+'</div><div><b>IT skills:</b> '","<div class=\"facts\"><div><b>done when</b>'+esc(p.done)+'</div><div><b>it skills</b>'"),
("'<b>Gate passed.</b> Phase 2 is complete, so every file has a copy. You can wipe.'","'<b>gate open</b> Phase 2 is complete: every file you kept has a copy in Backblaze. You can wipe.'"),
("'<b>Gate closed.</b> Finish all of Phase 2 before wiping anything. '","'<b>gate closed</b> Finish all of Phase 2 before wiping anything. '"),
("<span class=\"n\">'+s.n+'.</span>'","<span class=\"n\">'+String(s.n).padStart(2,\"0\")+'</span>'"),
("$(\"#next\").textContent=nx?\"Next up: \"+nx.t:\"All steps done\"","$(\"#next\").textContent=nx?nx.t:\"All steps done\""),
]
for x,y in reps:
    assert x in h, x[:60]
    h=h.replace(x,y)
open('/home/claude/runbook/index.html','w').write(h)
print("ok")
