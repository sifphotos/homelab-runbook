#!/usr/bin/env python3
"""studio-hub hardware + network topology. Writes topo.html (rendered to PNG by render.py)."""
import base64, html

W = 1800
BG, PANEL, LINE = "#0b0b0b", "#141312", "#2a2725"
INK, BODY, MUT = "#f2efea", "#d9d5ce", "#9a9690"
RUST, GLOW = "#b3381f", "#e06a52"
SILVER, SILVER_D = "#c9ccd0", "#8e9297"
POWER = "#6f6a64"

o = []
def add(s): o.append(s)
def esc(s): return html.escape(str(s))

def text(x, y, s, cls="b", size=18, anchor="start", fill=None, extra=""):
    f = f' fill="{fill}"' if fill else ""
    add(f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}"{f} {extra}>{esc(s)}</text>')

def rect(x, y, w, h, fill="none", stroke="none", sw=1, r=0, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d} {extra}/>')

def panel(x, y, w, h, kick, title, dashed=False):
    rect(x, y, w, h, PANEL, GLOW if dashed else LINE, 2, 18, "10 8" if dashed else None)
    text(x + 32, y + 44, kick, "k", 15, fill=GLOW if dashed else RUST)
    text(x + 32, y + 86, title, "h", 34)

# ---------------------------------------------------------------- illustrations
def g(x, y, s=1.0):
    add(f'<g transform="translate({x},{y}) scale({s})">')
def end(): add('</g>')

def ill_macmini(x, y, s=1.0):  # front view, silver
    g(x, y, s)
    rect(0, 0, 200, 72, "url(#alu)", "#7d8186", 1.5, 14)
    rect(4, 3, 192, 6, "#e6e8ea", r=3)
    for i in range(2): rect(26 + i * 18, 30, 6, 18, "#2b2d30", r=3)
    add('<circle cx="74" cy="39" r="2.4" fill="#e9fbe9"/><circle cx="92" cy="39" r="4" fill="#2b2d30"/>')
    end()

def ill_mount_with_mini(x, y, w, h):  # rack-mount panel holding the Mac mini, keystone at right
    rect(x, y, w, h, "url(#black)", "#000", 1.5, 6)
    for yy in (y + 18, y + h - 18):
        for xx in (x + 16, x + w - 16):
            add(f'<circle cx="{xx}" cy="{yy}" r="7" fill="{SILVER}" stroke="#666" stroke-width="1"/>')
    cw, ch = 220, h - 34
    cx = x + (w - cw) / 2
    rect(cx - 6, y + 14, cw + 12, ch + 6, "#050505", r=6)
    ill_macmini(cx + 10, y + 16 + (ch - 72 * 0.98) / 2, 1.0)
    rect(x + w - 62, y + h / 2 - 16, 26, 30, "#111", "#333", 1, 3)
    rect(x + w - 58, y + h / 2 - 10, 18, 16, RUST, r=2)

def ill_eero(x, y, s=1.0, back=True):
    g(x, y, s)
    add('<path d="M10,62 Q0,62 2,48 L14,14 Q18,2 34,2 L166,2 Q182,2 186,14 L198,48 Q200,62 190,62 Z" fill="url(#white)" stroke="#bdbdbd" stroke-width="1.5"/>')
    if back:
        rect(70, 26, 60, 26, "#e9e9e9", "#c8c8c8", 1, 4)
        rect(76, 31, 20, 16, "#6b6b6b", r=2); rect(104, 31, 20, 16, "#6b6b6b", r=2)
    else:
        add('<circle cx="100" cy="40" r="3" fill="#9fe3a2"/>')
    end()

def ill_sabrent(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 240, 134, "url(#black)", "#000", 1.5, 6)
    for i in range(2):
        yy = 8 + i * 46
        rect(8, yy, 224, 42, "#111", "#2c2c2c", 1, 3)
        rect(16, yy + 6, 54, 30, "#0c0c0c", "#2a2a2a", 1, 2)
        add(f'<circle cx="43" cy="{yy + 21}" r="6" fill="{SILVER}"/><text x="22" y="{yy + 25}" class="m" font-size="9" fill="{MUT}">{i + 1}</text>')
        for k in range(10): add(f'<circle cx="{120 + (k % 5) * 14}" cy="{yy + 14 + (k // 5) * 13}" r="1.6" fill="#333"/>')
    rect(8, 104, 224, 24, "#0e0e0e", "#2a2a2a", 1, 2)
    rect(16, 110, 18, 10, "#2b6fd6", r=1)
    rect(52, 113, 70, 4, "#000", r=1); rect(150, 113, 46, 4, "#000", r=1)
    text(87, 126, "CFAST", "m", 7, "middle", MUT); text(173, 126, "SD UHS-II", "m", 7, "middle", MUT)
    text(25, 99, "", "m", 7)
    end()

def ill_t7(x, y, s=1.0):  # top view, flat on the shelf
    g(x, y, s)
    rect(0, 0, 110, 66, "url(#gunmetal)", "#1f2023", 1.5, 10)
    rect(8, 8, 94, 50, "none", "#4a4c50", 1, 7)
    rect(96, 26, 10, 14, "#16171a", r=2)
    end()

def ill_pdu(x, y, w, h):
    rect(x, y, w, h, "url(#black)", "#000", 1.5, 4)
    for xx in (x + 14, x + w - 14):
        rect(xx - 6, y + h / 2 - 12, 12, 24, "#000", "#333", 1, 5)
    sx0 = x + w * 0.18
    rect(sx0, y + 6, 26, h - 12, "#1a0605", "#000", 1, 3)
    rect(sx0 + 4, y + 10, 18, h - 20, "#d8321f", r=2)
    for i in range(4):
        cx = x + w * 0.38 + i * w * 0.135
        ow = min(40, w * 0.1)
        rect(cx, y + 6, ow, h - 12, "#0d0d0d", "#2d2d2d", 1, 5)
        add(f'<rect x="{cx + ow * .28}" y="{y + h * .3}" width="3" height="{h * .22}" fill="#444"/><rect x="{cx + ow * .62}" y="{y + h * .3}" width="3" height="{h * .22}" fill="#444"/>')

def ill_brush(x, y, w, h):
    rect(x, y, w, h, "url(#alu)", "#7d8186", 1.5, 4)
    rect(x + 40, y + h / 2 - 10, w - 80, 20, "#1a1a1a", r=10)
    add(f'<line x1="{x + 46}" y1="{y + h / 2}" x2="{x + w - 46}" y2="{y + h / 2}" stroke="#3a3a3a" stroke-width="1.2" stroke-dasharray="2 2"/>')

def ill_ups(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 230, 92, "url(#black)", "#000", 1.5, 12)
    for i in range(7):
        cx = 16 + i * 30
        rect(cx, 20, 22, 30, "#0c0c0c", "#2c2c2c", 1, 5)
        add(f'<rect x="{cx + 6}" y="{27}" width="3" height="8" fill="#555"/><rect x="{cx + 13}" y="{27}" width="3" height="8" fill="#555"/>')
    add('<circle cx="30" cy="72" r="8" fill="#151515" stroke="#3a3a3a"/><circle cx="30" cy="72" r="2.5" fill="#53d36b"/>')
    rect(150, 66, 18, 10, "#111", "#333", 1, 2)
    end()

def ill_hp(x, y, s=1.0):  # HP mini, front
    g(x, y, s)
    rect(0, 0, 210, 46, "url(#black)", "#000", 1.5, 6)
    rect(0, 0, 210, 6, "#2a2a2a", r=3)
    for i in range(2): rect(18 + i * 22, 18, 14, 8, "#2b6fd6", r=1)
    rect(66, 18, 10, 8, "#222", r=3)
    add('<circle cx="92" cy="22" r="3" fill="#222"/><circle cx="188" cy="22" r="7" fill="#151515" stroke="#3a3a3a"/>')
    for k in range(16): add(f'<rect x="{112 + k * 4}" y="14" width="2" height="18" fill="#222"/>')
    end()

def ill_m2(x, y, s=1.0):  # 2230 drive on a 2230-to-2280 bracket
    g(x, y, s)
    rect(0, 6, 240, 34, "#1d3a24", "#0c1f12", 1, 3)       # bracket PCB
    add('<circle cx="232" cy="23" r="6" fill="#0b0b0b" stroke="#c8a64a" stroke-width="2"/>')
    for k in range(16): rect(-2, 9 + k * 1.9, 8, 1.2, "#d8b24a")
    rect(4, 0, 96, 46, "#121212", "#000", 1, 3)             # the 2230 drive
    add(f'<path d="M30,0 L100,0 L100,30 Z" fill="{RUST}" opacity=".9"/>')
    text(52, 40, "1TB 2230", "m", 9, "middle", INK)
    end()

def ill_hdd(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 100, 70, "url(#alu)", "#7d8186", 1.5, 6)
    add('<circle cx="42" cy="35" r="22" fill="none" stroke="#9a9ea3" stroke-width="2"/><circle cx="42" cy="35" r="4" fill="#9a9ea3"/>')
    end()

def ill_ram(x, y, s=1.0):
    g(x, y, s)
    for i in range(2):
        rect(0, i * 30, 150, 24, "#173d22", "#0c1f12", 1, 2)
        for k in range(4): rect(14 + k * 32, i * 30 + 5, 22, 12, "#111", r=1)
    end()

def ill_switch(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 170, 40, "url(#black)", "#000", 1.5, 5)
    for k in range(5):
        rect(16 + k * 28, 12, 20, 16, "#0c0c0c", "#3a3a3a", 1, 2)
        add(f'<circle cx="{20 + k * 28}" cy="8" r="1.6" fill="#53d36b"/>')
    end()

def ill_caldigit(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 140, 34, "url(#gunmetal)", "#1f2023", 1.5, 6)
    for k in range(4): rect(16 + k * 28, 13, 16, 7, "#0b0b0b", r=3)
    end()

def ill_nas(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 150, 130, "url(#black)", "#000", 1.5, 8)
    rect(10, 10, 130, 16, "#0d0d0d", "#2c2c2c", 1, 2)
    for k in range(4): rect(12 + k * 32, 34, 28, 86, "#101010", "#2a2a2a", 1, 3)
    end()

def ill_macbook(x, y, s=1.0):
    g(x, y, s)
    rect(14, 0, 152, 96, "#1c1d1f", "#5a5d62", 2, 7)
    rect(22, 8, 136, 80, "#0f1012", r=3)
    add('<path d="M0,100 L180,100 L172,110 L8,110 Z" fill="url(#alu)" stroke="#7d8186"/>')
    end()

def ill_cloud(x, y, s=1.0):
    g(x, y, s)
    add(f'<path d="M30,70 Q0,70 4,48 Q8,30 30,32 Q34,8 62,10 Q84,0 100,22 Q128,16 132,42 Q150,48 144,62 Q140,70 124,70 Z" fill="#1b1a19" stroke="{MUT}" stroke-width="2"/>')
    end()

def ill_das(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 120, 110, "url(#gunmetal)", "#1f2023", 1.5, 6)
    for k in range(4): rect(10, 10 + k * 24, 100, 18, "#141517", "#2c2e31", 1, 2)
    end()

def ill_gdrive(x, y, s=1.0):
    g(x, y, s)
    rect(0, 0, 70, 110, "url(#alu)", "#7d8186", 1.5, 5)
    for k in range(9): rect(10, 10 + k * 10, 50, 4, "#9a9ea3", r=2)
    end()

# ---------------------------------------------------------------- header
text(40, 70, "STUDIO-HUB · HARDWARE + NETWORK TOPOLOGY", "k", 18, fill=RUST)
text(36, 150, "the stack", "h", 92)
text(40, 196, "As built Dec 4, 2026, from the rack photo. Solid lines are live today; dashed outlines are planned.", "b", 21, fill=BODY)

# ---------------------------------------------------------------- row A: rack elevation + photo
AY = 240
panel(40, AY, 900, 900, "01 · RACK ELEVATION", "the rack, front view")
U = 74
rx, rw = 150, 470             # rack outer x and width
top = AY + 210                 # top of U8
# top plate + future items on it
text(rx + rw / 2, AY + 128, "TOP PLATE", "k", 12, "middle", MUT)
rect(rx + 160, AY + 146, 150, 44, "none", GLOW, 2, 8, "6 6")
ill_caldigit(rx + 165, AY + 152, 1.0)
add(f'<line x1="{rx}" y1="{top - 10}" x2="{rx + rw}" y2="{top - 10}" stroke="{SILVER}" stroke-width="8"/>')
# rails
for xx in (rx, rx + rw - 28):
    rect(xx, top - 14, 28, 8 * U + 40, "url(#rail)", "#7d8186", 1.5, 3)
    for k in range(8 * 3):
        add(f'<circle cx="{xx + 14}" cy="{top + 12 + k * (U / 3)}" r="4" fill="#5b5f64"/>')
add(f'<line x1="{rx}" y1="{top + 8 * U + 22}" x2="{rx + rw}" y2="{top + 8 * U + 22}" stroke="{SILVER}" stroke-width="8"/>')
for k in range(8):
    text(rx - 18, top + k * U + U / 2 + 6, f"U{8 - k}", "m", 14, "end", MUT)
ix, iw = rx + 28, rw - 56
# U8-U7 Mac mini mount
ill_mount_with_mini(ix - 22, top + 4, iw + 44, 2 * U - 8)
add(f'<path d="M{ix + iw + 4},{top + U} C{ix + iw + 70},{top + U + 30} {ix + iw + 60},{top + 2 * U + 34} {ix + iw - 140},{top + 2 * U + 34}" fill="none" stroke="{RUST}" stroke-width="5" stroke-linecap="round"/>')
# U6-U5 eero on shelf
add(f'<line x1="{ix}" y1="{top + 3 * U - 4}" x2="{ix + iw}" y2="{top + 3 * U - 4}" stroke="{SILVER}" stroke-width="5"/>')
ill_eero(ix + 80, top + 2 * U + 4, 1.05)
add(f'<path d="M{ix + 185},{top + 2 * U + 40} C{ix + 300},{top + 2 * U + 60} {ix + iw - 10},{top + 3 * U} {ix + iw + 40},{top + 4 * U + 40}" fill="none" stroke="#e8e8e8" stroke-width="3.5" stroke-linecap="round"/>')
rect(ix + 40, top + 3 * U + 6, 280, 62, "none", GLOW, 2, 8, "6 6")
ill_hp(ix + 60, top + 3 * U + 12, 1.15)
add(f'<line x1="{ix}" y1="{top + 4 * U - 4}" x2="{ix + iw}" y2="{top + 4 * U - 4}" stroke="{GLOW}" stroke-width="4" stroke-dasharray="8 6"/>')
# U4-U3 Sabrent + T7 on shelf
rect(ix - 6, top + 6 * U - 14, iw + 12, 10, "#111", "#000", 1, 2)
ill_sabrent(ix + 10, top + 4 * U + 6, 0.98)
ill_t7(ix + 268, top + 6 * U - 52, 1.0)
# U2 PDU, U1 brush
ill_pdu(ix - 22, top + 6 * U + 6, iw + 44, U - 12)
ill_brush(ix - 22, top + 7 * U + 6, iw + 44, U - 12)
# labels on the right
labs = [
    (top + U, "Mac mini M4 in rack mount", "Ethernet through the keystone"),
    (top + 2.5 * U, "eero 6 on a shelf", "inside the rack, both ports used"),
    (top + 3.5 * U, "HP EliteDesk (planned)", "its own shelf, between eero and Sabrent"),
    (top + 5 * U, "Sabrent DS-2BCR + T7 4TB", "ingest dock, Hot drive beside it"),
    (top + 6.5 * U, "4-outlet PDU", "lit switch, fed by the UPS"),
    (top + 7.5 * U, "brush panel", "cable pass-through"),
]
for yy, a, b in labs:
    add(f'<line x1="{rx + rw + 8}" y1="{yy}" x2="{rx + rw + 40}" y2="{yy}" stroke="{RUST}" stroke-width="2"/><circle cx="{rx + rw + 8}" cy="{yy}" r="4" fill="{RUST}"/>')
    text(rx + rw + 50, yy - 4, a, "t", 19)
    text(rx + rw + 50, yy + 20, b, "b", 15, fill=MUT)
text(rx + rw / 2, top + 8 * U + 62, "10-inch 8U open rack · M6 threaded rails · M6 x 14mm screws", "m", 14, "middle", MUT)
text(rx + 30, AY + 128 + 0, "", "m", 1)
add(f'<text x="{rx + rw + 50}" y="{AY + 174}" class="b" font-size="15" fill="{GLOW}">planned: CalDigit hub on the top plate</text>')
text(rx + rw / 2, top + 8 * U + 90, "Beside the rack: Wavlink 4-bay DAS (left) and the APC UPS", "m", 14, "middle", MUT)

# photo
panel(980, AY, 780, 900, "02 · AS BUILT", "your photo, Dec 4")
b64 = base64.b64encode(open("photo.jpg", "rb").read()).decode()
pw, ph = 560, 747
add(f'<clipPath id="pc"><rect x="{980 + (780 - pw) / 2}" y="{AY + 120}" width="{pw}" height="{ph}" rx="12"/></clipPath>')
add(f'<image href="data:image/jpeg;base64,{b64}" x="{980 + (780 - pw) / 2}" y="{AY + 120}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice" clip-path="url(#pc)"/>')

# ---------------------------------------------------------------- row B: topology
BY = AY + 940
BH = 920
panel(40, BY, 1720, BH, "03 · TOPOLOGY", "network, data and power")

def node(x, y, w, h, title, sub, draw=None, dashed=False, accent=False):
    rect(x, y, w, h, "#1a1917", GLOW if dashed else (RUST if accent else "#34302d"), 2.5 if (dashed or accent) else 1.5, 14, "8 6" if dashed else None)
    if draw: draw()
    text(x + 18, y + h - 42, title, "t", 19)
    text(x + 18, y + h - 18, sub, "b", 14, fill=GLOW if dashed else MUT)

def wire(d, kind, label=None, lx=None, ly=None, anchor="middle"):
    style = {"net": (GLOW, 4, None), "data": (BODY, 3, None), "power": (POWER, 5, None),
             "ts": (GLOW, 3, "2 7"), "future": (GLOW, 3, "10 8"), "fdata": (BODY, 2.5, "10 8"),
             "usb": (BODY, 2, "4 5")}[kind]
    c, w, dash = style
    da = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"{da} stroke-linecap="round" stroke-linejoin="round"/>')
    if label:
        tw = len(label) * 7.6 + 16
        bx = lx - tw / 2 if anchor == "middle" else (lx - 8 if anchor == "start" else lx - tw + 8)
        rect(bx, ly - 15, tw, 22, "#141312", r=4)
        text(lx, ly + 1, label, "m", 12.5, anchor, c if kind not in ("power",) else "#b3ada6")

X1, X2, X3, X4 = 80, 450, 830, 1300
NW = 300
R = [BY + 130, BY + 330, BY + 530, BY + 730]
NH = 150
# wires first, so cards sit on top
gy12 = (R[0] + NH + R[1]) / 2          # gap between rows 1 and 2
wire(f"M{X1 + NW if False else X1 + 300},{R[0] + 75} L{X2},{R[0] + 75}", "net")
wire(f"M{X2 + 300},{R[0] + 75} L{X3},{R[0] + 75}", "net")
wire(f"M{X1 + 150},{R[0] + NH} L{X1 + 150},{R[1]}", "net")
gy23 = (R[1] + NH + R[2]) / 2
wire(f"M{X1 + 300},{R[2] + 75} L{X2 - 35},{R[2] + 75} L{X2 - 35},{gy23} L{X3 - 35},{gy23} L{X3 - 35},{R[1] + 110} L{X3},{R[1] + 110}", "ts")
wire(f"M{X2 + 150},{R[0] + NH} L{X2 + 150},{R[1]}", "future")
wire(f"M{X2 + 150},{R[1] + NH} L{X2 + 150},{R[2]}", "future")
wire(f"M{X3 + 360},{R[0] + 75} L{X4},{R[0] + 75}", "data")
wire(f"M{X3 + 360},{R[1] + 75} L{X4},{R[1] + 75}", "data")
wire(f"M{X3 + 360},{R[1] + 130} L{X4 - 40},{R[1] + 130} L{X4 - 40},{R[2] + 75} L{X4},{R[2] + 75}", "usb")
wire(f"M{X3 + 180},{R[1] + NH} L{X3 + 180},{R[2]}", "fdata")
wire(f"M{X1 + 300},{R[3] + 75} L{X2},{R[3] + 75}", "power")
wire(f"M{X2 + 300},{R[3] + 75} L{X3},{R[3] + 75}", "power")
def tag(x, y, s, c=MUT, anchor="middle"):
    tw = len(s) * 7.6 + 16
    bx = x - tw / 2 if anchor == "middle" else x - 8
    rect(bx, y - 15, tw, 22, PANEL, r=4); text(x, y + 1, s, "m", 12.5, anchor, c)
# cards
node(X1, R[0], NW, NH, "home network", "ISP modem + eero mesh", lambda: ill_cloud(X1 + 18, R[0] + 10, 0.72))
node(X1, R[1], NW, NH, "WD EX4100 NAS", "4-bay · ~9TB also in B2", lambda: ill_nas(X1 + 18, R[1] + 10, 0.55))
node(X1, R[2], NW, NH, "MacBook Pro M3 Max", "edits locally · Tailscale", lambda: ill_macbook(X1 + 18, R[2] + 14, 0.55))
node(X1, R[3], NW, NH, "wall outlet", "120V", lambda: (rect(X1 + 22, R[3] + 18, 46, 62, "#e9e6e0", "#bdb9b2", 1.5, 6), rect(X1 + 34, R[3] + 30, 6, 14, "#555", r=1), rect(X1 + 50, R[3] + 30, 6, 14, "#555", r=1), add(f'<circle cx="{X1 + 45}" cy="{R[3] + 58}" r="4" fill="#555"/>')))
node(X2, R[0], NW, NH, "eero 6 (in rack)", "Wi-Fi 6 · 2 gigabit ports", lambda: ill_eero(X2 + 18, R[0] + 16, 0.8))
node(X2, R[1], NW, NH, "5-port gigabit switch", "planned · port for the HP", lambda: ill_switch(X2 + 18, R[1] + 22, 0.9), dashed=True)
node(X2, R[2], NW, NH, "HP EliteDesk · studio-svc", "planned · own shelf in the rack", lambda: ill_hp(X2 + 18, R[2] + 26, 0.95), dashed=True)
node(X2, R[3], NW, NH, "APC BN650M1 UPS", "USB to Mac mini: safe shutdown", lambda: ill_ups(X2 + 18, R[3] + 16, 0.6))
node(X3, R[0], 360, R[1] + NH - R[0], "Mac mini M4 · studio-hub", "always on · control node", lambda: (ill_macmini(X3 + 40, R[0] + 40, 1.4), [text(X3 + 22, R[0] + 190 + k * 26, t, "m", 13.5, fill=BODY) for k, t in enumerate(["hub agent · backups (planned)", "legacy-drive catalog (next)", "UPS-aware · Tailscale", "Projects + Handoff (planned)"])]), accent=True)
node(X3, R[2], 360, NH, "CalDigit Element Hub", "planned · TB4, top plate", lambda: ill_caldigit(X3 + 18, R[2] + 26, 0.8), dashed=True)
node(X3, R[3], 360, NH, "4-outlet PDU (in rack)", "powers Mac mini, Sabrent, eero", lambda: ill_pdu(X3 + 18, R[3] + 22, 320, 40))
node(X4, R[0], 400, NH, "Sabrent DS-2BCR", "2 bays · CFast · SD UHS-II", lambda: ill_sabrent(X4 + 18, R[0] + 12, 0.56))
node(X4, R[1], 400, NH, "Samsung T7 4TB · Hot", "active projects", lambda: ill_t7(X4 + 18, R[1] + 20, 0.6))
node(X4, R[2], 400, NH, "Wavlink DAS (beside rack)", "4-bay · read-only catalog · + G-Drive", lambda: (ill_das(X4 + 18, R[2] + 10, 0.42), ill_gdrive(X4 + 80, R[2] + 10, 0.42)))
LX, LY = X4, R[3]
rect(LX, LY, 400, NH, "#1a1917", "#34302d", 1.5, 14)
leg = [("net", "network (Ethernet)"), ("ts", "Tailscale, from anywhere"), ("data", "USB data"), ("power", "power"), ("future", "planned")]
for i, (k, lab) in enumerate(leg):
    yy = LY + 24 + i * 26
    wire(f"M{LX + 20},{yy} L{LX + 80},{yy}", k)
    text(LX + 94, yy + 5, lab, "b", 14, fill=BODY)
tag((X1 + 300 + X2) / 2, R[0] + 52, "white", GLOW)
tag((X2 + 300 + X3) / 2, R[0] + 52, "red Cat6", GLOW)
tag(X1 + 160, gy12 + 5, "LAN", GLOW, "start")
tag((X2 + 300 + X3 - 35) / 2, gy23 + 5, "Tailscale", GLOW)
tag(X2 + 160, gy12 + 5, "eero port", GLOW, "start")
tag(X2 + 160, gy23 - 14 if False else gy23 + 5, "Ethernet", GLOW, "start")
tag((X3 + 360 + X4) / 2, R[0] + 52, "USB-C 10Gb/s", BODY)
tag((X3 + 360 + X4) / 2, R[1] + 52, "USB-C 10Gb/s", BODY)
tag(X4 - 30, (R[1] + NH + R[2]) / 2 + 30, "read-only", BODY, "start") if False else None
tag(X3 + 190, (R[1] + NH + R[2]) / 2 + 5, "Thunderbolt 4", BODY, "start")
tag((X1 + 300 + X2) / 2, R[3] + 52, "AC", "#b3ada6")
tag((X2 + 300 + X3) / 2, R[3] + 52, "battery", "#b3ada6")

# ---------------------------------------------------------------- row C: spec cards
CY = BY + BH + 40
panel(40, CY, 1720, 940, "04 · SPECS", "what each part is")
cards = [
    ("Mac mini M4 · studio-hub", lambda x, y: ill_macmini(x + 50, y + 40, 1.4),
     ["Apple M4: 10-core CPU, 10-core GPU", "16GB unified memory · 256GB SSD", "3x Thunderbolt 4 (rear)", "2x USB-C 10Gb/s (front) · HDMI", "Gigabit Ethernet · Wi-Fi 6E"]),
    ("Mac mini rack mount (dock)", lambda x, y: ill_mount_with_mini(x + 20, y + 22, 360, 120),
     ["Front panel holds the mini, ports out", "Ethernet keystone pass-through", "Top of the rack (about 2U)", "Mac mini cools front to back"]),
    ("eero 6", lambda x, y: ill_eero(x + 90, y + 40, 1.1),
     ["Wi-Fi 6, dual-band (AX1800)", "2x gigabit Ethernet ports", "Built-in Zigbee smart home hub", "In the rack on a shelf", "Both ports in use today"]),
    ("Sabrent DS-2BCR", lambda x, y: ill_sabrent(x + 80, y + 14, 1.0),
     ["2 bays: 3.5\" or 2.5\" SATA, hot-swap", "RAID 0 / 1 / JBOD / single", "CFast 2.0 up to 550 MB/s", "SD UHS-II up to 270 MB/s", "USB-C 10Gb/s · 12V 4A adapter"]),
    ("Samsung T7 4TB · Hot", lambda x, y: ill_t7(x + 125, y + 40, 1.35),
     ["Portable NVMe SSD", "USB 3.2 Gen 2 (10Gb/s)", "Up to 1,050 MB/s read", "Active projects tier", "Lies flat beside the Sabrent"]),
    ("4-outlet 10\" PDU", lambda x, y: ill_pdu(x + 20, y + 52, 360, 56),
     ["1U, 10-inch rack", "4 AC outlets", "Lit master on/off switch", "Plugged into a UPS battery outlet"]),
    ("APC Back-UPS BN650M1", lambda x, y: ill_ups(x + 85, y + 30, 1.0),
     ["650VA / 360W, standby UPS", "7 outlets: 5 battery + surge, 2 surge", "USB to the Mac mini: safe shutdown", "Beside the rack (no 10\" UPS exists)", "Battery test, then maybe new battery"]),
    ("Rack + brush panel", lambda x, y: (ill_brush(x + 20, y + 30, 360, 50), add(f'<line x1="{x + 20}" y1="{y + 116}" x2="{x + 380}" y2="{y + 116}" stroke="{SILVER}" stroke-width="8"/>')),
     ["10-inch 8U open frame, silver", "10.45 W x 9.45 D x 16.65 H in", "Threaded M6 rails, M6 x 14mm screws", "1U brush panel at the bottom", "Top plate: CalDigit hub later"]),
]
cw, chh = 400, 375
for i, (name, draw, specs) in enumerate(cards):
    cx = 72 + (i % 4) * (cw + 20)
    cy = CY + 120 + (i // 4) * (chh + 20)
    rect(cx, cy, cw, chh, "#1a1917", "#34302d", 1.5, 14)
    rect(cx + 1, cy + 1, cw - 2, 150, "#201e1c", r=13)
    draw(cx, cy)
    text(cx + 20, cy + 186, name, "t", 19)
    for k, sline in enumerate(specs):
        text(cx + 20, cy + 218 + k * 28, sline, "b", 15, fill=BODY)

# ---------------------------------------------------------------- row D: future HP
DY = CY + 980
panel(40, DY, 1720, 560, "05 · PLANNED (SIDE B)", "studio-svc: the HP, next", dashed=True)
fx, fy = 80, DY + 130
rect(fx, fy, 520, 390, "#1a1917", GLOW, 2, 14, "8 6")
ill_hp(fx + 60, fy + 40, 1.9)
text(fx + 24, fy + 180, "HP EliteDesk 800 G3 Mini", "t", 22)
for k, sline in enumerate(["Intel Core i3 (6th/7th gen), 35W", "8GB DDR4 today → 32GB (2 x 16GB) later", "Ubuntu Server + Docker", "Uptime Kuma, ntfy, Forgejo, Grafana", "Own shelf between the eero and Sabrent", "Needs the 5-port switch (eero is full)"]):
    text(fx + 24, fy + 216 + k * 28, sline, "b", 15, fill=BODY)
sx = fx + 560
rect(sx, fy, 540, 185, "#1a1917", GLOW, 2, 14, "8 6")
ill_m2(sx + 24, fy + 30, 1.6)
text(sx + 24, fy + 130, "boot: DATO ARES ARS430 1TB", "t", 19)
text(sx + 24, fy + 158, "M.2 2230 NVMe on a 2230-to-2280 bracket · Gen4 drive, runs at Gen3 x4", "b", 13.5, fill=BODY)
rect(sx, fy + 205, 540, 185, "#1a1917", GLOW, 2, 14, "8 6")
ill_hdd(sx + 24, fy + 225, 1.0)
text(sx + 150, fy + 250, "storage: 500GB 2.5\" HDD", "t", 19)
text(sx + 150, fy + 280, "The HP's original drive, kept in its SATA bay", "b", 14, fill=BODY)
text(sx + 150, fy + 304, "for local Docker backups (or removed)", "b", 14, fill=BODY)
text(sx + 150, fy + 340, "NVMe can't go in this bay: SATA only", "b", 14, fill=MUT)
tx = sx + 580
rect(tx, fy, 520, 390, "#1a1917", "#34302d", 1.5, 14)
text(tx + 24, fy + 44, "TO BUY", "k", 14, fill=RUST)
ill_ram(tx + 24, fy + 64, 1.0)
text(tx + 200, fy + 84, "32GB DDR4-2400 SO-DIMM", "t", 17)
text(tx + 200, fy + 108, "2 x 16GB, still to buy", "b", 14, fill=BODY)
ill_m2(tx + 24, fy + 150, 0.62)
text(tx + 200, fy + 168, "HEFIX 2230 → 2280 bracket", "t", 17)
text(tx + 200, fy + 192, "B0H3F8DM55 · about $7 · Prime", "b", 14, fill=BODY)
ill_switch(tx + 24, fy + 240, 0.95)
text(tx + 200, fy + 256, "5-port gigabit switch", "t", 17)
text(tx + 200, fy + 280, "unmanaged is fine; goes on the PDU", "b", 14, fill=BODY)
ill_caldigit(tx + 24, fy + 322, 1.1)
text(tx + 200, fy + 336, "CalDigit Element Hub", "t", 17)
text(tx + 200, fy + 360, "Thunderbolt 4, top plate", "b", 14, fill=BODY)

H = DY + 560 + 70
text(40, H - 30, "Specs from the makers' pages and our build notes. Rack heights are approximate.", "m", 14, fill=MUT)

defs = f'''<defs>
<linearGradient id="alu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4e6e8"/><stop offset=".55" stop-color="#c3c6ca"/><stop offset="1" stop-color="#9da1a6"/></linearGradient>
<linearGradient id="rail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9da1a6"/><stop offset=".5" stop-color="#dfe1e3"/><stop offset="1" stop-color="#a4a8ad"/></linearGradient>
<linearGradient id="black" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a2a"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient>
<linearGradient id="gunmetal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4d52"/><stop offset="1" stop-color="#23252a"/></linearGradient>
<linearGradient id="white" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dcdcdc"/></linearGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .05 0"/></filter>
</defs>'''
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}
<rect width="{W}" height="{H}" fill="{BG}"/>{"".join(o)}<rect width="{W}" height="{H}" filter="url(#grain)" pointer-events="none"/></svg>'''
page = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>studio-hub topology</title><style>
@font-face{{font-family:Archivo;src:url(archivo-latin-wdth-italic.woff2) format("woff2");font-style:italic;font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:Archivo;src:url(archivo-latin-wdth-normal.woff2) format("woff2");font-style:normal;font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:JBM;src:url(jetbrains-mono-latin-500-normal.woff2) format("woff2")}}
body{{margin:0;background:{BG}}}
.h{{font-family:Archivo;font-style:italic;font-weight:900;font-stretch:125%;fill:{INK};text-transform:lowercase}}
.t{{font-family:Archivo;font-weight:700;fill:{INK}}}
.b{{font-family:Archivo;font-weight:400;fill:{BODY}}}
.k{{font-family:JBM;letter-spacing:.14em}}
.m{{font-family:JBM;fill:{MUT}}}
</style></head><body>{svg}</body></html>'''
open("topo.html", "w").write(page)
print("H", H)
