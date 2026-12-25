"""The flagship's decks, room by room, in the coordinates of layout.py. One mesh per room, plus solids and lamps for the framework."""
import json, math, random, sys
from kit import *
from layout import ROOMS, DOORS, STATIONS, HELLPODS

R = random.Random(4)
MESH, CEIL, SOLID, LAMPS, TEXTS = {}, {}, {}, [], []
EXTRA = {k: Mesh(90 + i) for i, k in enumerate(("people", "hellpods", "aircraft"))}   # shown in the pictures, not part of the rooms
WARM, COOL = (1, .78, .52), (.80, .89, 1)


def solid(room, lo, hi, pitch=0, name=""):
    """An axis-aligned solid box (yaw turns it, pitch lifts its X end, in degrees), never thinner than half a metre."""
    lo, hi = list(lo), list(hi)
    if hi[2] - lo[2] < .5: lo[2] = hi[2] - .5
    for a in (0, 1):
        if hi[a] - lo[a] < .5: c = (lo[a] + hi[a]) / 2; lo[a], hi[a] = c - .25, c + .25
    SOLID.setdefault(room, []).append({"name": name, "center": [round((a + b) / 2, 3) for a, b in zip(lo, hi)],
                                       "half": [round((b - a) / 2, 3) for a, b in zip(lo, hi)], "yaw": 0, "pitch": round(pitch, 3)})


def lamp(loc, size, watts, color=COOL, aimdir=(0, 0, -1), size_y=None):
    LAMPS.append({"at": loc, "size": size, "size_y": size_y or size, "watts": watts, "color": color, "aim": aimdir})


def frame(m, d):
    """The lined opening between two rooms."""
    _, _, x, y, z, w, h, along = d
    t = 3.4 if abs(x) > 40 else 2.4
    def b(a, c, s, mat, **k):   # a along the wall, c height; s = (along, through, height)
        p, q = ((x + a, y), (s[0], s[1])) if along == "x" else ((x, y + a), (s[1], s[0]))
        m.box((p[0], p[1], z + c), (q[0], q[1], s[2]), mat, **k)
    b(0, -.3, (w, t, .3), "floor")
    for s in (-1, 1):
        b(s * (w / 2 + .45), 0, (.9, t + .7, h + .9), "gunmetal", ch=.12); b(s * (w / 2 + .1), 0, (.25, t + .1, h), "charcoal")
        b(s * (w / 2 - .06), .4, (.08, t * .5, h - .8), "lamp")
        for k in range(5): b(s * (w / 2 + .45), .3 + k * .5, (.93, t + .76, .24), "yellow" if k % 2 == 0 else "charcoal")
    b(0, h, (w + 1.8, t + .7, .9), "gunmetal", ch=.12); b(0, h + .25, (w * .5, t + .76, .35), "yellow")
    lamp((x, y, z + h - .1), 1.5, 60)


def wall(m, room, ax, at, a0, a1, z, h, inward, doors=(), mat="gunmetal", step=4.0, screens=0.0):
    """A wall on the line ax = at, from a0 to a1; inward is the sign of the room's side."""
    def b(a, off, c, s, mt, **k):
        p = (at + inward * off, a) if ax == "x" else (a, at + inward * off)
        q = (s[1], s[0]) if ax == "x" else (s[0], s[1])
        m.box((p[0], p[1], c), (q[0], q[1], s[2]), mt, **k)
    def s_box(p0, p1, z0, z1, nm):
        lo, hi = sorted((at, at - inward * 1.0))
        solid(room, (lo, p0, z0) if ax == "x" else (p0, lo, z0), (hi, p1, z1) if ax == "x" else (p1, hi, z1), name=nm)
    cuts = sorted((c - w / 2, c + w / 2, hh) for c, w, hh in doors)
    pos = a0
    for c0, c1, hh in cuts:
        s_box(pos, c0, z, z + h, "wall"); s_box(c0, c1, z + hh, z + h, "over door"); pos = c1
    s_box(pos, a1, z, z + h, "wall")
    spans = []; pos = a0
    for c0, c1, hh in cuts: spans += [(pos, c0, 0), (c0, c1, hh)]; pos = c1
    spans.append((pos, a1, 0))
    for p0, p1, base in spans:
        b((p0 + p1) / 2, -.5, z + base, (p1 - p0, 1, h - base), "charcoal", tint=.9)
        n = max(1, round((p1 - p0) / step)); L = (p1 - p0) / n
        for i in range(n):
            c = p0 + (i + .5) * L
            if not base:
                b(c, .12, z, (L - .5, .3, 1.1), "charcoal", ch=.08)
                b(c, .14, z + 1.25, (L - .55, .26, 2.1), mat, ch=.08); b(c, .12, z + 3.5, (L - .55, .22, max(.4, min(h * .3, h - 5))), "plate" if R.random() < .3 else mat, ch=.08)
                if R.random() < screens: b(c, .3, z + 1.7, (L * .55, .06, 1.1), "holo")
                elif R.random() < .3: b(c + R.uniform(-.8, .8), .32, z + 1.6, (.7, .2, 1.0), "steel", ch=.05); b(c, .3, z + 3.0, (L * .5, .06, .1), "amber" if R.random() < .3 else "window")
                b(c, .32, z + 1.13, (L - .5, .08, .08), "yellow")
            top = z + max(base, 3.5 + max(.4, min(h * .3, h - 5)) + .25)
            if z + h - top > 1.2: b(c, .08, top, (L - .5, .2, z + h - top - .5), "charcoal" if i % 2 else mat, ch=.08); b(c, .22, top + .15, (L - .9, .12, .12), "window")
        for i in range(n + 1):
            if (i == 0 or i == n) and base: continue
            p = min(max(p0 + i * L, a0 + .2), a1 - .2)
            b(p, .35, z, (.42, .8, h), "gunmetal", ch=.1); b(p, .52, z + 2.6, (.16, .5, .5), "lamp" if i % 2 == 0 else "steel")


def shell(room, ceiling="gunmetal", tile=2.0, beams=6.0, bars=True, skip=(), screens=.1, watts=1.0, glass=None):
    x0, x1, y0, y1, z, h = ROOMS[room]
    m = MESH[room] = Mesh(len(MESH) + 20); c = CEIL[room] = Mesh(len(MESH) + 60)
    solid(room, (x0 - 1, y0 - 1, z - 1), (x1 + 1, y1 + 1, z), name="floor"); solid(room, (x0 - 1, y0 - 1, z + h), (x1 + 1, y1 + 1, z + h + 1), name="ceiling")
    nx, ny = round((x1 - x0) / tile), round((y1 - y0) / tile); tx, ty = (x1 - x0) / nx, (y1 - y0) / ny
    slabs = [(x0 - 1, x1 + 1, y0 - 1, y1 + 1)]
    if glass:   # a glass strip in the floor, as tile numbers i0, i1, j0, j1: the planet shows through, the solid floor stays
        i0, i1, j0, j1 = glass; a, b, e, f = x0 + i0 * tx, x0 + i1 * tx, y0 + j0 * ty, y0 + j1 * ty
        slabs = [(x0 - 1, a, y0 - 1, y1 + 1), (b, x1 + 1, y0 - 1, y1 + 1), (a, b, y0 - 1, e), (a, b, f, y1 + 1)]
        m.box(((a + b) / 2, (e + f) / 2, z - .1), (b - a, f - e, .08), "glass")
        for x in (a, b): m.box((x, (e + f) / 2, z - .5), (.34, f - e + .3, .52), "gunmetal"); m.box((x, (e + f) / 2, z + .02), (.1, f - e, .02), "lamp")
        for j in range(j0, j1 + 1, 2): m.box(((a + b) / 2, y0 + j * ty, z - .5), (b - a, .28, .51), "gunmetal")
        m.box(((a + b) / 2, (e + f) / 2, z - .5), (.22, f - e, .51), "gunmetal")
    for a, b, e, f in slabs: m.box(((a + b) / 2, (e + f) / 2, z - 1), (b - a, f - e, .94), "charcoal")
    for i in range(nx):
        for j in range(ny):
            if glass and glass[0] <= i < glass[1] and glass[2] <= j < glass[3]: continue
            m.box((x0 + (i + .5) * (x1 - x0) / nx, y0 + (j + .5) * (y1 - y0) / ny, z - .06), ((x1 - x0) / nx - .05, (y1 - y0) / ny - .05, .06), "floor", ch=.012, jitter=.07)
    door = {"x0": [], "x1": [], "y0": [], "y1": []}
    for a, b, dx, dy, dz, w, hh, along in DOORS:
        if room not in (a, b): continue
        if along == "x": door["y0" if abs(dy - y0) < 3 else "y1"].append((dx, w, hh + dz - z))
        else: door["x0" if abs(dx - x0) < 4 else "x1"].append((dy, w, hh + dz - z))
    for k, (ax, at, p0, p1, inn) in {"x0": ("x", x0, y0, y1, 1), "x1": ("x", x1, y0, y1, -1), "y0": ("y", y0, x0, x1, 1), "y1": ("y", y1, x0, x1, -1)}.items():
        if k not in skip: wall(m, room, ax, at, p0, p1, z, h, inn, door[k], screens=screens)
    c.box(((x0 + x1) / 2, (y0 + y1) / 2, z + h), (x1 - x0 + 2, y1 - y0 + 2, .8), "charcoal")
    n = max(2, round((y1 - y0) / beams)); W = x1 - x0
    for i in range(n + 1):
        y = y0 + i * (y1 - y0) / n
        c.box(((x0 + x1) / 2, y, z + h - .9), (W, .8, .9), ceiling, ch=0); c.box(((x0 + x1) / 2, y, z + h - 1.0), (W * .9, .3, .12), "steel")
    # slanted braces down both sides with red padding between them, and small orange beacons
    q = min(5.2, h * .36, W * .16); zt = z + h
    for i in range(n + 1):
        y = min(max(y0 + i * (y1 - y0) / n, y0 + .6), y1 - .6)
        for s, xw in ((1, x0), (-1, x1)):
            c.extrude([(xw, zt - q - 1), (xw + s * .9, zt - q - .8), (xw + s * (q + .3), zt - 1.4), (xw + s * (q + 1), zt - .9), (xw + s * (q + 1), zt), (xw, zt)], y - .45, y + .45, "gunmetal", axis="y")
            c.box((xw + s * (q * .5 + .62), y, zt - q * .5 - 1.35), (.2, .3, .24), "amber")
            if i < n:
                ya, yb = y + .5, y0 + (i + 1) * (y1 - y0) / n - .5; g = 5
                for j in range(g):
                    a, b = ya + j * (yb - ya) / g + .07, ya + (j + 1) * (yb - ya) / g - .07
                    c.extrude([(xw + s * .25, zt - q - .5), (xw + s * .5, zt - q - .62), (xw + s * (q + .25), zt - 1.0), (xw + s * (q + .25), zt - .75)], a, b, "padding", axis="y")
                c.cyl((xw + s * q * .55, ya, zt - q * .5 - 1.0), (xw + s * q * .55, yb, zt - q * .5 - 1.0), .13, mat="steel", n=8)
    if bars:
        k = max(1, round(W / 14))
        for i in range(n):
            y = y0 + (i + .5) * (y1 - y0) / n
            for j in range(k):
                x = x0 + (j + .5) * W / k
                c.box((x, y, z + h - .55), (W / k * .5, .7, .5), "steel"); c.box((x, y, z + h - .6), (W / k * .46, .45, .06), "lamp")
                lamp((x, y, z + h - .75), W / k * .46, 26 * h * watts * 1.25, COOL if room in ("bridge", "engineering") else (1, .87, .7), size_y=.6)
    return m, c, (x0, x1, y0, y1, z, h)


def rail(m, a, b, z, h=1.1):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); n = max(1, int(L / 2))
    for i in range(n + 1): p = a + (b - a) * i / n; m.box((p[0], p[1], z), (.09, .09, h), "steel")
    for zz, r in ((h, .05), (h * .55, .03)): m.cyl((*a, z + zz), (*b, z + zz), r, mat="yellow" if zz == h else "steel", n=8)


def console(m, x, y, z, yaw=0, w=2.4, screen="holo"):
    c = Mesh(R.randint(0, 999))
    c.extrude([(-.45, 0), (.4, 0), (.4, .75), (.05, 1.05), (-.45, 1.15)], -w / 2, w / 2, "gunmetal"); c.extrude([(-.46, .1), (.41, .1), (.41, .22), (-.46, .22)], -w / 2 - .02, w / 2 + .02, "yellow")
    c.quad([(-w * .44, .36, .80), (w * .44, .36, .80), (w * .44, .08, 1.05), (-w * .44, .08, 1.05)], screen)
    c.box((0, -.42, 1.15), (w * .92, .1, .75), "charcoal", ch=.03); c.box((0, -.36, 1.22), (w * .84, .03, .6), screen)
    m.add(c, (x, y, z), yaw)


def chair(m, x, y, z, yaw=0):
    c = Mesh(2); c.cyl((0, 0, 0), (0, 0, .45), .08, mat="steel", n=8); c.box((0, 0, .02), (.6, .6, .06), "charcoal"); c.box((0, 0, .45), (.6, .6, .14), "rubber", ch=.04); c.box((0, .3, .55), (.56, .12, .85), "rubber", ch=.04); c.box((0, .37, .8), (.3, .04, .3), "yellow"); m.add(c, (x, y, z), yaw)


def crate(m, x, y, z, s=(1.6, 1.1, .9), yaw=0, mat="olive"):
    m.box((x, y, z), s, mat, ch=.07, yaw=yaw)
    for k in (-.32, .32):
        ca, sa = math.cos(yaw), math.sin(yaw); m.box((x + k * s[0] * ca, y + k * s[0] * sa, z), (.12, s[1] + .05, s[2] + .03), "charcoal", yaw=yaw)
    m.box((x, y, z + s[2] * .55), (s[0] * .3, s[1] + .04, s[2] * .2), "yellow", yaw=yaw)


def person(m, x, y, z, yaw=0, crew=False):
    """A simple armored figure, 1.9 m, so sizes can be read."""
    p = Mesh(R.randint(0, 99)); A, B = ("cloth", "white") if crew else ("charcoal", "gunmetal")
    for s in (-1, 1):
        p.box((s * .14, 0, 0), (.19, .32, .16), "rubber", ch=.03); p.box((s * .14, .02, .14), (.19, .22, .78), A, ch=.03, taper=(1.05, 1.05)); p.box((s * .14, -.1, .42), (.17, .1, .2), B, ch=.03)
        p.box((s * .37, 0, .85), (.15, .19, .62), A, ch=.03); p.box((s * .38, 0, 1.32), (.25, .3, .22), "yellow" if s > 0 and not crew else B, ch=.05)
    p.box((0, 0, .9), (.44, .28, .62), A, ch=.05, taper=(1.15, 1.1)); p.box((0, -.13, 1.12), (.42, .14, .36), B, ch=.05)
    p.box((0, 0, 1.54), (.25, .29, .32), B if not crew else "white", ch=.08); p.box((0, -.14, 1.64), (.21, .05, .09), "amber" if not crew else "charcoal")
    if not crew: p.box((0, .2, .82), (.56, .05, .74), "cloth", taper=(.7, 1), shift=(0, -.03))
    EXTRA["people"].add(p, (x, y, z), yaw)


def star(m, c, r, mat, u=(1, 0, 0), v=(0, 1, 0), lift=.012):
    """A flat five-pointed star in the plane of u and v."""
    c, u, v = (np.array(q, float) for q in (c, u, v)); n = np.cross(u, v)
    pts = [c + n * lift + (u * math.sin(k * math.pi / 5) + v * math.cos(k * math.pi / 5)) * (r if k % 2 == 0 else r * .4) for k in range(10)]
    m.poly(pts + [c + n * lift], [(k, (k + 1) % 10, 10) for k in range(10)], mat, tint=1)


def banner(m, x, y, z, h, w, face):
    """Super Earth's blue hanging: lit globe, star and gold trim; face = sign of the side it looks to along X."""
    m.box((x, y, z - h), (.06, w, h), "cloth", tint=1)
    for s in (-1, 1): m.box((x + face * .04, y + s * w * .46, z - h), (.03, w * .05, h), "brass")
    for q in (.985, .05): m.box((x + face * .04, y, z - h * q), (.03, w * .96, .1), "brass")
    c = (x + face * .05, y, z - h * .33); r = w * .3
    m.cyl(c, (c[0] + face * .02, *c[1:]), r, mat="white", n=28); m.tube((c[0], *c[1:]), (c[0] + face * .02, *c[1:]), r * 1.22, r * 1.12, "white", 28)
    for dy, dz, a, b in ((-.3, .25, .75, .5), (.35, -.1, .6, .75), (-.1, -.55, .7, .35)): m.box((c[0] + face * .03, y + dy * r, c[2] + dz * r - b * r / 2), (.02, a * r, b * r), "cloth", tint=1, ch=0)
    star(m, (x + face * .06, y, z - h * .72), w * .24, "white", (0, face, 0), (0, 0, 1))
    m.cyl((x, y - w * .56, z), (x, y + w * .56, z), .07, mat="brass", n=8)


def carpet(m, x, y0, y1, w, z):
    """The blue runner with white lines, a chain of small stars and a big star at each end."""
    m.box((x, (y0 + y1) / 2, z), (w, y1 - y0, .02), "carpet", tint=1); L = y1 - y0
    for s in (-1, 1):
        m.box((x + s * w * .45, (y0 + y1) / 2, z + .02), (.07, L - .3, .006), "white"); m.box((x + s * w * .39, (y0 + y1) / 2, z + .02), (.12, L - .5, .006), "brass")
    for y in (y0 + w * .55, y1 - w * .55): m.tube((x, y, z + .02), (x, y, z + .028), w * .35, w * .32, "white", 36); star(m, (x, y, z + .02), w * .27, "white")
    n = int((L - 2.4 * w) / 1.5)
    for i in range(max(0, n)): star(m, (x, y0 + 1.2 * w + (i + .5) * (L - 2.4 * w) / n, z + .02), w * .09, "white")


def hazard(m, x0, x1, y0, y1, z, w=.34):
    """Yellow and black edging painted on the floor."""
    for a0, a1, f in ((x0, x1, lambda t, q: (t, (y0, y1)[q])), (y0, y1, lambda t, q: ((x0, x1)[q], t))):
        n = int((a1 - a0) / .6)
        for q in (0, 1):
            for i in range(n):
                p = f(a0 + (i + .5) * (a1 - a0) / n, q); s = (.6, w) if a0 == x0 and a1 == x1 and f(0, 0)[0] == 0 else (w, .6)
                m.box((p[0], p[1], z), (s[0], s[1], .012), "yellow" if i % 2 else "charcoal", tint=.9)


def floor_globe(m, x, y, z, r):
    """The lit globe set into the floor, with its three arcs."""
    m.cyl((x, y, z - .02), (x, y, z + .03), r * 1.5, mat="charcoal", n=48); m.tube((x, y, z + .02), (x, y, z + .05), r * 1.55, r * 1.45, "gunmetal", 48)
    m.cyl((x, y, z + .03), (x, y, z + .04), r, mat="window", n=48)
    for dx, dy, a, b, t in ((-.42, .3, .5, .34, .3), (-.3, -.3, .3, .5, -.2), (.3, .34, .62, .3, .1), (.34, -.12, .36, .52, .3), (.62, -.45, .2, .16, 0), (0, .72, .5, .12, 0)): m.cyl((x + dx * r, y + dy * r, z + .04), (x + dx * r, y + dy * r, z + .046), 1, mat="charcoal", n=9); m.v[-18:] = [(x + dx * r + (p[0] - x - dx * r) * a * r * .55, y + dy * r + (p[1] - y - dy * r) * b * r * .55, p[2]) for p in m.v[-18:]]
    for q in (1.1, 1.2, 1.3):
        for k in range(9, 28): a, b = k * math.pi / 18 + math.pi / 2 - .06, (k + 1) * math.pi / 18 + math.pi / 2 - .06; m.quad([(x + r * (q + e) * math.cos(t), y - r * (q + e) * math.sin(t), z + .045) for t, e in ((a, 0), (b, 0), (b, .05), (a, .05))], "window") if 12 <= k <= 24 else None


def holo_globe(m, x, y, z, r):
    n = 24
    for k in range(-3, 4):
        a = k * math.pi / 8; rr, zz = r * math.cos(a), z + r * math.sin(a); m.tube((x, y, zz - .012), (x, y, zz + .012), rr, rr - .03, "holo", 40)
    for k in range(6):
        a = k * math.pi / 6; pts = [(x + r * math.cos(t) * math.cos(a), y + r * math.cos(t) * math.sin(a), z + r * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(41)]]
        for p, q in zip(pts, pts[1:]): m.cyl(p, q, .012, mat="holo", n=4, caps=False)
    for _ in range(60):
        a, b = R.uniform(0, 2 * math.pi), R.uniform(-1, 1); s = math.sqrt(1 - b * b); q = R.uniform(.06, .16)
        m.box((x + r * s * math.cos(a), y + r * s * math.sin(a), z + r * b - q / 2), (q, q, q), R.choice(["holo", "holo", "amber", "window"]))


def bridge():
    m, c, (x0, x1, y0, y1, z, h) = shell("bridge", skip=("y1",), screens=.35, watts=.4, glass=(6, 14, 9, 11))
    # the forward window: raked frame, mullions and glass
    solid("bridge", (x0, y1, z), (x1, y1 + 1, z + h), name="window")
    m.box((0, y1 + .4, z), (40, 1.6, 1.3), "gunmetal", ch=.1); m.box((0, y1 - .5, z + 1.3), (38, .2, .12), "yellow")
    m.box((0, y1 + .4, z + 11.6), (40, 1.6, 2.4), "gunmetal", ch=.1)
    for i in range(9):
        x = -20 + i * 5; m.box((x, y1 + .4, z), (.7 if i % 4 else 1.4, 1.3, h), "gunmetal", ch=.1)
    for zz in (4.6, 8.2): m.box((0, y1 + .4, z + zz), (40, .5, .3), "steel")
    # captain's walk
    m.box((0, 28.5, z), (14, 11, .5), "gunmetal", ch=.05); m.box((0, 28.8, z + .5), (12, 9.4, .5), "plate", ch=.05); solid("bridge", (-7, 23, z), (7, 34, z + .5), name="walk"); solid("bridge", (-6, 24.1, z + .5), (6, 33.5, z + 1), name="walk top")
    m.box((0, 23.0, z + .52), (13.8, .12, .06), "lamp"); m.box((0, 24.2, z + 1.02), (11.8, .1, .05), "lamp")
    for s in (-1, 1): rail(m, (s * 5.9, 24.4), (s * 5.9, 33.3), z + 1); console(m, s * 3.4, 32.4, z + 1, math.pi, 2.8)
    rail(m, (-5.9, 33.3), (5.9, 33.3), z + 1); m.box((0, 29, z + 1), (1.4, 1.4, .3), "charcoal", ch=.05); chair(m, 0, 29, z + 1.3, math.pi)
    # galactic war table
    tx, ty, _ = STATIONS["war_table"]
    for r, zz, hh, mt in ((5.2, 0, .18, "charcoal"), (3.4, .18, .75, "gunmetal"), (3.7, .93, .2, "plate")): m.cyl((tx, ty, z + zz), (tx, ty, z + zz + hh), r, r * .97, mt, 32)
    m.tube((tx, ty, z + .18), (tx, ty, z + .24), 5.1, 4.9, "lamp", 48); m.tube((tx, ty, z + 1.1), (tx, ty, z + 1.17), 3.72, 3.5, "yellow", 48); m.cyl((tx, ty, z + 1.13), (tx, ty, z + 1.15), 3.1, mat="holo", n=48, tint=.4)
    holo_globe(m, tx, ty, z + 4.4, 2.3); solid("bridge", (tx - 3.2, ty - 3.2, z), (tx + 3.2, ty + 3.2, z + 1.1), name="war table")
    for r in (3.4, 4.0): m.tube((tx, ty, z + 4.38), (tx, ty, z + 4.4), r, r - .05, "holo", 64)
    lamp((tx, ty, z + 4.4), 2, 260, (.35, .7, 1)); c.tube((tx, ty, z + h - 1.7), (tx, ty, z + h - 1.0), 6, 5.2, "gunmetal", 40); c.tube((tx, ty, z + h - 1.75), (tx, ty, z + h - 1.65), 5.8, 5.4, "lamp", 48); lamp((tx, ty, z + h - 1.8), 8, 500)
    # crew stations, three rows a side, each a step higher
    for s in (-1, 1):
        for k in range(3):
            x = s * (9.6 + k * 3.3); zz = z + .35 * k
            if k: m.box((s * (9.6 + k * 3.3 + 1.0), 17.4, z), (3.3, 23.2, .35 * k), "gunmetal", ch=.04); solid("bridge", (min(x - s * .65, x + s * 2.65), 5.8, z), (max(x - s * .65, x + s * 2.65), 29, zz), name="tier")
            for j in range(6):
                y = 7 + j * 4; console(m, x, y, zz, s * -math.pi / 2, 3.1, "holo" if (j + k) % 4 else "amber"); chair(m, x + s * 1.35, y, zz, s * math.pi / 2 * -1 + math.pi)
                if R.random() < .55: person(m, x + s * 1.0, y, zz, s * -math.pi / 2, crew=True)
    carpet(m, 0, 1, 11.6, 3.4, z)
    for s in (-1, 1): banner(m, s * 19.2, 2.8, z + 12.6, 6.4, 3, -s)
    for i in range(4): person(m, *[(-2.2, 9.4), (1.6, 9.0), (4.6, 12.0), (0, 30.8)][i], z + (1 if i == 3 else 0), [math.pi, math.pi, math.pi * .8, math.pi][i])


def concourse():
    m, c, (x0, x1, y0, y1, z, h) = shell("concourse", watts=.55)
    carpet(m, 0, -38, -13.5, 4.2, z); carpet(m, 0, -88, -54, 4.2, z); floor_globe(m, 0, -7.5, z, 2.7); hazard(m, -4.9, 4.9, -12.3, -2.7, z); lamp((0, -7.5, z + .2), 4, 120, (1, .95, .85), (0, 0, 1))
    for s in (-1, 1):   # balconies, kept clear of the side doors
        m.box((s * 10.2, -45, z + 8), (3.6, 90, .5), "gunmetal", ch=.05); m.box((s * 8.45, -45, z + 7.95), (.15, 90, .62), "yellow"); m.box((s * 9.6, -45, z + 7.9), (.4, 88, .1), "lamp"); rail(m, (s * 8.5, -89.5), (s * 8.5, -.5), z + 8.5)
        solid("concourse", (min(s * 8.4, s * 12), -90, z + 8), (max(s * 8.4, s * 12), 0, z + 8.5), name="balcony")
        for y in range(-84, 0, 12):
            if min(abs(y + 24), abs(y + 68)) < 5.2: continue
            m.box((s * 8.9, y, z), (1.1, 1.5, 8), "gunmetal", ch=.12, taper=(.8, .8)); m.box((s * 8.9, y, z), (1.4, 1.8, .7), "charcoal", ch=.1); m.box((s * 8.3, y, z + 1), (.08, .3, 6), "lamp")
            solid("concourse", (s * 8.9 - .55, y - .75, z), (s * 8.9 + .55, y + .75, z + 8), name="column"); banner(m, s * 8.15, y + 6, z + 8, 4.6, 2.2, -s) if min(abs(y + 30), abs(y + 74)) > 5 else None
            lamp((s * 9.6, y + 6, z + 7.8), .5, 130, WARM, size_y=8)
        for y in range(-86, 0, 7): m.box((s * 11.55, y, z + 9.6), (.1, 4, 2.6), "window" if R.random() < .7 else "amber", tint=.5)
    for s in (-1, 1): m.box((s * 4.2, -45, z), (.18, 89, .012), "lamp"); m.box((s * 4.55, -45, z), (.22, 89, .012), "yellow")
    # monument in the middle: a hologram of the flagship over a stone plinth
    y = -46
    m.box((0, y, z), (6, 12, .4), "charcoal", ch=.06); m.box((0, y, z + .4), (4.6, 10.4, .9), "white", ch=.1); m.box((0, y, z + .8), (4.7, 10.5, .14), "yellow"); solid("concourse", (-3, y - 6, z), (3, y + 6, z + 1.3), name="monument")
    m.loft([[(-1.0, y - 4.4, 3.2), (1.0, y - 4.4, 3.2), (1.0, y - 4.4, 3.5), (0, y - 4.4, 3.9), (-1.0, y - 4.4, 3.5)], [(-1.35, y - 3, 3.1), (1.35, y - 3, 3.1), (1.35, y - 3, 3.4), (0, y - 3, 3.95), (-1.35, y - 3, 3.4)], [(-.25, y + 4.6, 3.3), (.25, y + 4.6, 3.3), (.25, y + 4.6, 3.38), (0, y + 4.6, 3.45), (-.25, y + 4.6, 3.38)]], "holo", tint=1)
    m.box((0, y - 3.1, 3.9), (.5, .7, .8), "holo"); lamp((0, y, z + 3), 2, 160, (.35, .7, 1))
    for yy in (-14, -34, -58, -78):
        for s in (-1, 1): m.box((s * 6.6, yy, z), (1, 3.4, .5), "charcoal", ch=.05); m.box((s * 6.6, yy, z + .5), (.9, 3.2, .08), "rubber")
    for px, py, a, cr in ((-2, -12, 0, 0), (1.2, -16, .4, 0), (5, -30, 1.6, 1), (-5, -36, -1.4, 1), (3, -60, 0, 0), (-3.4, -64, 3, 0), (-1, -74, .1, 1), (6, -52, 2, 1)): person(m, px, py, z, a, bool(cr))


def rifle(m, x, y, z, face, big=1.0):
    """A generic long gun on a wall rack, lying along Y."""
    m.box((x, y, z), (.09, .55 * big, .16 * big), "charcoal"); m.cyl((x, y + .25 * big, z + .1), (x, y + .85 * big, z + .1), .028 * big, mat="steel", n=8); m.box((x, y - .42 * big, z), (.07, .32 * big, .13 * big), "gunmetal"); m.box((x, y + .02, z - .2 * big), (.06, .12, .22 * big), "yellow" if R.random() < .4 else "charcoal"); m.box((x, y, z + .17 * big), (.05, .22, .07), "gunmetal")


def armory():
    m, c, (x0, x1, y0, y1, z, h) = shell("armory", watts=.85)
    for y in (-38, -34, -14, -10):
        for k in range(4): m.box((x0 + 1.0, y, z + .9 + k * .75), (.5, 3.4, .06), "steel"); [rifle(m, x0 + 1.15, y - .8 + q * 1.75, z + 1.05 + k * .75, 1, 1 + .25 * (k == 0)) for q in range(2)]
        m.box((x0 + .8, y, z + 4.1), (.3, 3.2, .12), "lamp"); lamp((x0 + 1.6, y, z + 4), 1, 34, COOL, (-.3, 0, -1), 3)
    for i in range(7):   # armor stands in lit bays
        x = -43 + i * 4.3
        for y, a in ((y1 - 1.6, 0), (y0 + 1.6, math.pi)):
            m.cyl((x, y, z), (x, y, z + .35), 1.1, 1.0, "charcoal", 20); m.tube((x, y, z + .33), (x, y, z + .38), 1.0, .85, "lamp", 24); person(m, x, y, z + .38, a); m.box((x, y + (.9 if a == 0 else -.9), z + .35), (1.9, .12, 3), "charcoal"); lamp((x, y - (.6 if a == 0 else -.6), z + 3.6), .6, 28, WARM)
    ax, ay, _ = STATIONS["armory"]
    m.cyl((ax, ay, z), (ax, ay, z + .15), 3.4, mat="charcoal", n=32); m.tube((ax, ay, z + .14), (ax, ay, z + .18), 3.3, 3.15, "lamp", 48)
    m.box((ax, ay, z + .15), (1.6, 3.6, .95), "gunmetal", ch=.1); m.box((ax, ay, z + 1.1), (1.4, 3.3, .04), "holo", tint=.5); m.box((ax, ay, z + .8), (1.66, 3.66, .1), "yellow"); rifle(m, ax, ay, z + 1.9, 1, 1.9); solid("armory", (ax - .8, ay - 1.8, z), (ax + .8, ay + 1.8, z + 1.1), name="armory terminal")
    for bx in (-22, -38):
        for by in (-15.5, -32.5): m.box((bx, by, z), (4.4, 1.5, .95), "gunmetal", ch=.06); m.box((bx, by, z + .95), (4.3, 1.4, .06), "steel"); rifle(m, bx, by, z + 1.05, 1); crate(m, bx + 1.4, by, z + 1, (.8, .6, .4)); crate(m, bx - 1.5, by, z + 1, (.6, .5, .3), .3); solid("armory", (bx - 2.2, by - .75, z), (bx + 2.2, by + .75, z + 1), name="bench")
    person(m, -26.4, -24, z, math.pi / 2 * 3); person(m, -22, -17.2, z, math.pi, True)


def engineering():
    m, c, (x0, x1, y0, y1, z, h) = shell("engineering", watts=.35, screens=.25)
    x, y = 32, -27
    m.cyl((x, y, z), (x, y, z + .5), 7, 6.7, "charcoal", 32); m.cyl((x, y, z + .5), (x, y, z + 1.8), 4.6, 4, "gunmetal", 24); m.cyl((x, y, z + h - 2), (x, y, z + h), 3.6, 4.8, "gunmetal", 24); solid("engineering", (x - 4.4, y - 4.4, z), (x + 4.4, y + 4.4, z + h), name="reactor")
    m.cyl((x, y, z + 1.8), (x, y, z + h - 2), 1.5, mat="engine", n=24, tint=.5)
    for k in range(6): zz = z + 2.3 + k * 1.65; m.tube((x, y, zz), (x, y, zz + .75), 2.9, 2.1, "plate" if k % 2 else "gunmetal", 24); m.tube((x, y, zz + .28), (x, y, zz + .44), 2.96, 2.8, "yellow", 24)
    for k in range(8):
        a = k * math.pi / 4 + .39; m.cyl((x + 3.3 * math.cos(a), y + 3.3 * math.sin(a), z + 1.6), (x + 3.3 * math.cos(a), y + 3.3 * math.sin(a), z + h - 1.8), .22, mat="steel", n=10)
        rail(m, (x + 6.5 * math.cos(a), y + 6.5 * math.sin(a)), (x + 6.5 * math.cos(a + math.pi / 4), y + 6.5 * math.sin(a + math.pi / 4)), z + .5) if k not in (2,) else None
    for zz in (4, 8, 11): lamp((x - 3.4, y + 3.4, z + zz), 1.5, 330, (.45, .72, 1), (-1, 1, 0)); lamp((x - 3.4, y - 3.4, z + zz), 1.5, 330, (.45, .72, 1), (-1, -1, 0))
    for k in range(5): zz = z + 6 + k * 1.2; m.cyl((x1 - 1.2, y0, zz), (x1 - 1.2, y1, zz), .32 + .06 * (k % 2), mat=("steel", "olive", "gunmetal", "steel", "yellow")[k], n=12); m.cyl((x1 - 1.2, y - 5 + k * 2.4, zz), (x + 3.5, y - 1.8 + k * .8, zz), .25, mat="steel", n=10)
    sx, sy, _ = STATIONS["ship_management"]
    m.box((sx, sy, z), (9, 3.2, .25), "charcoal", ch=.05); console(m, sx, sy, z + .25, 0, 4.6); [console(m, sx + s * 3.6, sy + .5, z + .25, -s * .5, 2.4, "amber" if s > 0 else "holo") for s in (-1, 1)]; solid("engineering", (sx - 4.5, sy - .6, z), (sx + 4.5, sy + .6, z + 1.4), name="ship management")
    m.box((sx, y1 - .55, z + 2.6), (9, .1, 4.2), "charcoal"); m.box((sx, y1 - .62, z + 2.8), (8.6, .06, 3.8), "holo", tint=.35)
    person(m, sx, sy + 1.3, z + .25, 0); person(m, 24, -20, z, 2, True); person(m, 38, -17.5, z, 1, True)


def barracks():
    m, c, (x0, x1, y0, y1, z, h) = shell("barracks", watts=.6)
    for i in range(8):   # bunk stacks
        x = -44 + i * 3.6
        for y in (y1 - 1.9, y0 + 1.9):
            for k in range(3): m.box((x, y, z + .4 + k * 1.45), (2.2, 3.0, .16), "gunmetal", ch=.03); m.box((x, y, z + .56 + k * 1.45), (1.9, 2.7, .16), "cloth" if k != 1 else "olive", ch=.05); m.box((x, y + (1 if y > -60 else -1), z + .72 + k * 1.45), (1.3, .5, .14), "white", ch=.04); m.box((x, y + (1.4 if y > -60 else -1.4), z + 1.4 + k * 1.45), (1.2, .05, .06), "amber")
            for s in (-1, 1): m.box((x + s * 1.15, y - 1.5, z), (.1, .1, 4.4), "steel"); m.box((x + s * 1.15, y + 1.5, z), (.1, .1, 4.4), "steel")
            solid("barracks", (x - 1.2, y - 1.5, z), (x + 1.2, y + 1.5, z + 4.2), name="bunks")
    for i in range(4):   # mess tables
        x = -40 + i * 5.6; m.box((x, -68, z + .72), (1.7, 9, .1), "steel", ch=.02); solid("barracks", (x - 1.6, -72.5, z), (x + 1.6, -63.5, z + .8), name="table")
        for yy in (-71.5, -68, -64.5): m.box((x, yy, z), (.3, .3, .72), "charcoal")
        for s in (-1, 1): m.box((x + s * 1.4, -68, z + .42), (.5, 9, .08), "rubber"); [m.box((x + s * 1.4, yy, z), (.12, .3, .42), "steel") for yy in (-71.5, -64.5)]
        for k in range(7): m.box((x + R.uniform(-.5, .5), -72 + k * 1.3, z + .82), (.42, .32, .04), R.choice(["white", "olive"])); m.cyl((x + .5, -71.6 + k * 1.3, z + .82), (x + .5, -71.6 + k * 1.3, z + .95), .05, mat="yellow", n=8)
    for px, py, a, cr in ((-37, -66, -1.57, 1), (-31, -70, 1.57, 1), (-20, -64, .5, 0), (-26, -58, 3, 0)): person(m, px, py, z, a, bool(cr))
    m.box((x0 + .9, -68, z + 7.1), (.1, 10, 2.4), "charcoal"); m.box((x0 + .98, -68, z + 7.25), (.06, 9.6, 2.1), "holo", tint=.4); lamp((-30, -68, z + 5), 8, 260, WARM)


def trophy_hall():
    m, c, (x0, x1, y0, y1, z, h) = shell("trophy_hall", watts=.4)
    for i in range(3):
        for j in range(3):
            x, y = 20 + i * 10, -77.5 + j * 9.5
            m.cyl((x, y, z), (x, y, z + .9), 1.7, 1.5, "white", 8); m.tube((x, y, z + .7), (x, y, z + .82), 1.62, 1.4, "yellow", 8); m.tube((x, y, z + .9), (x, y, z + 3.8), 1.3, 1.27, "glass", 24); m.cyl((x, y, z + 3.8), (x, y, z + 4.0), 1.35, mat="gunmetal", n=24); solid("trophy_hall", (x - 1.4, y - 1.4, z), (x + 1.4, y + 1.4, z + 4), name="display")
            k = (i + j * 3) % 4
            if k == 0: m.box((x, y, z + 1.6), (1, .8, .9), "gunmetal", ch=.15); [m.box((x + s * .22, y - .42, z + 2.05), (.16, .05, .16), "red") for s in (-1, 1)]; m.box((x, y, z + 1.3), (.6, .6, .3), "steel")
            elif k == 1: [m.cyl((x + .5 * math.cos(q), y + .5 * math.sin(q), z + 1), (x + .12 * math.cos(q), y + .12 * math.sin(q), z + 3), .16, .02, "white", 6) for q in (0, 1.6, 3.1, 4.7)]
            elif k == 2: holo_globe(m, x, y, z + 2.4, .85)
            else: m.box((x, y, z + 1.0), (.5, .5, 1.1), "steel", taper=(.2, .2)); m.box((x, y, z + 2.1), (.8, .8, .5), "yellow", ch=.12)
            lamp((x, y, z + 3.7), .8, 42, WARM)
    for y in (-80, -75, -61, -56): banner(m, x1 - 1, y, z + 8.4, 5.5, 2.6, -1)
    for px, py, a in ((26, -66, 1), (34, -74, -2)): person(m, px, py, z, a)


def cradle():
    """The launch hatch a pod stands on."""
    p = Mesh(8)
    p.tube((0, 0, -.02), (0, 0, .14), 2.9, 1.75, "charcoal", 32)
    for k in range(24):
        a = k * math.pi / 12; p.box((2.35 * math.cos(a), 2.35 * math.sin(a), .13), (.34, .8, .03), "yellow" if k % 2 else "charcoal", yaw=a)
    p.cyl((0, 0, -.6), (0, 0, .02), 1.7, mat="amber", n=24, tint=.4)
    return p


def hellpod():
    """Stand-in drop pod, nose down."""
    p = Mesh(9)
    p.cyl((0, 0, .15), (0, 0, 1.0), .35, 1.0, "charcoal", 16); p.cyl((0, 0, 1.0), (0, 0, 1.35), 1.0, 1.12, "steel", 16); p.cyl((0, 0, 1.35), (0, 0, 3.7), 1.12, 1.12, "gunmetal", 16); p.tube((0, 0, 1.6), (0, 0, 1.85), 1.16, 1.0, "yellow", 16); p.cyl((0, 0, 3.7), (0, 0, 4.2), 1.12, .72, "plate", 16); p.cyl((0, 0, 4.2), (0, 0, 4.4), .4, mat="steel", n=12)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4; ca, sa = math.cos(a), math.sin(a)
        p.box((1.22 * ca, 1.22 * sa, 1.4), (.42, .2, 2.7), "plate", ch=.05, yaw=a); p.box((1.45 * ca, 1.45 * sa, 3.2), (.5, .08, 1.0), "charcoal", yaw=a, taper=(.4, 1)); p.cyl((2.5 * ca, 2.5 * sa, .1), (1.3 * ca, 1.3 * sa, 1.7), .11, mat="steel", n=8)
    p.box((0, -1.05, 1.95), (1.15, .3, 1.7), "charcoal", ch=.04); p.box((0, -1.17, 2.05), (.95, .14, 1.45), "rubber"); p.box((0, -1.24, 3.3), (.8, .06, .1), "lamp")
    return p


def hellpod_bay():
    m, c, (x0, x1, y0, y1, z, h) = shell("hellpod_bay", watts=.4, tile=2.4, glass=(10, 13, 2, 16))
    n = 16   # the stairs down from the concourse
    for i in range(n): m.box((0, y1 - (i + .5) * .5, z), (14, .5, 4 - i * .25), "gunmetal", jitter=.05); m.box((0, y1 - (i + 1) * .5 + .04, z + 4 - i * .25 - .05), (13.6, .06, .055), "lamp" if i % 4 == 0 else "yellow")
    ang = math.degrees(math.atan2(4, 8)); SOLID["hellpod_bay"].append({"name": "stairs", "center": [0, y1 - 4, z + 1.73], "half": [4.6, 7, .25], "yaw": 90, "pitch": round(ang, 3)})   # long axis up the stairs
    for i in range(7): solid("hellpod_bay", (-7, y1 - i - 1, z - .5), (7, y1 - i if i else y1 + 1, z + 4 - (i + 1) * .5 - .3), name="under the stairs")
    for s in (-1, 1): m.extrude([(y1, z), (y1 - 8.2, z), (y1 - 8.2, z + .6), (y1, z + 5)], min(s * 7, s * 7.5), max(s * 7, s * 7.5), "plate"); solid("hellpod_bay", (min(s * 7, s * 7.5), y1 - 8.2, z), (max(s * 7, s * 7.5), y1, z + 4.5), name="stair side")
    pod, hatch = hellpod(), cradle()
    for i, (px, py, pz) in enumerate(HELLPODS):
        s = 1 if px > 0 else -1; m.add(hatch, (px, py, pz)); EXTRA['hellpods'].add(pod, (px, py, pz), yaw=(-math.pi / 2 if s < 0 else math.pi / 2) + math.pi); solid("standins", (px - 1.2, py - 1.2, pz), (px + 1.2, py + 1.2, pz + 4.4), name=f"hellpod {i + 1}")
        m.box((px + s * 4.2, py, pz), (1.5, 2.2, 15), "gunmetal", ch=.15); m.box((px + s * 3.4, py, pz + 6), (.25, 1.4, 6), "charcoal"); m.box((px + s * 2.2, py, pz + 5.4), (4.4, .7, .7), "plate", ch=.08); m.box((px, py, pz + 4.4), (1.3, 1.3, 1.1), "yellow", ch=.1)
        m.box((px + s * 3.42, py, pz + 1.7), (.12, 1.5, .9), "holo"); m.box((px + s * 3.4, py, pz + 7.2), (.4, 1.8, 1.8), "charcoal", ch=.05); TEXTS.append((str(i + 1), 1.6, (px + s * 3.17, py, pz + 8.1), (math.pi / 2, 0, -s * math.pi / 2), "yellow"))
        c.cyl((px, py, z + 9), (px, py, z + h), .18, mat="steel", n=8); lamp((px - s * 1.5, py, pz + 9.5), 1.6, 210, COOL); lamp((px, py, pz + .1), 1.4, 25, WARM, (0, 0, 1)); m.box((px - s * 4.3, py, z), (.3, 6.4, .012), "yellow")
    for s in (-1, 1): c.box((s * 11, -122, z + h - 3.2), (1.2, 46, 1), "gunmetal", ch=.1); c.box((s * 11, -122, z + h - 3.3), (.3, 45, .1), "yellow"); m.box((s * 4, -121, z), (.2, 42, .012), "lamp")
    for s in (-1, 1):   # side galleries
        m.box((s * 25.6, -119, z + 9), (4.4, 52, .4), "gunmetal", ch=.05); rail(m, (s * 23.5, -144.6), (s * 23.5, -93.4), z + 9.4); solid("hellpod_bay", (min(s * 23.4, s * 28), -146, z + 8.9), (max(s * 23.4, s * 28), -92, z + 9.4), name="gallery")
        for y in range(-142, -96, 8): m.box((s * 27.2, y, z + 10.4), (.1, 4.4, 2.2), "holo", tint=.5); crate(m, s * 25.8, y + 4, z, yaw=R.uniform(-.2, .2)); crate(m, s * 25.8, y + 4, z + .92, (1.2, .9, .7), R.uniform(-.3, .3), "gunmetal")
    lx, ly, _ = STATIONS["stratagem_loadout"]; m.cyl((lx, ly, z), (lx, ly, z + .12), 1.7, mat="charcoal", n=24); m.cyl((lx, ly, z + .12), (lx, ly, z + 1.0), .8, .65, "gunmetal", 12); m.cyl((lx, ly, z + 1.0), (lx, ly, z + 1.1), 1.0, mat="holo", n=24, tint=.6); solid("hellpod_bay", (lx - .8, ly - .8, z), (lx + .8, ly + .8, z + 1.1), name="loadout")
    for px, py, a in ((-7.0, -110, -1.57), (7.0, -119, 1.57), (-6.6, -128, -1.57), (1.2, -106, .4), (6.2, -137, 1.57)): person(m, px, py, z, a)
    for px, py, a in ((-15.5, -123, 1), (15.6, -114.5, 4)): person(m, px, py, z, a, True)


def pelican():
    """Stand-in dropship, about 24 m long and 20 m wide, nose along +Y."""
    a = Mesh(31)
    ring = lambda y, w, lo, hi, k=.3: [(-w, y, lo + (hi - lo) * k), (-w * .75, y, lo), (w * .75, y, lo), (w, y, lo + (hi - lo) * k), (w, y, hi - (hi - lo) * .3), (w * .6, y, hi), (-w * .6, y, hi), (-w, y, hi - (hi - lo) * .3)]
    a.loft([ring(-10, 1.6, 3.4, 5.0), ring(-7, 2.3, 1.5, 5.4), ring(4, 2.4, 1.3, 5.3), ring(8, 2.0, 1.5, 4.7), ring(11.4, .9, 2.0, 3.3)], "olive", tint=.9)
    a.loft([ring(5.4, 1.75, 3.6, 5.5), ring(8.4, 1.5, 3.3, 4.85), ring(10, .9, 3.0, 3.6)], "charcoal"); a.box((0, 9.2, 3.95), (1.9, 1.4, .3), "window", tint=.4)
    for s in (-1, 1):
        for y, sc in ((3.6, 1), (-6.4, 1.15)):
            a.box((s * 4.4, y, 4.3), (4.6, 2.2, .5), "gunmetal", ch=.1); a.box((s * 7.6, y, 2.9), (2.6 * sc, 4.2 * sc, 2.7), "gunmetal", ch=.35); a.cyl((s * 7.6, y, 2.95), (s * 7.6, y, 2.3), 1.05, 1.25, "charcoal", 16); a.cyl((s * 7.6, y, 2.42), (s * 7.6, y, 2.4), .9, mat="engine", n=16, tint=.3); a.box((s * 7.6, y + 1.4 * sc, 4.6), (2.65 * sc, .5, 1.02), "yellow")
        a.box((s * 1.7, -10.4, 4.7), (.3, 2.6, 2.6), "gunmetal", taper=(1, .5), shift=(0, -.4)); a.box((s * 2.5, -1, 1.7), (.3, 6, 1.6), "gunmetal", ch=.08)
        for y in (-5, 5.8): a.cyl((s * 1.7, y, 0), (s * 1.5, y, 1.8), .16, mat="steel", n=8); a.box((s * 1.7, y, 0), (.8, 1.5, .18), "charcoal", ch=.05)
    a.box((0, -10.4, 7.1), (4, 1.4, .3), "gunmetal", ch=.05); a.cyl((0, 9.6, 1.9), (0, 12, 1.8), .14, mat="steel", n=8); a.box((0, 9.4, 1.5), (.8, .9, .7), "charcoal", ch=.1); a.box((0, -.5, 5.3), (2.6, 7, .4), "gunmetal", ch=.1)
    return a


def eagle():
    """Stand-in strike fighter, about 20 m long and 15 m wide."""
    a = Mesh(32)
    ring = lambda y, w, lo, hi: [(-w, y, (lo + hi) / 2), (-w * .6, y, lo), (w * .6, y, lo), (w, y, (lo + hi) / 2), (w * .5, y, hi), (-w * .5, y, hi)]
    a.loft([ring(-8.4, 1.5, 1.9, 3.3), ring(-4, 1.9, 1.7, 3.8), ring(3, 1.4, 1.8, 3.7), ring(7, .8, 2.0, 3.2), ring(11, .15, 2.4, 2.6)], "gunmetal"); a.loft([ring(1.5, .7, 3.3, 4.0), ring(3.8, .72, 3.2, 4.35), ring(6.6, .35, 2.9, 3.35)], "amber", tint=.12)
    for s in (-1, 1):
        w = [(s * 1.4, 1.6), (s * 7.6, -4.6), (s * 7.6, -6.6), (s * 1.4, -6.2)]; a.extrude(w, 2.55, 2.8, "plate", axis="z"); a.extrude([(s * 5.6, -2.6), (s * 7.6, -4.6), (s * 7.6, -6.6), (s * 5.6, -6.5)], 2.53, 2.83, "yellow", axis="z")
        a.extrude([(-5.2, 3.3), (-8.6, 3.3), (-9.6, 6.2), (-8.2, 6.2)], s * 1.7 - .1, s * 1.7 + .1, "gunmetal"); a.box((s * 2.1, .4, 1.9), (1.1, 4.4, 1.4), "charcoal", ch=.12); a.cyl((s * .9, -8.2, 2.6), (s * .9, -9.8, 2.6), .8, .68, "steel", 16); a.cyl((s * .9, -9.6, 2.6), (s * .9, -9.62, 2.6), .6, mat="engine", n=16, tint=.3)
        for k, x in enumerate((3.3, 4.8)): a.cyl((s * x, -4.6, 2.15), (s * x, -1.4 + k * -.7, 2.15), .24, mat="white", n=10); a.cyl((s * x, -1.4 + k * -.7, 2.15), (s * x, -.7 + k * -.7, 2.15), .24, .02, "yellow", 10)
        a.cyl((s * 1.6, -3.4, 0), (s * 1.4, -3.4, 1.9), .12, mat="steel", n=8); a.cyl((s * 1.6 - .16, -3.4, .4), (s * 1.6 + .16, -3.4, .4), .4, mat="rubber", n=14)
    a.cyl((0, 5, 0), (0, 5, 2.1), .11, mat="steel", n=8); a.cyl((-.13, 5, .33), (.13, 5, .33), .33, mat="rubber", n=14)
    return a


def buzzard():
    """Stand-in attack aircraft, about 18 m long and 22 m wide, twin fixed guns."""
    a = Mesh(33)
    ring = lambda y, w, lo, hi: [(-w, y, lo + .4 * (hi - lo)), (-w * .7, y, lo), (w * .7, y, lo), (w, y, lo + .4 * (hi - lo)), (w * .7, y, hi), (-w * .7, y, hi)]
    a.loft([ring(-9, .5, 3.1, 3.8), ring(-3, 1.4, 2.0, 4.1), ring(4, 1.5, 1.7, 4.0), ring(7.5, .8, 1.9, 3.2)], "charcoal"); a.loft([ring(2.6, .9, 3.6, 4.7), ring(4.6, .9, 3.5, 4.6), ring(6.8, .5, 2.9, 3.4)], "amber", tint=.12)
    for s in (-1, 1):
        a.extrude([(s * 1.2, 2), (s * 11, .2), (s * 11, -1.6), (s * 1.2, -2.2)], 3.5, 3.8, "gunmetal", axis="z"); a.extrude([(s * 9.4, .5), (s * 11, .2), (s * 11, -1.6), (s * 9.4, -1.73)], 3.48, 3.83, "yellow", axis="z")
        a.cyl((s * 4.4, 2.6, 3.3), (s * 4.4, -4.6, 3.3), 1.05, .85, "gunmetal", 16); a.tube((s * 4.4, 2.6, 3.3), (s * 4.4, 3.0, 3.3), 1.12, .85, "steel", 16); a.cyl((s * 4.4, -4.6, 3.3), (s * 4.4, -4.62, 3.3), .7, mat="engine", n=16, tint=.3)
        a.cyl((s * .74, 6, 2.0), (s * .74, 9.4, 2.0), .1, mat="steel", n=8); a.extrude([(-6.4, 3.4), (-9, 3.4), (-9.8, 6.2), (-8.4, 6.2)], s * 2.8 - .1, s * 2.8 + .1, "gunmetal"); a.box((s * 1.6, -8.4, 3.5), (2.6, 1.6, .16), "gunmetal")
        for x in (6.4, 7.8, 9.2): a.cyl((s * x, -1.4, 3.1), (s * x, 1.4, 3.1), .22, mat="olive", n=10); a.cyl((s * x, 1.4, 3.1), (s * x, 1.9, 3.1), .22, .04, "yellow", 10)
        a.cyl((s * 2.6, -1, 0), (s * 1.4, -1, 2.3), .13, mat="steel", n=8); a.cyl((s * 2.6 - .18, -1, .45), (s * 2.6 + .18, -1, .45), .45, mat="rubber", n=14)
    a.cyl((0, 5.6, 0), (0, 5.6, 2), .1, mat="steel", n=8); a.cyl((-.13, 5.6, .33), (.13, 5.6, .33), .33, mat="rubber", n=14)
    return a


PADS = {"PELICAN": (23, -181), "EAGLE 1": (-23, -181), "BUZZARD": (-23, -239), "ARRIVALS": (23, -239)}


def hangar():
    m, c, (x0, x1, y0, y1, z, h) = shell("hangar", tile=5, beams=10, skip=("y0",), watts=1.0)
    # the open stern: heavy frame and a force field
    solid("hangar", (x0, y0 - 1, z), (x1, y0, z + h), name="force field")
    for s in (-1, 1): m.box((s * 42.5, y0, z), (6, 3, h), "gunmetal", ch=.3); m.box((s * 39.3, y0 + .6, z), (.3, 2, h - 4), "lamp"); [m.box((s * 42.5, y0 + 1.55, z + .8 + k * 2.4), (5, .1, 1.1), "yellow") for k in range(9)]
    m.box((0, y0, z + h - 5), (84, 3, 5), "gunmetal", ch=.3); m.box((0, y0 + 1.55, z + h - 3.4), (70, .1, 1.2), "yellow"); m.quad([(-39.4, y0, z), (39.4, y0, z), (39.4, y0, z + h - 5), (-39.4, y0, z + h - 5)], "forcefield")
    for name, (px, py) in PADS.items():
        m.tube((px, py, z - .01), (px, py, z + .02), 15.6, 15.1, "yellow", 48); m.tube((px, py, z - .01), (px, py, z + .02), 14.6, 14.5, "lamp", 48)
        for k in range(8): a = k * math.pi / 4; m.box((px + 16.4 * math.cos(a), py + 16.4 * math.sin(a), z), (1.1, .5, .1), "amber", yaw=a)
        TEXTS.append((name, 2.6, (px, py + (-12.8 if py > -200 else 12.8), z + .04), (0, 0, 0 if py > -200 else math.pi), "white")); lamp((px, py, z + h - 3), 9, 2600)
    for craft, name, yaw, L, W, H in ((pelican(), "PELICAN", math.pi, 12, 9.5, 7.5), (eagle(), "EAGLE 1", math.pi, 10.5, 7.6, 6.2), (buzzard(), "BUZZARD", math.pi, 9.5, 11, 6.2)):
        px, py = PADS[name]; EXTRA['aircraft'].add(craft, (px, py, z), yaw); solid("standins", (px - W * .45, py - L, z), (px + W * .45, py + L, z + H * .7), name=name.title())
    for s in (-1, 1):   # taxi lane and overhead cranes
        m.box((s * 4.5, -210, z), (.35, 118, .02), "yellow"); m.box((s * 5.1, -210, z), (.14, 118, .02), "lamp"); c.box((s * 40, -210, z + h - 5), (1.6, 118, 1.4), "gunmetal", ch=.1)
    for y in range(-264, -152, 8): m.box((0, y, z), (.4, 3.6, .02), "white")
    for y, x in ((-197, 12), (-222, -14)): c.box((0, y, z + h - 6.4), (80, 2, 1.6), "yellow", ch=.12); c.box((x, y, z + h - 8), (3, 3, 1.8), "charcoal", ch=.12); c.cyl((x, y, z + h - 13), (x, y, z + h - 8), .09, mat="steel", n=6); c.box((x, y, z + h - 14), (.9, .5, 1.1), "yellow", ch=.1)
    for s in (-1, 1):
        for y0_ in (-160, -200, -222, -262):
            for k in range(5): crate(m, s * (42.4 - (k % 2) * 2), y0_ + (k // 2) * 1.7 - 2, z + (.92 if k == 4 else 0), yaw=R.uniform(-.08, .08), mat=R.choice(["olive", "gunmetal", "olive"]))
        for y in (-172, -190, -231, -250): m.cyl((s * 42, y - 3.4, z + 1.7), (s * 42, y + 3.4, z + 1.7), 1.45, mat="plate", n=18); m.cyl((s * 42, y - .4, z + 1.7), (s * 42, y + .4, z + 1.7), 1.48, mat="yellow", n=18); m.box((s * 42, y, z), (2, 6, .7), "charcoal"); solid("hangar", (s * 42 - 1.5, y - 3.5, z), (s * 42 + 1.5, y + 3.5, z + 3.1), name="fuel tank")
        m.box((s * 41.5, -210, z + 12), (6.6, 118, .4), "gunmetal", ch=.05); rail(m, (s * 38.4, -268), (s * 38.4, -152), z + 12.4)
    for px, py, a, cr in ((14, -170, 1, 1), (31.5, -190, 4, 1), (-14, -174, 5, 1), (-12.6, -238, 1.5, 1), (0, -160, 0, 0), (2, -163, .3, 0), (-1.8, -166, 0, 0), (1, -200, 3, 1)): person(m, px, py, z, a, bool(cr))


def gun_deck(room, s):
    m, c, (x0, x1, y0, y1, z, h) = shell(room, watts=.55, beams=8)
    out = x1 if s > 0 else x0
    for i in range(5):
        y = -250 + i * 20
        if abs(y + 210) < 1: pass
        gx = out - s * 8
        m.box((gx + s * 1.5, y, z), (9, 7, .5), "charcoal", ch=.08); [m.box((gx + s * 1.5, y + q * 3.2, z + .5), (8.6, .5, 1.6), "gunmetal", ch=.08) for q in (-1, 1)]
        m.cyl((gx - s * 1.8, y, z + 3), (gx + s * 1.2, y, z + 3), 1.75, mat="gunmetal", n=20); m.cyl((gx - s * 2.7, y, z + 3), (gx - s * 1.8, y, z + 3), 1.45, 1.7, "steel", 20); m.cyl((gx - s * 2.74, y, z + 3), (gx - s * 2.7, y, z + 3), 1.0, mat="charcoal", n=20); m.tube((gx - s * 1.5, y, z + 3), (gx - s * 1.1, y, z + 3), 1.82, 1.6, "yellow", 20)
        m.cyl((gx + s * 1.2, y, z + 3), (out + s * 1.2, y, z + 3), 1.25, 1.1, "steel", 20); m.tube((out - s * 1.0, y, z + 3), (out - s * .2, y, z + 3), 2.3, 1.3, "plate", 20)
        for q in (-1, 1): m.cyl((gx - s * .6, y + q * 2.2, z + 3), (gx + s * 5, y + q * 2.2, z + 3), .3, mat="steel", n=10); m.box((gx, y + q * 1.9, z + 1.6), (2.4, .5, 2.2), "plate", ch=.1)
        solid(room, (min(gx - s * 2.7, out), y - 3.5, z), (max(gx - s * 2.7, out), y + 3.5, z + 4.8), name=f"gun {i + 1}")
        m.box((gx - s * 5.6, y, z), (4.8, 1.6, .7), "gunmetal", ch=.06); m.cyl((gx - s * 7.6, y, z + 1.1), (gx - s * 4.6, y, z + 1.1), .42, mat="olive", n=14); m.cyl((gx - s * 4.6, y, z + 1.1), (gx - s * 3.6, y, z + 1.1), .42, .05, "yellow", 14)
        TEXTS.append((f"380-{i + 1}", 1.3, (out - s * .62, y + s * 6.5 * 0 + 5.4, z + 6), (math.pi / 2, 0, -s * math.pi / 2), "yellow")); lamp((gx - s * 3, y, z + 7), 2, 330, WARM)
        for k in range(6): m.cyl((out - s * (1.4 + (k % 3) * 1.0), y + 10, z + .1 + (k // 3) * 0), (out - s * (1.4 + (k % 3) * 1.0), y + 10 + 0, z + 1.9), .4, mat="olive", n=12) if k < 3 and i < 4 else None; m.cyl((out - s * (1.4 + (k % 3) * 1.0), y + 10, z + 1.9), (out - s * (1.4 + (k % 3) * 1.0), y + 10, z + 2.7), .4, .05, "yellow", 12) if k < 3 and i < 4 else None
        person(m, gx - s * 4.4, y + 2.4, z, s * 1.57 * (1 if i % 2 else -1), True)
    inn = x0 if s > 0 else x1; m.box((inn + s * 2.2, (y0 + y1) / 2, z), (.2, y1 - y0 - 2, .02), "yellow")


def briefing():
    """Where the squad is told what it is dying for: stepped benches around a table, facing a wall of screens."""
    m, c, (x0, x1, y0, y1, z, h) = shell("briefing", watts=.55)
    m.box((-42, y1 - .8, z + 2), (30, .3, 8), "charcoal", ch=.05); m.box((-42, y1 - .98, z + 2.3), (18, .06, 7.4), "holo", tint=.45)
    for q in (-1, 1):
        for k in range(3): m.box((-42 + q * 12, y1 - .98, z + 2.3 + k * 2.5), (5, .06, 2.3), "holo" if (k + q) % 3 else "amber", tint=.35)
    for k in range(5): m.cyl((-48 + k * 3, y1 - 1.04, z + 4 + (k * 7 % 4)), (-48 + k * 3, y1 - 1.0, z + 4 + (k * 7 % 4)), .5 + .2 * (k % 3), mat="amber", n=24)   # objectives on the map
    m.box((-42, 30.5, z), (22, 6, .5), "gunmetal", ch=.05); solid("briefing", (-53, 27.5, z), (-31, 33.5, z + .5), name="stage"); m.box((-42, 27.45, z + .4), (21.6, .08, .07), "lamp")
    m.box((-49, 30, z + .5), (1.3, .8, 1.15), "white", ch=.08); m.box((-49, 29.58, z + .9), (.6, .04, .5), "yellow"); person(m, -49, 31, z + .5, 0, True); solid("briefing", (-49.7, 29.6, z), (-48.3, 30.4, z + 1.7), name="lectern")
    m.cyl((-42, 20, z), (-42, 20, z + .9), 2.6, 2.3, "gunmetal", 24); m.tube((-42, 20, z + .88), (-42, 20, z + .98), 2.65, 2.4, "yellow", 32); m.cyl((-42, 20, z + .9), (-42, 20, z + .94), 2.3, mat="holo", n=32, tint=.5); solid("briefing", (-44.3, 17.7, z), (-39.7, 22.3, z + 1), name="map table")
    for k in range(26): a = R.uniform(0, 6.28); q = R.uniform(0, 2); m.box((-42 + q * math.cos(a), 20 + q * math.sin(a), z + .95), (.25, .25, R.uniform(.1, .8)), "holo" if k % 5 else "amber")
    lamp((-42, 20, z + 2.4), 2, 160, (.35, .7, 1)); lamp((-42, y1 - 2, z + 6), 12, 420, (.45, .72, 1), (0, -1, -.2), 5)
    for k in range(4):     # benches, each row a step higher toward the back
        y = 12.5 - k * 3.6; zz = z + .3 * k
        for q in (-1, 1):
            if q > 0 and k > 1: continue     # the way in from the bridge
            cx = -42 + q * 7.6
            if k: m.box((cx, y - .6, z), (12.4, 3.6, .3 * k), "gunmetal", ch=.03); solid("briefing", (cx - 6.2, y - 2.4, z), (cx + 6.2, y + 1.2, zz), name="step")
            m.box((cx, y, zz), (11.6, .9, .45), "charcoal", ch=.04); m.box((cx, y, zz + .45), (11.4, .85, .08), "rubber"); m.box((cx, y - .5, zz + .5), (11.4, .12, .6), "gunmetal", ch=.03); m.box((cx, y - .5, zz + 1.1), (11.4, .13, .05), "yellow")
            for j in range(5):
                if R.random() < .4: person(m, cx - 4.6 + j * 2.3, y + .8, zz, math.pi)
    carpet(m, -42, 0, 16.6, 2.4, z)
    for q in (-1, 1): banner(m, (x0 + .8) if q < 0 else (x1 - .8), 24, z + 10, 6, 2.8, -q)


def war_council():
    """The Democracy Officer's council room: a long table under a hologram, and the officer's desk."""
    m, c, (x0, x1, y0, y1, z, h) = shell("war_council", watts=.75)
    cx = 42; carpet(m, cx, -1, 33, 9, z)
    m.box((cx, 14, z), (2, 11, .7), "charcoal", ch=.06); m.box((cx, 14, z + .7), (4.4, 15, .22), "gunmetal", ch=.06); m.box((cx, 14, z + .92), (3.0, 13.4, .02), "holo", tint=.35); m.box((cx, 14, z + .74), (4.5, 15.1, .06), "yellow"); solid("war_council", (cx - 2.2, 6.5, z), (cx + 2.2, 21.5, z + .95), name="council table")
    for j in range(6):
        for q in (-1, 1): chair(m, cx + q * 3, 7.8 + j * 2.5, z, -q * math.pi / 2); person(m, cx + q * 4.2, 7.8 + j * 2.5, z, q * math.pi / 2 * (-1), True) if R.random() < .35 else None
    for y in (9.5, 14, 18.5): holo_globe(m, cx, y, z + 2.6, 1.0 if y != 14 else 1.35); lamp((cx, y, z + 2.6), 1, 80, (.35, .7, 1))
    m.box((cx, 29, z), (6, 2, 1.0), "gunmetal", ch=.1); m.box((cx, 29, z + 1.0), (6.3, 2.3, .1), "white", ch=.03); m.box((cx, 27.94, z + .3), (2, .05, .5), "yellow"); m.box((cx - 1.6, 29, z + 1.1), (1.2, .1, .7), "charcoal"); chair(m, cx, 31, z, 0); solid("war_council", (cx - 3.1, 27.9, z), (cx + 3.1, 30.1, z + 1.1), name="desk"); person(m, cx, 32.2, z, 0, True)
    m.cyl((cx, y1 - .7, z + 6.4), (cx, y1 - .95, z + 6.4), 3.0, mat="cloth", n=48); m.tube((cx, y1 - .6, z + 6.4), (cx, y1 - 1.0, z + 6.4), 3.35, 3.0, "brass", 48); star(m, (cx, y1 - .97, z + 6.4), 2.2, "white", (1, 0, 0), (0, 0, 1)); lamp((cx, y1 - 5, z + 9), 2, 300, WARM, (0, 1, -.5))
    for q in (-1, 1):
        for y in (10, 18, 26): banner(m, cx + q * 19.2, y, z + 10, 6.4, 2.8, -q); m.box((cx + q * 17, y + 4, z), (1.6, 1.6, 1.1), "white", ch=.1); m.box((cx + q * 17, y + 4, z + 1.1), (.7, .7, 1.5), "brass", ch=.15, taper=(.5, .5)); solid("war_council", (cx + q * 17 - .8, y + 3.2, z), (cx + q * 17 + .8, y + 4.8, z + 2.6), name="bust")


def firing_range():
    """Five long lanes with bot and bug shaped targets."""
    m, c, (x0, x1, y0, y1, z, h) = shell("firing_range", watts=1.1)
    fx = -62; m.box((fx, -24, z), (.5, 30, .012), "yellow")
    for i in range(6):     # lane walls
        y = -39 + i * 6; m.box((-65.5, y, z), (6, .25, 2.6), "gunmetal", ch=.05); m.box((-65.5, y, z + 2.6), (6, .3, .08), "yellow"); solid("firing_range", (-68.5, y - .25, z), (-62.5, y + .25, z + 2.7), name="lane wall")
        if i < 5: m.box((-79, y, z), (20, .1, .012), "white")
    for i in range(5):
        y = -36 + i * 6
        m.box((-68, y, z), (.9, 5.6, .95), "charcoal", ch=.05); m.box((-68, y, z + .95), (1, 5.7, .06), "steel"); rifle(m, -68, y - .6, z + 1.05, 1); crate(m, -68, y + 1.7, z + 1.01, (.6, .5, .35)); solid("firing_range", (-68.5, y - 2.8, z), (-67.5, y + 2.8, z + 1), name="counter")
        TEXTS.append((str(i + 1), 1.3, (-68.4, y, z + 4.7), (math.pi / 2, 0, math.pi / 2), "yellow")); m.box((-68.6, y, z + 4.2), (.3, 2, 1.8), "charcoal", ch=.05); m.box((-68.6, y, z + 6), (.12, .12, h - 6), "steel")
        for k, tx in enumerate((-76 - i % 2 * 3, -86, -92)):
            ty = y + (-1.6, 1.4, 0)[k]; m.cyl((tx, ty, z), (tx, ty, z + .7), .06, mat="steel", n=8); m.box((tx, ty, z), (.8, .8, .08), "charcoal")
            if (i + k) % 2: m.box((tx, ty, z + .7), (.08, .8, 1.0), "red"); m.box((tx, ty, z + 1.7), (.08, .4, .4), "red"); m.box((tx + .06, ty, z + 1.85), (.03, .26, .07), "amber")
            else: m.cyl((tx - .04, ty, z + 1.2), (tx + .04, ty, z + 1.2), .62, mat="yellow", n=8); m.cyl((tx + .04, ty, z + 1.2), (tx + .06, ty, z + 1.2), .28, mat="red", n=16)
        lamp((-86, y, z + 8), 2, 150, WARM)
        if i in (1, 2, 4): person(m, -66.4, y - .4, z, -math.pi / 2)
    m.box((x0 + 1.4, -24, z), (1.6, 30, 5), "olive", ch=.2)
    for k in range(5): m.box((x0 + 2.3, -24, z + .5 + k), (.3, 30, .5), "rubber", ch=.08)
    solid("firing_range", (x0, -39.5, z), (x0 + 2.5, -8.5, z + 5), name="bullet trap")
    for y in (-36, -32, -16, -12): m.box((x1 - 1, y, z), (1.2, 3, 2.6), "gunmetal", ch=.08); [rifle(m, x1 - 1.7, y, z + .6 + k * .7, -1) for k in range(3)]; solid("firing_range", (x1 - 1.7, y - 1.5, z), (x1, y + 1.5, z + 2.6), name="rack")
    person(m, -53, -28, z, 1.2, True); crate(m, -54, -37.6, z, (2, 1.3, 1)); crate(m, -56.6, -37.6, z, (2, 1.3, 1)); crate(m, -55.2, -37.6, z + 1.02, (1.8, 1.2, .9), .1, "gunmetal")


def cryo_bay():
    """Frozen Helldivers waiting for their turn, and beds for the few who come back."""
    m, c, (x0, x1, y0, y1, z, h) = shell("cryo_bay", watts=.3)
    tube = Mesh(77); tube.cyl((0, 0, 0), (0, 0, .5), 1.0, .95, "gunmetal", 16); tube.tube((0, 0, .46), (0, 0, .56), .98, .8, "lamp", 24); tube.tube((0, 0, .5), (0, 0, 3.0), .82, .79, "glass", 20); tube.cyl((0, 0, 3.0), (0, 0, 3.7), .95, .8, "gunmetal", 16); tube.box((0, .95, 0), (1.1, .5, 3.7), "charcoal", ch=.06); tube.box((0, -.92, 3.15), (.8, .08, .22), "yellow"); tube.cyl((.4, .9, 3.6), (.4, .9, 5.2), .12, mat="steel", n=8); tube.box((.62, -.78, .9), (.3, .1, .4), "holo", yaw=.6)
    for i in range(13):
        x = -90 + i * 3
        for y, a in ((y1 - 1.7, 0), (y0 + 1.7, math.pi)): m.add(tube, (x, y, z), a); solid("cryo_bay", (x - 1, y - 1.2, z), (x + 1, y + 1.2, z + 3.7), name="cryo tube"); person(m, x, y, z + .5, a)
    for x in range(-88, -52, 7):
        for q in (-1, 1): lamp((x, -68 + q * 11, z + 4.6), 4, 95, (.45, .75, 1), (0, q, -.8), .6)
    for i in range(5):     # medical beds down the middle
        x = -86 + i * 7; m.box((x, -68, z), (1.0, 2.0, .6), "gunmetal", ch=.05); m.box((x, -68, z + .6), (1.3, 2.9, .16), "white", ch=.05); m.box((x, -66.9, z + .76), (1, .5, .12), "cloth", ch=.04); solid("cryo_bay", (x - .7, -69.5, z), (x + .7, -66.5, z + .8), name="bed")
        m.box((x + 1.5, -66.9, z), (.7, .7, 1.1), "gunmetal", ch=.05); m.box((x + 1.5, -67.27, z + 1.1), (.8, .08, .6), "holo"); m.cyl((x, -68, z + 3.2), (x, -68, z + h - .9), .07, mat="steel", n=8); m.cyl((x, -68, z + 3.05), (x, -68, z + 3.25), .75, .6, "white", 24); m.cyl((x, -68, z + 3.03), (x, -68, z + 3.05), .55, mat="lamp", n=24); lamp((x, -68, z + 3), 1, 60, COOL)
    for q in (-1, 1): m.box((-70, -68 + q * 6, z), (38, .12, .012), "yellow")
    m.box((x0 + .75, -68, z + 2), (.1, 9, 5), "charcoal"); m.box((x0 + .82, -68, z + 2.2), (.06, 8.6, 4.6), "holo", tint=.35)
    for px, py, a in ((-83, -68.4, 1.57), (-62, -64.4, 0), (-76.4, -71, 2.6)): person(m, px, py, z, a, True)


def workshop():
    """Stratagems being put together and taken apart: a sentry, a mech frame, a mortar and an orbital shell."""
    m, c, (x0, x1, y0, y1, z, h) = shell("workshop", watts=.95, screens=.2)
    stands = [(58, -16), (70, -16), (82, -16), (58, -32), (70, -32), (82, -32)]
    for i, (x, y) in enumerate(stands):
        m.box((x, y, z), (7, 6.4, .3), "charcoal", ch=.05); hazard(m, x - 3.5, x + 3.5, y - 3.2, y + 3.2, z + .3, .3); solid("workshop", (x - 3.5, y - 3.2, z), (x + 3.5, y + 3.2, z + .3), name="stand"); lamp((x, y, z + 7.5), 1.6, 190, WARM); k = z + .3
        if i in (0, 5):       # sentry
            for a in (0, 2.1, 4.2): m.cyl((x, y, k + 1.1), (x + 1.3 * math.cos(a), y + 1.3 * math.sin(a), k), .1, mat="steel", n=8)
            m.cyl((x, y, k + 1), (x, y, k + 1.5), .4, .5, "gunmetal", 16); m.box((x, y, k + 1.5), (.9, 1.5, .8), "plate", ch=.1); m.box((x, y - .3, k + 2.3), (.4, .7, .2), "yellow", ch=.04); [m.cyl((x + q * .22, y - .7, k + 1.9), (x + q * .22, y - 2.5, k + 1.9), .07, mat="steel", n=8) for q in (-1, 1)]; m.box((x + .7, y, k + 1.5), (.5, .9, .7), "olive", ch=.06); top = 2.6
        elif i == 1:          # a mech's frame, one arm off
            for q in (-1, 1): m.box((x + q * .9, y - .3, k), (.8, 1.5, .3), "charcoal", ch=.08); m.cyl((x + q * .9, y, k + .3), (x + q * .8, y + .5, k + 1.6), .2, mat="steel", n=10); m.cyl((x + q * .8, y + .5, k + 1.6), (x + q * .7, y, k + 2.7), .26, mat="gunmetal", n=10)
            m.box((x, y, k + 2.6), (2.3, 1.9, 1.9), "olive", ch=.25); m.box((x, y - .98, k + 3.3), (1.1, .06, .5), "amber"); m.box((x, y - .97, k + 2.8), (1.6, .06, .14), "yellow"); m.box((x + 1.7, y - .3, k + 3), (.7, 1.6, .8), "gunmetal", ch=.1); m.cyl((x + 1.7, y - 1.1, k + 3.4), (x + 1.7, y - 2.8, k + 3.4), .2, mat="steel", n=12); m.box((x - 2.6, y - .6, k + .5), (.7, 1.7, .8), "gunmetal", ch=.1); m.box((x - 2.6, y - .6, k), (1.2, 1.4, .5), "charcoal"); top = 4.6
        elif i == 2:          # mortar
            m.cyl((x, y, k), (x, y, k + .5), 1.2, 1.0, "gunmetal", 16); [m.cyl((x + q * .4, y + .2, k + .6), (x + q * .4, y - .9, k + 2.6), .26, mat="steel", n=12) for q in (-1, 1)]; m.box((x, y + .2, k + .5), (1.5, 1.1, .8), "plate", ch=.1); m.box((x, y + .78, k + .7), (1.1, .05, .3), "yellow"); top = 2.8
        elif i == 3:          # an orbital shell on its cradle
            m.cyl((x - 2.6, y, k + 1.4), (x + 1.2, y, k + 1.4), .85, mat="olive", n=24); m.cyl((x + 1.2, y, k + 1.4), (x + 2.8, y, k + 1.4), .85, .1, "yellow", 24); m.tube((x - 2.1, y, k + 1.4), (x - 1.8, y, k + 1.4), .9, .8, "brass", 24); [m.box((x + q, y, k), (.4, 2, .8), "charcoal", ch=.05) for q in (-1.8, .6)]; top = 2.4
        else:                 # a supply pod, opened
            m.box((x, y, k), (2.2, 2.2, .3), "charcoal", ch=.05); m.cyl((x, y, k + .3), (x, y, k + 2.8), .9, mat="gunmetal", n=12); [m.box((x + 1.3 * math.cos(a), y + 1.3 * math.sin(a), k + .5), (.6, .5, 1.5), "yellow" if n % 2 else "olive", ch=.06, yaw=a) for n, a in enumerate((0, 1.57, 3.14, 4.71))]; top = 3.1
        solid("workshop", (x - 1.6, y - 1.4, k), (x + 1.6, y + 1.4, k + top), name="exhibit")
        s = 1 if y > -24 else -1; ax, ay = x + 2.9, y + s * 2.5    # a robot arm at each stand
        m.cyl((ax, ay, k), (ax, ay, k + .8), .35, .3, "yellow", 12); m.cyl((ax, ay, k + .8), (ax - .3, ay + s * .3, k + 3.4), .2, mat="yellow", n=10); m.cyl((ax - .3, ay + s * .3, k + 3.4), (ax - 1.3, ay - s * 1.2, k + 3.9), .16, mat="gunmetal", n=10); m.cyl((ax - 1.3, ay - s * 1.2, k + 3.9), (ax - 1.4, ay - s * 1.3, k + 3.3), .1, .04, "steel", 8)
    for y in (-14, -34): m.box((x1 - 1.4, y, z), (1.8, 8, 1), "gunmetal", ch=.05); m.box((x1 - 1.4, y, z + 1), (1.9, 8.1, .06), "steel"); [crate(m, x1 - 1.4, y - 3 + k * 1.7, z + 1.06, (.7, .8, .5), R.uniform(-.3, .3), R.choice(("olive", "gunmetal"))) for k in range(4)]; solid("workshop", (x1 - 2.3, y - 4, z), (x1, y + 4, z + 1.1), name="bench")
    for q in (-1, 1): c.box((70, -24 + q * 8, z + h - 2.2), (42, .8, .7), "yellow", ch=.08)
    for px, py, a in ((64, -21, 0), (76, -26, 3), (87, -24, 1.57)): person(m, px, py, z, a, True)


def broadcast():
    """The Ministry of Truth's studio: a flag-draped stage, cameras and an edit desk."""
    m, c, (x0, x1, y0, y1, z, h) = shell("broadcast", watts=.3)
    m.box((85, -68, z), (12, 22, .6), "gunmetal", ch=.05); solid("broadcast", (79, -79, z), (91, -57, z + .6), name="stage"); m.box((79 - .03, -68, z + .5), (.06, 21.8, .07), "lamp"); m.box((85, -68, z + .6), (11.6, 21.6, .02), "carpet", tint=1); m.box((78.2, -68, z), (1.6, 6, .3), "plate", ch=.03); solid("broadcast", (77.4, -71, z), (79, -65, z + .3), name="stage step")
    m.box((x1 - 1.2, -68, z + .6), (.2, 20, 10), "cloth", tint=1); m.cyl((x1 - 1.32, -68, z + 6), (x1 - 1.42, -68, z + 6), 2.9, mat="white", n=48); m.cyl((x1 - 1.42, -68, z + 6), (x1 - 1.46, -68, z + 6), 2.5, mat="cloth", n=48); star(m, (x1 - 1.5, -68, z + 6), 2.0, "white", (0, -1, 0), (0, 0, 1))
    for q in (-1, 1): m.box((x1 - 1.4, -68 + q * 7.4, z + 1.4), (.1, 4.4, 6.1), "holo", tint=.4); banner(m, x1 - 1.4, -68 + q * 11.6, z + 10.4, 8, 3, -1); m.cyl((87, -68 + q * 4, z + .6), (87, -68 + q * 4, z + 4.4), .06, mat="brass", n=8); m.box((86.98, -68 + q * 3.3, z + 2.6), (.05, 1.4, 1.7), "cloth", tint=1)
    m.box((83.5, -68, z + .6), (.9, 1.8, 1.2), "white", ch=.1); m.box((83.02, -68, z + 1), (.05, .9, .5), "yellow"); person(m, 84.6, -68, z + .6, -math.pi / 2); solid("broadcast", (83, -69, z + .6), (84, -67, z + 1.8), name="lectern")
    for x, y, a in ((71, -74, -.35), (69, -68, 0), (71, -62, .35)):   # cameras, looking at the stage
        k = Mesh(5)
        for t in (0, 2.1, 4.2): k.cyl((0, 0, 1.4), (.8 * math.cos(t), .8 * math.sin(t), 0), .05, mat="steel", n=6)
        k.box((0, 0, 1.4), (1.2, .5, .6), "charcoal", ch=.06); k.cyl((.6, 0, 1.7), (1.0, 0, 1.7), .2, .26, "gunmetal", 14); k.cyl((1.0, 0, 1.7), (1.01, 0, 1.7), .2, mat="bridgeglass", n=14); k.box((-.1, 0, 2.0), (.12, .12, .1), "red"); k.box((-.62, 0, 1.5), (.04, .4, .35), "holo")
        m.add(k, (x, y, z), -a); person(m, x - 1.5, y, z, math.pi / 2, True); solid("broadcast", (x - .7, y - .5, z), (x + .8, y + .5, z + 2), name="camera")
    for q in (-1, 1):
        lamp((74, -68 + q * 9, z + 8.6), 1.4, 520, WARM, (1, -q * .75, -.55)); c.box((74, -68 + q * 9, z + 8.5), (.9, .9, 1.1), "charcoal", ch=.1); c.box((74.5, -68 + q * 9, z + 8.6), (.06, .7, .7), "lamp")
        for j in range(4): console(m, 53 + j * 3.4, -68 + q * 12.4, z, 0 if q > 0 else math.pi, 3, "holo" if j % 2 else "amber"); chair(m, 53 + j * 3.4, -68 + q * 11, z, 0 if q < 0 else math.pi)
        solid("broadcast", (51.4, -68 + q * 12.4 - .5, z), (64.8, -68 + q * 12.4 + .5, z + 1.8), name="edit desk")
        for j in range(5): m.box((52 + j * 3, -68 + q * 15.3, z + 3), (2.7, .1, 1.7), "holo", tint=.35 + .1 * (j % 3))
    c.box((70, -68, z + h - 2.4), (.4, 26, .4), "steel")


def build():
    bridge(); concourse(); armory(); engineering(); barracks(); trophy_hall(); hellpod_bay(); hangar(); gun_deck("gun_deck_port", -1); gun_deck("gun_deck_starboard", 1)
    briefing(); war_council(); firing_range(); cryo_bay(); workshop(); broadcast()
    owner = {"hangar": "hangar", "hellpod_bay": "hellpod_bay"}
    for d in DOORS: frame(MESH[d[1]], d); a = d; w = a[5]; solid(a[1], *(((a[2] - w / 2, a[3] - 2, a[4] - 1), (a[2] + w / 2, a[3] + 2, a[4])) if a[7] == "x" else ((a[2] - 2, a[3] - w / 2, a[4] - 1), (a[2] + 2, a[3] + w / 2, a[4]))), name="doorway floor"); [solid(a[1], *(((a[2] + q * (w / 2 + .5) - .5, a[3] - 2, a[4]), (a[2] + q * (w / 2 + .5) + .5, a[3] + 2, a[4] + a[6])) if a[7] == "x" else ((a[2] - 2, a[3] + q * (w / 2 + .5) - .5, a[4]), (a[2] + 2, a[3] + q * (w / 2 + .5) + .5, a[4] + a[6]))), name="doorway side") for q in (-1, 1)]
    obs = {k: v.object(k) for k, v in MESH.items()}; ce = {k: v.object(k + "_ceiling") for k, v in CEIL.items()}; tx = [text("text_" + b.replace(" ", "_"), b, s, l, r, mt) for b, s, l, r, mt in TEXTS]
    ex = {k: v.object(k) for k, v in EXTRA.items()}
    return obs, ce, tx, ex


def room_of(p):
    for k, (x0, x1, y0, y1, z, h) in ROOMS.items():
        if x0 - 1 <= p[0] <= x1 + 1 and y0 - 1 <= p[1] <= y1 + 1: return k


SHOTS = {"bridge": ((-6.5, 1.2, 5.6), (1.6, 22, 2.9), 20), "concourse": ((-2.6, -4.5, 3.0), (.6, -60, 4.6), 20), "armory": ((-21.5, -31, 2.6), (-42, -20.5, 1.9), 23), "engineering": ((17, -10.5, 3.4), (34, -28, 5.2), 18),
         "barracks": ((-17, -66, 3.2), (-40, -69, 1.6), 19), "trophy_hall": ((15.4, -63.4, 2.7), (39, -69.5, 2.0), 20), "hellpod_bay": ((-1.5, -94.2, 5.4), (.8, -124, -.6), 19), "hangar": ((40.5, -153.5, 12.5), (-10, -212, -5), 17), "hangar_aft": ((37, -262, 9.5), (-5, -196, -1), 18), "gun_deck_starboard": ((50.4, -160.5, 2.2), (61.5, -190, -1.8), 21),
         "briefing": ((-24.5, -1.5, 5.2), (-45, 24, 2.0), 20), "war_council": ((27, -2, 4.4), (45, 20, 2.2), 20), "firing_range": ((-50, -11, 4.4), (-76, -28, .8), 21), "cryo_bay": ((-50.5, -66, 3.4), (-75, -70.5, 1.6), 20), "workshop": ((50.5, -20.5, 4.6), (72, -25, 1.4), 18), "broadcast": ((52, -62, 4.4), (84, -69, 2.4), 22)}

if __name__ == "__main__":
    reset(); obs, ce, tx, ex = build(); out, which, q, smp = sys.argv[1], sys.argv[2].split(","), float(sys.argv[3]), int(sys.argv[4])
    print("polys", {k: len(o.data.polygons) for k, o in obs.items()})
    if "glb" in which:
        for k, o in obs.items():
            export(f"{out}/deck-{k}.glb", [o, ce[k]] + [t for t in tx if room_of(t.location) == k])
        [export(f"{out}/standin-{k}.glb", [ex[k]]) for k in ("hellpods", "aircraft")]; export(f"{out}/flagship-decks.glb", list(obs.values()) + tx + list(ex.values()), False)
        json.dump(SOLID, open(out + "/solids.json", "w"), indent=1); json.dump([dict(l, room=room_of(l["at"])) for l in LAMPS], open(out + "/lamps.json", "w"), indent=1)
    from exterior import space
    space(planet=False)
    for l in list(bpy.data.objects):
        if l.type == "LIGHT": bpy.data.objects.remove(l)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=3200, location=(300, 2500, -2950)); p = bpy.context.object; [setattr(f, "use_smooth", True) for f in p.data.polygons]
    pm = bpy.data.materials.new("p"); pm.use_nodes = True; b = next(n for n in pm.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (.05, .13, .2, 1)
    lw = pm.node_tree.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .3; pm.node_tree.links.new(lw.outputs["Facing"], b.inputs["Emission Strength"]); nz = pm.node_tree.nodes.new("ShaderNodeTexNoise"); tc = pm.node_tree.nodes.new("ShaderNodeTexCoord"); rp = pm.node_tree.nodes.new("ShaderNodeValToRGB"); pm.node_tree.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value = 1 / 420; nz.inputs["Detail"].default_value = 9; nz.inputs["Distortion"].default_value = 1.2; e = rp.color_ramp.elements; e[0].position, e[1].position = .42, .68; e[0].color, e[1].color = (.05, .17, .36, 1), (.75, .82, .9, 1); mid = rp.color_ramp.elements.new(.52); mid.color = (.14, .3, .36, 1)
    pm.node_tree.links.new(nz.outputs[0], rp.inputs[0]); pm.node_tree.links.new(rp.outputs[0], b.inputs["Emission Color"]); pm.node_tree.links.new(rp.outputs[0], b.inputs["Base Color"]); p.data.materials.append(pm)
    c = p.copy(); bpy.context.scene.collection.objects.link(c); c.location = (-900, -4300, -2700)
    ls = {}
    for l in LAMPS:
        o = light("AREA", l["at"], l["watts"], l["color"], l["size"], target=[a + b for a, b in zip(l["at"], l["aim"])], size_y=l["size_y"]); o.data.spread = 2.6; ls.setdefault(room_of(l["at"]), []).append(o)
    sz = (int(1600 * q), int(1000 * q))
    for k, (cam, tgt, lens) in SHOTS.items():
        p.location = (0, -1500, -3450) if k == "hellpod_bay" else (300, 2500, -2950); c.hide_render = k == "hellpod_bay"   # the planet lies ahead of the bridge and right under the pods
        if k in which: render(f"{out}/{k}.png", cam, tgt, lens, sz, smp, exposure=.35)
    if "cutaway" in which:
        for o in ce.values(): o.hide_render = True
        for o in (p, c): o.hide_render = True
        for v in ls.values():
            for o in v: o.data.energy *= .8
        light("SUN", (0, 0, 0), 4, (.9, .95, 1), .3, target=(.5, .35, -1))
        bpy.context.scene.world = bpy.data.worlds.new("plain"); bpy.context.scene.world.use_nodes = True; next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND").inputs[0].default_value = (.035, .045, .06, 1)
        cam, tgt = (-420, -330, 420), (0, -117, 0)
        render(f"{out}/cutaway.png", cam, tgt, 36, (int(1600 * q), int(1100 * q)), smp, ortho=350, exposure=.7)
        from bpy_extras.object_utils import world_to_camera_view as w2c
        from mathutils import Vector
        lab = {k: list(w2c(bpy.context.scene, bpy.context.scene.camera, Vector(((v[0] + v[1]) / 2, (v[2] + v[3]) / 2, v[4]))))[:2] for k, v in ROOMS.items()}
        json.dump(lab, open(out + "/labels.json", "w"))
