"""Bulk Mania header: the muscle chicken in front of a barn, by day (light theme) and by night (dark theme),
plus holiday decorations. Every layer is the same 800 x 400 picture, shown full width and anchored at the
bottom of the header, so the layers line up at any phone width:
  scene-day.svg / scene-night.svg   barn, fence, hills, grass, sun or moon
  chicken.svg                       the chicken (drawn by art.py)
  deco/<holiday>-back.svg           decorations behind the chicken (on the barn, in the sky)
  deco/<holiday>-front.svg          decorations in front (hats, things on the grass)
The sky itself is a CSS gradient on the header, so it stretches when the words make the header taller.
Run: python3 icon/scene.py (after any change to art.py)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art
from art import O, circle, brush, blob

W_, H_ = 800, 400
S = 0.385                                   # chicken art units -> scene units
TX, TY = 775 - S * 936, 397 - S * 850       # the chicken's right edge at x 775, its feet on the grass
CX = TX + S * 512                           # the chicken's middle, about x 625
GROUND = 381                                # where things stand on the grass

def svg(body, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_} {H_}" width="{W_}" height="{H_}">{defs}{body}</svg>'
def placed(body):
    """Draw in art.py's coordinates (after its 60-unit lift, like ground_shadow and the finished chicken)."""
    return f'<g transform="translate({TX:.2f} {TY:.2f}) scale({S})">{body}</g>'
def in_chicken(body):
    """Draw in the coordinates art.py uses inside the chicken (before its 60-unit lift): for hats and such."""
    return placed(f'<g transform="translate(0 {-art.UP})">{body}</g>')

DAY = dict(far="#a9dc93", far_line="#8fca78", near="#82cd66", grass="#67c24a", tuft="#4ba337", barn="#c9432f", barn_d="#a8352a",
           roof="#6e2e25", trim="#fff6ec", fence="#f6f1e7", fence_d="#d8cfc0", ink=O, shadow="#1c5a12")
NIGHT = dict(far="#1d3a2a", far_line="#183223", near="#224a2e", grass="#3f8a34", tuft="#2f6e27", barn="#7e2a21", barn_d="#66221b",
             roof="#3e1b17", trim="#c9c2b6", fence="#8d959c", fence_d="#6f777e", ink="#0d1410", shadow="#000")

def hills(c):
    far = "M0,318 C90,296 170,300 250,312 C340,326 410,300 500,296 C600,292 690,310 800,302 L800,400 L0,400 Z"
    near = "M0,352 C110,338 200,344 300,352 C380,358 440,346 520,346 C620,346 700,356 800,350 L800,400 L0,400 Z"
    return (f'<path d="{far}" fill="{c["far"]}"/>'
            f'<path d="M0,318 C90,296 170,300 250,312 C340,326 410,300 500,296 C600,292 690,310 800,302" fill="none" stroke="{c["far_line"]}" stroke-width="3"/>'
            f'<path d="{near}" fill="{c["near"]}"/>')

def barn(c, night=False):
    """A red gambrel barn right behind the chicken, so its roof shows above the chicken's head and its doors between the legs."""
    x0, x1, eave, peak, base = 478, 772, 212, 104, GROUND
    mid = (x0 + x1) / 2
    k1x, k1y, k2x = x0 + 34, eave - 52, x1 - 34
    roof = f"M{x0-12},{eave+6} L{k1x},{k1y} L{mid},{peak} L{k2x},{k1y} L{x1+12},{eave+6} Z"
    o = [f'<rect x="{x0}" y="{eave}" width="{x1-x0}" height="{base-eave}" fill="{c["barn"]}" stroke="{c["ink"]}" stroke-width="5"/>']
    for x in range(x0 + 22, x1, 22):     # boards
        o.append(f'<path d="M{x},{eave+8} L{x},{base-2}" stroke="{c["barn_d"]}" stroke-width="2.5"/>')
    o.append(f'<path d="{roof}" fill="{c["roof"]}" stroke="{c["ink"]}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x0-6},{eave+2} L{k1x},{k1y+4} L{mid},{peak+6} L{k2x},{k1y+4} L{x1+6},{eave+2}" fill="none" stroke="{c["trim"]}" stroke-width="5" stroke-linejoin="round"/>')
    # gable and loft door
    o.append(f'<path d="M{k1x+14},{eave} L{k1x+14},{k1y+18} L{mid},{peak+34} L{k2x-14},{k1y+18} L{k2x-14},{eave} Z" fill="{c["barn"]}" stroke="{c["ink"]}" stroke-width="4" stroke-linejoin="round"/>')
    lx, ly = mid - 22, peak + 58
    loft = "#ffd56a" if night else c["trim"]
    o.append(f'<rect x="{lx}" y="{ly}" width="44" height="40" fill="{loft}" stroke="{c["ink"]}" stroke-width="4"/>')
    if not night: o.append(f'<path d="M{lx},{ly} L{lx+44},{ly+40} M{lx+44},{ly} L{lx},{ly+40}" stroke="{c["barn_d"]}" stroke-width="4"/>')
    # big doors, white X braces
    dx0, dx1, dy = mid - 78, mid + 78, 284
    o.append(f'<rect x="{dx0}" y="{dy}" width="{dx1-dx0}" height="{base-dy}" fill="{c["barn_d"]}" stroke="{c["trim"]}" stroke-width="7"/>')
    o.append(f'<path d="M{mid},{dy} L{mid},{base} M{dx0},{dy} L{mid},{base} M{mid},{dy} L{dx0},{base} M{mid},{dy} L{dx1},{base} M{dx1},{dy} L{mid},{base}" stroke="{c["trim"]}" stroke-width="6"/>')
    # side windows
    for wx in (x0 + 18, x1 - 52):
        o.append(f'<rect x="{wx}" y="{eave+22}" width="34" height="30" fill="{loft if night else "#cfe9f5"}" stroke="{c["trim"]}" stroke-width="5"/>')
    return "\n".join(o)

def fence(c, x_from=-10, x_to=478):
    o = []
    for y in (350, 365):
        o.append(f'<rect x="{x_from}" y="{y}" width="{x_to-x_from}" height="6" rx="2" fill="{c["fence"]}" stroke="{c["ink"]}" stroke-width="2.5"/>')
    for x in range(x_from + 18, x_to - 4, 36):
        o.append(f'<path d="M{x-5},{GROUND+2} L{x-5},{345} L{x},{338} L{x+5},{345} L{x+5},{GROUND+2} Z" fill="{c["fence"]}" stroke="{c["ink"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    return "\n".join(o)

def grass(c):
    top = f"M0,{GROUND-4} " + " ".join(f"Q{x+25},{GROUND-10 if (x//50)%2 else GROUND+2} {x+50},{GROUND-4}" for x in range(0, 800, 50))
    o = [f'<path d="{top} L800,400 L0,400 Z" fill="{c["grass"]}"/>']
    rnd = random.Random(7)
    for x in range(14, 800, 31):
        if 540 < x < 720: continue          # keep the chicken's feet clear
        y = GROUND + 6 + rnd.random() * 9
        o.append(f'<path d="M{x},{y} l-4,-9 M{x},{y} l1,-12 M{x},{y} l6,-9" stroke="{c["tuft"]}" stroke-width="2.6" stroke-linecap="round" fill="none"/>')
    return "\n".join(o)

def sun():
    rays = "".join(f'<path d="M{705+math.cos(a)*40:.1f},{62+math.sin(a)*40:.1f} L{705+math.cos(a)*54:.1f},{62+math.sin(a)*54:.1f}" stroke="#ffcf3a" stroke-width="6" stroke-linecap="round"/>'
                   for a in [i * math.pi / 6 for i in range(12)])
    return f'<circle cx="705" cy="62" r="50" fill="#fff3b0" opacity=".45"/>{rays}<circle cx="705" cy="62" r="30" fill="#ffd84d" stroke="#f2b51f" stroke-width="4"/>'

def moon_and_stars():
    rnd = random.Random(3)
    o = ['<defs><mask id="crescent"><circle cx="705" cy="60" r="26" fill="#fff"/><circle cx="717" cy="51" r="23" fill="#000"/></mask></defs>',
         '<circle cx="705" cy="60" r="38" fill="#fff6d0" opacity=".12"/>',
         '<circle cx="705" cy="60" r="26" fill="#fff1bd" mask="url(#crescent)"/>']
    for _ in range(46):
        x, y = rnd.uniform(10, 790), rnd.uniform(6, 260)
        if abs(x - 705) < 46 and abs(y - 60) < 46: continue
        if x < 350 or (x < 445 and y > 180): continue     # the title and the motto
        r = rnd.choice((1.2, 1.4, 1.8, 2.4))
        if r > 2:
            o.append(f'<path d="M{x:.1f},{y-r*2.2:.1f} L{x+r*.6:.1f},{y-r*.6:.1f} L{x+r*2.2:.1f},{y:.1f} L{x+r*.6:.1f},{y+r*.6:.1f} L{x:.1f},{y+r*2.2:.1f} L{x-r*.6:.1f},{y+r*.6:.1f} L{x-r*2.2:.1f},{y:.1f} L{x-r*.6:.1f},{y-r*.6:.1f} Z" fill="#fff6d8"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff6d8" opacity="{rnd.uniform(.55, 1):.2f}"/>')
    return "\n".join(o)

def clouds():
    return art.cloud(462, 52, .42) + art.cloud(588, 22, .26)

def scene(night=False):
    c = NIGHT if night else DAY
    sky = moon_and_stars() if night else sun() + clouds()
    return svg(sky + hills(c) + barn(c, night) + fence(c) + grass(c))

def chicken_layer():
    return svg(placed(art.ground_shadow() + art.chicken()))


# ---------- Holiday decorations ----------
ROOF = [(466, 218), (512, 160), (625, 104), (738, 160), (784, 218)]   # the barn roof's outer edge
TRIM = [(472, 214), (512, 164), (625, 110), (738, 164), (778, 214)]   # its white trim
INK = "#24302a"
KEEP_CLEAR = (572, 140, 680, 236)          # the chicken's face: no confetti or snow over it

def along(pts, step):
    """Points every `step` units along a broken line."""
    out, carry = [], 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = carry
        while t <= L:
            out.append((x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L)); t += step
        carry = t - L
    return out
def clear_of_face(x, y, pad=8):
    a, b, c, d = KEEP_CLEAR
    return not (a - pad < x < c + pad and b - pad < y < d + pad)

def string_lights(pts, colors, step=19, sag=8):
    pp = along(pts, step)
    d = f"M{pp[0][0]:.1f},{pp[0][1]+3:.1f}" + "".join(f" Q{(a[0]+b[0])/2:.1f},{(a[1]+b[1])/2+sag+3:.1f} {b[0]:.1f},{b[1]+3:.1f}" for a, b in zip(pp, pp[1:]))
    o = [f'<path d="{d}" fill="none" stroke="#2b3a2e" stroke-width="2"/>']
    for i, (a, b) in enumerate(zip(pp, pp[1:])):
        x, y, col = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag / 2 + 8, colors[i % len(colors)]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{col}" opacity=".28"/>'
                 f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.8" ry="5.4" fill="{col}" stroke="#2b3a2e" stroke-width="1.2"/>'
                 f'<rect x="{x-2.2:.1f}" y="{y-8:.1f}" width="4.4" height="3" fill="#3d4a40"/>')
    return "\n".join(o)

def snow_cap(pts, thick=10):
    d = "M" + " L".join(f"{x},{y-4}" for x, y in pts)
    o = [f'<path d="{d}" fill="none" stroke="#bcd6e6" stroke-width="{thick+3}" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{thick}" stroke-linecap="round" stroke-linejoin="round"/>']
    for x, y in along(pts, 23)[1:-1]:
        o.append(f'<path d="M{x-4:.1f},{y-1:.1f} q4,{9 + (x * 7 % 6):.0f} 8,0 Z" fill="#fff"/>')
    return "\n".join(o)

def snowflake(x, y, r):
    d = "".join(f"M{x:.1f},{y:.1f} L{x+math.cos(a)*r:.1f},{y+math.sin(a)*r:.1f} " for a in [i * math.pi / 3 + .3 for i in range(6)])
    w = max(1.5, r / 3.6)
    return f'<path d="{d}" stroke="#a9c9dc" stroke-width="{w+1.6:.1f}" stroke-linecap="round"/><path d="{d}" stroke="#fff" stroke-width="{w:.1f}" stroke-linecap="round"/>'

def scatter(seed, n, box, fn, avoid_face=True):
    rnd, o, tries = random.Random(seed), [], 0
    x0, y0, x1, y1 = box
    while len(o) < n and tries < n * 30:
        tries += 1
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if avoid_face and not clear_of_face(x, y): continue
        if x < 445 and y > 180: continue            # the motto and the tabs: nothing over them
        o.append(fn(rnd, x, y))
    return "\n".join(o)

def confetti_bit(rnd, x, y):
    col = rnd.choice(("#ff4f7b", "#ffd23f", "#3ec1ff", "#7be26b", "#b88cff", "#ff9f40"))
    if rnd.random() < .35:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(2.2, 3.4):.1f}" fill="{col}"/>'
    w, h, a = rnd.uniform(4, 7), rnd.uniform(8, 12), rnd.uniform(0, 180)
    return f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1" fill="{col}" transform="rotate({a:.0f} {x:.1f} {y:.1f})"/>'

def burst(x, y, r, col, col2="#fff6c2", n=14):
    o = []
    for i in range(n):
        a = i * 2 * math.pi / n
        x1, y1, x2, y2 = x + math.cos(a) * r * .35, y + math.sin(a) * r * .35, x + math.cos(a) * r, y + math.sin(a) * r
        o.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/>'
                 f'<circle cx="{x2+math.cos(a)*5:.1f}" cy="{y2+math.sin(a)*5:.1f}" r="2.3" fill="{col2}"/>')
    return f'<circle cx="{x}" cy="{y}" r="{r*1.15:.1f}" fill="{col}" opacity=".12"/>' + "".join(o) + f'<circle cx="{x}" cy="{y}" r="3.2" fill="{col2}"/>'

def heart(x, y, k, col, stroke=INK, sw=2.5):
    d = (f"M{x},{y+k*.9:.1f} C{x-k*1.5:.1f},{y-k*.05:.1f} {x-k*.85:.1f},{y-k*1.3:.1f} {x},{y-k*.58:.1f} "
         f"C{x+k*.85:.1f},{y-k*1.3:.1f} {x+k*1.5:.1f},{y-k*.05:.1f} {x},{y+k*.9:.1f} Z")
    return (f'<path d="{d}" fill="{col}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="M{x-k*.82:.1f},{y-k*.3:.1f} Q{x-k*.75:.1f},{y-k*.85:.1f} {x-k*.3:.1f},{y-k*.85:.1f}" fill="none" stroke="#fff" stroke-width="{max(1.5,k/7):.1f}" stroke-linecap="round" opacity=".75"/>')

def shamrock(x, y, k, rot=0, col="#2fa44f"):
    leaves = "".join(heart(x + math.cos(a) * k * .62, y + math.sin(a) * k * .62, k * .55, col, INK, 1.8).replace(
        f'<path d="M', f'<path transform="rotate({math.degrees(a)+90:.0f} {x + math.cos(a)*k*.62:.1f} {y + math.sin(a)*k*.62:.1f})" d="M', 1)
        for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6))
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x},{y} q{k*.2:.1f},{k*.8:.1f} {k*.6:.1f},{k*1.2:.1f}" fill="none" stroke="#1e7a37" stroke-width="{max(1.6,k/6):.1f}" stroke-linecap="round"/>'
            f'{leaves}</g>')

def egg(x, y, k, rot, col, band):
    return (f'<g transform="rotate({rot} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{k*.74:.1f}" ry="{k:.1f}" fill="{col}" stroke="{INK}" stroke-width="2.2"/>'
            f'<path d="M{x-k*.72:.1f},{y} q{k*.36:.1f},{-k*.3:.1f} {k*.72:.1f},0 t{k*.72:.1f},0" fill="none" stroke="{band}" stroke-width="{k*.28:.1f}"/>'
            f'<ellipse cx="{x-k*.25:.1f}" cy="{y-k*.45:.1f}" rx="{k*.14:.1f}" ry="{k*.24:.1f}" fill="#fff" opacity=".7"/></g>')

def pumpkin(x, y, k, face=True):
    o = [f'<ellipse cx="{x}" cy="{y+k*.95:.1f}" rx="{k*1.2:.1f}" ry="{k*.22:.1f}" fill="#1c5a12" opacity=".22"/>',
         f'<path d="M{x},{y-k*.85:.1f} q{k*.15:.1f},{-k*.45:.1f} {k*.4:.1f},{-k*.5:.1f}" fill="none" stroke="#4c6b2a" stroke-width="{k*.22:.1f}" stroke-linecap="round"/>']
    for dx, rx in ((-k * .55, k * .62), (k * .55, k * .62), (0, k * .7)):
        o.append(f'<ellipse cx="{x+dx:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{k*.9:.1f}" fill="#f08a1c" stroke="{INK}" stroke-width="2.2"/>')
    if face:
        o.append(f'<path d="M{x-k*.55:.1f},{y-k*.2:.1f} l{k*.18:.1f},{-k*.3:.1f} l{k*.18:.1f},{k*.3:.1f} Z M{x+k*.19:.1f},{y-k*.2:.1f} l{k*.18:.1f},{-k*.3:.1f} l{k*.18:.1f},{k*.3:.1f} Z" fill="#3a1d05"/>'
                 f'<path d="M{x-k*.55:.1f},{y+k*.2:.1f} q{k*.55:.1f},{k*.5:.1f} {k*1.1:.1f},0 l{-k*.2:.1f},{k*.12:.1f} l{-k*.17:.1f},{-k*.1:.1f} l{-k*.18:.1f},{k*.12:.1f} l{-k*.18:.1f},{-k*.1:.1f} l{-k*.17:.1f},{k*.12:.1f} Z" fill="#3a1d05"/>')
    return "\n".join(o)

def bat(x, y, k):
    d = (f"M{x},{y} C{x-k*.4:.1f},{y-k*.5:.1f} {x-k*1.1:.1f},{y-k*.6:.1f} {x-k*1.7:.1f},{y-k*.25:.1f} "
         f"C{x-k*1.35:.1f},{y-k*.05:.1f} {x-k*1.2:.1f},{y+k*.2:.1f} {x-k*1.25:.1f},{y+k*.4:.1f} C{x-k*1:.1f},{y+k*.2:.1f} {x-k*.7:.1f},{y+k*.2:.1f} {x-k*.55:.1f},{y+k*.45:.1f} "
         f"C{x-k*.35:.1f},{y+k*.25:.1f} {x-k*.15:.1f},{y+k*.25:.1f} {x},{y+k*.4:.1f} C{x+k*.15:.1f},{y+k*.25:.1f} {x+k*.35:.1f},{y+k*.25:.1f} {x+k*.55:.1f},{y+k*.45:.1f} "
         f"C{x+k*.7:.1f},{y+k*.2:.1f} {x+k*1:.1f},{y+k*.2:.1f} {x+k*1.25:.1f},{y+k*.4:.1f} C{x+k*1.2:.1f},{y+k*.2:.1f} {x+k*1.35:.1f},{y-k*.05:.1f} {x+k*1.7:.1f},{y-k*.25:.1f} "
         f"C{x+k*1.1:.1f},{y-k*.6:.1f} {x+k*.4:.1f},{y-k*.5:.1f} {x},{y} Z")
    return (f'<path d="{d}" fill="#30263d" stroke="#a896c4" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="{x-k*.12:.1f}" cy="{y+k*.05:.1f}" r="{k*.07:.1f}" fill="#ffd34d"/><circle cx="{x+k*.12:.1f}" cy="{y+k*.05:.1f}" r="{k*.07:.1f}" fill="#ffd34d"/>')

def leaf(x, y, k, rot, col):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x},{y-k:.1f} C{x+k*.75:.1f},{y-k*.55:.1f} {x+k*.65:.1f},{y+k*.55:.1f} {x},{y+k:.1f} '
            f'C{x-k*.65:.1f},{y+k*.55:.1f} {x-k*.75:.1f},{y-k*.55:.1f} {x},{y-k:.1f} Z" fill="{col}" stroke="#6b3a12" stroke-width="1.6"/>'
            f'<path d="M{x},{y-k*.8:.1f} L{x},{y+k*1.35:.1f}" stroke="#6b3a12" stroke-width="1.4"/></g>')

def flag(x, y, k):
    o = [f'<path d="M{x},{y} L{x},{y-k*2.6:.1f}" stroke="#7a5a3a" stroke-width="{k*.18:.1f}" stroke-linecap="round"/>']
    fx, fy, fw, fh = x, y - k * 2.6, k * 1.9, k * 1.2
    for i in range(7):
        o.append(f'<rect x="{fx:.1f}" y="{fy+i*fh/7:.1f}" width="{fw:.1f}" height="{fh/7+.2:.1f}" fill="{"#d63a3a" if i%2==0 else "#ffffff"}"/>')
    o.append(f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{fw*.42:.1f}" height="{fh*.54:.1f}" fill="#2a4da0"/>')
    o.append(f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{fw:.1f}" height="{fh:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    return "\n".join(o)

def pennants(pts, colors, step=22, k=13):
    """Triangle flags on a cord along the roof edge."""
    pp = along(pts, step)
    o = ["<path d=\"M" + " L".join(f"{x:.1f},{y+4:.1f}" for x, y in pp) + "\" fill=\"none\" stroke=\"#5a4a3a\" stroke-width=\"1.6\"/>"]
    for i, (a, b) in enumerate(zip(pp, pp[1:])):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        o.append(f'<path d="M{a[0]+2:.1f},{a[1]+4:.1f} L{b[0]-2:.1f},{b[1]+4:.1f} L{mx:.1f},{my+k+4:.1f} Z" fill="{colors[i % len(colors)]}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>')
    return "\n".join(o)

GROUND_SPOTS = [(572, 386), (690, 388), (786, 386)]      # between the fists and legs, and past the right fist

# Hats are drawn in the chicken's own coordinates: the top of the head is at (512, 300), the comb above it.
def outline(d, fill, sw=10):
    return f'<path d="{d}" fill="{fill}" stroke="{O}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'

def santa_hat():
    cone = ("M426,318 C426,248 470,198 540,190 C600,184 646,214 664,262 L672,280 C654,270 634,270 620,280 "
            "C612,252 598,236 580,228 C596,258 602,290 600,318 Z")
    return (outline(cone, "#d8282b") +
            '<path d="M580,228 C596,258 602,290 600,318 L566,318 C572,290 572,258 560,236 Z" fill="#a91d22"/>' +
            '<path d="M416,326 C468,290 556,290 610,326" fill="none" stroke="#24302a" stroke-width="40" stroke-linecap="round"/>'
            '<path d="M416,326 C468,290 556,290 610,326" fill="none" stroke="#ffffff" stroke-width="30" stroke-linecap="round"/>'
            '<path d="M432,314 C470,296 520,292 560,298" fill="none" stroke="#e6edf1" stroke-width="8" stroke-linecap="round"/>' +
            circle(676, 284, 24, "#ffffff", O, 9) + circle(670, 278, 9, "#e6edf1", None))

def party_hat():
    cone = "M430,312 L512,92 L596,312 Z"
    stripes = "".join(f'<path d="M{384+i*46},344 L{450+i*46},70" stroke="{c}" stroke-width="22"/>' for i, c in enumerate(("#3ec1ff", "#ff4f7b", "#3ec1ff", "#ff4f7b", "#3ec1ff", "#ff4f7b")))
    return (f'<g transform="rotate(-8 512 300)"><defs><clipPath id="ph"><path d="{cone}"/></clipPath></defs>'
            + outline(cone, "#ffd23f") + f'<g clip-path="url(#ph)">{stripes}</g>' + f'<path d="{cone}" fill="none" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>'
            + "".join(f'<path d="M512,92 l{math.cos(a)*34:.1f},{math.sin(a)*34:.1f}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
                      for a, c in zip([i * math.pi / 5 - math.pi for i in range(6)], ("#ffd23f", "#ff4f7b", "#3ec1ff", "#7be26b", "#ffd23f", "#ff4f7b")))
            + circle(512, 92, 14, "#ffd23f", O, 7) + "</g>")

def heart_headband():
    o = ['<path d="M420,336 C440,280 584,280 604,336" fill="none" stroke="#24302a" stroke-width="22" stroke-linecap="round"/>',
         '<path d="M420,336 C440,280 584,280 604,336" fill="none" stroke="#ef5b93" stroke-width="13" stroke-linecap="round"/>']
    for (bx, by), (tx, ty) in (((470, 296), (436, 168)), ((554, 296), (590, 168))):
        pts = [(bx + (tx - bx) * t / 8 + (10 if t % 2 else -10) * (t not in (0, 8)), by + (ty - by) * t / 8) for t in range(9)]
        o.append('<path d="M' + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '" fill="none" stroke="#24302a" stroke-width="7" stroke-linejoin="round"/>')
        o.append(heart(tx, ty - 8, 44, "#ff5f97", O, 9))
    return "\n".join(o)

def top_hat(crown, band, buckle, brim=None, star_band=False, stripes=None):
    brim = brim or crown
    o = [f'<ellipse cx="512" cy="304" rx="116" ry="22" fill="{brim}" stroke="{O}" stroke-width="9"/>',
         outline("M452,302 L464,170 Q512,158 560,170 L572,302 Z", crown, 9)]
    if stripes:
        o.append('<defs><clipPath id="th"><path d="M452,302 L464,170 Q512,158 560,170 L572,302 Z"/></clipPath></defs><g clip-path="url(#th)">'
                 + "".join(f'<rect x="{458+i*24}" y="160" width="12" height="150" fill="{stripes}"/>' for i in range(5)) + "</g>"
                 + '<path d="M452,302 L464,170 Q512,158 560,170 L572,302 Z" fill="none" stroke="#24302a" stroke-width="9" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="512" cy="170" rx="48" ry="11" fill="{brim}" stroke="{O}" stroke-width="7"/>')
    o.append(outline("M455,262 L569,262 L571,292 L453,292 Z", band, 7))
    if star_band:
        o += [art.star(x, 277, 9, "#ffffff").replace(f'stroke="{art.INK}"', 'stroke="#24302a"') for x in (480, 512, 544)]
    if buckle:
        o.append(f'<rect x="494" y="258" width="36" height="38" rx="3" fill="none" stroke="{O}" stroke-width="12"/>'
                 f'<rect x="494" y="258" width="36" height="38" rx="3" fill="none" stroke="{buckle}" stroke-width="7"/>')
    return "\n".join(o)

def bunny_ears():
    o = ['<path d="M420,334 C440,282 584,282 604,334" fill="none" stroke="#24302a" stroke-width="20" stroke-linecap="round"/>',
         '<path d="M420,334 C440,282 584,282 604,334" fill="none" stroke="#f7a8c4" stroke-width="12" stroke-linecap="round"/>']
    for x, rot in ((474, -14), (552, 16)):
        o.append(f'<g transform="rotate({rot} {x} 300)">'
                 + outline(f"M{x-26},300 C{x-34},230 {x-22},142 {x},128 C{x+22},142 {x+34},230 {x+26},300 Z", "#fbf7f4", 9)
                 + f'<path d="M{x-12},292 C{x-18},236 {x-10},168 {x},154 C{x+10},168 {x+18},236 {x+12},292 Z" fill="#f7a8c4"/></g>')
    return "\n".join(o)

def witch_hat():
    cone = "M440,300 C470,246 498,176 518,124 C534,90 572,78 606,92 C580,102 562,124 556,160 C550,214 566,262 584,300 Z"
    return (f'<ellipse cx="512" cy="304" rx="132" ry="22" fill="#2b2238" stroke="{O}" stroke-width="9"/>' + outline(cone, "#352a46", 9)
            + '<path d="M452,282 C490,266 550,266 578,282 L584,300 C548,290 484,290 446,300 Z" fill="#8a4fc2" stroke="#24302a" stroke-width="6" stroke-linejoin="round"/>'
            + '<rect x="500" y="270" width="26" height="24" rx="2" fill="none" stroke="#ffd34d" stroke-width="5"/>')

HATS = {"christmas": santa_hat, "newyear": party_hat, "valentines": heart_headband, "easter": bunny_ears, "halloween": witch_hat,
        "stpatricks": lambda: top_hat("#2e9a4a", "#1b1b1b", "#ffcf3a") + f'<g transform="translate(578 262) scale(2.4) translate(-578 -262)">{shamrock(578, 262, 14, -20)}</g>',
        "july4": lambda: top_hat("#ffffff", "#2a4da0", None, brim="#2a4da0", star_band=True, stripes="#d63a3a"),
        "thanksgiving": lambda: top_hat("#2b2b2b", "#151515", "#d9b45a")}

def decorations(key):
    """(back, front) for a holiday: back goes between the scene and the chicken, front over everything."""
    back, front = [], [in_chicken(HATS[key]())]
    if key == "christmas":
        back += [snow_cap(ROOF), string_lights(TRIM, ("#ff4b4b", "#3ddc7a", "#ffd23f", "#4fb6ff"))]
        back += [f'<path d="M{x-7},339 q7,-9 14,0 Z" fill="#fff" stroke="#bcd6e6" stroke-width="1.5"/>' for x in range(8, 478, 36)]
        # snow on the hilltops (behind everything, so in the back layer) and drifts on the grass
        back.insert(0, '<path d="M0,318 C90,296 170,300 250,312 C340,326 410,300 500,296 C600,292 690,310 800,302 L800,312 C690,320 600,303 500,307 C410,311 340,337 250,323 C170,311 90,307 0,329 Z" fill="#f4f9fc"/>'
                       '<path d="M0,352 C110,338 200,344 300,352 C380,358 440,346 520,346 C620,346 700,356 800,350 L800,362 C700,368 620,358 520,358 C440,358 380,370 300,364 C200,356 110,350 0,364 Z" fill="#ffffff"/>')
        drift = ("M0,377 C40,367 90,369 130,373 C180,378 220,365 270,367 C330,369 360,379 410,377 C470,375 500,366 560,368 "
                 "C620,370 650,379 700,377 C740,375 770,367 800,369 L800,390 C760,393 720,388 680,391 C620,395 580,389 520,390 "
                 "C460,392 420,388 370,391 C320,394 280,388 230,390 C170,392 120,388 70,391 C40,393 20,389 0,391 Z")
        front.append(f'<path d="{drift}" fill="#ffffff" stroke="#bcd6e6" stroke-width="2" stroke-linejoin="round"/>'
                     '<path d="M30,374 C60,371 90,372 115,375 M300,369 C330,370 350,375 380,376 M590,370 C620,372 640,377 670,377" fill="none" stroke="#dfeaf2" stroke-width="2.5" stroke-linecap="round"/>')
        front.append(scatter(11, 26, (350, 4, 800, 330), lambda r, x, y: snowflake(x, y, r.uniform(3.5, 7.5))))
    elif key == "newyear":
        back += [burst(392, 46, 30, "#ffd23f"), burst(534, 82, 22, "#ff4f7b", "#ffe1ea"), burst(790, 150, 20, "#3ec1ff", "#e3f6ff")]
        front.append(scatter(5, 56, (350, 4, 800, 372), confetti_bit))
    elif key == "valentines":
        back.append("".join(heart(x, y + 10, 6.5, c, INK, 1.4) for (x, y), c in zip(along(TRIM, 26)[1:-1], ("#e8364f", "#ff8fb4") * 9)))
        back.append("".join(heart(x, y, k, c, INK, 1.8) for x, y, k, c in ((390, 54, 13, "#ff8fb4"), (515, 30, 9, "#e8364f"), (542, 88, 11, "#ff5f8f"), (782, 112, 10, "#ff8fb4"))))
    elif key == "stpatricks":
        cx, cy, r0 = 240, 372, 196          # behind the motto: the arc tops out just under the title
        arc = "".join(f'<path d="M{cx-r0+i*7.5},{cy} A{r0-i*7.5},{r0-i*7.5} 0 0 1 {cx+r0-i*7.5},{cy}" fill="none" stroke="{c}" stroke-width="8"/>'
                      for i, c in enumerate(("#ff5a5a", "#ff9f40", "#ffd23f", "#62d26f", "#3ec1ff", "#8a6cff")))
        back.append(f'<g opacity=".8">{arc}</g>')
        front += [shamrock(x, y - 6, 9, r) for (x, y), r in zip(GROUND_SPOTS + [(458, 392)], (-15, 10, -5, 20))]
    elif key == "easter":
        back.append(pennants(TRIM, ("#ffb3cf", "#b7e4ff", "#fff0a6", "#c9f2b5", "#dcc8ff")))
        front += [egg(x, y - 8, 9.5, r, col, band) for (x, y), r, col, band in zip(GROUND_SPOTS + [(462, 394)], (-12, 15, -8, 10),
                  ("#ffb3cf", "#b7e4ff", "#fff0a6", "#c9f2b5"), ("#ff6fa3", "#4fa8e8", "#ffcf3a", "#6fc95a"))]
    elif key == "july4":
        back += [burst(392, 46, 28, "#ff4b4b"), burst(520, 76, 22, "#ffffff", "#cfe6ff"), burst(790, 150, 20, "#3e7bff", "#dbe7ff")]
        back.append(pennants(TRIM, ("#d63a3a", "#ffffff", "#2a4da0")))
        front += [flag(x, y, 9) for x, y in ((566, 389), (784, 389))]
    elif key == "halloween":
        back += [bat(x, y, k) for x, y, k in ((392, 52, 16), (528, 86, 12), (470, 112, 9), (782, 124, 11))]
        web = "".join(f'<path d="M478,214 L{478+math.cos(a)*44:.1f},{214+math.sin(a)*44:.1f}" stroke="#eeeeee" stroke-width="1.4"/>' for a in [i * math.pi / 8 for i in range(5)])
        web += "".join(f'<path d="M' + " L".join(f"{478+math.cos(i*math.pi/8)*r:.1f},{214+math.sin(i*math.pi/8)*r:.1f}" for i in range(5)) + '" fill="none" stroke="#eeeeee" stroke-width="1.2"/>' for r in (14, 26, 38))
        back.append(web)
        front += [pumpkin(574, 375, 13), pumpkin(784, 372, 16)]
    elif key == "thanksgiving":
        front.append(scatter(9, 16, (350, 10, 800, 360), lambda r, x, y: leaf(x, y, r.uniform(6, 9), r.uniform(0, 360), r.choice(("#e8742a", "#d9472b", "#f2b233", "#b8561f")))))
        front += [pumpkin(574, 378, 11, face=False), pumpkin(786, 375, 14, face=False)]
    return svg("".join(back)), svg("".join(front))

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    www = os.path.join(here, "..", "www")
    files = {"scene-day.svg": scene(), "scene-night.svg": scene(night=True), "chicken.svg": chicken_layer()}
    os.makedirs(os.path.join(www, "deco"), exist_ok=True)
    for key in HATS:
        back, front = decorations(key)
        files[f"deco/{key}-back.svg"], files[f"deco/{key}-front.svg"] = back, front
    for name, s in files.items():
        open(os.path.join(www, name), "w").write(s)
    print("wrote", len(files), "files:", ", ".join(f"{n} {len(s)//1024}K" for n, s in files.items()))
