"""Bulk Mania logo: a cartoon chicken with huge tattooed cartoon arms, fists planted on the grass,
under a light blue sky. Writes the SVGs for the app header (www/chicken.svg)
and for the Android icon layers. Run: python3 icon/art.py, then render the PNGs (see README)."""
import math, os

O = "#22302a"          # outline
W = 14                 # outline width, in a 1024 square
WHITE, SHADE = "#ffffff", "#dfe7ea"
RED, BEAK = "#e8412f", "#ffb52e"
KRAFT, KRAFT_D, HANDLE = "#d39b5d", "#b37b41", "#7d5127"
LEAF, LEAF_D = "#5cbc49", "#3f9a34"
SKY, GRASS, GRASS_D = "#a8dcf6", "#67c24a", "#4ba337"
SKIN, SKIN_D, SKIN_L = "#eeb183", "#c97f52", "#fbd3b0"
INK, TAT_RED, TAT_CREAM = "#1f3d66", "#d63a2b", "#fbebc7"

UP = 60                # the chicken is drawn 60 higher than its body coordinates
FEET = 866 - UP        # where the feet meet the ground
TOP, BOTTOM = 172, 834 # top of the comb, bottom of the bags (after UP)
MID = (TOP + BOTTOM) / 2

def circle(x, y, r, fill, stroke=O, sw=W):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{s}/>'

def line(d, c=SKIN_D, w=8, op=1):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

# ---------- The arms: drawn in detail, hanging low and bowed out like the sketch ----------
# Shading is painted over the skin (and the tattoos) with multiply, so ink sits under the same shadows.
M1, M2, M3, M4 = "#e8d7bd", "#cba78e", "#a77c5f", "#876148"   # multiply: light shadow, core shadow, groove, deep crease
HI1, HI2 = "#f8c9a0", "#ffe6d0"                                 # highlight, shine
VEIN_BODY = "#e9a574"
NAIL = "#f6d6c4"

ARM = ("M392,462 C386,414 356,378 310,376 C262,374 226,402 216,446 "    # deltoid cap
       "C213,466 214,486 204,502 "                                         # deltoid tucks in where it inserts
       "C160,500 112,524 102,574 C98,598 104,614 100,630 "                 # triceps, outer head, bulging out
       "C96,662 108,698 128,716 "                                          # lower triceps into the elbow
       "C110,724 98,744 98,766 C98,796 116,826 156,840 L300,812 "         # elbow, brachioradialis bulge, wrist
       "C304,790 306,764 302,740 C298,716 288,700 272,688 "               # flexors bulging on the inside
       "C262,680 254,672 246,666 C270,650 292,624 292,590 "               # inner elbow, biceps peak
       "C292,566 306,556 330,556 C348,556 362,560 372,566 Z")             # armpit, back to the body
def _n(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
    return -dy / L, dx / L
def lens(a, b, c, w, fill, op=1):
    """A brush stroke along the curve a-c-b: w wide in the middle, pointed at both ends."""
    nx, ny = _n(a, b)
    return (f'<path d="M{a[0]},{a[1]} Q{c[0]+nx*w:.1f},{c[1]+ny*w:.1f} {b[0]},{b[1]} '
            f'Q{c[0]-nx*w:.1f},{c[1]-ny*w:.1f} {a[0]},{a[1]} Z" fill="{fill}" opacity="{op}"/>')
def sliver(a, b, c, d, fill, op=1):
    """A shading sliver on one side of the curve a-c-b, about d thick in the middle (negative d: other side)."""
    nx, ny = _n(a, b)
    return (f'<path d="M{a[0]},{a[1]} Q{c[0]},{c[1]} {b[0]},{b[1]} '
            f'Q{c[0]+nx*d*2:.1f},{c[1]+ny*d*2:.1f} {a[0]},{a[1]} Z" fill="{fill}" opacity="{op}"/>')
def hatch(x0, y0, x1, y1, n, length, ang, col=M3, op=.55, w=1.6):
    """n short parallel pen strokes spread from (x0,y0) to (x1,y1)."""
    dx, dy = math.cos(math.radians(ang)) * length, math.sin(math.radians(ang)) * length
    return "".join(f'<path d="M{x0+(x1-x0)*i/(n-1):.1f},{y0+(y1-y0)*i/(n-1):.1f} l{dx:.1f},{dy:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>' for i in range(n))
def _spline(pts, n=14, closed=False):
    """Points along a smooth Catmull-Rom curve through pts (any number of values per point)."""
    P = list(pts)
    P = ([P[-1]] + P + [P[0], P[1]]) if closed else ([P[0]] + P + [P[-1]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                     + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in range(len(p1))))
    if not closed:
        out.append(tuple(P[-2]))
    return out
def brush(pts, fill=O, op=1, blend=False, k=1.0):
    """An inked stroke through pts [(x, y, width), ...]; width 0 gives a pointed end. k scales every width."""
    S = _spline(pts)
    L, R = [], []
    for i, (x, y, w) in enumerate(S):
        a, b = S[max(i - 1, 0)], S[min(i + 1, len(S) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]; d = math.hypot(tx, ty) or 1
        h = max(w, 0) * k / 2
        L.append((x - ty / d * h, y + tx / d * h)); R.append((x + ty / d * h, y - tx / d * h))
    st = ' style="mix-blend-mode:multiply"' if blend else ""
    return '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in L + R[::-1]) + f' Z" fill="{fill}" opacity="{op}"{st}/>'
def blob(pts, fill, op=1):
    """A smooth closed shape through pts."""
    return '<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in _spline(pts, closed=True)) + f' Z" fill="{fill}" opacity="{op}"/>'
def vein(d, w=7):
    return (f'<path d="{d}" fill="none" stroke="{M3}" stroke-width="{w+3.5}" stroke-linecap="round" opacity=".7" style="mix-blend-mode:multiply"/>'
            f'<path d="{d}" fill="none" stroke="{VEIN_BODY}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{HI1}" stroke-width="{w*0.38:.1f}" stroke-linecap="round" transform="translate(-1.2,-1)"/>')

ARM_DEFS = (f'<clipPath id="armClip"><path d="{ARM}"/></clipPath>'
            '<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>'
            + "".join(f'<radialGradient id="{i}" cx="{x}" cy="{y}" r="{r}" gradientUnits="userSpaceOnUse">'
                      f'<stop offset="0" stop-color="{HI1}" stop-opacity=".95"/><stop offset=".55" stop-color="{HI1}" stop-opacity=".35"/>'
                      f'<stop offset="1" stop-color="{HI1}" stop-opacity="0"/></radialGradient>'
                      for i, x, y, r in (("gDelt", 244, 452, 78), ("gBi", 226, 630, 44), ("gTri", 160, 650, 34), ("gFore", 178, 772, 42))))

# Muscle grooves on the left arm, as (x, y, width) points. Shared by the shading and the ink.
G_DELT_LOW  = [(204,502,7), (232,528,7.5), (272,544,5.5), (318,550,0)]          # bottom of the deltoid
G_DELT_REAR = [(272,390,0), (246,420,4.5), (230,458,4.5), (220,496,0)]          # rear head of the deltoid
G_BI_TRI    = [(216,524,6.5), (206,560,6.5), (204,600,5), (212,636,5), (234,664,0)]   # biceps against triceps and brachialis
G_TRI_LOW   = [(100,630,7), (132,628,6.5), (166,614,4.5), (198,592,0)]          # bottom of the triceps' outer head
G_BI_HEADS  = [(268,548,0), (259,596,3), (248,644,0)]                           # the two heads of the biceps
G_ELBOW     = [(128,716,7), (150,722,5), (176,718,0)]                           # elbow crease
G_IN_ELBOW  = [(214,666,0), (234,674,4.5), (256,680,3), (272,690,0)]            # inside of the elbow
G_BRACHIO   = [(150,724,0), (166,760,5.5), (190,800,5.5), (206,830,0)]          # brachioradialis
G_EXT       = [(198,700,0), (214,744,4.5), (232,790,4.5), (244,824,0)]          # wrist extensor
G_FLEX      = [(250,684,0), (260,730,5), (268,780,4.5), (272,818,0)]            # flexors

def arm(ink=""):
    """One huge cartoon arm with every major muscle cut in: deltoid with its rear head, biceps with two heads,
    triceps, brachialis and three forearm muscles, each with its own shadow, fibres and shine. ink: this arm's tattoos."""
    o = [f'<g clip-path="url(#armClip)">', f'<path d="{ARM}" fill="{SKIN}"/>', ink]
    # veins first, so the shadows fall over them too
    o += [vein("M246,556 C240,586 238,616 244,646", 6), vein("M241,604 C252,612 262,622 270,636", 4.5),
          vein("M250,690 C244,724 236,756 228,790 C224,806 226,820 230,834", 5.5), vein("M236,756 C250,772 260,794 266,816", 4.5)]
    # 1. the shadow side of every muscle (multiply, so the tattoos are shaded with the skin)
    o.append('<g style="mix-blend-mode:multiply">' + "".join([
        blob([(200,500),(232,528),(272,546),(320,552),(360,552),(360,528),(322,534),(280,528),(242,512),(214,486)], M1),   # deltoid, lower edge
        blob([(276,388),(248,420),(232,458),(220,498),(212,492),(222,454),(238,418),(262,392)], M1, .8),                    # rear deltoid
        blob([(330,546),(286,576),(268,612),(252,644),(236,670),(320,690),(360,560)], M1),                                   # biceps, side facing the body
        blob([(96,632),(132,632),(168,618),(202,594),(208,560),(218,524),(202,526),(192,558),(188,584),(164,600),(132,614),(96,616)], M1),  # triceps
        blob([(120,720),(160,722),(204,690),(230,668),(212,656),(184,676),(150,700),(118,706)], M1),                         # brachialis
        blob([(150,724),(166,760),(190,800),(208,834),(188,836),(172,800),(152,764),(138,728)], M1),                         # brachioradialis
        blob([(198,700),(214,744),(232,790),(246,826),(232,828),(218,792),(200,748),(186,708)], M1, .85),                    # extensor
        blob([(262,688),(284,730),(290,772),(290,820),(330,820),(330,690)], M1),                                             # flexors
        blob([(240,664),(274,688),(266,706),(240,700),(218,680)], M2, .7),                                                   # biceps shading the inner elbow
        blob([(124,714),(162,718),(182,716),(164,730),(128,734)], M2, .7),                                                   # elbow
    ]) + '</g>')
    # 2. a dark halo along the deepest cuts
    for g in (G_DELT_LOW, G_BI_TRI, G_TRI_LOW, G_ELBOW, G_IN_ELBOW, G_BRACHIO, G_FLEX):
        o.append(brush(g, M2, .85, True, k=2.6))
    # 3. muscle fibres
    fibres = [
        [(222,492,0), (250,500,2.2), (292,510,2), (330,516,0)],                    # deltoid, under the tattoo
        [(226,500,0), (262,516,2.2), (304,526,0)],
        [(246,404,0), (234,440,2), (224,476,0)], [(258,398,0), (244,436,2), (232,474,0)],   # rear deltoid
        [(228,546,0), (218,592,2.2), (226,640,0)], [(244,548,0), (236,596,2.2), (238,644,0)],  # biceps
        [(282,566,0), (274,606,2.2), (256,646,0)],
        [(194,518,0), (140,546,2.4), (112,598,0)], [(198,534,0), (154,566,2.4), (128,616,0)],  # triceps
        [(200,552,0), (170,584,2.2), (150,616,0)],
        [(116,646,0), (148,664,2.2), (190,660,0)], [(120,676,0), (152,690,2), (186,684,0)],    # brachialis
        [(122,736,0), (110,772,2.4), (132,822,0)], [(138,730,0), (128,772,2.4), (152,826,0)],  # brachioradialis
        [(176,722,0), (194,766,2.2), (214,818,0)],                                             # extensor
        [(238,700,0), (244,750,2.2), (250,806,0)],                                             # middle of the forearm
        [(268,700,0), (282,746,2.2), (284,800,0)],                                             # flexors
    ]
    for f in fibres:
        o.append(brush(f, M3, .55, True))
    # 4. light on each muscle
    o += [lens((234,410), (352,394), (292,364), 11, HI1), lens((260,398), (330,390), (296,378), 3.8, HI2),   # deltoid
          lens((238,420), (224,474), (224,446), 5, HI1, .75),                                               # rear deltoid
          lens((226,548), (234,630), (214,590), 10, HI1), lens((227,566), (230,612), (220,588), 3.4, HI2),  # biceps
          lens((120,548), (108,612), (100,578), 9, HI1), lens((114,564), (106,598), (102,580), 3, HI2),    # triceps
          lens((112,642), (120,696), (104,668), 6, HI1, .9),                                                # brachialis
          lens((112,738), (110,800), (96,768), 8, HI1), lens((108,754), (106,786), (100,770), 2.8, HI2),   # brachioradialis
          lens((178,726), (206,788), (184,758), 5, HI1, .85),                                               # extensor
          lens((262,700), (284,756), (268,726), 5, HI1, .85)]                                               # flexors
    # 6. ink: every muscle cut
    for g, op in ((G_DELT_LOW, 1), (G_DELT_REAR, 1), (G_BI_TRI, 1), (G_TRI_LOW, 1), (G_BI_HEADS, .6), (G_ELBOW, 1),
                  (G_IN_ELBOW, 1), (G_BRACHIO, 1), (G_EXT, .85), (G_FLEX, 1)):
        o.append(brush(g, O, op))
    o.append('</g>')
    o.append(f'<path d="{ARM}" fill="none" stroke="{O}" stroke-width="{W}" stroke-linejoin="round"/>')
    o.append(fist())
    cuff = ((384, 474, 20), (372, 500, 21), (364, 528, 21), (360, 556, 20), (364, 582, 18))
    for (cx, cy, r) in cuff:
        o.append(circle(cx, cy, r, WHITE, O, 10))
    for (cx, cy, r) in cuff:
        o.append(circle(cx + 12, cy, r, WHITE, None))
    return "\n".join(o)

def fist():
    """A big fist resting on the ground, palm toward us: four fingers in front, the thumb across them from the outside."""
    o = []
    body = "M150,816 C140,836 142,868 160,884 C186,898 276,900 306,884 C324,872 328,840 314,814 C300,794 262,786 230,790 C196,794 164,800 150,816 Z"
    o.append(f'<path d="{body}" fill="{SKIN}" stroke="{O}" stroke-width="{W}" stroke-linejoin="round"/>')
    o.append(f'<g style="mix-blend-mode:multiply">{sliver((150, 850), (310, 878), (230, 914), 8, M1)}</g>')
    o.append(lens((164, 812), (286, 796), (222, 784), 5, HI1))
    for (x0, x1) in ((166, 204), (204, 241), (241, 278), (278, 312)):           # fingers, pinky to index
        o.append(f'<rect x="{x0}" y="838" width="{x1-x0}" height="58" rx="17" fill="{SKIN}" stroke="{O}" stroke-width="7"/>')
        o.append(f'<path d="M{x0+8},888 Q{(x0+x1)/2},894 {x1-8},888" fill="none" stroke="{M1}" stroke-width="5" stroke-linecap="round" style="mix-blend-mode:multiply"/>')
        o.append(f'<path d="M{x0+9},848 Q{(x0+x1)/2},843 {x1-9},848" fill="none" stroke="{HI1}" stroke-width="4" stroke-linecap="round"/>')
    thumb = "M326,812 C304,806 262,810 238,824 C224,832 226,852 242,852 C268,852 302,846 328,840 Z"
    o.append(f'<path d="{thumb}" fill="{SKIN}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<g style="mix-blend-mode:multiply">{sliver((244, 850), (326, 840), (284, 858), 5, M1)}</g>')
    o.append(lens((250, 822), (318, 812), (284, 808), 3, HI1))
    o.append(f'<path d="M236,830 C230,838 234,848 244,848 L256,846 C260,838 258,830 252,826 Z" fill="{NAIL}" stroke="{O}" stroke-width="3.5" stroke-linejoin="round"/>')
    # Drawn with the thumb on the inside, then flipped about the fist's middle (x 234):
    # palm toward us and hanging down, the thumb sits on the outside with the index finger next to it.
    return '<g transform="translate(468,0) scale(-1,1)">' + "\n".join(o) + "</g>"

def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'

def nautical_star(cx, cy, r, dark, light):
    """A two-tone nautical star, the old-school sailor tattoo."""
    o = []
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        l = (cx + r * .42 * math.cos(a - math.pi / 5), cy + r * .42 * math.sin(a - math.pi / 5))
        rr = (cx + r * .42 * math.cos(a + math.pi / 5), cy + r * .42 * math.sin(a + math.pi / 5))
        o.append(f'<polygon points="{cx},{cy} {l[0]:.1f},{l[1]:.1f} {tip[0]:.1f},{tip[1]:.1f}" fill="{dark}"/>')
        o.append(f'<polygon points="{cx},{cy} {tip[0]:.1f},{tip[1]:.1f} {rr[0]:.1f},{rr[1]:.1f}" fill="{light}"/>')
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * .42
        pts.append(f"{cx + rad*math.cos(a):.1f},{cy + rad*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    return "".join(o)

def banner(cx, cy, w, text, size=17):
    """A ribbon banner with folded tails and a word on it."""
    h = 24; x0, x1 = cx - w / 2, cx + w / 2
    tails = (f'M{x0+4},{cy-4} L{x0-14},{cy-2} L{x0-6},{cy+8} L{x0-14},{cy+18} L{x0+8},{cy+16} Z '
             f'M{x1-4},{cy-4} L{x1+14},{cy-2} L{x1+6},{cy+8} L{x1+14},{cy+18} L{x1-8},{cy+16} Z')
    o = [f'<path d="{tails}" fill="#e2c48d" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>',
         f'<path d="M{x0},{cy-h/2} Q{cx},{cy-h/2-6} {x1},{cy-h/2} L{x1},{cy+h/2} Q{cx},{cy+h/2-6} {x0},{cy+h/2} Z" fill="{TAT_CREAM}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',
         f'<path d="M{x0+6},{cy+h/2-5} Q{cx},{cy+h/2-10} {x1-6},{cy+h/2-5}" fill="none" stroke="#e2c48d" stroke-width="3"/>',
         f'<text x="{cx}" y="{cy+size*0.36:.1f}" text-anchor="middle" font-family="Arial Black,Arial,Helvetica,sans-serif" font-weight="900" font-size="{size}" fill="{INK}" letter-spacing="1">{text}</text>']
    return "".join(o)

def tattoos(side):
    """Old-school flash: a heart with a rose and a MOM banner, and a nautical star on the left arm;
    a crossed fork and knife with a BULK banner, and a dumbbell on the right."""
    t = []
    if side == "right":
        return right_tattoos()
    hx, hy, k = 302, 448, 25
    heart = (f'M{hx},{hy+k*0.9} C{hx-k*1.5},{hy-k*0.05} {hx-k*0.85},{hy-k*1.3} {hx},{hy-k*0.58} '
             f'C{hx+k*0.85},{hy-k*1.3} {hx+k*1.5},{hy-k*0.05} {hx},{hy+k*0.9} Z')
    # rose and leaves tucked behind the heart
    t.append(f'<ellipse cx="{hx-30}" cy="{hy-30}" rx="15" ry="9" transform="rotate(-35 {hx-30} {hy-30})" fill="#4f9a4a" stroke="{INK}" stroke-width="3.5"/>')
    t.append(f'<ellipse cx="{hx+32}" cy="{hy-28}" rx="14" ry="8" transform="rotate(30 {hx+32} {hy-28})" fill="#4f9a4a" stroke="{INK}" stroke-width="3.5"/>')
    t.append(f'<circle cx="{hx-18}" cy="{hy-34}" r="13" fill="{TAT_RED}" stroke="{INK}" stroke-width="3.5"/>'
             f'<path d="M{hx-24},{hy-34} q6,-8 12,0 q-6,6 -10,-1 M{hx-18},{hy-42} q8,2 6,10" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
    t.append(f'<path d="{heart}" fill="{TAT_RED}"/>')
    t.append(f'<path d="M{hx+4},{hy+k*0.7} C{hx+k*1.1},{hy+k*0.05} {hx+k*1.05},{hy-k*0.8} {hx+k*0.55},{hy-k*0.95} '
             f'C{hx+k*1.35},{hy-k*0.45} {hx+k*1.2},{hy+k*0.25} {hx+4},{hy+k*0.7} Z" fill="#9c2216" opacity=".75"/>')        # shading
    t.append(f'<path d="{heart}" fill="none" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>')
    t.append(f'<path d="M{hx-k*0.95},{hy-k*0.35} Q{hx-k*0.85},{hy-k*0.95} {hx-k*0.35},{hy-k*0.92}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>')
    t.append(banner(hx, hy + 4, 62, "MOM", 16))
    return f'<g transform="rotate(-8 302 448)">' + "\n".join(t) + "</g>" + nautical_star(136, 780, 18, INK, "#f2c230")

def right_tattoos():
    t = []
    fx, fy = 1024 - 302, 444
    for rot, kind in ((-34, "knife"), (34, "fork")):
        g = f'<g transform="translate({fx} {fy}) rotate({rot})">'
        if kind == "knife":
            g += (f'<rect x="-6" y="10" width="12" height="30" rx="4" fill="#8b5a2b" stroke="{INK}" stroke-width="3.5"/>'
                  f'<circle cx="0" cy="18" r="2" fill="#f2d39a"/><circle cx="0" cy="31" r="2" fill="#f2d39a"/>'
                  f'<path d="M-6,10 L-6,-38 Q12,-30 8,10 Z" fill="#dfe8ee" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
                  f'<path d="M-1,4 L-1,-30" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>')
        else:
            g += (f'<rect x="-4.5" y="-4" width="9" height="44" rx="4" fill="#dfe8ee" stroke="{INK}" stroke-width="3.5"/>'
                  f'<path d="M-11,-40 L-11,-14 Q-11,-4 0,-4 Q11,-4 11,-14 L11,-40" fill="#dfe8ee" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
                  f'<path d="M-4,-40 L-4,-14 M4,-40 L4,-14" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
        t.append(g + '</g>')
    t.append(banner(fx, fy + 10, 66, "BULK", 15))
    for (x, y) in ((fx - 42, fy - 30), (fx + 42, fy - 30)):
        t.append(star(x, y, 8, "#f2c230"))
    dx, dy = 1024 - 136, 780                                                      # dumbbell, along the forearm
    db = [f'<rect x="{dx-26}" y="{dy-3}" width="52" height="6" rx="3" fill="#b8c6cf" stroke="{INK}" stroke-width="3"/>']
    for sx in (-1, 1):
        db.append(f'<rect x="{dx+sx*22-7}" y="{dy-16}" width="14" height="32" rx="4" fill="#3b4a5a" stroke="{INK}" stroke-width="3"/>'
                  f'<rect x="{dx+sx*31-4}" y="{dy-11}" width="8" height="22" rx="3" fill="#3b4a5a" stroke="{INK}" stroke-width="3"/>'
                  f'<path d="M{dx+sx*22-3},{dy-11} l0,10" stroke="#8fa3b3" stroke-width="2.5" stroke-linecap="round"/>')
    dumbbell = f'<g transform="rotate(-73 {dx} {dy})">' + "".join(db) + "</g>"
    return f'<g transform="rotate(8 722 444)">' + "\n".join(t) + "</g>" + dumbbell

def legs():
    out = []
    for x, d in ((474, -1), (550, 1)):
        foot = (x + 8 * d, 846)
        toes = [(foot[0] - 40, 862), (foot[0] - 2 * d, 872), (foot[0] + 36, 862)]
        segs = [((x, 760), foot)] + [(foot, t) for t in toes]
        for col, w in ((O, 30), (BEAK, 15)):
            for a, b in segs:
                out.append(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    return "\n".join(out)

def chicken():
    body = "M512,300 C598,300 646,356 650,432 C654,494 706,552 704,640 C702,734 622,782 512,782 C402,782 322,734 320,640 C318,552 370,494 374,432 C378,356 426,300 512,300 Z"
    shade = "M326,660 C344,742 424,782 512,782 C600,782 680,742 698,660 C664,728 594,756 512,756 C430,756 360,728 326,660 Z"
    g = [legs()]
    g += [circle(468, 296, 30, RED), circle(512, 268, 36, RED), circle(556, 296, 30, RED)]
    g.append(f'<path d="{body}" fill="{WHITE}" stroke="{O}" stroke-width="{W}" stroke-linejoin="round"/>')
    g.append(f'<path d="{shade}" fill="{SHADE}"/>')
    for x in (482, 512, 542):
        y = 640 if x == 512 else 624
        g.append(f'<path d="M{x-14},{y} Q{x},{y+14} {x+14},{y}" fill="none" stroke="#c9d4da" stroke-width="7" stroke-linecap="round"/>')
    g += [f'<circle cx="{x}" cy="446" r="18" fill="#ff9c8a" opacity=".55"/>' for x in (428, 596)]
    g.append(shades())
    g.append(f'<path d="M430,340 L496,360 M528,360 L594,340" stroke="{O}" stroke-width="16" stroke-linecap="round"/>')
    g.append(f'<ellipse cx="512" cy="502" rx="17" ry="24" fill="{RED}" stroke="{O}" stroke-width="10"/>')
    g.append(mustache())
    g.append(f'<path d="M476,430 L548,430 L512,478 Z" fill="{BEAK}" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
    g.append(f'<path d="M490,440 L534,440" stroke="#e8962a" stroke-width="6" stroke-linecap="round"/>')
    g.append(arm(tattoos("left")))
    unmirror = f'<g transform="translate(1024,0) scale(-1,1)">{tattoos("right")}</g>'
    g.append(f'<g transform="translate(1024,0) scale(-1,1)">{arm(unmirror)}</g>')
    return f'<defs>{ARM_DEFS}</defs><g transform="translate(0,{-UP})">' + "\n".join(g) + "</g>"

def shades():
    """Black wraparound sunglasses with a shine."""
    lens_shape = ("M416,386 C450,370 490,372 512,384 C534,372 574,370 608,386 C614,402 610,424 598,434 "
                  "C578,442 550,438 530,428 C522,422 502,422 494,428 C474,438 446,442 426,434 C414,424 410,402 416,386 Z")
    K = "#141618"
    o = ['<defs><linearGradient id="smoke" x1="0" y1="372" x2="0" y2="440" gradientUnits="userSpaceOnUse">'
         '<stop offset="0" stop-color="#4d565e"/><stop offset=".5" stop-color="#1d2125"/><stop offset="1" stop-color="#0c0d0f"/></linearGradient></defs>']
    o.append(f'<path d="M418,394 L382,401 M606,394 L642,401" stroke="{K}" stroke-width="15" stroke-linecap="round"/>')   # arms of the glasses
    o.append(f'<path d="{lens_shape}" fill="url(#smoke)" stroke="{K}" stroke-width="11" stroke-linejoin="round"/>')
    o.append(f'<path d="M422,388 C452,374 490,376 512,388 C534,376 572,374 602,388" fill="none" stroke="{K}" stroke-width="11" stroke-linecap="round"/>')  # top of the frame
    o.append('<path d="M432,384 C456,376 486,377 504,385 M520,385 C538,377 568,376 592,384" fill="none" stroke="#5b646c" stroke-width="2.5" stroke-linecap="round"/>')
    for x in (440, 538):                                                                                                         # shine
        o.append(f'<path d="M{x},424 L{x+22},396" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>')
        o.append(f'<path d="M{x+18},426 L{x+32},408" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".5"/>')
    return "\n".join(o)

def mustache():
    """A big black horseshoe mustache under the beak, drooping down both sides."""
    shape = ("M512,458 C540,452 572,456 590,470 C600,478 604,494 602,516 C600,540 596,560 588,574 "
             "C580,578 574,572 574,562 C574,540 572,516 562,500 C552,488 534,484 512,488 "
             "C490,484 472,488 462,500 C452,516 450,540 450,562 C450,572 444,578 436,574 "
             "C428,560 424,540 422,516 C420,494 424,478 434,470 C452,456 484,452 512,458 Z")
    o = [f'<path d="{shape}" fill="#16181a" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>']
    for d in ("M470,470 Q450,490 446,530", "M492,468 Q470,480 462,494", "M554,470 Q574,490 578,530",
              "M532,468 Q554,480 562,494", "M436,500 Q432,530 440,560", "M588,500 Q592,530 584,560"):
        o.append(f'<path d="{d}" fill="none" stroke="#3c4248" stroke-width="4" stroke-linecap="round"/>')
    o.append('<path d="M480,464 Q500,458 512,462 Q524,458 544,464" fill="none" stroke="#68727b" stroke-width="5" stroke-linecap="round"/>')
    return "\n".join(o)

def cloud(cx, cy, k):
    return (f'<g fill="#fff" opacity=".92" transform="translate({cx},{cy}) scale({k})"><circle cx="-46" cy="10" r="34"/>'
            f'<circle cx="0" cy="-8" r="46"/><circle cx="48" cy="10" r="34"/><rect x="-80" y="10" width="160" height="34" rx="17"/></g>')

def sky_and_grass(grass_top, clouds=()):
    s = [f'<rect width="1024" height="1024" fill="{SKY}"/>'] + [cloud(*c) for c in clouds]
    wave = f"M0,{grass_top+14} " + " ".join(f"Q{x+64},{grass_top-14 if (x//128)%2==0 else grass_top+30} {x+128},{grass_top+8}" for x in range(0, 1024, 128))
    s.append(f'<path d="{wave} L1024,1024 L0,1024 Z" fill="{GRASS}"/>')
    for x in range(40, 1024, 96):
        y = grass_top + 46 + (x * 37 % 60)
        s.append(f'<path d="M{x},{y} l-10,-22 M{x},{y} l2,-28 M{x},{y} l14,-22" stroke="{GRASS_D}" stroke-width="7" stroke-linecap="round" fill="none"/>')
    return "\n".join(s)

def ground_shadow():
    s = f'<ellipse cx="512" cy="{FEET}" rx="120" ry="16" fill="#1c5a12" opacity=".22"/>'
    for x in (236, 788):   # under the fists
        s += f'<ellipse cx="{x}" cy="{FEET + 30}" rx="100" ry="14" fill="#1c5a12" opacity=".22"/>'
    return s

def svg(body, view="0 0 1024 1024", w=1024, h=1024, defs=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{view}">{defs}{body}</svg>'

def full(rounded=0):
    """The whole picture: sky, grass and the chicken. rounded: corner radius, for the legacy icon."""
    inner = sky_and_grass(FEET - 26, clouds=((150, 120, .8), (880, 210, .6))) + ground_shadow() + chicken()
    if not rounded:
        return svg(inner)
    return svg(f'<g clip-path="url(#r)">{inner}</g>', defs=f'<defs><clipPath id="r"><rect width="1024" height="1024" rx="{rounded}"/></clipPath></defs>')

# Android adaptive icon: two 108dp layers; launchers show the middle 72dp and may crop to a 66dp circle.
FG_SCALE = 0.62
def fg():
    return svg(f'<g transform="translate(512 512) scale({FG_SCALE}) translate(-512 {-MID})">{ground_shadow()}{chicken()}</g>')
def bg():
    feet = 512 + (FEET - MID) * FG_SCALE
    return svg(sky_and_grass(int(feet - 16), clouds=((330, 300, .5),)))
def splash_logo():
    hill = f'<ellipse cx="512" cy="{FEET + 40}" rx="420" ry="70" fill="{GRASS}"/>'
    return svg(f'{hill}{ground_shadow()}{chicken()}')

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"full.svg": full(), "badge.svg": full(rounded=230), "fg.svg": fg(), "bg.svg": bg(), "splash_logo.svg": splash_logo()}
    for name, s in out.items():
        open(os.path.join(here, name), "w").write(s)
    open(os.path.join(here, "..", "www", "chicken.svg"), "w").write(svg(chicken(), view="88 160 848 690", w=848, h=690))
    print("wrote", ", ".join(out), "and www/chicken.svg")
