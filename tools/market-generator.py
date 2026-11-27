#!/usr/bin/env python3
"""Generates assets/hq.svg: an isometric cutaway 'grocery store' at 1920x1074."""
import json, math, random, sys

random.seed(7)
VW, VH = 1920, 1074
S = 23.0
C = math.cos(math.radians(30))
OX, OY = 1040.0, 655.0
W, D, H = 27.0, 9.0, 7.0  # building size (3 rooms x 9), floor height

out = []
def add(s): out.append(s)

YOFF = 0.0
def P(x, y, z):
    y += YOFF
    return (OX + (x - y) * C * S, OY + (x + y) * 0.5 * S - z * S)

def pts(*ps):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in ps)

def poly(ps, fill, stroke=None, sw=1, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    add(f'<polygon points="{pts(*ps)}" fill="{fill}"{st} {extra}/>')

def quad_x(x, y0, y1, z0, z1):  # face at constant x (normal +x)
    return [P(x, y0, z0), P(x, y1, z0), P(x, y1, z1), P(x, y0, z1)]
def quad_y(y, x0, x1, z0, z1):  # face at constant y (normal +y)
    return [P(x0, y, z0), P(x1, y, z0), P(x1, y, z1), P(x0, y, z1)]
def quad_z(z, x0, x1, y0, y1):
    return [P(x0, y0, z), P(x1, y0, z), P(x1, y1, z), P(x0, y1, z)]

def box(x, y, z, w, d, h, top, fy, fx, stroke=None, sw=1, cls=""):
    if cls: add(f'<g class="{cls}">')
    poly(quad_y(y + d, x, x + w, z, z + h), fy, stroke, sw)
    poly(quad_x(x + w, y, y + d, z, z + h), fx, stroke, sw)
    poly(quad_z(z + h, x, x + w, y, y + d), top, stroke, sw)
    if cls: add('</g>')

def line(a, b, col, sw=2, extra=""):
    add(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" {extra}/>')

def circ(c, r, fill, extra=""):
    add(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>')

def text_on_y(x, y, z, txt, size, fill, anchor="start", extra=""):
    """Text painted on a wall of constant y, reading along +x."""
    px, py = P(x, y, z)
    add(f'<text transform="matrix({C:.4f},0.5,0,1,{px:.1f},{py:.1f})" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{txt}</text>')

def text_on_x(x, y, z, txt, size, fill, anchor="start", extra=""):
    """Text painted on a wall of constant x, reading along -y."""
    px, py = P(x, y, z)
    add(f'<text transform="matrix({C:.4f},-0.5,0,1,{px:.1f},{py:.1f})" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{txt}</text>')

def ellipse_iso(cx, cy, z, r, fill, extra=""):
    p = P(cx, cy, z)
    add(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="{r*S*C*1.15:.1f}" ry="{r*S*0.66:.1f}" fill="{fill}" {extra}/>')

# palette
NIGHT = "#23402F"; NAVY = "#2F5A3F"; NAVY2 = "#3D7350"
GOLD = "#F2B33D"; GOLD2 = "#FFE29A"; CREAM = "#F7EBCB"; MAPLE = "#D7263D"
WALL_B = "#F6E9CF"; WALL_L = "#E8D5AE"; FLOOR = "#C9925E"
SLAB_T = "#8C5A3A"; SLAB_Y = "#6E4529"; SLAB_X = "#55341F"

add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}" width="{VW}" height="{VH}" font-family="JetBrains Mono, Menlo, monospace">')
add('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#7CCBEA"/><stop offset=".6" stop-color="#BFE7F3"/><stop offset="1" stop-color="#FFF1D2"/>
</linearGradient>
<linearGradient id="aur" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#3EE6B0" stop-opacity="0"/><stop offset=".3" stop-color="#3EE6B0" stop-opacity=".55"/>
 <stop offset=".65" stop-color="#5BC8E3" stop-opacity=".45"/><stop offset="1" stop-color="#E3B95B" stop-opacity="0"/>
</linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#9BCB7E"/><stop offset="1" stop-color="#5E9A57"/>
</linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="#F4D98E" stop-opacity=".55"/><stop offset="1" stop-color="#F4D98E" stop-opacity="0"/>
</radialGradient>
<radialGradient id="cool" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="#5BC8E3" stop-opacity=".35"/><stop offset="1" stop-color="#5BC8E3" stop-opacity="0"/>
</radialGradient>
<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<style>
.tw{animation:tw 3s ease-in-out infinite}
@keyframes tw{50%{opacity:.25}}
.aur{animation:aur 14s ease-in-out infinite alternate;transform-origin:50% 30%}
@keyframes aur{to{transform:translateX(60px) scaleY(1.15);opacity:.7}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.7s steps(2) infinite .4s}
.led3{animation:led .9s steps(2) infinite .2s}
@keyframes led{50%{opacity:.15}}
.bob{animation:bob 3.2s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-14px)}}
.prop{animation:led .12s steps(2) infinite}
.belt{animation:belt 6s linear infinite}
@keyframes belt{from{transform:translate(0,0)}to{transform:translate(__BX__px,__BY__px)}}
.b2{animation-delay:-2s}.b3{animation-delay:-4s}
.steam{animation:steam 2.6s ease-in-out infinite}
@keyframes steam{0%{opacity:0;transform:translateY(6px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-16px)}}
.snow{animation:snow linear infinite}
@keyframes snow{from{transform:translateY(-80px)}to{transform:translateY(1150px)}}
.arm{animation:arm 3s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}
@keyframes arm{50%{transform:rotate(-14deg)}}
.code{animation:code 4s steps(6) infinite}
@keyframes code{0%{clip-path:inset(0 100% 0 0)}80%,100%{clip-path:inset(0 0 0 0)}}
.tail{animation:tail 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:0 100%}
@keyframes tail{50%{transform:rotate(18deg)}}
.rbt{animation:rbt 9s ease-in-out infinite alternate}
@keyframes rbt{to{transform:translate(__RX__px,__RY__px)}}
.cloud{animation:cloud 60s linear infinite alternate}
@keyframes cloud{to{transform:translateX(140px)}}
@media (prefers-reduced-motion: reduce){*{animation:none!important}}
</style>'''.replace('__BX__',f'{15*C*S:.1f}').replace('__BY__',f'{15*0.5*S:.1f}').replace('__RX__',f'{10*C*S:.1f}').replace('__RY__',f'{10*0.5*S:.1f}'))

# ---------- sky ----------
add(f'<rect width="{VW}" height="{VH}" fill="url(#sky)"/>')
for i in range(0):
    x, y = random.uniform(0, VW), random.uniform(0, 640)
    r = random.choice([0.8, 1, 1.2, 1.6, 2.1])
    d = random.uniform(0, 3)
    add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#F7EBCB" opacity="{random.uniform(.35,.95):.2f}" class="tw" style="animation-delay:-{d:.1f}s"/>')
# aurora
add('<g filter="url(#blur)" opacity="0">')
add('<path class="aur" d="M-80 260 C 220 120, 420 330, 700 200 S 1180 90, 1450 230 S 1850 170, 2000 120 L 2000 230 C 1800 280, 1600 330, 1450 330 S 1000 200, 700 300 S 220 230, -80 360 Z" fill="url(#aur)"/>')
add('<path class="aur" style="animation-delay:-6s" d="M-80 150 C 300 60, 520 220, 860 120 S 1400 40, 2000 60 L 2000 120 C 1500 120, 1300 170, 900 190 S 300 140, -80 220 Z" fill="url(#aur)" opacity=".6"/>')
add('</g>')
# moon
add('<circle cx="1700" cy="150" r="120" fill="#FFE9A8" opacity=".45"/><circle cx="1700" cy="150" r="58" fill="#FFD25E"/>')
for (cx_, cy_, sc_, dl) in [(300, 120, 1.0, 0), (900, 80, .8, -20), (1350, 230, 1.2, -40), (560, 300, .7, -10)]:
    add(f'<g class="cloud" style="animation-delay:{dl}s"><g transform="translate({cx_},{cy_}) scale({sc_})" fill="#FFFFFF" opacity=".92"><ellipse cx="0" cy="0" rx="70" ry="26"/><ellipse cx="-38" cy="-14" rx="34" ry="26"/><ellipse cx="22" cy="-24" rx="40" ry="32"/></g></g>')

# ---------- distant skyline with CN Tower ----------
HZ = 700
add('<g fill="#A8CFC0">')
x = -20
random.seed(11)
while x < VW + 40:
    w = random.randint(40, 110); h = random.randint(50, 190)
    if 200 < x < 560: h += 60
    add(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h+10}"/>')
    x += w - random.randint(0, 12)
add('</g>')
# window lights
random.seed(12)
add('<g fill="#FFFFFF">')
for i in range(140):
    add(f'<rect x="{random.randint(0,VW)}" y="{random.randint(HZ-180,HZ-10)}" width="3" height="4" opacity="{random.uniform(.2,.7):.2f}"/>')
add('</g>')
# CN Tower
cx = 380
add('<g fill="#93BCAE">')
add(f'<polygon points="{cx-30},{HZ} {cx-7},{HZ-330} {cx+7},{HZ-330} {cx+30},{HZ}"/>')
add(f'<ellipse cx="{cx}" cy="{HZ-335}" rx="30" ry="13"/><rect x="{cx-24}" y="{HZ-352}" width="48" height="20" rx="8"/>')
add(f'<rect x="{cx-9}" y="{HZ-400}" width="18" height="50"/><ellipse cx="{cx}" cy="{HZ-402}" rx="13" ry="6"/>')
add(f'<polygon points="{cx-3},{HZ-402} {cx},{HZ-520} {cx+3},{HZ-402}"/>')
add('</g>')
add(f'<rect x="{cx-24}" y="{HZ-345}" width="48" height="3" fill="{GOLD}" opacity=".8"/>')
add(f'<circle cx="{cx}" cy="{HZ-520}" r="4" fill="{MAPLE}" class="led"/>')
add(f'<circle cx="{cx}" cy="{HZ-520}" r="12" fill="{MAPLE}" opacity=".25" class="led"/>')

# snowy ground
add(f'<rect x="0" y="{HZ}" width="{VW}" height="{VH-HZ}" fill="url(#ground)"/>')
add(f'<path d="M0 {HZ} Q 480 {HZ-18} 960 {HZ} T 1920 {HZ} V {HZ+40} H 0 Z" fill="#B5DA92" opacity=".7"/>')

# ---------- iso plaza under the building ----------
GX0, GX1, GY0, GY1 = -6.0, 33.0, -12.5, 16.0
box(GX0, GY0, -1.4, GX1 - GX0, GY1 - GY0, 1.0, "#ECE3D0", "#CDBF9F", "#B3A483")
# snow texture: light paths
poly(quad_z(-0.399, 6, 9.5, 9, GY1), "#DCCFB2")        # path to café door
poly(quad_z(-0.399, GX0, GX1, 12.2, 13.6), "#D3C5A6")   # sidewalk band
# trees
def tree(x, y, sc=1.0):
    box(x - .3, y - .3, -0.4, .6, .6, 1.0 * sc, "#5A3D2B", "#4A3122", "#3A271B")
    for i, (r, z, h) in enumerate([(1.6, .5, 1.8), (1.25, 1.8, 1.6), (.85, 3.0, 1.5)]):
        r *= sc; z *= sc; h *= sc
        b = P(x, y, z - .4); t = P(x, y, z + h - .4)
        l = (b[0] - r * S * 1.0, b[1]); rr = (b[0] + r * S * 1.0, b[1])
        add(f'<polygon points="{pts(l, t, rr)}" fill="#3E8E4F"/>')
        add(f'<polygon points="{pts(t, rr, (b[0], b[1] + r*S*.35))}" fill="#2F7340"/>')
        add(f'<polygon points="{pts((t[0]-r*S*.45, t[1]+h*S*.45), t, (t[0]+r*S*.45, t[1]+h*S*.45))}" fill="#6FBF6B"/>')
for (tx, ty, sc) in [(-4, -10, 1.1), (-4.5, -4, 1.0), (-4, 6, 1.15), (31, -9, 1.0), (31.5, -2.5, .9), (31, 5, 1.05)]:
    tree(tx, ty, sc)

# ---------- building ----------
def slab(z, t=0.7):
    box(0, 0, z - t, W, D, t, SLAB_T, SLAB_Y, SLAB_X, stroke=GOLD, sw=1.2)
    # snow on the front edge
    poly([P(0, D, z), P(W, D, z), P(W, D + .25, z - .15), P(0, D + .25, z - .15)], "#FFFFFF")

def room_shell(x0, z0, label=None, wallb=WALL_B, walll=WALL_L, floor=FLOOR):
    x1 = x0 + 9
    poly(quad_z(z0, x0, x1, 0, D), floor)
    # floor tiles
    for i in range(1, 9):
        line(P(x0 + i, 0, z0), P(x0 + i, D, z0), "#B57F4E", 1)
    for j in range(1, 9):
        line(P(x0, j, z0), P(x1, j, z0), "#B57F4E", 1)
    poly(quad_y(0, x0, x1, z0, z0 + H), wallb)
    poly(quad_x(x0, 0, D, z0, z0 + H), walll)
    # skirting + ceiling light strip
    poly(quad_y(0.01, x0, x1, z0, z0 + .25), "#7A5236")
    line(P(x0, 0, z0 + H - .05), P(x1, 0, z0 + H - .05), GOLD, 1.5, 'opacity=".6"')
    line(P(x0, 0, z0 + H - .05), P(x0, D, z0 + H - .05), GOLD, 1.5, 'opacity=".6"')
    if label:
        # little door-plate label on the back wall, top-left
        poly(quad_y(0.02, x0 + .5, x0 + 4.2, z0 + H - 1.25, z0 + H - .45), NIGHT, GOLD, 1)
        text_on_y(x0 + .75, 0.03, z0 + H - 1.0, label, 13, GOLD2)

def partition(x, z0):
    # visible top of the wall (thickness .3)
    poly(quad_z(z0 + H, x - .3, x, 0, D), "#E3D0A6")
    poly(quad_y(D, x - .3, x, z0, z0 + H), "#D3BD8F")

def pillar(x, y, z0):
    box(x - .35, y - .35, z0, .7, .7, H, "#2F7A4E", "#25603D", "#1C4A2F", stroke=GOLD, sw=.8)

# ===== FIRST FLOOR (back tier) =====
YOFF = -D
box(0, 0, 0, W, D, H, SLAB_T, SLAB_Y, SLAB_X, stroke=GOLD, sw=1.2)
Z = H
# --- Room D: staff room (about) ---
room_shell(0, Z, "~/about")
# lockers on left wall
for i in range(3):
    box(0.05, 0.6 + i * 1.25, Z, .9, 1.15, 4.6, "#2F7A4E", "#25603D", "#1C4A2F", stroke=GOLD, sw=.6)
    circ(P(0.96, 1.0 + i * 1.25, Z + 2.4), 2, GOLD2)
# certificate frame + schedule board on back wall
poly(quad_y(0.02, 2.2, 4.4, Z + 3.4, Z + 5.4), CREAM, GOLD, 2)
text_on_y(3.3, 0.03, Z + 4.75, "FOOD", 11, NAVY, "middle", 'font-weight="600"')
text_on_y(3.3, 0.03, Z + 4.25, "HANDLER", 9, NAVY, "middle", 'font-weight="600"')
circ(P(3.3, 0.03, Z + 3.8), 6, MAPLE)
poly(quad_y(0.02, 5.0, 8.4, Z + 2.8, Z + 5.6), "#23402F", GOLD, 1.4)
text_on_y(6.7, 0.03, Z + 5.1, "SHIFTS", 12, GOLD2, "middle", 'letter-spacing="2"')
for r in range(4):
    for c in range(5):
        on = (r + c) % 3 != 0
        poly(quad_y(0.03, 5.3 + c * .62, 5.8 + c * .62, Z + 4.4 - r * .45, Z + 4.7 - r * .45), "#3EE6B0" if on else NAVY2, None, 1, 'opacity=".75"')
# table, chairs, kettle, apron on hook
ellipse_iso(4.5, 5.2, Z + .02, 2.6, "#E07A5F")
box(3.2, 4.2, Z, 2.8, 1.8, 1.5, "#E3B95B", "#4A3A2A", "#3A2D20")
for (cx_, cy_) in [(2.3, 4.8), (6.4, 4.8)]:
    box(cx_, cy_, Z, .8, .8, .85, MAPLE, "#951024", "#7A0C1D")
box(3.6, 4.6, Z + 1.5, .35, .35, .35, CREAM, "#D9CBA5", "#BFAF88")
s = P(3.77, 4.77, Z + 2.0)
add(f'<path class="steam" d="M{s[0]:.0f} {s[1]:.0f} q -5 -8 0 -14 q 5 -6 0 -12" stroke="{CREAM}" stroke-width="2" fill="none"/>')
poly(quad_x(9.02 - 9 + 8.98, 5.2, 6.6, Z + 2.0, Z + 4.2), CREAM)  # apron on partition
box(7.3, 6.6, Z, .9, .9, .9, "#B98F3E", "#8C6A2C", "#6E5322")
for (dx, dz) in [(-.5, 1.3), (.4, 1.6), (0, 2.0), (-.2, 1.7)]:
    p = P(7.75 + dx * .5, 7.05, Z + dz)
    add(f'<ellipse cx="{p[0]:.1f}" cy="{p[1]:.1f}" rx="14" ry="7" fill="#2F7A5A" transform="rotate({dx*60:.0f} {p[0]:.1f} {p[1]:.1f})"/>')

# --- Room E: stockroom (inventory) ---
room_shell(9, Z, "~/stock")
# tall racking along back wall with boxes
for rx in (9.6, 13.2):
    box(rx, 0.4, Z, 3.2, 1.6, 5.4, "#8A97A8", "#6F7C8E", "#5B6676", stroke="#3B4C74", sw=1)
    for lvl in range(4):
        zz = Z + .2 + lvl * 1.35
        poly(quad_z(zz, rx, rx + 3.2, 0.4, 2.0), "#8C99B5")
        for b in range(3):
            if (lvl + b + int(rx)) % 5 == 0: continue
            col = ["#C9A26A", "#B98F3E", "#D6B57A"][(lvl + b) % 3]
            box(rx + .15 + b * 1.0, 0.6, zz, .85, 1.2, .9, col, "#9C7630", "#7E5F27")
# pallet of boxes + scanner gun
box(10.2, 4.6, Z, 2.6, 2.2, .3, "#8C6A2C", "#6E5322", "#5A4520")
for (bx, by, bz) in [(10.3, 4.7, .3), (11.6, 4.7, .3), (10.3, 5.8, .3), (11.6, 5.8, .3), (10.9, 5.2, 1.2)]:
    box(bx, by, Z + bz, 1.1, 1.0, .9, "#D6B57A", "#B98F3E", "#9C7630")
    line(P(bx + .55, by + 1.0, Z + bz), P(bx + .55, by + 1.0, Z + bz + .9), "#7E5F27", 1)
# clipboard stand / inventory screen
box(15.2, 4.4, Z, .3, .3, 2.6, "#8C99B5", "#6C7896", "#4B566C")
poly(quad_y(4.72, 14.6, 16.4, Z + 2.6, Z + 3.8), "#23402F", GOLD, 1.2)
add('<g class="code">')
for r in range(3):
    poly(quad_y(4.71, 14.8, 14.8 + [1.3, .9, 1.1][r], Z + 3.45 - r * .3, Z + 3.6 - r * .3), ["#3EE6B0", GOLD2, "#5BC8E3"][r])
add('</g>')
text_on_y(15.5, 4.73, Z + 2.75, "STOCK ✓", 9, GOLD2, "middle")
# hand truck
box(16.6, 6.2, Z, 1.0, .8, .15, "#7A879F", "#5D6982", "#4B566C")
line(P(16.7, 7.0, Z + .1), P(16.7, 7.0, Z + 3.0), MAPLE, 4)
line(P(17.5, 7.0, Z + .1), P(17.5, 7.0, Z + 3.0), MAPLE, 4)
box(16.65, 6.25, Z + .15, .9, .7, .8, "#D6B57A", "#B98F3E", "#9C7630")
box(16.65, 6.25, Z + .95, .9, .7, .8, "#C9A26A", "#B98F3E", "#9C7630")

# --- Room F: phone orders desk (contact) ---
room_shell(18, Z, "~/contact")
# order board on back wall
poly(quad_y(0.02, 18.6, 26.6, Z + 2.6, Z + 5.9), CREAM, GOLD, 2)
text_on_y(22.6, 0.03, Z + 5.3, "ORDERS FOR PICKUP", 12, NAVY, "middle", 'font-weight="600" letter-spacing="1"')
for i in range(4):
    x0 = 18.9 + i * 1.95
    nc = [GOLD, "#5BC8E3", "#3EE6B0", "#F28C9B"][i]
    poly(quad_y(0.03, x0, x0 + 1.6, Z + 3.0, Z + 4.7), nc)
    for r in range(3):
        line(P(x0 + .2, 0.04, Z + 4.3 - r * .4), P(x0 + 1.3 - r * .2, 0.04, Z + 4.3 - r * .4), NAVY, 1)
# desk, phone, monitor, chair
box(19.6, 3.6, Z, 5.0, 1.6, 1.55, "#E3B95B", "#4A3A2A", "#3A2D20")
box(20.2, 3.9, Z + 1.55, 1.0, .7, .3, "#1E2A44", "#121B30", "#0C1424")
ph = P(20.7, 4.25, Z + 2.1)
add(f'<path d="M{ph[0]-14:.0f} {ph[1]:.0f} q 14 -16 28 0" stroke="#1E2A44" stroke-width="7" fill="none" stroke-linecap="round"/>')
circ((ph[0] + 26, ph[1] - 24), 9, "url(#glow)")
add(f'<text x="{ph[0]+18:.0f}" y="{ph[1]-20:.0f}" font-size="16" fill="{GOLD2}" class="led2">☎</text>')
box(22.9, 3.95, Z + 1.55, .2, .2, .5, "#8C99B5", "#6C7896", "#4B566C")
poly(quad_y(4.0, 22.3, 23.8, Z + 2.0, Z + 3.1), "#23402F", "#8C99B5", 1.2)
add('<g class="code">')
for r in range(4):
    poly(quad_y(3.99, 22.45, 22.45 + [1.0, .7, 1.1, .5][r], Z + 2.85 - r * .22, Z + 2.95 - r * .22), [GOLD2, "#5BC8E3", "#3EE6B0", CREAM][r])
add('</g>')
box(21.6, 6.0, Z, 1.1, 1.0, .9, "#1E2A44", "#121B30", "#0C1424")
box(21.6, 6.85, Z + .9, 1.1, .18, 1.3, "#1E2A44", "#121B30", "#0C1424")
# packed order bags waiting
for (bx, by) in [(25.0, 5.6), (25.6, 6.6)]:
    box(bx, by, Z, .9, .7, 1.2, CREAM, "#D9CBA5", "#BFAF88")
    poly(quad_y(by + .71, bx + .2, bx + .7, Z + .4, Z + .8), "#3EE6B0", None, 1, 'opacity=".6"')
partition(9, Z); partition(18, Z)
pillar(W, D, Z); pillar(0, D, Z); pillar(W, 0, Z)
# ===== ROOF =====
RZ = 2 * H
poly(quad_z(RZ, 0, W, 0, D), "#9CC2FF", GOLD, 1.4, 'fill-opacity=".08"')
for gx in range(3, 27, 3):
    line(P(gx, 0, RZ), P(gx, D, RZ), GOLD, .7, 'opacity=".35"')
poly(quad_z(RZ + .02, 0, W, 0, .3), "#FFFFFF"); poly(quad_z(RZ + .02, 0, .3, 0, D), "#FFFFFF")
# antenna + dish
box(2.0, 1.2, RZ, .4, .4, 5.0, "#8C99B5", "#6C7896", "#4B566C")
ant = P(2.2, 1.4, RZ + 5.0)
circ(ant, 4.5, MAPLE, 'class="led"'); circ(ant, 13, MAPLE, 'opacity=".3" class="led"')
# maple flag on the front-right corner
fb = P(30.5, 4.0, -0.4)
fp = (fb[0], fb[1] - 120)
line(fb, fp, "#C9D3EA", 3)
add(f'<g transform="translate({fp[0]:.0f},{fp[1]+4:.0f})"><rect x="0" y="0" width="54" height="30" fill="{CREAM}"/><rect width="13" height="30" fill="{MAPLE}"/><rect x="41" width="13" height="30" fill="{MAPLE}"/>'
    f'<path d="M27 4 l2 4 3-1.5-.8 5 3.5-2.5.8 2 3-.6-1.3 3.4 1.3.8-5 3.8.6 2-4.3-.8v4.6h-1.4v-4.6l-4.3.8.6-2-5-3.8 1.3-.8-1.3-3.4 3 .6.8-2 3.5 2.5-.8-5 3 1.5z" fill="{MAPLE}"/></g>')
# neon sign frame (frontal billboard); the name itself is HTML on the page
sb = P(13.5, 0.6, RZ)
SW_, SH_ = 470, 84
sx0, sy0 = sb[0] - SW_ / 2, sb[1] - 215
for dx in (-150, 150):
    line((sb[0] + dx, sb[1] + 6), (sb[0] + dx, sy0 + SH_), "#4B566C", 7)
    line((sb[0] + dx + 3, sb[1] + 6), (sb[0] + dx + 3, sy0 + SH_), "#6C7896", 2)
add(f'<rect x="{sx0-10:.0f}" y="{sy0-10:.0f}" width="{SW_+20}" height="{SH_+20}" rx="12" fill="url(#glow)" opacity=".7"/>')
add(f'<rect x="{sx0:.0f}" y="{sy0:.0f}" width="{SW_}" height="{SH_}" rx="10" fill="#2F5A3F" stroke="{GOLD}" stroke-width="3"/>')
for bx in range(14):
    circ((sx0 + 18 + bx * (SW_ - 36) / 13, sy0 + SH_ - 8), 2.2, GOLD2, f'class="{["led","led2","led3"][bx%3]}"')
SIGN = (sb[0], sy0 + SH_ / 2)
# the cat on the parapet, front-left
cb = P(0.9, D - .3, RZ)
add(f'<g transform="translate({cb[0]:.0f},{cb[1]-4:.0f})">'
    f'<path class="tail" d="M14 -8 q 18 -2 16 -22" stroke="#0B0F1C" stroke-width="5" fill="none" stroke-linecap="round"/>'
    f'<ellipse cx="0" cy="-12" rx="15" ry="12" fill="#0B0F1C"/><circle cx="-8" cy="-28" r="9" fill="#0B0F1C"/>'
    f'<polygon points="-16,-32 -14,-42 -9,-35" fill="#0B0F1C"/><polygon points="-6,-35 -1,-42 0,-31" fill="#0B0F1C"/>'
    f'<circle cx="-11" cy="-29" r="1.8" fill="{GOLD2}"/><circle cx="-5" cy="-29" r="1.8" fill="{GOLD2}"/></g>')
CAT = (cb[0] - 4, cb[1] - 22)

YOFF = 0.0
box(0, 0, -0.45, W, D, 0.45, SLAB_T, SLAB_Y, SLAB_X, stroke=GOLD, sw=1.2)
Z = 0
# --- Room A: checkout (cash) ---
room_shell(0, Z, "~/checkout")
# window with snow on left wall
poly(quad_x(0.02, 2.0, 6.5, 2.2, 5.6), "#BFE6F2", GOLD, 1.2)
line(P(0.03, 4.25, 2.2), P(0.03, 4.25, 5.6), GOLD, 1.2)
poly(quad_x(0.03, 2.0, 6.5, 2.2, 2.6), "#FFFFFF")
# OPEN sign
poly(quad_y(0.02, 1.4, 4.9, 3.6, 5.4), "#23402F", GOLD, 1.4)
text_on_y(3.15, 0.03, 4.75, "OPEN", 24, MAPLE, "middle", 'font-weight="600" letter-spacing="4" class="led2"')
text_on_y(3.15, 0.03, 4.0, "cash · debit", 11, CREAM, "middle")
# checkout counter with belt + till
box(1.2, 2.6, Z, 5.2, 1.6, 1.6, "#E3B95B", "#4A3A2A", "#3A2D20")
poly(quad_z(Z + 1.61, 1.4, 4.2, 2.8, 4.0), "#2A2F3D")
for i in range(5):
    line(P(1.6 + i * .55, 2.8, Z + 1.62), P(1.6 + i * .55, 4.0, Z + 1.62), "#4D5A78", 1)
box(4.6, 2.8, Z + 1.6, 1.4, 1.1, .55, "#C9D3EA", "#7A879F", "#5D6982")   # till drawer
poly(quad_y(3.0, 4.75, 5.85, Z + 2.25, Z + 3.0), "#23402F", "#8C99B5", 1)
text_on_y(5.3, 3.01, Z + 2.5, "$ 0.00", 9, "#3EE6B0", "middle")
box(4.3, 3.3, Z + 1.6, .3, .3, .3, MAPLE, "#951024", "#7A0C1D")       # card reader
# groceries on belt
for (gx, col) in [(1.7, "#3EE6B0"), (2.5, GOLD), (3.3, MAPLE)]:
    box(gx, 3.1, Z + 1.62, .5, .5, .5, col, "#B98F3E", "#9C7630")
# bag rack
box(1.4, 5.0, Z, .6, .6, 1.0, "#7A879F", "#5D6982", "#4B566C")
box(1.3, 4.9, Z + 1.0, .8, .8, 1.0, CREAM, "#D9CBA5", "#BFAF88")
# shopping cart
cxp = (6.2, 6.6)
box(cxp[0], cxp[1], Z + .6, 1.6, 1.0, .9, "none", "#8C99B5", "#6C7896", stroke="#C9D3EA", sw=1.2)
for (wx, wy) in [(6.3, 6.7), (7.6, 6.7), (6.3, 7.5), (7.6, 7.5)]:
    circ(P(wx, wy, Z + .1), 3.5, "#1E2A44")
# pendant lamps
for lx in (2.5, 5.5):
    a = P(lx, 4.2, Z + H); b = P(lx, 4.2, Z + 4.6)
    line(a, b, "#7A879F", 1.2)
    add(f'<circle cx="{b[0]:.1f}" cy="{b[1]+6:.1f}" r="40" fill="url(#glow)"/>')
    add(f'<path d="M{b[0]-9:.1f} {b[1]+8:.1f} L {b[0]-4:.1f} {b[1]:.1f} L {b[0]+4:.1f} {b[1]:.1f} L {b[0]+9:.1f} {b[1]+8:.1f} Z" fill="{GOLD}"/>')

# --- Room B: shop floor aisles (experience) ---
room_shell(9, Z, "~/aisles")
poly(quad_y(0.02, 11.2, 15.0, 4.6, 5.65), "#23402F", GOLD, 1.2)
text_on_y(13.1, 0.03, 5.1, "JD BEST", 15, GOLD2, "middle", 'letter-spacing="3" font-weight="600"')
text_on_y(13.1, 0.03, 4.75, "afro caribbean", 9, CREAM, "middle")
PROD = [GOLD, MAPLE, "#3EE6B0", CREAM, "#5BC8E3", "#F28C9B", "#E37B3C"]
def shelf(x0, y0, w, d, h):
    box(x0, y0, Z, w, d, h, "#2F7A4E", "#25603D", "#1C4A2F", stroke=GOLD, sw=.6)
    for lvl in range(3):
        zz = Z + .35 + lvl * (h - .5) / 3
        for k in range(int(w / .45)):
            col = PROD[(k + lvl * 2 + int(x0)) % len(PROD)]
            poly(quad_y(y0 + d + .01, x0 + .08 + k * .45, x0 + .42 + k * .45, zz, zz + .55 + (k % 3) * .1), col)
# back wall shelving
shelf(9.4, 0.3, 8.2, .9, 3.9)
# island aisle
shelf(10.6, 3.6, 5.2, 1.0, 2.6)
# produce crates in front: plantain, yams, peppers
CR = []
for i, (fruit, col) in enumerate([("plantain", "#F2C94C"), ("yam", "#A9774A"), ("pepper", MAPLE)]):
    cx0 = 10.4 + i * 2.2
    box(cx0, 5.9, Z, 1.8, 1.4, .8, "#8C6A2C", "#6E5322", "#5A4520")
    random.seed(30 + i)
    for k in range(9):
        p = P(cx0 + .3 + (k % 3) * .55 + random.uniform(-.1, .1), 6.1 + (k // 3) * .4, Z + .85)
        if fruit == "plantain":
            add(f'<path d="M{p[0]-8:.0f} {p[1]:.0f} q 8 8 16 -4" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        elif fruit == "yam":
            add(f'<ellipse cx="{p[0]:.0f}" cy="{p[1]:.0f}" rx="9" ry="5" fill="{col}" transform="rotate(-20 {p[0]:.0f} {p[1]:.0f})"/>')
        else:
            circ(p, 4.5, col if k % 2 else "#E37B3C"); circ((p[0], p[1] - 4), 1.5, "#3EE6B0")
    CR.append(P(cx0 + .9, 6.6, Z + 1.2))
PEPPER = CR[2]
# price tag
poly(quad_y(7.31, 14.9, 16.3, Z + .2, Z + .6), CREAM)
text_on_y(15.6, 7.32, Z + .28, "$2.99/lb", 8, NAVY, "middle")

# --- Room C: meat counter (counter) ---
room_shell(18, Z, "~/counter", wallb="#E4F1EA", walll="#CFE5D8")
add(f'<ellipse cx="{P(22.5,3,Z)[0]:.0f}" cy="{P(22.5,3,Z)[1]:.0f}" rx="210" ry="90" fill="url(#cool)"/>')
# tiled back wall
for r in range(6):
    for c in range(8):
        poly(quad_y(0.02, 18.4 + c * 1.05, 19.35 + c * 1.05, 0.5 + r * .9, 1.3 + r * .9), "#D7E2F5" if (r + c) % 2 else "#C3D1EC", None, 1, 'opacity=".22"')
# hanging menu board
poly(quad_y(0.03, 19.0, 26.0, 4.3, 5.9), "#23402F", GOLD, 1.4)
text_on_y(22.5, 0.04, 5.3, "FRESH CUTS", 14, GOLD2, "middle", 'letter-spacing="2"')
text_on_y(22.5, 0.04, 4.65, "goat · beef · chicken · fish", 10, CREAM, "middle")
# back prep table with knife rack + scale
box(18.8, 0.5, Z, 7.6, 1.4, 1.6, "#C9D3EA", "#8C99B5", "#6C7896")
poly(quad_y(0.03, 19.4, 21.4, 2.3, 2.6), "#5A3D2B")
for k in range(5):
    line(P(19.6 + k * .38, 0.04, 2.55), P(19.6 + k * .38, 0.04, 1.85), "#C9D3EA", 2.4)
box(23.2, 0.8, Z + 1.6, 1.3, .9, .35, "#E3B95B", "#B98F3E", "#9C7630")   # scale
poly(quad_y(1.71, 23.4, 24.3, Z + 1.7, Z + 1.92), "#23402F")
text_on_y(23.85, 1.72, Z + 1.74, "1.25kg", 7, "#3EE6B0", "middle")
box(20.0, 0.8, Z + 1.6, 1.6, 1.0, .15, "#8C6A2C", "#6E5322", "#5A4520")   # cutting board
box(20.4, 1.0, Z + 1.75, .9, .6, .3, "#C0504D", "#9A3A37", "#7E2E2B")      # meat on board
# glass display case
box(18.8, 4.0, Z, 7.6, 1.6, 1.2, "#E3B95B", "#4A3A2A", "#3A2D20")
for i in range(6):
    mx = 19.1 + i * 1.2
    box(mx, 4.3, Z + 1.2, 1.0, .9, .25, ["#C0504D", "#D9776B", "#E8B4A0", "#C0504D", "#F2C9A0", "#D9776B"][i], "#9A3A37", "#7E2E2B")
poly([P(18.8, 4.0, Z + 2.6), P(26.4, 4.0, Z + 2.6), P(26.4, 5.6, Z + 1.2), P(18.8, 5.6, Z + 1.2)], "#9CC2FF", "#C9D3EA", 1.2, 'fill-opacity=".18"')
poly(quad_x(26.4, 4.0, 5.6, Z + 1.2, Z + 2.6), "#9CC2FF", "#C9D3EA", 1, 'fill-opacity=".12"')
# wrapped packs ready
for (wx, wy) in [(25.0, 6.6), (25.9, 6.9)]:
    box(wx, wy, Z, .8, .6, .35, CREAM, "#D9CBA5", "#BFAF88")
    poly(quad_y(wy + .61, wx + .1, wx + .5, Z + .1, Z + .28), GOLD)
# thermometer
poly(quad_x(18.02, 6.6, 7.4, 2.0, 4.0), "#23402F", GOLD, 1)
line(P(18.03, 7.0, 2.3), P(18.03, 7.0, 3.6), "#3EE6B0", 3)
text_on_x(18.03, 7.3, 3.75, "4°C", 9, GOLD2)
partition(9, Z); partition(18, Z)
pillar(W, D, Z); pillar(0, D, Z); pillar(W, 0, Z)
# glass roof over the front tier
poly(quad_z(H, 0, W, 0, D), "#9CC2FF", GOLD, 1.4, 'fill-opacity=".08"')
for gx in range(3, 27, 3):
    line(P(gx, 0, H), P(gx, D, H), GOLD, .7, 'opacity=".35"')
# striped market awning along the ground-floor front
AW = 1.6
for i in range(18):
    x0 = i * 1.5; x1 = x0 + 1.5
    col = "#2F7A4E" if i % 2 == 0 else "#FFF6E5"
    poly([P(x0, D, H + .1), P(x1, D, H + .1), P(x1, D + AW, H - .9), P(x0, D + AW, H - .9)], col, "#1C4A2F", .6)
    c = P(x0 + .75, D + AW, H - .9)
    add(f'<path d="M{P(x0, D + AW, H - .9)[0]:.1f} {P(x0, D + AW, H - .9)[1]:.1f} Q {c[0]:.1f} {c[1]+14:.1f} {P(x1, D + AW, H - .9)[0]:.1f} {P(x1, D + AW, H - .9)[1]:.1f} Z" fill="{col}" stroke="#1C4A2F" stroke-width=".6"/>')
poly([P(W, D, H + .1), P(W, 0, H + .1), P(W + AW, 0, H - .9), P(W + AW, D, H - .9)], "#2F7A4E", "#1C4A2F", .6, 'opacity=".0"')
# ---------- outside the building ----------
# café door glow + lamp posts
for (lx, ly) in [(-2.5, 10.5)]:
    b = P(lx, ly, -0.4); t = P(lx, ly, 4.2)
    line(b, t, "#4B566C", 4)
    add(f'<circle cx="{t[0]:.0f}" cy="{t[1]:.0f}" r="55" fill="url(#glow)"/><circle cx="{t[0]:.0f}" cy="{t[1]:.0f}" r="7" fill="{GOLD2}"/>')
# outdoor fruit stand
box(10.5, 10.4, -0.4, 4.2, 1.4, 1.0, "#C9925E", "#A8743F", "#8C5F33")
random.seed(44)
for k in range(16):
    p = P(10.8 + (k % 8) * .5, 10.7 + (k // 8) * .6, .62)
    circ(p, 6, ["#E4572E", "#F2B33D", "#6FBF6B", "#E37B3C"][k % 4])
line(P(10.6, 11.8, -0.4), P(10.6, 11.8, 2.6), "#7A5236", 3); line(P(14.6, 11.8, -0.4), P(14.6, 11.8, 2.6), "#7A5236", 3)
poly([P(10.3, 10.2, 2.8), P(14.9, 10.2, 2.8), P(14.9, 12.2, 2.2), P(10.3, 12.2, 2.2)], "#E4572E", "#9A3A21", .8)
for i in range(1, 5):
    poly([P(10.3 + i * .92 - .46, 10.2, 2.8), P(10.3 + i * .92, 10.2, 2.8), P(10.3 + i * .92, 12.2, 2.2), P(10.3 + i * .92 - .46, 12.2, 2.2)], "#FFF6E5")
# delivery robot rolling on the sidewalk
add('<g class="rbt">')
box(3.0, 12.4, -0.4, 1.2, .9, .9, CREAM, "#C9D3EA", "#9FB0D6")
f = P(3.6, 13.31, 0.45)
add(f'<rect x="{f[0]-10:.0f}" y="{f[1]-5:.0f}" width="20" height="8" rx="3" fill="#23402F"/><circle cx="{f[0]-4:.0f}" cy="{f[1]-1:.0f}" r="1.6" fill="#3EE6B0"/><circle cx="{f[0]+4:.0f}" cy="{f[1]-1:.0f}" r="1.6" fill="#3EE6B0"/>')
fl = P(3.3, 12.6, 1.9)
line(P(3.3, 12.6, .5), fl, "#8C99B5", 1.5)
add(f'<polygon points="{fl[0]:.0f},{fl[1]:.0f} {fl[0]+14:.0f},{fl[1]+4:.0f} {fl[0]:.0f},{fl[1]+9:.0f}" fill="{MAPLE}"/>')
add('</g>')

# the drone, above the roof on the right
dc = P(31.0, -8.0, RZ + 3.5)
add(f'<g class="bob"><g transform="translate({dc[0]:.0f},{dc[1]:.0f})">'
    f'<rect x="-26" y="-6" width="52" height="12" rx="6" fill="#C9D3EA"/><rect x="-10" y="-12" width="20" height="10" rx="4" fill="#23402F"/>'
    f'<circle cx="0" cy="-7" r="2.5" fill="#3EE6B0" class="led"/>'
    f'<line x1="-26" y1="-2" x2="-40" y2="-12" stroke="#8C99B5" stroke-width="3"/><line x1="26" y1="-2" x2="40" y2="-12" stroke="#8C99B5" stroke-width="3"/>'
    f'<ellipse class="prop" cx="-40" cy="-14" rx="20" ry="3" fill="#C9D3EA" opacity=".8"/><ellipse class="prop" cx="40" cy="-14" rx="20" ry="3" fill="#C9D3EA" opacity=".8"/>'
    f'<line x1="0" y1="6" x2="0" y2="24" stroke="#8C99B5" stroke-width="1.5"/>'
    f'<rect x="-13" y="24" width="26" height="20" rx="2" fill="{GOLD}"/><line x1="-13" y1="34" x2="13" y2="34" stroke="#9C7630" stroke-width="2"/>'
    f'</g></g>')
DRONE = (dc[0], dc[1] + 10)

# falling snow
random.seed(5)
add('<g fill="#F7EBCB" opacity=".75">')
for i in range(0):
    x = random.uniform(0, VW); r = random.choice([1.2, 1.6, 2.2, 2.8])
    dur = random.uniform(9, 22); d = random.uniform(0, 22)
    add(f'<circle cx="{x:.0f}" cy="0" r="{r}" class="snow" style="animation-duration:{dur:.1f}s;animation-delay:-{d:.1f}s"/>')
add('</g>')
add('</svg>')

svg = "\n".join(out)
open(sys.argv[1], "w").write(svg)

def pct(p):
    return [round(p[0] / VW * 100, 1), round(p[1] / VH * 100, 1)]
spots = {
    "cash": pct(P(4.5, 4.5, 3.2)),
    "experience": pct(P(13.5, 4.5, 3.2)),
    "counter": pct(P(22.5, 4.5, 3.2)),
    "about": pct(P(4.5, -4.5, H + 3.2)),
    "inventory": pct(P(13.5, -4.5, H + 3.2)),
    "contact": pct(P(22.5, -4.5, H + 3.2)),
    "sign": pct(SIGN), "cat": pct(CAT), "drone": pct(DRONE), "pepper": pct((PEPPER[0], PEPPER[1] - 6)),
    "sign_w": round(SW_ / VW * 100, 2), "sign_h": round(SH_ / VW * 100, 2),
    "bldg_center_x": round(P(13.5, 4.5, 0)[0] / VW, 3),
}
print(json.dumps(spots))
