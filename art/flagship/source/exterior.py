"""The flagship's outside: 3,600 m long, bow along +Y, meters, Z up.

A broad armored stern with six small and three large engines, and a front in the style of the game's Super Destroyer: two
canted beams that end in a fork around the bow gun. The command citadel and the lit decks hang upside down under the hull,
so the bridge looks down at the planet and the hellpods drop straight out.
"""
import math, random, sys
from kit import *
from superdestroyer import JOIN, R, PIVOT, BEAM, slope, strip, clutter, beams, spine, bow_mount, bow_gun, turret, flip, destroyer

GRIME.update(size=260, flow=(1, .16, 1), amount=0)
for k, c in dict(gunmetal="3B4148", plate="6E757C", charcoal="1C1F23", steel="8E9296", yellow="F2C200").items(): MATS[k] = (c, *MATS[k][1:])   # the ship's own cool steel
Y0, Y1 = -1700, JOIN                                                     # JOIN: where the armor beams take over from the hull
PLAN = [(-1700, 430), (-1560, 560), (-1050, 590), (-700, 552), (-350, 480), (-50, 424), (140, 401), (JOIN, 395)]  # y, half width
RIDGE = [(-1700, 150), (-1100, 175), (0, 146), (JOIN, 140)]
KEEL = [(-1700, -150), (-1000, -210), (0, -178), (JOIN, -170)]
EDGE = [(-1700, 26), (JOIN, 24)]                                          # half height of the side trench
MELT = (-640, 150)                                                       # over this stretch the lens-shaped hull turns into the beams' outline
FRONT_TOP = [(0, 136), (96, 136), (152, 118), (212, 128), (395, -70)]     # the beams' and spine's outline: x, z
PLATED = 1604                                                            # the same plating runs from the stern to here
CHANNEL = 40                                                             # forward of this the middle is open, with the spine inside
WELLS = (-560, -170)                                                     # where the hellpod wells are, along the hull


def interp(tab, y):
    if y <= tab[0][0]: return tab[0][1]
    for (a, p), (b, q) in zip(tab, tab[1:]):
        if y <= b: return p + (q - p) * (y - a) / (b - a)
    return tab[-1][1]


def smooth(tab, y):
    """Like interp, but the curve has no corners."""
    if y <= tab[0][0] or y >= tab[-1][0]: return interp(tab, y)
    d = [(q - p) / (b - a) for (a, p), (b, q) in zip(tab, tab[1:])]
    m = [d[0]] + [0 if u * v <= 0 else 2 * u * v / (u + v) for u, v in zip(d, d[1:])] + [0]
    for i, ((a, p), (b, q)) in enumerate(zip(tab, tab[1:])):
        if y <= b:
            h = b - a; t = (y - a) / h
            return p * (1 + 2 * t) * (1 - t) ** 2 + m[i] * h * t * (1 - t) ** 2 + q * t * t * (3 - 2 * t) - m[i + 1] * h * t * t * (1 - t)


def melt(y):
    """0 on the stern's shape, 1 on the beams' shape."""
    t = min(1, max(0, (y - MELT[0]) / (MELT[1] - MELT[0]))); return t * t * (3 - 2 * t)


half = lambda y: interp(PLAN, y) if y < -1050 else smooth(PLAN[2:], y)
rim = lambda y: (interp(EDGE, y) * (1 - melt(y)) - 70 * melt(y), -interp(EDGE, y) * (1 - melt(y)) - 116 * melt(y))   # top and bottom of the side trench
trench = lambda y: 16 * (1 - melt(y))                                                                              # its depth
CREASE = 212 / 395


def deck(x, y):
    """Height of the upper armor at (x, y): steep shoulder, then a gentle roof."""
    w, r, e, t = half(y), interp(RIDGE, y), interp(EDGE, y), melt(y)
    u = min(1, abs(x) / w)
    return (e + (r - e) * (1 - u) ** .8) * (1 - t) + interp(FRONT_TOP, u * 395) * t


def belly(x, y):
    w, k, e, t = half(y), interp(KEEL, y), interp(EDGE, y), melt(y)
    u = min(1, abs(x) / w)
    return (-e + (k + e) * (1 - u) ** .62) * (1 - t) - 116 * t


def section(y, k=1.0, kz=1.0):
    """The hull's outline at y, all the way around."""
    us = (-1, -.7, -.4, 0, .4, .7, 1); w = half(y)
    return [(u * w * k, y, deck(u * w, y) * kz) for u in us] + [(u * w * k, y, belly(u * w, y) * kz) for u in us[::-1]]


def hull():
    m = Mesh(3); n0 = 76
    ys = [Y0 + (Y1 - Y0) * i / n0 for i in range(n0 + 1)]
    us = [0, .12, .25, 152 / 395, .46, CREASE, .64, .76, .88, 1]
    for sgn in (-1, 1):
        for up in (deck, belly):
            vs = [(sgn * half(y) * u, y, up(half(y) * u, y)) for y in ys for u in us]; n = len(us)
            m.poly(vs, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n0) for j in range(n - 1) if up is belly or j > 2 or ys[i] < CHANNEL], "charcoal", tint=1.0)
        for a, b in zip(ys, ys[1:]):   # recessed side trench, shallower and lower toward the bow
            wa, wb = half(a) - trench(a), half(b) - trench(b); (ta, ba), (tb, bb) = rim(a), rim(b); k = trench(a) / 4
            m.quad([(sgn * wa, a, ba - k), (sgn * wb, b, bb - k), (sgn * wb, b, tb + k), (sgn * wa, a, ta + k)], "charcoal")
        inner = [y for y in ys if y >= CHANNEL - 25]
        for a, b in zip(inner, inner[1:]): m.quad([(sgn * half(y) * 152 / 395, y, z) for y, z in ((a, -20), (b, -20), (b, deck(half(b) * 152 / 395, b)), (a, deck(half(a) * 152 / 395, a)))], "charcoal")
    m.quad(section(Y0), "charcoal")
    y = next(y for y in ys if y >= CHANNEL); w = half(y) * 152 / 395   # bulkhead where the middle opens up
    m.quad([(-w, y, -20)] + [(u * w, y, deck(u * w, y)) for u in (-1, -.6, 0, .6, 1)] + [(w, y, -20)], "gunmetal")
    chin = lambda y, z, x: [(-x, y, z), (x, y, z), (x, y, 0), (-x, y, 0)]   # the belly rises between the beams instead of stopping short
    m.loft([chin(Y1 - 30, -115, 310), chin(Y1, -115, 310), chin(Y1 + 110, -96, 306), chin(Y1 + 260, -40, 300)], "gunmetal")
    for x in range(-260, 261, 40):
        if abs(x) > 90: m.box((x, Y1 + 70, -106), (22, 90, 12), "charcoal", ch=2, tint=1.4)
    return m


def plates(m):
    """Armor plates with gaps, laid in rows that follow the hull's outline, top and bottom."""
    for up, sgnz in ((deck, 1), (belly, -1)):
        y = Y0 + 6
        while y < PLATED - 14:
            ly = R.choice([34, 46, 60, 78]); ly = min(ly, PLATED - y); ym = y + ly / 2; t = melt(ym)
            s0 = 2
            for sgn in (-1, 1):
                x = s0
                while x < half(ym) - 8:
                    lx = min(R.choice([26, 38, 54, 70]) * (1 - .3 * t * (x > CREASE * half(ym) - 5 or sgnz < 0)), half(ym + ly / 2) - 3 - x); fold = CREASE * half(ym)
                    if sgnz > 0 and melt(ym) > .3 and x < fold < x + lx: lx = fold - x + .1 if fold - x > 8 else lx   # a joint runs along the beams' edge
                    if half(ym) - x - lx < 12: lx = half(ym + ly / 2) - 3 - x
                    if lx < 7: break
                    if R.random() > .035 and not (sgnz < 0 and x + lx < 150 * city_w(ym)) and not (sgnz > 0 and x + lx < (62 if ym < CHANNEL - 40 else 160)) and not (sgnz < 0 and ym > Y1 and x + lx < 300):
                        lift = R.choice([2.5, 3, 4, 4, 6, 8])
                        a, b = x + 1.2, x + lx - 1.2; c, d = y + 1.2, y + ly - 1.2
                        q = [(a, c), (b, c), (b, d), (a, d)]; ch = 1.6
                        q2 = [(a + ch, c + ch), (b - ch, c + ch), (b - ch, d - ch), (a + ch, d - ch)]
                        lo = [(sgn * p, t, up(p, t) - sgnz * 1) for p, t in q]
                        hi = [(sgn * p, t, up(p, t) + sgnz * lift) for p, t in q2]
                        edge = x + lx > half(ym) - 45 and ym < -200 * R.random() - 100
                        mat = "plate" if (edge or R.random() < .2) else "gunmetal"
                        m.poly(lo + hi, [(4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], mat, jitter=.17)
                        if R.random() < .5:   # hatches and vents on the plate
                            for _ in range(R.randint(1, 4)):
                                px, py = R.uniform(a + 5, max(b - 5, a + 5.1)), R.uniform(c + 5, max(d - 5, c + 5.1))
                                hh = R.uniform(2, 7) if not (ym > 250 and 255 < px < 345) else 2; z = up(px, py) + sgnz * lift
                                m.box((sgn * px, py, z - (hh if sgnz < 0 else 0)), (R.uniform(3, 11), R.uniform(3, 14), hh), R.choice(["gunmetal", "charcoal", "steel", "plate"]), ch=.6)
                    x += lx
            y += ly


def ports(m):
    """Rows of lit ports and small housings along the flanks, sparse by the stern and denser toward the bow."""
    for sg in (-1, 1):
        for u, step in ((.62, 13), (.925, 9), (.945, 9)):
            for y in range(-700, 1580, step):
                if R.random() > .34 * min(1, (y + 760) / 900) or (u == .62 and y > 850): continue
                L = R.choice((3, 3, 6)); w = half(y); p = [(a * w, b) for a, b in ((u, y), (u, y + L), (u + .006, y + L), (u + .006, y))]
                strip(m, [(sg * x, yy, deck(x, yy)) for x, yy in (p if sg < 0 else p[::-1])], "window", 10.5)
        for _ in range(110):
            y = R.uniform(-900, 1540)
            if R.random() > min(1, (y + 1000) / 1000): continue
            x = half(y) * R.choice((.63, .88, .9, .915)); m.box((sg * x, y, deck(x, y) + 2), (R.uniform(5, 11), R.uniform(8, 34), R.uniform(6, 11)), R.choice(("gunmetal", "charcoal")), ch=1)


def city_w(y):
    """How wide the city on the spine is at y, 0..1 (times 150 m)."""
    return interp([(-1600, .55), (-1300, 1.0), (-700, .95), (0, .62), (520, .34), (700, .18), (701, 0)], y) if -1610 < y < 700 else 0


def windows(m, c, s, yaw=0, dens=.5, step=5.0):
    """Rows of lit windows on the four walls of a tower."""
    for k in range(4):
        L = s[0] if k % 2 == 0 else s[1]; D = (s[1] if k % 2 == 0 else s[0]) / 2 + .25
        ang = k * math.pi / 2; ca, sa = math.cos(ang), math.sin(ang)
        rows = int((s[2] - 5) / step)
        for r in range(rows):
            if R.random() > dens: continue
            z = c[2] + 4 + r * step; a = -L / 2 + 2
            while a < L / 2 - 3:
                w = R.choice([1.5, 2.5, 4, 7])
                if a + w > L / 2 - 2: break
                if R.random() < .55:
                    p = [(a, -D, z), (a + w, -D, z), (a + w, -D, z + 1.5), (a, -D, z + 1.5)]
                    m.quad([(c[0] + x * ca - y * sa, c[1] + x * sa + y * ca, zz) for x, y, zz in p], "amber" if R.random() < .06 else "window")
                a += w + R.choice([1.2, 2, 5])


def tower(m, x, y, z, sx, sy, h):
    mat = R.choice(["gunmetal", "gunmetal", "plate"])
    m.box((x, y, z - 14), (sx, sy, h * .6 + 14), mat, ch=2)
    windows(m, (x, y, z), (sx, sy, h * .6))
    if h > 24:
        kx, ky = R.uniform(.55, .85), R.uniform(.55, .85); z2 = z + h * .6
        ox, oy = R.uniform(-.1, .1) * sx, R.uniform(-.1, .1) * sy
        m.box((x + ox, y + oy, z2), (sx * kx, sy * ky, h * .4), R.choice(["gunmetal", "plate", "charcoal"]), ch=1.5)
        windows(m, (x + ox, y + oy, z2), (sx * kx, sy * ky, h * .4))
        if R.random() < .35: m.box((x + ox, y + oy, z + h), (sx * .2, sy * .2, R.uniform(8, 34)), "steel", taper=(.3, .3))
        if R.random() < .16: m.box((x + ox, y + oy, z + h - 7), (sx * kx + .6, sy * ky + .6, 2.6), "yellow")
    elif R.random() < .6:
        m.box((x, y, z + h * .6), (sx * .4, sy * .4, 4), "charcoal", ch=.8)


def city(m):
    """Lit decks and quarters either side of a central avenue, built upright and hung under the hull by hang()."""
    y = -1590
    while y < -40:
        w = 150 * city_w(y); step = R.choice([22, 28, 36])
        x = 13 if y < WELLS[0] - 40 or y > WELLS[1] else 92    # the hellpod wells stay clear
        while x < w - 8:
            sx = min(R.choice([16, 22, 30, 38]), w - x)
            u = x / 150
            peak = interp([(-1600, 40), (-1250, 95), (-600, 80), (0, 50), (690, 16)], y)
            for sg in (-1, 1):
                if R.random() < .95:
                    h = peak * (1 - .7 * u) * R.uniform(.45, 1.15) + 8
                    if -1100 < y < -860 and x < 125: h *= .3   # nothing blocks the bridge's view
                    if y < -1075: h = min(h, 62)          # and nothing touches the command deck
                    tower(m, sg * (x + sx / 2), y + step / 2, -belly(x + sx / 2, y) - 2, sx - 4, step - 4, h)
            x += sx
        y += step
    # the avenue between the towers: light strips and cross bridges
    for y in range(-1010, -600, 14):
        z = -belly(0, y) + 1.5
        for sg in (-1, 1): m.box((sg * 9.5, y, z), (1, 9, .8), "window")
        if R.random() < .13: m.box((0, y, z + R.uniform(18, 34)), (30, 6, 5), "plate", ch=1)
    # terrace wall that frames the city
    for y in range(-1600, -40, 20):
        for sg in (-1, 1):
            x = 150 * city_w(y) + 3
            m.box((sg * x, y + 10, -belly(x, y) - 8), (9, 19, 19), "plate", ch=2, yaw=sg * -.07)
            m.quad([(sg * (x + 5.2), y + 3, -belly(x, y) + 4), (sg * (x + 5.2), y + 16, -belly(x, y) + 4), (sg * (x + 5.2), y + 16, -belly(x, y) + 5.6), (sg * (x + 5.2), y + 3, -belly(x, y) + 5.6)], "window")


DECKS = [(-1078, 108), (-1118, 158), (-1300, 168), (-1352, 206), (-1560, 206), (-1622, 150)]   # y, half width of the command deck


def outline(k, z, dy=0.0):
    """The command deck's outline, drawn in by k meters."""
    s = [(w - k, y + (-k if y > -1200 else k if y < -1500 else 0) + dy, z) for y, w in DECKS]
    return s + [(-x, y, zz) for x, y, zz in s[::-1]]


def keep(m):
    """The command deck: a wide, flat slab on a long stepped neck, reaching from the bridge windows back over the engines. Hung upside down."""
    y, z = -1345, -belly(0, -1345) - 14
    for sx, sy, h, mat in ((250, 520, 52, "gunmetal"), (206, 456, 50, "plate"), (164, 400, 54, "gunmetal")):
        m.box((0, y, z), (sx, sy, h), mat, ch=6, taper=(.94, .97)); windows(m, (0, y, z + 6), (sx * .985, sy * .985, h - 14), dens=.8, step=6)
        for sg in (-1, 1):
            for k in range(8): m.box((sg * sx * .49, y - sy * .42 + k * sy * .12, z), (10, 14, h * .92), "charcoal", ch=2, taper=(.6, .9), shift=(-sg * 2, 0))
        z += h
    # the slab: underlip, a glazed gallery all the way round, and an armored rim
    m.loft([outline(44, z - 6), outline(6, z + 16)], "gunmetal"); m.loft([outline(6, z + 16), outline(0, z + 20), outline(0, z + 26), outline(5, z + 30)], "plate")
    m.loft([outline(9, z + 29), outline(9, z + 45)], "charcoal"); m.loft([outline(4, z + 44), outline(0, z + 48), outline(0, z + 62), outline(24, z + 76)], "gunmetal")
    ring = outline(8.4, 0)
    for a, b in zip(ring, ring[1:] + ring[:1]):      # gallery windows
        a, b = np.array(a), np.array(b); L = np.linalg.norm(b - a); n = int(L / 8.5); front = a[1] > -1125 and b[1] > -1125
        for i in range(n):
            if not front and R.random() < .3: continue
            p, q = a + (b - a) * (i + .12) / n, a + (b - a) * (i + .88) / n; m.quad([(p[0], p[1], z + 32), (q[0], q[1], z + 32), (q[0], q[1], z + 43), (p[0], p[1], z + 43)], "window")
        for zz in (z + 46.5,): m.quad([(*(a[:2] * 1.0), zz - 1.5), (*b[:2], zz - 1.5), (*b[:2], zz + 1), (*a[:2], zz + 1)], "yellow")
    for k in range(26):    # the bridge's slanted glass, looking ahead and down at the planet
        x0 = -103 + k * 8; m.quad([(x0, -1079.4, z + 63), (x0 + 6.8, -1079.4, z + 63), (x0 + 6.8 * .96, -1101, z + 76.4), (x0 * .97, -1101, z + 76.4)], "bridgeglass")
    m.box((0, -1077, z + 22), (214, 4, 4), "yellow"); z += 76
    # plates, terraces and a glazed spine on the slab's outer face
    for py in range(-1590, -1110, 40):
        w = interp([(b, a) for b, a in DECKS[::-1]], py + 20) - 30; px = 34
        while px < w - 8:
            lx = min(R.choice([26, 38, 54]), w - px)
            for sg in (-1, 1): m.box((sg * (px + lx / 2), py + 20, z - 3), (lx - 2, 38, R.choice([5, 6, 8])), "plate" if R.random() < .2 else "gunmetal", ch=1.2, jitter=.17)
            px += lx
    m.box((0, -1350, z - 2), (60, 470, 16), "gunmetal", ch=5); m.box((0, -1350, z + 13.4), (26, 440, 1), "bridgeglass")
    for k in range(15): m.box((0, -1560 + k * 30, z + 12), (30, 3, 4), "charcoal")
    for sg in (-1, 1): m.box((sg * 16, -1350, z + 13), (2.4, 444, 3), "yellow")
    for cy, sx, sy, h in ((-1220, 86, 120, 24), (-1450, 104, 170, 26)):
        for sg in (-1, 1): m.box((sg * 92, cy, z), (sx * .8, sy, h), "gunmetal", ch=5, taper=(.86, .9)); windows(m, (sg * 92, cy, z), (sx * .79, sy * .98, h), dens=.9); m.box((sg * 92, cy - 12, z + h), (sx * .4, sy * .5, 11), "plate", ch=3)
    m.box((0, -1505, z + 12), (54, 70, 30), "plate", ch=5); windows(m, (0, -1505, z + 12), (54, 70, 30), dens=.9); m.cyl((0, -1505, z + 40), (0, -1505, z + 150), 3, .8, "steel", 8)
    for sg in (-1, 1): m.cyl((sg * 92, -1470, z + 34), (sg * 92, -1470, z + 88), 2, .7, "steel", 8); m.box((sg * 150, -1350, z + 5), (6, 6, 5), "red")
    for sg in (-1, 1):   # fins, out at the slab's edges
        x = sg * 216; y = -1480
        m.extrude([(y - 130, z - 330), (y + 90, z - 330), (y + 34, z + 20), (y - 52, z + 116), (y - 96, z + 116)], x - 9, x + 9, "gunmetal")
        m.extrude([(y - 97, z + 84), (y - 35, z + 84), (y - 50, z + 107), (y - 97, z + 107)], x - 10, x + 10, "yellow")
        for k in range(9): m.box((x, y - 78 + k * 3, z - 170 + k * 25), (20, 64 - k * 5, 5), "charcoal")
        m.box((x, y - 76, z + 114), (5, 5, 6), "amber")


def flanks(m):
    """Yellow bow bands and a broken stripe down each shoulder, hugging the plates."""
    def band(ya, yb, ua, ub, mat, up=deck, lift=9):
        for sg in (-1, 1):
            n = max(2, int((yb - ya) / 25)); k = max(2, int((ub - ua) * 12))
            for i in range(n):
                for j in range(k):
                    c = [(ya + (yb - ya) * (i + a) / n, ua + (ub - ua) * (j + b) / k) for a, b in ((0, 0), (0, 1), (1, 1), (1, 0))]
                    p = []
                    for y, u in c:
                        x = half(y) * u
                        p.append((sg * x, y, up(x, y) + (lift if up is deck else -lift)))
                    m.quad(p, mat, tint=.95)
    line = lambda y: .60 + (CREASE - .60) * min(1, max(0, (y + 900) / 800))   # the broken stripe drifts onto the beams' yellow edge line
    for y in list(range(-1350, -200, 150)) + [-150]:
        end = y + 105 if y < -150 else Y1 + 2
        for i in range(int((end - y) / 15)):
            a = y + i * (end - y) / int((end - y) / 15); band(a, a + (end - y) / int((end - y) / 15), line(a), line(a) + .035 - .015 * melt(a), "yellow")


def stern(m):
    y = Y0
    spots = [(0, 20, 88), (-215, 0, 74), (215, 0, 74)]
    for x, z, r in spots:
        m.tube((x, y + 30, z), (x, y - 70, z), r, r * .82, "gunmetal", 32); m.tube((x, y - 58, z), (x, y - 82, z), r * 1.07, r * .84, "plate", 32)
        m.cyl((x, y - 22, z), (x, y - 24, z), r * .82, r * .82, "engine", 32); m.tube((x, y - 40, z), (x, y - 44, z), r * .85, r * .5, "charcoal", 32)
        m.tube((x, y - 73, z), (x, y - 77, z), r * 1.09, r, "yellow", 32)
        for k in range(12):
            a = k * math.pi / 6; m.cyl((x + r * 1.02 * math.cos(a), y + 5, z + r * 1.02 * math.sin(a)), (x + r * 1.05 * math.cos(a), y - 74, z + r * 1.05 * math.sin(a)), 4, 4, "charcoal", 6)
    for x, z in ((-108, -82), (108, -82), (-345, -2), (345, -2), (-108, 98), (108, 98)):
        m.tube((x, y + 20, z), (x, y - 44, z), 27, 21, "plate", 20); m.cyl((x, y - 14, z), (x, y - 16, z), 21, 21, "engine", 20)
    for sg in (-1, 1):   # stern shoulders
        m.box((sg * 470, y + 60, -34), (90, 170, 74), "gunmetal", ch=8); m.box((sg * 470, y + 60, 38), (60, 130, 16), "plate", ch=4)


def topside(m):
    """The back of the ship: a low machinery ridge, signal masts and beacons between the siege guns."""
    for y in range(-1590, -20, 60):
        z = deck(30, y) - 6
        m.box((0, y + 30, z), (118, 56, 16), "gunmetal", ch=4)
        for sg in (-1, 1): m.box((sg * 60, y + 30, z), (5, 50, 20), "charcoal", tint=1.5); m.box((sg * 63, y + 30, z + 9), (1.4, 30, 1.8), "window")
        clutter(m, -44, 44, y + 6, y + 54, z + 16, 7, 26, 20)
    for y, h in ((-1450, 190), (-1240, 250), (-1000, 150), (-620, 130)): z = deck(0, y); m.box((0, y, z), (60, 84, 44), "plate", ch=8); m.box((0, y + 42.5, z + 26), (44, 1.5, 6), "window"); m.cyl((0, y, z + 40), (0, y, z + 40 + h), 4, 1.4, "steel", 8); m.box((0, y, z + 38 + h), (7, 7, 7), "lamp")
    for y in (-1520, -1120, -800, -360):
        for sg in (-1, 1): m.box((sg * 82, y, deck(82, y) + 4), (18, 8, 7), "red", tint=1); m.box((sg * 82, y, deck(82, y) + 11), (12, 5, 3), "amber")


def underside(m):
    """The eight hellpod wells in their clear lane, and four hangar bays."""
    ym = (WELLS[0] + WELLS[1]) / 2; z = belly(50, ym)
    m.box((0, ym, z - 26), (176, WELLS[1] - WELLS[0], 40), "gunmetal", ch=0)
    for sg in (-1, 1):
        m.box((sg * 87, ym, z - 30), (7, WELLS[1] - WELLS[0], 10), "yellow"); m.box((sg * 5, ym, z - 28.5), (3, 370, 3), "lamp")
        for i in range(4):
            y = ym + (i - 1.5) * 94; x = 46
            m.tube((sg * x, y, z - 22), (sg * x, y, z - 40), 38, 28, "plate", 28); m.tube((sg * x, y, z - 38), (sg * x, y, z - 42), 35, 31, "yellow", 28); m.cyl((sg * x, y, z - 30), (sg * x, y, z - 27), 28, 28, "amber", 28)
            m.cyl((sg * x, y, z - 30), (sg * x, y, z - 44), 11, 12, "steel", 12); m.cyl((sg * x, y, z - 44), (sg * x, y, z - 60), 12, 3, "charcoal", 12)   # the pod, nose down
        for y in (-1180, -760):
            x = 270; zz = belly(x, y)
            m.box((sg * x, y, zz - 34), (170, 270, 44), "gunmetal", ch=0, taper=(1.15, 1.08)); m.box((sg * x, y, zz - 35.5), (136, 228, 2), "forcefield")
            for dy in (-122, 122): m.box((sg * x, y + dy, zz - 38), (150, 9, 5), "yellow")
            for dx in (-74, 74): m.box((sg * x + dx, y, zz - 38), (7, 236, 5), "yellow")


def guns(m):
    big, t, n = turret(barrels=2), turret(), 0
    spots = [(sg * half(y) * .47, y, deck(half(y) * .47, y), 4.4, math.pi / 2 - sg * .5) for sg in (-1, 1) for y in (-880, -470)] + [(0, 260, 138, 4.3, math.pi / 2), (0, 500, 138, 4.3, math.pi / 2)]
    for x, y, z, k, yaw in spots:   # siege turrets on top: the guns behind the heavier orbitals
        m.cyl((x, y, z - 40), (x, y, z + 12), 19.5 * k, 18 * k, "gunmetal", 24); m.tube((x, y, z + 11), (x, y, z + 14), 18.2 * k, 15.8 * k, "yellow", 24); m.add(big, (x, y, z + 16), yaw=yaw, scale=k); n += 1
    low = flip(turret(barrels=2, pitch=38)); k = 3.7   # the prongs' six orbital cannons, underneath and aimed down at the planet
    for sg in (-1, 1):
        for y in (1060, 1290, 1520):
            x = 338; m.box((sg * x, y, -142), (150, 176, 40), "gunmetal", ch=12); m.box((sg * (x + 76), y, -126), (5, 120, 10), "yellow")
            m.cyl((sg * x, y, -140), (sg * x, y, -158), 18.5 * k, 17 * k, "gunmetal", 24); m.tube((sg * x, y, -157), (sg * x, y, -160), 17.6 * k, 15.4 * k, "yellow", 24); m.add(low, (sg * x, y, -161), yaw=math.pi / 2 - sg * .1, scale=k); n += 1
    for sg in (-1, 1):
        for y in (-1380, -1080, -680):   # three medium turrets on each shoulder
            x = half(y) - 78; z = deck(x, y) + 3
            m.box((sg * x, y, z - 44), (76, 74, 52), "gunmetal", ch=5); m.add(t, (sg * x, y, z + 10), yaw=math.pi / 2 - sg * .9, scale=1.8); n += 1
        for i in range(5):               # the 380 mm guns under the armor beams
            y = 330 + i * 150; x = 396
            m.box((sg * x, y, -118), (30, 66, 52), "plate", ch=6); m.tube((sg * (x + 14), y, -92), (sg * (x + 20), y, -92), 17, 9, "yellow", 18); m.cyl((sg * x, y, -92), (sg * (x + 74), y, -92), 8.5, 6.5, "steel", 12); m.cyl((sg * (x + 64), y, -92), (sg * (x + 82), y, -92), 10, 10, "charcoal", 12); n += 1
        for y in range(-1560, 1640, 12):   # lit ports in the side trench
            x = half(y) - trench(y) + 2; (hi, lo) = rim(y); e = (hi - lo) / 2; mid = (hi + lo) / 2
            if y > 290 and (y < 960 and (y - 330) % 150 in range(-0, 40) or (y + 40 - 330) % 150 < 40 and y < 960): continue
            if R.random() < .62: m.box((sg * x, y, mid + R.choice([-.6, -.15, .35]) * e), (3, R.choice([2.4, 5, 8]), 2), "window")
            if R.random() < .2: m.box((sg * (x - 3 * melt(y)), y, mid - e * .8), (10, 10, e * 1.6), "gunmetal", ch=2)
    under = flip(turret(barrels=3))
    for x, y in ((-62, 440), (62, 440), (-62, 580), (62, 580)): m.add(under, (x, y, -122), yaw=math.pi / 2, scale=1.7); n += 1
    print("guns", n)


def objects():
    m = hull(); plates(m); ports(m); flanks(m); beams(m, True); spine(m, True)
    below = Mesh(21); city(below); keep(below); below = flip(below)
    g = Mesh(9); guns(g); bow_mount(g); s = Mesh(10); topside(s); stern(s); underside(s)
    return [m.object("flagship_hull"), below.object("flagship_citadel"), g.object("flagship_guns"), s.object("flagship_systems")] + lettering()


def gun_object(angle=0):
    """The bow gun as its own object, turning about PIVOT; angle in degrees, up is positive."""
    from mathutils import Matrix
    o = bow_gun().object("bow_gun"); o.data.transform(Matrix.Translation([-c for c in PIVOT])); o.location = PIVOT; o.rotation_euler = (math.radians(angle), 0, 0)
    return o


def space(planet=True):
    s = bpy.context.scene; w = bpy.data.worlds.new("W"); s.world = w; w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc = nt.nodes.new("ShaderNodeTexCoord"); no = nt.nodes.new("ShaderNodeTexVoronoi"); no.inputs["Scale"].default_value = 160
    ra = nt.nodes.new("ShaderNodeValToRGB"); ra.color_ramp.elements[0].color = (1, 1, 1, 1); ra.color_ramp.elements[1].color = (0, 0, 0, 1); ra.color_ramp.elements[1].position = .075
    ne = nt.nodes.new("ShaderNodeTexNoise"); ne.inputs["Scale"].default_value = 2.2; ne.inputs["Detail"].default_value = 8
    r2 = nt.nodes.new("ShaderNodeValToRGB"); r2.color_ramp.elements[0].position = .42; r2.color_ramp.elements[0].color = (.0015, .002, .004, 1); r2.color_ramp.elements[1].position = .8; r2.color_ramp.elements[1].color = (.03, .045, .08, 1)
    ad = nt.nodes.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = .8
    L = nt.links.new
    L(tc.outputs["Generated"], no.inputs["Vector"]); L(no.outputs["Distance"], ra.inputs[0]); L(tc.outputs["Generated"], ne.inputs["Vector"]); L(ne.outputs[0], r2.inputs[0])
    L(r2.outputs[0], ad.inputs[6]); L(ra.outputs[0], ad.inputs[7]); L(ad.outputs[2], bg.inputs[0])
    if planet:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=42000, location=(-9000, 16000, -46500)); p = bpy.context.object
        for f in p.data.polygons: f.use_smooth = True
        m = bpy.data.materials.new("planet"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = .8
        tc = nt.nodes.new("ShaderNodeTexCoord"); a = nt.nodes.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = 5; a.inputs["Detail"].default_value = 14; a.inputs["Distortion"].default_value = .6
        cr = nt.nodes.new("ShaderNodeValToRGB"); e = cr.color_ramp.elements; e[0].position = .38; e[0].color = (.012, .035, .06, 1); e[1].position = .68; e[1].color = (.5, .52, .54, 1)
        k = e.new(.5); k.color = (.055, .075, .06, 1); k = e.new(.56); k.color = (.16, .13, .09, 1)
        nt.links.new(tc.outputs["Generated"], a.inputs["Vector"]); nt.links.new(a.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
        lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .22; mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .5
        nt.links.new(lw.outputs["Facing"], mu.inputs[0]); nt.links.new(mu.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = (.12, .3, .7, 1)
        p.data.materials.append(m)
    light("SUN", (0, 0, 0), 9, (1, .95, .88), .01, target=(-.75, -.45, -.6))
    light("SUN", (0, 0, 0), 2.2, (.55, .7, 1), .3, target=(.6, -.5, .35))
    light("SUN", (0, 0, 0), 1.6, (.6, .75, 1), .5, target=(.1, .8, -.6))
    light("SUN", (0, 0, 0), 1.3, (.5, .68, 1), .6, target=(-.3, -.2, .9))


def lettering():
    """The ship's name and speed lines in yellow on both beams, like the game's ships."""
    from mathutils import Matrix, Vector
    out, s = [], Mesh(4)
    a, b = BEAM[1], BEAM[2]
    for sg in (-1, 1):
        pt = lambda y, u: Vector((sg * (a[0] + (b[0] - a[0]) * u), y, a[1] + (b[1] - a[1]) * u))
        along = Vector((0, sg, 0)); up = (pt(0, 0) - pt(0, 1)).normalized(); n = along.cross(up)
        t = text("lettering", "SES SUPER EARTH", 104, (0, 0, 0), (0, 0, 0), "yellow")
        t.matrix_world = Matrix.Translation(pt(690, .45) + n * 13) @ Matrix((along, up, n)).transposed().to_4x4(); out.append(t)
        for i, end in enumerate((1580, 1490, 1410)): strip(s, slope(sg, a, b, 1190, end + 20, .33 + i * .09, .385 + i * .09), "yellow", 13)
    return out + [s.object("speed_lines")]


if __name__ == "__main__":
    reset(); obs = objects(); gun = gun_object()
    print("polys", sum(len(o.data.polygons) for o in obs))
    out = sys.argv[1]; which = sys.argv[2].split(","); q = float(sys.argv[3]); smp = int(sys.argv[4])
    if "glb" in which:
        export(out + "/flagship-outside.glb", obs); r = gun.location.copy(); gun.location = (0, 0, 0); bpy.context.view_layer.update(); export(out + "/flagship-bow-gun.glb", [gun]); gun.location = r
    space()
    for o in bpy.data.objects:   # the planet must not shade the light that comes off it
        if o.type == "MESH" and max(o.dimensions) > 5000: o.visible_shadow = False
    light("SUN", (0, 0, 0), 2.2, (.62, .78, 1), .9, target=(-.25, -.2, 1))   # planet light from below
    first = destroyer().object("super_destroyer_for_scale"); first.location = (1000, 1300, -40)
    for loc in ((1080, 760, 80), (-900, 1500, 60), (900, -500, -190), (-1050, 500, -90)):
        c = bpy.data.objects.new("sd", first.data); bpy.context.scene.collection.objects.link(c); c.location = loc
    sz = (int(1600 * q), int(1000 * q))
    shots = {"hero": ((1950, 3300, 1150), (60, 330, -40), 36, 0), "raised": ((1300, 2900, 520), (40, 1150, 130), 30, 30), "lowered": ((1500, 2650, 120), (30, 1130, -60), 30, -18), "top": ((0, 60, 5600), (0, 61, 0), 27, 0),
             "side": ((4600, 260, 420), (0, 60, 0), 38, 0), "stern": ((-1500, -3300, 700), (-20, -1000, 0), 34, 0), "guns": ((1050, 120, 620), (60, -760, 90), 24, 0), "front": ((1500, 2350, 260), (180, 1080, 0), 34, 0), "frontlow": ((1250, 2250, -620), (160, 1100, -60), 34, 0), "join": ((1500, 900, 520), (250, 20, 0), 34, 0), "under": ((1500, 1150, -900), (20, -560, -170), 28, 0), "citadel": ((760, -420, -640), (20, -1310, -360), 30, 0), "slab": ((-820, -1980, -620), (0, -1330, -340), 32, 0), "wells": ((330, 160, -560), (0, -420, -200), 26, 0)}
    for k, (c, t, l, ang) in shots.items():
        gun.rotation_euler[0] = math.radians(ang)
        if k in which: render(f"{out}/{k}.png", c, t, l, sz, smp)
