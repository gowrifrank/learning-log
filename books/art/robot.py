"""Cover of the robotics book: a humanoid that carries a small world, and the rows of its simulated twins behind it.

    blender -b -P robot.py -- out.png [width] [samples]
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bpy  # noqa: E402
from shapes import *  # noqa: E402,F403

out, width, samples = (sys.argv[sys.argv.index("--") + 1:] + ["500", "48"])[:3] if len(sys.argv[sys.argv.index("--") + 1:]) == 1 else sys.argv[sys.argv.index("--") + 1:][:3]
scene = reset()
world((.004, .008, .006), 1)

REAL = dict(shell=mat("shell", "#f1f3ee", .05, .24, .8), dark=mat("dark", "#0c0e0d", .5, .34, .3), joint=mat("joint", "#3a403b", .95, .28),
            visor=mat("visor", "#020303", .0, .04, 1), glow=mat("glow", "#8fe000", emit=14), soft=mat("soft", "#76b900", emit=3), eye=mat("eye", "#a6f02c", emit=26))


def humanoid(M, coll, carry):
    B = lambda *a, **k: blob(*a, coll=coll, **k)
    L = lambda *a, **k: limb(*a, coll=coll, **k)
    s, d, j = M["shell"], M["dark"], M["joint"]
    # head
    B("skull", (0, .012, 1.655), (.078, .098, .112), s, .85, .9, bend=lambda x, y, z: (x * (1 - .13 * max(-z, 0)), y * (1 - .1 * max(-z, 0)), z))
    B("visor", (0, -.030, 1.648), (.0715, .0685, .083), M["visor"], .8, .85, bend=lambda x, y, z: (x * (1 - .16 * max(-z, 0)), y, z))
    for x in (-.03, .03):
        B("eye", (x, -.0955, 1.657), (.0125, .0045, .0050), M["eye"], .6, .6, rot=(0, 0, x * 500), n=16)
        L("ear", (x * 2.45, .012, 1.655), (x * 2.9, .012, 1.655), [(0, .030), (.6, .031), (1, .026)], d)
        tube("earring", [(x * 2.86, .012 + .022 * math.cos(a / 20 * math.tau), 1.655 + .022 * math.sin(a / 20 * math.tau)) for a in range(21)], .0022, M["glow"], coll)
    # neck
    L("neck", (0, .018, 1.47), (0, .014, 1.585), [(0, .050), (.4, .040), (1, .041)], d)
    for z in (1.505, 1.525, 1.545, 1.565):
        tube("neckring", [(.0425 * math.cos(a / 32 * math.tau), .016 + .0425 * math.sin(a / 32 * math.tau), z) for a in range(33)], .0032, j, coll)
    for x in (-1, 1):
        L("tendon", (x * .068, .01, 1.468), (x * .038, .018, 1.59), [(0, .009), (.5, .009), (.55, .006), (1, .006)], j)
    # chest: a dark core, two breast plates, a belly plate
    taper = lambda x, y, z: (x * (.80 + .20 * min(1, (z + 1) / 1.3)), y * (.84 + .16 * (z + 1) / 2) - .10 * max(z, 0) ** 2 * (y < 0) * y, z)
    B("core", (0, .008, 1.325), (.168, .098, .168), d, .45, .5, bend=taper)
    for x in (-1, 1):
        B("plate", (x * .090, -.010, 1.372), (.080, .101, .098), s, .42, .42, rot=(0, x * 3, x * -8), bend=lambda a, b, c: (a * (.90 + .10 * (c + 1) / 2), b * (1 - .10 * (c > 0) * c * c), c))
        B("lower", (x * .087, -.006, 1.232), (.066, .092, .036), s, .42, .42, rot=(0, x * 8, x * -8))
        B("side", (x * .150, .012, 1.262), (.022, .060, .060), M["joint"], .5, .5, rot=(0, x * 9, 0))
        for k in range(3):
            B("vent", (x * (.128 - .002 * k), -.1010 + .0012 * k, 1.318 - .010 * k), (.021, .004, .0021), M["glow"] if k == 0 else d, .4, .4, rot=(0, 0, x * -10), n=12)
        B("collar", (x * .092, .018, 1.468), (.078, .060, .022), s, .8, .8, rot=(0, x * 17, 0))
    # the computer in the chest
    B("frame", (0, -.1085, 1.352), (.058, .012, .058), j, .3, .3)
    B("glass", (0, -.1165, 1.352), (.051, .008, .051), M["visor"], .25, .25)
    B("chip", (0, -.1235, 1.352), (.0185, .0035, .0185), M["glow"], .2, .2, n=20)
    for k in range(4):
        r = lambda u, v: (u * math.cos(k * math.pi / 2) - v * math.sin(k * math.pi / 2), -.1245, 1.352 + u * math.sin(k * math.pi / 2) + v * math.cos(k * math.pi / 2))
        for v in (-.014, -.0047, .0047, .014):
            bent = v * 2.3
            tube("trace", [r(.0205, v), r(.027, v), r(.034, bent), r(.043, bent)], .0011, M["soft"], coll, n=8)
            ball("pad", r(.0435, bent), .0021, M["glow"], coll, n=8)
    # waist and hips
    for i, z in enumerate((1.165, 1.137, 1.109, 1.081, 1.053)):
        B("rib", (0, .012, z), (.098 - .005 * i + .004 * max(0, i - 2), .072, .0175), d if i % 2 else j, .5, .8)
    B("belly", (0, -.045, 1.112), (.047, .030, .062), s, .5, .6)
    B("bellylight", (0, -.0752, 1.112), (.004, .0022, .030), M["glow"], .5, .5, n=12)
    B("hip", (0, .012, .985), (.150, .092, .062), s, .5, .55, bend=lambda x, y, z: (x * (.86 + .14 * (1 - z) / 2), y, z))
    for x in (-1, 1):
        L("hipjoint", (x * .125, .012, .945), (x * .178, .012, .945), [(0, .055), (.7, .055), (1, .043)], d)
        L("thigh", (x * .108, .008, .93), (x * .112, .0, .54), [(0, .050), (.12, .078), (.45, .074), (.9, .052), (1, .040)], s)
        L("knee", (x * .055, -.004, .515), (x * .169, -.004, .515), [(0, .036), (.1, .046), (.9, .046), (1, .036)], d)
        L("shin", (x * .112, .0, .49), (x * .112, .02, .10), [(0, .038), (.2, .058), (.6, .047), (1, .034)], s)
        B("foot", (x * .112, -.035, .045), (.045, .125, .042), d, .5, .6)
    # arms
    hang = lambda x: ((x * .218, .016, 1.418), (x * .262, .045, 1.150), (x * .268, -.075, .925))
    for x in (-1, 1):
        S, E, W = ((-.218, .010, 1.418), (-.318, .030, 1.175), (-.300, -.235, 1.150)) if carry and x < 0 else hang(x)
        S, E, W = Vector(S), Vector(E), Vector(W)
        ball("shoulder", S, .063, d, coll, 28)
        B("cap", S + Vector((x * .013, 0, .012)), (.064, .070, .066), s, .8, .8, rot=(0, x * 14, 0))
        tube("capring", [S + Vector((x * .079, .030 * math.cos(a / 28 * math.tau), .012 + .030 * math.sin(a / 28 * math.tau))) for a in range(29)], .0026, M["glow"], coll)
        ue = S.lerp(E, .16), S.lerp(E, .90)
        L("upper", *ue, [(0, .038), (.12, .050), (.5, .047), (.88, .039), (1, .030)], s)
        L("upperdark", S, E, [(0, .036), (1, .031)], d)
        ax = (E - S).cross(W - E).normalized() if (E - S).cross(W - E).length > .001 else Vector((1, 0, 0))
        L("elbow", E - ax * .047, E + ax * .047, [(0, .027), (.12, .037), (.88, .037), (1, .027)], j)
        for q in (-1, 1):
            tube("elbowring", [E + ax * q * .0475 + (ax.orthogonal().normalized() * math.cos(a / 24 * math.tau) + ax.cross(ax.orthogonal()).normalized() * math.sin(a / 24 * math.tau)) * .019 for a in range(25)], .0018, M["soft"], coll, n=8)
        L("fore", E.lerp(W, .14), E.lerp(W, .88), [(0, .034), (.15, .047), (.45, .044), (.9, .031), (1, .026)], s)
        L("foredark", E, W, [(0, .029), (1, .024)], d)
        ball("wrist", W, .026, j, coll)
        hand(M, coll, W, x, carry and x < 0)


def hand(M, coll, W, x, open_hand):
    d, j, s = M["dark"], M["joint"], M["shell"]
    if open_hand:   # palm up, fingers around the little world
        f, up, side = Vector((.06, -1, .02)).normalized(), Vector((0, 0, 1)), Vector((1, .06, 0)).normalized()
    else:           # hanging down
        f, up, side = Vector((0, -.35, -1)).normalized(), Vector((-x, 0, 0)), Vector((0, -1, .35)).normalized()
    p = lambda a, b, c: W + f * a + side * b + up * c
    R = Matrix((side, f, up)).transposed().to_euler()
    for name, at, size, m in (("palm", p(.058, 0, .0), (.041, .047, .0145), d), ("back", p(.055, 0, -.0125), (.035, .040, .008), s)):
        o = blob(name, at, size, m, .55, .55, coll=coll)
        o.rotation_euler = R
    curl = (.10, .55, 1.0) if open_hand else (.18, .5, .8)
    fingers = [(.100, b, 0, l) for b, l in ((-.030, .92), (-.0102, 1.0), (.0102, .97), (.030, .82))]
    for a, b, w, l in fingers:
        q, ang, sp = p(a, b, .002), 0.0, b * 2.2 if open_hand else b * .4
        for seg, (length, r) in enumerate(((.038, .0092), (.029, .0082), (.024, .0072))):
            ang = curl[seg]
            e = q + ((f + side * sp).normalized() * math.cos(ang) + up * math.sin(ang)) * length * l
            limb("fseg", q, e, [(0, r * .9), (.1, r), (.85, r * .94), (1, r * .7)], s if seg == 1 else d, coll, n=20)
            ball("fjoint", q, r * .98, j, coll, 10)
            q = e
        ball("tip", q, .0071, d, coll, 10)
    t = -1 if x < 0 else 1
    t = t if open_hand else -t * 0 + 1
    q = p(.030, .040 * t, .004)
    for length, r, v in ((.036, .0108, (.35, .75 * t, .55)), (.030, .0094, (.45, .25 * t, .85)), (.024, .0084, (.35, -.15 * t, .92))):
        e = q + (f * v[0] + side * v[1] + up * v[2]).normalized() * length
        limb("thumb", q, e, [(0, r * .9), (.1, r), (.85, r * .94), (1, r * .7)], d, coll, n=20)
        ball("tjoint", q, r, j, coll, 10)
        q = e
    ball("ttip", q, .008, d, coll, 10)


humanoid(REAL, scene.collection, True)

# the little world above the hand
C, R0 = Vector((-.284, -.306, 1.296)), .082
rnd = random.Random(12)
bumps = [(Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized(), rnd.uniform(.35, .75), rnd.uniform(.5, 1)) for _ in range(19)]


def land(v):
    h = sum(a * max(0, 1 - ((v - c).length / w) ** 2) for c, w, a in bumps)
    return h + .10 * math.sin(9 * v.x + 3 * v.z) * math.sin(8 * v.y + 1) + .05 * math.sin(23 * v.z + 9 * v.y) * math.sin(21 * v.x)


n, vs = 150, []
for i in range(n + 1):
    a = -math.pi / 2 + math.pi * i / n
    for k in range(2 * n):
        b = math.pi * k / n
        v = Vector((math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)))
        h = land(v)
        vs.append(C + v * R0 * (1 + (.035 + .06 * min(h - .33, .8) if h > .33 else 0)))
faces = grid_faces(n + 1, 2 * n)
planet = mesh("planet", vs, faces, mat("sea", "#06486e", .1, .16, 1, emit=.12))
for m in (mat("coast", "#d9c98a", 0, .7), mat("grass", "#69b313", 0, .6, emit=.10), mat("hill", "#3f7d18", 0, .7), mat("snow", "#f4f8f4", 0, .5, emit=.15)):
    planet.data.materials.append(m)
for f in planet.data.polygons:
    h = ((sum((planet.data.vertices[i].co for i in f.vertices), Vector()) / 4 - C).length / R0 - 1)
    f.material_index = 0 if h < .012 else 1 if h < .0385 else 2 if h < .066 else 3 if h < .077 else 4
air = ghost("air", "#5fd2ff", 1.5, 0, 90, .0)
ball("air", C, R0 * 1.12, air, n=48)
for tilt, r, m in ((20, 1.42, REAL["soft"]), (-38, 1.55, mat("orbit", "#38d5e8", emit=2.5))):
    t = math.radians(tilt)
    ring = [C + Vector((math.cos(a), math.sin(a) * .96, math.sin(a) * .28 + math.cos(a) * math.tan(t) * .6)).normalized() * R0 * r for a in [k / 90 * math.tau for k in range(91)]]
    tube("orbit", ring, .0007, m, n=6)
W = mat("tiny", "#ffffff", 0, .4, emit=.8)


def stand(lon, lat):
    """A place on the ground of the little world: point, and the directions up, right, forward."""
    a, b = math.radians(lat), math.radians(lon)
    u = Vector((math.cos(a) * math.sin(b), -math.cos(a) * math.cos(b), math.sin(a)))
    r = u.cross(Vector((0, .35, 1))).normalized() * -1
    h = land(u)
    return C + u * R0 * (1 + (.035 + .06 * min(h - .33, .8) if h > .33 else 0)), u, r, r.cross(u)


def tiny(lon, lat, k, parts, balls):
    p, u, r, f = stand(lon, lat)
    q = lambda a, b, c=0: p + (r * a + u * b + f * c) * k
    for *pts, w in parts:
        tube("t", [q(*x) for x in pts], w * k, W, n=8)
    for x, w in balls:
        ball("t", q(*x), w * k, W, n=10)


tiny(4, 62, .038, [((-.2, 0), (-.16, .45), (0, .85), .07), ((.2, 0), (.16, .45), (0, .85), .07), ((0, .85), (0, 1.35), .16), ((-.42, .8), (-.3, 1.3), (.3, 1.3), (.5, 1.75), .055)], [((0, 1.68), .17)])
tiny(-46, 44, .033, [((-.6, .75), (.6, .75), .17), ((-.6, .7), (-.72, .35), (-.55, 0), .06), ((-.4, .7), (-.52, .35), (-.3, 0), .06), ((.6, .7), (.48, .35), (.7, 0), .06), ((.4, .7), (.28, .35), (.4, 0), .06)], [((.85, .95), .19)])
tiny(50, 40, .031, [((s * .2, .5), (s * w, .95), (s * (w + .35), 0), .05) for s in (-1, 1) for w in (.45, .75)], [((0, .5), .30)])
p = C + Vector((.118, -.06, .085))
for a, b in ((-1, -1), (1, 1), (-1, 1), (1, -1)):
    tube("arm", [p, p + Vector((a * .0105, b * .0105, .002))], .0011, W, n=6)
    tube("rotor", [p + Vector((a * .0105 + .0062 * math.cos(k / 16 * math.tau), b * .0105 + .0062 * math.sin(k / 16 * math.tau), .003)) for k in range(17)], .0006, REAL["glow"], n=6)
ball("drone", p, .0042, W, n=12)

# the simulated twins
twins = bpy.data.collections.new("twin")
holo = ghost("holo", "#66ba00", .36, 3.4, 12.5, .012)
humanoid({k: holo for k in REAL}, twins, False)
for row in range(9):
    y = 1.15 + 1.25 * row
    for col in range(-9, 10):
        x = (col + (.5 if row % 2 == 0 else 0)) * (.86 + .02 * row)
        if abs(x) < 9:
            o = bpy.data.objects.new("i", None)
            o.instance_type, o.instance_collection = "COLLECTION", twins
            o.location = (x, y, 0)
            scene.collection.objects.link(o)

# floor with the grid of a simulator
mesh("floor", [(-40, -6, 0), (40, -6, 0), (40, 60, 0), (-40, 60, 0)], [(0, 1, 2, 3)], mat("floor", "#050705", .2, .25), smooth=False)
halo((0, 21, 2.6), 9, "#3f7a00", .10, 1.5)
line = ghost("line", "#76b900", .35, 2, 16, .5)
for i in range(-30, 31):
    tube("gx", [(i * .5, -2, .002), (i * .5, 20, .002)], .0035, line, n=4)
for i in range(-4, 40):
    tube("gy", [(-15, i * .5, .002), (15, i * .5, .002)], .0035, line, n=4)

light("AREA", (-1.9, -1.5, 2.9), (0, 0, 1.35), 95, "#fffaf0", .8)
light("AREA", (2.3, -.6, 1.7), (0, 0, 1.35), 26, "#9fdcff", .4, 1.8)
light("AREA", (-1.3, 1.3, 2.2), (0, 0, 1.4), 130, "#a4ff2e", .5, 1.6)
light("AREA", (1.3, 1.2, 2.3), (0, 0, 1.45), 130, "#8dff5a", .4, 1.6)
light("POINT", C + Vector((-.06, -.20, .10)), C, .7, "#dff6ff", .05).visible_glossy = False
camera((.10, -3.3, 1.72), (-.02, 0, 1.655), 1.60, focus=(-.05, -.14, 1.5), fstop=5.0)
render(out, int(width), int(samples))
