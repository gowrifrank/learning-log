"""Cover of the Python book, in blocks and pixels: a cube snake climbs from a row of boxes (a list) up a tree to a sky of connected stars (a graph).

    blender -b -P blocks.py -- out.png [width] [samples]
"""
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bpy  # noqa: E402
from shapes import *  # noqa: E402,F403

args = sys.argv[sys.argv.index("--") + 1:]
out, width, samples = args[0], int(args[1]) if len(args) > 1 else 500, int(args[2]) if len(args) > 2 else 48
scene = reset()
world((.004, .008, .013), 1)
rnd = random.Random(8)
rgb = lambda h: [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


def pixels(name, rows, colours, emit=0.0, rough=.75, shake=.0):
    """A material from a small pixel drawing: rows of letters, each letter is a colour. shake = a little random brightness per pixel."""
    h, w = len(rows), len(rows[0])
    img = bpy.data.images.new(name, w, h)
    px = []
    for row in reversed(rows):
        for ch in row:
            k = 1 + rnd.uniform(-shake, shake)
            px += [min(1, c * k) for c in rgb(colours[ch])] + [1]
    img.pixels = px
    img.pack()
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    b, tex = t.nodes["Principled BSDF"], t.nodes.new("ShaderNodeTexImage")
    tex.image, tex.interpolation = img, "Closest"
    t.links.new(tex.outputs[0], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    if emit:
        t.links.new(tex.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emit
    return m


def noise(name, colours, n=8, **k):
    keys = "abcdefgh"[:len(colours)]
    return pixels(name, ["".join(rnd.choice(keys) for _ in range(n)) for _ in range(n)], dict(zip(keys, colours)), **k)


class Pile:
    """Many blocks in one mesh. A block has one material, or a dict front/top/side."""

    def __init__(self):
        self.v, self.f, self.uv, self.m, self.mats = [], [], [], [], []

    def add(self, at, size, m, turn=0.0):
        s = [v / 2 for v in (size if isinstance(size, (tuple, list)) else (size,) * 3)]
        c, q = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        pick = (lambda k: m.get(k, m["side"])) if isinstance(m, dict) else (lambda k: m)
        for kind, corners in (("front", ((-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1))), ("back", ((1, 1, -1), (-1, 1, -1), (-1, 1, 1), (1, 1, 1))),
                              ("side", ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1))), ("side", ((-1, 1, -1), (-1, -1, -1), (-1, -1, 1), (-1, 1, 1))),
                              ("top", ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))), ("under", ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)))):
            i = len(self.v)
            for x, y, z in corners:
                x, y, z = x * s[0], y * s[1], z * s[2]
                self.v.append((at[0] + x * c - y * q, at[1] + x * q + y * c, at[2] + z))
            self.uv += [(0, 0), (1, 0), (1, 1), (0, 1)]
            self.f.append((i, i + 1, i + 2, i + 3))
            mm = pick(kind)
            if mm not in self.mats:
                self.mats.append(mm)
            self.m.append(self.mats.index(mm))

    def done(self, name):
        o = mesh(name, self.v, self.f, self.mats[0], smooth=False, uvs=self.uv)
        for m in self.mats[1:]:
            o.data.materials.append(m)
        o.data.polygons.foreach_set("material_index", self.m)
        return o


# --- drawings
G = {"a": "#5fb81a", "b": "#74cf26", "c": "#4a9a12", "d": "#8fe03a", "y": "#ffd43b", "o": "#f0a81c", "k": "#0b1206", "w": "#ffffff", "g": "#2f6d0c", "p": "#ff5d8f", "t": "#1fa294", "u": "#167a74"}
skin1 = pixels("skin1", ["abyyyyab", "byttttyb", "yttuutty", "ytuyyuty", "ytuyyuty", "yttuutty", "byttttyb", "abyyyyab"], G, shake=.07, rough=.55)
skin2 = pixels("skin2", ["abdabbad", "badbabda", "abbadabb", "dabbabad", "bdabbdab", "abadabba", "babbadbd", "dabdabab"], G, shake=.07, rough=.55)
face = pixels("face", ["abdabbadabbadabb", "badbabdaabdabbad", "acccabbaabbaccca", "wwwwcbbaabbcwwww", "wkkwcabbabacwkkw", "wkkwcbabbabcwkkw", "wkkwcabaabacwkkw", "wwwwbabkkbabwwww"[:16],
                       "abbadabbabbadabb", "bkabbabdadbabakb", "dkkbdabaabbdabkk"[:14] + "kd", "bdkkkkkkkkkkkkdb", "abbyyyyyyyyyybba", "yoyyyoyyyyoyyyoy"], G, shake=.05, rough=.5)
crown_top = pixels("crown", ["abacabab", "bacttcab", "acttttca", "cttttttc", "acttttca", "bacttcab", "abaccaba", "babbabba"], G, shake=.07, rough=.5)
bark = pixels("bark", ["abcabdab", "abcabdab", "dbcabaab", "dbcabacb", "abdabacb", "abdcbabb", "cbacbabd", "cbabbabd"], {"a": "#5b3c22", "b": "#6d4a2b", "c": "#3f2915", "d": "#805a36"}, shake=.08)
grass_top = noise("grass", ["#1f6b34", "#26783c", "#1a5c2e", "#2f8747"], shake=.08)
grass_side = pixels("grass side", ["abababba", "babaabab", "axbbxabx", "xxaxxxxx", "xyxxxyxx", "xxxyxxxx", "yxxxxxyx", "xxyxxxxx"], {"a": "#1f6b34", "b": "#2a8040", "x": "#6b4a2d", "y": "#543820"}, shake=.08)
dirt = noise("dirt", ["#6b4a2d", "#5c3f26", "#7a5636", "#4e3520"], shake=.06)
stone = noise("stone", ["#5d6670", "#4c545d", "#6d7780", "#3f464e"], shake=.06)
ore = pixels("ore", ["abababab", "bacbabba", "accbabab", "bacbacba", "ababccab", "babaacba", "abababab", "babababa"], {"a": "#5d6670", "b": "#4c545d", "c": "#76e000"}, emit=.6, shake=.05)
leaf = [noise(f"leaf{i}", c, shake=.12, rough=.9) for i, c in enumerate((["#1e5c26", "#27702e", "#164a1d", "#328a38"], ["#17554a", "#1f6d5e", "#114238", "#2a8a75"]))]
lamp = lambda n, a, b, c, e: pixels(n, ["bbbbbbbb", "baaaaaab", "baccccab", "baccccab", "baccccab", "baccccab", "baaaaaab", "bbbbbbbb"], {"a": a, "b": b, "c": c}, emit=e)
lamp_lime, lamp_cyan, lamp_gold = lamp("ll", "#a5ef3c", "#6db016", "#f1ffc9", 5), lamp("lc", "#62e4f5", "#1f9fb4", "#e2fcff", 5), lamp("lg", "#ffce4a", "#d18d12", "#fff4c9", 5)
glow_lime, glow_cyan, glow_gold = mat("gl", "#c8ff5a", emit=9), mat("gc", "#38d5e8", emit=6), mat("gg", "#ffc53d", emit=8)

# --- a floating island
B = .23
ground = Pile()
for i in range(-6, 7):
    for k in range(-5, 5):
        d = math.hypot(i / 5.9, (k + .5) / 4.6) + rnd.uniform(-.10, .06)
        if d > 1.0:
            continue
        deep = max(1, round((1.05 - d) * 6.5 + rnd.uniform(-.6, .8)))
        for z in range(deep):
            m = {"top": grass_top, "side": grass_side, "under": dirt} if z == 0 else dirt if z == 1 else ore if rnd.random() < .16 else stone
            ground.add((i * B, k * B, -B / 2 - z * B), B, m)
for _ in range(34):                                     # grass and flowers
    x, y = rnd.uniform(-1.2, 1.2), rnd.uniform(-.40, .85)
    if math.hypot(x / 1.25, y / .95) < .86 and math.hypot(x, y) > .45:
        n = rnd.choice((1, 2, 2, 3))
        for z in range(n):
            ground.add((x, y, .014 + .028 * z), .028, grass_top)
        if n == 3:
            ground.add((x, y, .014 + .028 * 3), .042, rnd.choice((glow_gold, glow_cyan, mat("rose", "#ff5d8f", emit=2))))
ground.done("island")

# --- the snake: one cube after the other, like in the old phone game
c = .130
ring = [(x, -1) for x in range(-1, 3)] + [(2, y) for y in range(0, 3)] + [(x, 2) for x in range(1, -2, -1)] + [(-1, y) for y in range(1, -1, -1)]
way = [(-7, 4, 0), (-8, 4, 0), (-8, 3, 0), (-8, 2, 0), (-7, 2, 0), (-6, 2, 0), (-6, 1, 0), (-6, 0, 0), (-5, 0, 0), (-4, 0, 0), (-4, 1, 0), (-3, 1, 0), (-3, 0, 0), (-3, -1, 0), (-2, -1, 0)]
z = 0
for turn in range(2):
    for n, (x, y) in enumerate(ring):
        way.append((x, y, z))
        if n in (1, 5, 9) and not (turn == 1 and n > 5):
            z += 1
            way.append((x, y, z))
        if turn == 1 and n == 3:
            break
way += [(3, -1, z), (4, -1, z), (4, -1, z + 1), (4, -2, z + 1)]
seat = lambda p: Vector(((p[0] - .5) * c, (p[1] - .5) * c, (p[2] + .5) * c))
snake = Pile()
for i, p in enumerate(way):
    k = min(1, .46 + .06 * i)
    at = seat(p)
    at.z -= c * (1 - k) / 2
    if p[2] == 0:
        at.z = c * k / 2
    snake.add(at, c * k * .985, skin1 if i % 2 == 0 else skin2)
head = seat(way[-1]) + Vector((.0, -c * 1.55, .06))
H = (c * 2.3, c * 2.0, c * 1.9)
snake.add(head, H, {"front": face, "top": crown_top, "side": skin2, "under": pixels("belly", ["yoyy", "yyyo", "oyyy", "yyoy"], G)}, turn=9)
f = Vector((math.sin(math.radians(9)), -math.cos(math.radians(9)), 0))
s_ = Vector((f.y, -f.x, 0)) * -1
pink = mat("tongue", "#ff4f86", 0, .5, emit=.7)
e = H[0] / 16
for a, b, w in [(k, 0, 1.9) for k in range(1, 6)] + [(6, -1.4, 1.5), (6, 1.4, 1.5), (7, -2.3, 1.4), (7, 2.3, 1.4)]:
    snake.add(head + f * (H[1] / 2 + (a - .5) * e * 1.3) + s_ * b * e + Vector((0, 0, -H[2] * .31 - max(0, a - 3) * .35 * e)), (w * e, 1.35 * e, .8 * e), pink, turn=9)
snake.done("snake")

# --- the tree: trunk of blocks, every branch splits in two
tree = Pile()
high = 7
for z in range(high):
    for x in (0, 1):
        for y in (0, 1):
            tree.add(seat((x, y, z)), c, bark)
for x, y in ((-1, 0), (2, 1), (0, 2), (1, -1), (-1, 2)):
    if (x, y) != (1, -1):
        tree.add(seat((x, y, 0)) + Vector((0, 0, -c * .22)), (c, c, c * .56), bark)
q0 = .036
used, tips = set(), []


def voxels(line, r):
    for p in line:
        n = max(1, round(2 * r / q0))
        for i in range(n):
            for k in range(n):
                w = Vector(p) + Vector(((i - (n - 1) / 2) * q0, 0, (k - (n - 1) / 2) * q0))
                key = tuple(round(v / q0) for v in w)
                if key not in used:
                    used.add(key)
                    tree.add([v * q0 for v in key], q0 * (1 if n > 1 else .92), bark if r > .016 else twig)


twig = noise("twig", ["#2d8f5a", "#38a86b", "#247a4b"], n=2, emit=.35)


def grow(p, angle, length, depth, r):
    q = p + Vector((math.sin(angle), rnd.uniform(-.05, .05), math.cos(angle))) * length
    m = (p + q) / 2 + Vector((math.cos(angle), 0, -math.sin(angle))) * length * .10 * (1 if angle > 0 else -1)
    voxels(smooth_line([p, m, q], 16), r)
    tree.add(q + Vector((0, -.02, 0)), .046 + .017 * depth, lamp_lime if depth > 1 else lamp_gold if depth else lamp_cyan)
    if depth == 0:
        tips.append(q)
        return
    for k in (-1, 1):
        grow(q, angle * .74 + k * (.60, .50, .47)[3 - depth] * rnd.uniform(.9, 1.08), length * rnd.uniform(.68, .74), depth - 1, r * .60)


top = Vector((0, 0, high * c + .02))
tree.add(top + Vector((0, 0, .02)), c * 1.35, lamp_lime)
for k in (-1, 1):
    grow(top, k * .74, .335, 3, .046)
for _ in range(380):                                    # leaves behind the branches, in a grid
    p = rnd.choice(tips) + Vector((rnd.gauss(0, .10), 0, rnd.gauss(-.03, .085)))
    L_ = .092
    key = (round(p.x / L_), rnd.choice((2, 3, 4)), round(p.z / L_))
    if key not in used:
        used.add(key)
        tree.add([v * L_ for v in key], L_ * .99, rnd.choice(leaf))
tree.done("tree")

# --- the row of boxes: a list with six letters
FONT = {"P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."], "y": ["#...#", "#...#", "#...#", ".####", "....#", "#...#", ".###."],
        "t": [".#...", ".#...", "####.", ".#...", ".#...", ".#..#", "..##."], "h": ["#....", "#....", "#.##.", "##..#", "#...#", "#...#", "#...#"],
        "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."], "n": [".....", ".....", "#.##.", "##..#", "#...#", "#...#", "#...#"]}
boxes = Pile()
glass = mat("glass", "#0b2028", .1, .18, .8, emit=.05)
for k, char in enumerate("Python"):
    at, a = Vector((-.725 + .29 * k, -.70, .125)), .25
    boxes.add(at, a * .97, glass)
    rim, th = (glow_gold if k == 0 else glow_cyan), .011
    for u in (-1, 1):
        for v in (-1, 1):
            h = (a - th) / 2
            boxes.add(at + Vector((0, u * h, v * h)), (a, th, th), rim)
            boxes.add(at + Vector((u * h, 0, v * h)), (th, a, th), rim)
            boxes.add(at + Vector((u * h, v * h, 0)), (th, th, a), rim)
    g = .0235
    for r, row in enumerate(FONT[char]):
        for col, ch in enumerate(row):
            if ch == "#":
                boxes.add(at + Vector(((col - 2) * g, -a / 2 + .001, (3 - r) * g)), (g * .93, .012, g * .93), glow_gold if k == 0 else glow_lime)
boxes.done("boxes")

# --- the sky: square stars, and lines between neighbours
stars = [t + Vector((0, 0, .02)) for t in tips]
for _ in range(2600):
    p = Vector((rnd.uniform(-1.7, 1.7), rnd.uniform(.2, 1.1), rnd.uniform(1.25, 3.9)))
    if all((p - q).length > .25 for q in stars) and (p.z > 1.95 or abs(p.x) > 1.12):
        stars.append(p)
sky = Pile()
for p in stars[len(tips):]:
    sky.add(p, rnd.choice((.018, .022, .030, .040)), rnd.choice((lamp_cyan, lamp_cyan, lamp_lime, lamp_gold)))
threads = [ghost("t1", "#38d5e8", .50, 0, 30, .8), ghost("t2", "#9be22e", .50, 0, 30, .8)]
done = set()
for i, p in enumerate(stars):
    for k in sorted(range(len(stars)), key=lambda k: (stars[k] - p).length)[1:4]:
        if (min(i, k), max(i, k)) not in done and (stars[k] - p).length < .62:
            done.add((min(i, k), max(i, k)))
            tube("thread", [p, stars[k]], .0022, rnd.choice(threads), n=4)
dust = mat("dust", "#cfe9ff", emit=2.5)
for _ in range(330):
    sky.add((rnd.uniform(-6, 6), rnd.uniform(5, 9), rnd.uniform(-4, 7)), rnd.uniform(.010, .026), dust)
for _ in range(26):                                     # little lights rise from the leaves
    sky.add((rnd.uniform(-1.0, 1.0), rnd.uniform(-.3, .3), rnd.uniform(.35, 1.6)), rnd.uniform(.007, .013), rnd.choice((glow_lime, glow_cyan)))
sky.done("sky")

halo((0, 6, 1.9), 3.6, "#0f7f8f", .20, 1.8)
halo((0, 5.5, .9), 2.6, "#4f8f00", .20, 1.8)
light("AREA", (-1.9, -2.6, 2.6), (0, 0, .8), 120, "#fff6e6", .7)
light("AREA", (2.2, -1.6, 1.5), (0, 0, .7), 34, "#8be9ff", .6)
light("AREA", (-1.4, 1.6, 1.9), (0, 0, .8), 80, "#a4ff2e", .5)
light("AREA", (1.6, 1.5, 2.1), (0, 0, .9), 80, "#38d5e8", .5)
light("AREA", (0, -1.6, -1.8), (0, 0, -.3), 16, "#76b900", .8)
camera((1.05, -5.7, 2.25), (0, 0, 1.02), 3.75, focus=(.2, -.5, 1.0), fstop=5.6)
render(out, width, samples)
