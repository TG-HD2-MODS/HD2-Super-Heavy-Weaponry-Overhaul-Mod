"""Parts in the style of the game's Super Destroyer: armor beams, spine, turrets, bow gun, and the whole small ship for scale."""
import math, random, sys
from kit import *

R = random.Random(7)
JOIN = 260   # on the flagship the armor beams start here; behind it the hull has the same outline
PIVOT = (0, 900, 10)   # the bow gun turns up and down about this point
BEAM = [(152, 118), (212, 128), (395, -70), (395, -116), (330, -116), (296, -72), (180, 40)]        # x, z of the starboard armor beam
BULGE = [(90, 150), (232, 166), (470, -20), (470, -138), (380, -196), (90, -196)]
STERN = [(-215, 188), (215, 188), (335, 66), (335, -92), (215, -184), (-215, -184), (-335, -92), (-335, 66)]
SPINE = [(-122, 60), (-96, 136), (96, 136), (122, 60), (122, -66), (84, -118), (-84, -118), (-122, -66)]


def face(m, p, rows, size, mat=None, gap=3, thick=6, tint=(.83, 1.17), skip=0.0, r=R):
    """Armor plates over a four-cornered face: p goes around it, starting along its length."""
    p = np.array(p, float); n = np.cross(p[1] - p[0], p[3] - p[0]); n /= np.linalg.norm(n)
    at = lambda u, v: (p[0] * (1 - u) + p[1] * u) * (1 - v) + (p[3] * (1 - u) + p[2] * u) * v
    L, H = np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[3] - p[0])
    for i in range(rows):
        v0, v1 = i / rows + gap / H / 2, (i + 1) / rows - gap / H / 2; u = 0
        while u < 1:
            w = size * r.uniform(.6, 1.7) / L; e = 1 if u + w > 1 - .4 * size / L else u + w
            if r.random() >= skip:
                q = [at(u + gap / L / 2, v0), at(e - gap / L / 2, v0), at(e - gap / L / 2, v1), at(u + gap / L / 2, v1)]; t = thick * r.uniform(.6, 1.25)
                m.poly([a - n * 2 for a in q] + [a + n * t for a in q], [(4, 5, 6, 7)] + [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)], mat or ("plate" if r.random() < .2 else "gunmetal"), tint=r.uniform(*tint))
            u = e


def strip(m, p, mat, thick=9):
    p = np.array(p, float); n = np.cross(p[1] - p[0], p[3] - p[0]); n /= np.linalg.norm(n)
    m.poly([a - n * 2 for a in p] + [a + n * thick for a in p], [(4, 5, 6, 7)] + [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)], mat, tint=1)


def slope(sg, a, b, y0, y1, u0=0.0, u1=1.0, lean=0.0):
    """Corners of a patch on the flat between two outline points a (upper) and b (lower); its outside faces away from the hull."""
    pt = lambda y, u: (sg * (a[0] + (b[0] - a[0]) * u), y + lean * u, a[1] + (b[1] - a[1]) * u)
    q = [pt(y0, u1), pt(y1, u1), pt(y1, u0), pt(y0, u0)]
    return q if sg > 0 else [q[1], q[0], q[3], q[2]]


def clutter(m, x0, x1, y0, y1, z, n, h, s=26):
    """Machinery on a deck or in a channel."""
    for _ in range(n):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1); a, b, c = R.uniform(.4, 1.3) * s, R.uniform(.5, 2.6) * s, R.uniform(.25, 1) * h
        m.box((x, y, z), (a, b, c), R.choice(["gunmetal", "gunmetal", "charcoal", "plate"]), ch=min(a, c) * .16)
        if R.random() < .22: m.box((x, y + b / 2, z + c * .5), (a * .5, 1.5, 2.4), "window")


def beams(m, full):
    a0 = JOIN if full else -280
    for sg in (-1, 1):
        sec = lambda y, cutback=0: [(sg * x, y - cutback * (z + 116) / 244, z) for x, z in BEAM]
        m.loft([sec(a0), sec(1690), sec(1800, 190)], "charcoal" if full else "gunmetal", tint=1 if full else .9)
        if full:
            face(m, slope(-sg, (-BEAM[5][0], BEAM[5][1]), (-BEAM[6][0], BEAM[6][1]), 620, 1650), 2, 130, "gunmetal", tint=(.6, .85))
        # yellow line along the upper edge, and the tip's dark armored rim
        strip(m, slope(sg, BEAM[1], BEAM[2], a0 if full else -150, 1560, .0, .028), "yellow", 10)
        rim = lambda y, k, cb: [(sg * (x + (k * 9 if x > 250 else -k * 7)), y - cb * (z + 116) / 244, z + (k * 9 if z > 0 else -k * 9)) for x, z in BEAM]
        m.loft([rim(1668, 1, 20), rim(1700, 1.4, 90), rim(1790, 1.4, 190), rim(1812, .2, 200)], "charcoal", tint=1.5)
        # truss rail, tip mast, forward antenna
        x = 176
        for z, w in ((150, 6), (168, 8)): m.box((sg * x, 780 + (135 if full else 0), z), (w, 1720 - (270 if full else 0), w), "gunmetal")
        for i in range(4 if full else 0, 25):
            y = -70 + i * 70; m.box((sg * x, y, 118), (9, 14, 54), "charcoal", tint=1.4)
            if full and i < 24: m.cyl((sg * x, y + 5, 128), (sg * x, y + 65, 166), 2.6, mat="gunmetal", n=5)
        m.box((sg * 182, 1540, 110), (40, 62, 60), "gunmetal", ch=6); m.box((sg * 182, 1540, 160), (26, 46, 150), "gunmetal", ch=5, taper=(.85, .8)); m.box((sg * 182, 1564, 280), (18, 4, 12), "lamp")
        m.cyl((sg * 372, 1790, -98), (sg * 372, 1960, -98), 6, 3.5, "steel", 8); m.box((sg * 372, 1962, -102), (9, 9, 9), "lamp")
        for y in () if full else range(-120, 1640, 88):
            if y % 3: m.box((sg * 396, y, -98), (5, 26, 5), "window")
            if full and y % 5 == 0: m.box((sg * 398, y + 40, -100), (12, 44, 26), "charcoal", ch=3, tint=1.4)


def spine(m, full):
    end = 700 if full else 1560
    m.loft([[(x, y, z) for x, z in SPINE] for y in (-970, end - 46)] + [[(x * .9, end, z * .88) for x, z in SPINE]], "gunmetal", tint=.85)
    if full:
        face(m, [(-94, 46, 136), (-94, end - 60, 136), (94, end - 60, 136), (94, 46, 136)][::-1], 3, 120)
        for sg in (-1, 1): clutter(m, sg * 118 - 10, sg * 146 + 6, 60, 640, 20, 70, 74, 17); clutter(m, sg * 90 - 24, sg * 90 + 24, 430, 640, -138, 20, 20, 24)
    for y in ((120, 370, 500) if full else (100, 480, 860, 1240)):
        for sg in (-1, 1): m.box((sg * 142, y, 58), (92, 46, 40), "gunmetal", ch=8); m.box((sg * 142, y, 98), (70, 12, 5), "yellow")


def bulge(m, full):
    for sg in (-1, 1):
        sec = lambda y, k=1.0: [(sg * (90 + (x - 90) * k), y, z * (.35 + .65 * k)) for x, z in BULGE]
        m.loft([sec(-1000, .86), sec(-960), sec(-250), sec(-120, .72)], "gunmetal", tint=.9)
        if full:
            face(m, slope(sg, BULGE[1], BULGE[2], -950, -255, .02, .98), 3, 170); face(m, slope(sg, BULGE[0], BULGE[1], -950, -255, .04, .96), 1, 130, "gunmetal", tint=(.9, 1.4))
            face(m, slope(sg, BULGE[3], BULGE[4], -950, -255, .04, .96), 1, 150, "gunmetal", tint=(.8, 1.2))
            for u, step in ((.36, 11), (.69, 9)):
                for y in range(-700, -262, step):
                    if R.random() < .4: strip(m, slope(sg, BULGE[1], BULGE[2], y, y + R.choice((3, 3, 6)), u, u + .012), "window", 8)
        # the game's slanted double band, wide then narrow
        for y0, w in ((-905, 92), (-790, 26)):
            strip(m, slope(sg, BULGE[1], BULGE[2], y0 + 58, y0 + 58 + w, .02, .98, -58), "yellow", 11); strip(m, slope(sg, BULGE[2], BULGE[3], y0, y0 + w, .02, .98), "yellow", 9)
        for i in range(3):      # side bays framed in yellow
            y = -630 + i * 142; x = sg * 470
            m.box((x, y, -132), (30, 128, 104), "charcoal", ch=6, tint=1.3)
            for dz in (-126, -40): m.box((x + sg * 15, y, dz), (5, 112, 7), "yellow")
            for dy in (-53, 53): m.box((x + sg * 15, y + dy, -126), (5, 7, 92), "yellow")
            m.box((x + sg * 14, y, -112), (6, 88, 58), "gunmetal", tint=.8); m.box((x + sg * 17, y, -92), (4, 26, 8), "amber")
            for k in (-30, 0, 30): m.box((x + sg * 17, y + k, -68), (3, 20, 3), "window")
        # forward face: grille between two round lights
        for k in range(6): m.box((sg * 398, -196 + k * 1.0, -96 + k * 15), (76, 60, 6), "charcoal", yaw=-sg * .55, tint=1.5)
        for z in (-116, 8): m.cyl((sg * 392, -190, z), (sg * 404, -156, z), 15, 15, "charcoal", 16); m.cyl((sg * 403, -158, z), (sg * 405, -152, z), 11, 11, "lamp", 16)
        for y in range(-940, -260, 34):
            if (y // 34) % 4: m.box((sg * 471, y, -14), (5, 20, 4), "window")


def fins(m, full):
    """Chevron armor plates on pylons, leading edges swept forward and striped yellow."""
    for sg in (-1, 1):
        m.loft([[(sg * 300, y, z) for y, z in ((-1560, -52), (-1120, -62), (-1070, 0), (-1120, 62), (-1560, 52))], [(sg * 640, y, z) for y, z in ((-1540, -40), (-1190, -44), (-1160, 0), (-1190, 44), (-1540, 40))]], "charcoal", tint=1.5)
        for y in (-1480, -1240): m.cyl((sg * 330, y, 96), (sg * 640, y + 20, 52), 13, mat="steel", n=10); m.cyl((sg * 330, y, -96), (sg * 640, y + 20, -52), 13, mat="steel", n=10)
        m.box((sg * 664, -1370, -84), (104, 600, 168), "gunmetal", ch=22)
        for k in range(7): m.box((sg * 717, -1370, -62 + k * 18), (5, 520, 6), "charcoal", tint=1.5)
        for dz in (-46, 46): m.cyl((sg * 664, -1072, dz), (sg * 664, -1062, dz), 20, 20, "charcoal", 16); m.cyl((sg * 664, -1062, dz), (sg * 664, -1058, dz), 13, 13, "lamp", 16)
        for up in (1, -1):
            lo = [(-1700, 716, 74), (-1052, 716, 74)]; hi = [(-1560, 596, 352), (-905, 596, 352)]   # y, x, z
            if up < 0: hi = [(-1570, 610, 318), (-925, 610, 318)]
            q = np.array([(sg * x, y, up * z) for y, x, z in (lo[0], lo[1], hi[1], hi[0])], float)
            n = np.array([sg * .9, 0, up * .42]); n /= np.linalg.norm(n); inn = q - n * 30
            m.poly(list(q) + list(inn), [(0, 1, 2, 3), (7, 6, 5, 4)] + [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)], "gunmetal", tint=.95)
            at = lambda u, v: (q[0] * (1 - u) + q[1] * u) * (1 - v) + (q[3] * (1 - u) + q[2] * u) * v
            pat = lambda u0, u1, v0, v1, s=0.0: (lambda c: c if sg * up > 0 else [c[1], c[0], c[3], c[2]])([at(u0, v0), at(u1, v0), at(u1 + s, v1), at(u0 + s, v1)])
            if full: face(m, pat(.01, .93, .02, .98), 3, 190)
            strip(m, pat(.945, 1, 0, 1), "yellow", 10)
            if full:
                for k in range(60):
                    if R.random() < .4: strip(m, pat(.03 + k * .015, .034 + k * .015, .06, .07), "window", 8)
            for u0, u1, v0, v1 in ((.36, .55, .16, .5), (.58, .77, .16, .74)): strip(m, pat(u0, u1, v0, v1, .05), "charcoal", 12)
        for dz in (-42, 42): engine(m, sg * 664, -1670, dz, 38)


def engine(m, x, y, z, r):
    m.tube((x, y + 30, z), (x, y - r * .8, z), r, r * .84, "gunmetal", 28); m.tube((x, y - r * .62, z), (x, y - r * .95, z), r * 1.08, r * .85, "plate", 28)
    m.cyl((x, y - r * .2, z), (x, y - r * .22, z), r * .84, r * .84, "engine", 28); m.tube((x, y - r * .42, z), (x, y - r * .47, z), r * .86, r * .56, "charcoal", 28)
    for k in range(4): a = k * math.pi / 2 + .78; m.cyl((x, y - r * .5, z), (x + r * .85 * math.cos(a), y - r * .5, z + r * .85 * math.sin(a)), r * .05, mat="charcoal", n=6)


def stern(m, full):
    ring = lambda y, k: [(x * k, y, z * k) for x, z in STERN]
    m.loft([ring(-1690, .84), ring(-1640, .97), ring(-1600, 1), ring(-1010, 1), ring(-950, .9)], "gunmetal", tint=.85)
    if full:
        for sg in (-1, 1):
            face(m, slope(sg, STERN[1], STERN[2], -1590, -1015, .04, .96), 2, 150); face(m, slope(sg, STERN[3], STERN[4], -1590, -1015, .04, .96), 2, 150, "gunmetal")
            m.box((sg * 336, -1300, 70), (10, 520, 10), "yellow"); clutter(m, sg * 330, sg * 338, -1580, -1020, -80, 26, 130, 16)
        clutter(m, -190, 190, -1590, -1020, 184, 150, 46, 30)
    for x, z in ((-78, 88), (78, 88), (-78, -84), (78, -84), (-222, 2), (222, 2)): engine(m, x, -1680, z, 74)
    # stern deck: signal houses, masts and red beacons
    for x, y, a, b, h in ((0, -1180, 150, 190, 60), (-120, -1420, 90, 150, 52), (120, -1420, 90, 150, 52), (0, -1440, 80, 260, 84)): m.box((x, y, 186), (a, b, h), "plate", ch=12); m.box((x, y + b / 2 + 1, 186 + h * .5), (a * .7, 3, 7), "window")
    for x, y, h in ((0, -1440, 250), (-60, -1180, 170), (70, -1170, 140), (-140, -1420, 150), (150, -1380, 120)): m.cyl((x, y, 200), (x, y, 200 + h), 4, 1.6, "steel", 8); m.box((x, y, 198 + h), (7, 7, 7), "lamp")
    for x, y in ((-90, -1050), (90, -1050), (-190, -1300), (190, -1300)): m.box((x, y, 188), (26, 10, 8), "red", tint=1); m.box((x, y, 196), (18, 5, 3), "amber")


def bridge(m, full):
    """The command bridge hangs under the hull behind the fork, as on a Super Destroyer; the flagship's has two tiers."""
    for z0, z1, w0, w1, y0, y1 in ((-112, -214, 230, 196, -150, 330), (-214, -290, 150, 118, -110, 250))[:2 if full else 1]:
        r = lambda w, z, e: [(-w, y0, z), (w, y0, z), (w, y1 - 150 - e, z), (w * .5, y1 - e, z), (-w * .5, y1 - e, z), (-w, y1 - 150 - e, z)]
        mid0, mid1 = z0 + (z1 - z0) * .32, z0 + (z1 - z0) * .74; wa, wb = w0 + (w1 - w0) * .3, w0 + (w1 - w0) * .7
        m.loft([r(w0, z0, 0), r(wa, mid0, 0)], "plate", tint=.9); m.loft([r(wa * .97, mid0, 6), r(wb * .97, mid1, 26)], "bridgeglass"); m.loft([r(wb, mid1, 24), r(w1, z1, 44)], "gunmetal"); m.loft([r(wa * 1.012, mid0 + 9, -3), r(wa * 1.012, mid0, -3)], "yellow")
        a, b = r(wa, mid0, 0), r(wb, mid1, 26)
        for i in range(6):
            for k in range(7): u = k / 7; p, q = [np.array(c[i]) * (1 - u) + np.array(c[(i + 1) % 6]) * u for c in (a, b)]; m.cyl(p, q, 3.6, mat="charcoal", n=5)
    for sg in (-1, 1): m.box((sg * 240, 40, -128), (60, 300, 34), "gunmetal", ch=10); m.cyl((sg * 300, -120, -120), (sg * 200, 60, -190), 9, mat="steel", n=8)


def underside(m, full):
    """Belly: the hangar mouth in its yellow frame, hull plates and channels."""
    z = -198
    m.box((0, -600, z - 14), (420, 560, 20), "charcoal", tint=1.3)
    for x in (-170, 170): m.box((x, -600, z - 24), (12, 420, 14), "yellow")
    for y in (-804, -396): m.box((0, y, z - 24), (352, 12, 14), "yellow")
    m.box((0, -600, z - 17), (328, 396, 4), "forcefield")
    for y in range(-780, -400, 54):
        for x in (-188, 188): m.box((x, y, z - 22), (8, 20, 8), "lamp")
    if full:
        clutter(m, -200, 200, -1590, -960, -206, 60, 26, 34)
        for i in range(8): m.cyl(((-1) ** i * 64, -60 - (i // 2) * 60, -196), ((-1) ** i * 64, -60 - (i // 2) * 60, -212), 20, 17, "yellow" if i < 0 else "steel", 14)


def flip(t):
    c = Mesh_copy(t); c.v = [(x, y, -z) for x, y, z in c.v]; c.f = [f[::-1] for f in c.f]; return c


def turret(big=True, barrels=3, pitch=0):
    """A gun that points along +X, base at the origin; pitch raises the barrels, in degrees."""
    t = Mesh(11); ca, sa = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    at = lambda x, y, z: (10 + (x - 10) * ca - (z - 8.5) * sa, y, 8.5 + (x - 10) * sa + (z - 8.5) * ca)
    t.cyl((0, 0, -6), (0, 0, 3), 15, 14, "charcoal", 20); t.tube((0, 0, 2.4), (0, 0, 4), 15.5, 13, "yellow", 20)
    prof = [(-13, 3), (13, 3), (17, 7), (9, 14), (-11, 15), (-15, 9)]
    t.extrude(prof, -12, 12, "plate", axis="y"); t.extrude([(a * .8, b * .97) for a, b in prof], -14, 14, "gunmetal", axis="y")
    for k in range(barrels):
        y = (k - (barrels - 1) / 2) * 7
        t.cyl(at(12, y, 8.5), at(22, y, 9), 2.9, 2.5, "charcoal", 10); t.cyl(at(22, y, 9), at(52, y, 10.5), 1.7, 1.45, "steel", 10)
        t.cyl(at(50, y, 10.4), at(56, y, 10.7), 2.5, 2.5, "charcoal", 10); t.cyl(at(46, y, 10.2), at(47.5, y, 10.3), 1.9, 1.9, "yellow", 10)
    t.box((-6, 0, 15), (7, 9, 3), "charcoal", ch=.8)
    return t


def guns(m, full):
    big, n = turret(barrels=2), 0
    if full:                # siege turrets on top: the guns behind the heavier orbitals
        spots = [(sg * 188, y, 160, 4.6, math.pi / 2 - sg * .3) for sg in (-1, 1) for y in (-690, -390)] + [(0, 60, 138, 4.3, math.pi / 2), (0, 400, 138, 4.3, math.pi / 2)]
        for x, y, z, k, yaw in spots:
            m.cyl((x, y, z - 34), (x, y, z + 10), 19.5 * k, 18 * k, "gunmetal", 24); m.tube((x, y, z + 9), (x, y, z + 12), 18.2 * k, 15.8 * k, "yellow", 24); m.add(big, (x, y, z + 14), yaw=yaw, scale=k); n += 1
        for sg in (-1, 1):  # the five 380 mm guns of each gun deck
            for i in range(5):
                y = 60 + i * 170; x = 396
                m.box((sg * x, y, -118), (30, 66, 52), "plate", ch=6); m.tube((sg * (x + 14), y, -92), (sg * (x + 20), y, -92), 17, 9, "yellow", 18); m.cyl((sg * x, y, -92), (sg * (x + 74), y, -92), 8.5, 6.5, "steel", 12); m.cyl((sg * (x + 64), y, -92), (sg * (x + 82), y, -92), 10, 10, "charcoal", 12); n += 1
    under = flip(turret(barrels=3))
    for x, y in ((-62, 440), (62, 440), (-62, 580), (62, 580)): m.add(under, (x, y, -122), yaw=math.pi / 2, scale=1.7); n += 1
    if not full:
        for x in (-40, 0, 40): m.cyl((x, 1540, -10), (x, 1860, -10), 12, 8, "steel", 8)
        m.box((0, 1560, -60), (150, 60, 100), "charcoal", tint=1.4)
    return n


def bow_mount(m):
    """What holds the bow gun: two armored cheeks reaching forward from the spine, with bearings, rams and a red-lit breech well."""
    x0, y0, z0 = PIVOT
    for sg in (-1, 1):
        m.extrude([(560, -100), (560, 128), (760, 128), (y0 + 60, 84), (y0 + 100, 10), (y0 + 40, -76), (760, -104)], sg * 98, sg * 146, "gunmetal", tint=1.05)
        m.extrude([(600, -70), (600, 100), (750, 100), (y0 + 34, 64), (y0 + 66, 10), (y0 + 22, -52), (750, -76)], sg * 146, sg * 154, "plate")
        m.cyl((sg * 160, y0, z0), (sg * 94, y0, z0), 62, 62, "gunmetal", 28); m.tube((sg * 158, y0, z0), (sg * 164, y0, z0), 56, 44, "yellow", 28); m.cyl((sg * 158, y0, z0), (sg * 168, y0, z0), 26, 22, "steel", 20)
        m.box((sg * 122, 690, 124), (40, 150, 16), "plate", ch=5); m.box((sg * 122, 690, 140), (12, 110, 4), "yellow")
        m.cyl((sg * 80, 690, -84), (sg * 74, y0 - 40, -50), 12, mat="steel", n=12)


def bow_gun():
    """The bow gun, level, built around PIVOT so it can be turned up and down on its own."""
    g = Mesh(14); x0, y0, z0 = PIVOT
    oct_ = lambda y, w, h, k=.42: [(x0 + a * w, y0 + y, z0 + b * h) for a, b in ((-1, -k), (-k, -1), (k, -1), (1, -k), (1, k), (k, 1), (-k, 1), (-1, k))]
    g.cyl((-92, y0, z0), (92, y0, z0), 58, 58, "steel", 28); [g.tube((q * 90, y0, z0), (q * 78, y0, z0), 66, 40, "charcoal", 28) for q in (-1, 1)]
    g.loft([oct_(-150, 46, 40), oct_(-128, 66, 60), oct_(-20, 86, 88), oct_(110, 88, 86), oct_(190, 78, 74)], "gunmetal", tint=.95)           # breech house
    g.loft([oct_(-104, 70, 66), oct_(-84, 73, 69)], "yellow"); g.loft([oct_(118, 79, 77), oct_(136, 76, 74)], "yellow")
    for q in (-1, 1):
        g.box((q * 40, y0 - 10, z0 + 82), (34, 150, 22), "plate", ch=6); g.cyl((q * 62, y0 + 60, z0 + 66), (q * 60, y0 + 420, z0 + 64), 16, mat="steel", n=14); g.cyl((q * 62, y0 + 60, z0 - 66), (q * 60, y0 + 420, z0 - 64), 16, mat="steel", n=14)
        for k in range(5): g.box((q * 87, y0 - 70 + k * 22, z0 - 26), (5, 11, 52), "charcoal", ch=1)
    g.box((0, y0 - 30, z0 + 88), (30, 70, 24), "charcoal", ch=5); g.box((0, y0 + 6, z0 + 94), (22, 3, 8), "window")
    g.loft([oct_(180, 80, 75), oct_(420, 75, 70), oct_(440, 66, 62)], "plate", tint=.85)                                                       # armored sleeve
    for k in range(6): g.loft([oct_(200 + k * 38, 84, 79), oct_(214 + k * 38, 84, 79)], "gunmetal"); g.loft([oct_(217 + k * 38, 80.5, 75.5), oct_(231 + k * 38, 80.5, 75.5)], "charcoal", tint=1.8)
    g.cyl((0, y0 + 430, z0), (0, y0 + 860, z0), 56, 50, "steel", 24)
    for k in range(4): g.tube((0, y0 + 470 + k * 84, z0), (0, y0 + 500 + k * 84, z0), 68 - k, 48, "gunmetal" if k != 1 else "yellow", 24); g.tube((0, y0 + 506 + k * 84, z0), (0, y0 + 513 + k * 84, z0), 62 - k, 48, "holo", 24)
    g.loft([oct_(800, 74, 69), oct_(816, 82, 77), oct_(880, 82, 77), oct_(896, 72, 67)], "gunmetal"); g.tube((0, y0 + 890, z0), (0, y0 + 925, z0), 62, 36, "charcoal", 24); g.cyl((0, y0 + 896, z0), (0, y0 + 898, z0), 36, mat="engine", n=24, tint=.5)
    for q in (-1, 1): [g.box((q * 82.5, y0 + 832 + k * 18, z0 - 24), (3, 9, 48), "charcoal") for k in range(3)]; g.box((q * 83, y0 + 806, z0 - 30), (3, 5, 60), "yellow")
    return g


def build(full=True):
    h, g = Mesh(8), Mesh(9)
    beams(h, full); spine(h, full); bulge(h, full); fins(h, full); stern(h, full); bridge(h, full); underside(h, full)
    n = guns(g, full)
    if full: bow_mount(g); print("guns", n)
    return h, g


def destroyer():
    """A plain 170 m Super Destroyer for scale, the length the Helldivers wiki gives."""
    h, g = build(False); h.add(g); d = Mesh(3); d.add(h, scale=170 / 3600); return d
