W,H=1400,930
o=[]
def box(x,y,w,h,title,sub,fill="#fff",stroke="#d3d0c7",sw=2,r=14,ts=21,ss=17):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    if title: o.append(f'<text x="{x+22}" y="{y+38}" class="t" font-size="{ts}">{title}</text>')
    if sub: o.append(f'<text x="{x+22}" y="{y+66}" class="s" font-size="{ss}">{sub}</text>')
def arrow(d,both=False):
    o.append(f'<path d="{d}" fill="none" stroke="#b9b5aa" stroke-width="2" marker-end="url(#a)"{" marker-start=\"url(#a2)\"" if both else ""}/>')
def label(x,y,t,anchor="middle"):
    o.append(f'<text x="{x}" y="{y}" class="s" font-size="17" text-anchor="{anchor}">{t}</text>')
o.append('<text x="40" y="52" class="t" font-size="27">One always-on control node runs the business backend; a Linux node watches it</text>')
o.append('<text x="40" y="104" class="h" font-size="18">Sources</text>')
o.append('<text x="1030" y="104" class="h" font-size="18">Storage tiers (3-2-1)</text>')
src=[("Camera cards","SD slot on the dock"),("Legacy drives","historical cleanup"),("MacBook","remote access"),("Email","triage queue")]
for i,(a,b) in enumerate(src):
    y=125+i*112; box(40,y,250,92,a,b); arrow(f"M290 {y+46} L336 {y+46}")
# control node
box(340,125,640,440,None,None,fill="#eef4fc",stroke="#2f7de1",sw=3,r=16)
o.append('<text x="368" y="163" class="t" font-size="21">Control node: Mac mini M4, always on</text>')
inner=[("Ingest pipeline","launchd, on mount"),("Asset catalog","SQLite, SHA-256"),("Dedup + archive","verified copies"),("Backup verify","integrity checks"),("Hub agent","nightly jobs, alerts"),("Local LLM","naming, triage")]
for i,(a,b) in enumerate(inner):
    x=368+(i%2)*302; y=185+(i//2)*124
    box(x,y,276,100,a,b,fill="#eef4fc",stroke="#c9d3df")
tiers=[("Hot: Work SSD","active projects"),("Archive: DAS disk","verified masters"),("Backup: 2nd disk","separate drive in the dock"),("Offline: 3rd disk","monthly copy, stored away"),("Off-site: cloud","Backblaze, versioned")]
for i,(a,b) in enumerate(tiers):
    y=125+i*90; box(1030,y,330,80,None,None)
    o.append(f'<text x="1052" y="{y+34}" class="t" font-size="20">{a}</text><text x="1052" y="{y+60}" class="s" font-size="16">{b}</text>')
    arrow(f"M980 {y+40} L1026 {y+40}")
# bottom row
box(340,700,200,95,"Phone","alerts, approvals")
arrow("M440 569 L440 696",both=True); label(430,640,"Tailscale, hardware keys","end")
# services node
box(600,660,500,230,None,None,fill="#eef7ef",stroke="#3a9a5b",sw=3,r=16)
o.append('<text x="626" y="698" class="t" font-size="21">Services node: HP EliteDesk, Linux</text>')
svc=[("Monitoring","Uptime Kuma, Grafana"),("Push alerts","ntfy"),("Private Git","Forgejo"),("Config backup","nightly, to the Mac")]
for i,(a,b) in enumerate(svc):
    x=626+(i%2)*232; y=716+(i//2)*84
    o.append(f'<rect x="{x}" y="{y}" width="216" height="72" rx="12" fill="#eef7ef" stroke="#c6dccb" stroke-width="2"/>')
    o.append(f'<text x="{x+16}" y="{y+30}" class="t" font-size="18">{a}</text><text x="{x+16}" y="{y+55}" class="s" font-size="15">{b}</text>')
arrow("M790 569 L790 656",both=True); label(805,620,"health checks, heartbeat","start")
arrow("M600 760 L544 760"); label(571,722,"push","middle"); label(571,743,"alerts","middle")
# Claude
box(1140,700,220,95,"Claude","complex tasks")
arrow("M960 569 L960 600 L1250 600 L1250 696"); label(1105,590,"routes heavy work","middle")
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#b9b5aa"/></marker>
<marker id="a2" markerWidth="10" markerHeight="10" refX="2" refY="5" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#b9b5aa"/></marker></defs>
<style>.t{{font-family:Inter,Helvetica,Arial,sans-serif;font-weight:600;fill:#1d1d1b}}.s{{font-family:Inter,Helvetica,Arial,sans-serif;fill:#5f5d57}}.h{{font-family:Inter,Helvetica,Arial,sans-serif;font-weight:600;fill:#6b6963}}</style>
<rect width="{W}" height="{H}" fill="#fff"/>{"".join(o)}</svg>'''
open('/home/claude/diagram/diagram.svg','w').write(svg)
open('/home/claude/diagram/index.html','w').write(f'<html><body style="margin:0">{svg}</body></html>')
