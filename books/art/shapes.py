"""Small building kit for the cover pictures (runs inside Blender, no add-ons needed)."""
import math

import bpy
from mathutils import Matrix, Vector


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.world = bpy.data.worlds.new("w")
    s.world.use_nodes = True
    return s


def world(colour, strength):
    bg = bpy.context.scene.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*colour, 1)
    bg.inputs[1].default_value = strength


def hexc(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


def mat(name, colour, metal=0.0, rough=.35, coat=0.0, emit=0.0, alpha=1.0, trans=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    c = hexc(colour)
    b.inputs["Base Color"].default_value = (*c, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = .05
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


def ghost(name, colour, strength, near, far, body=.02):
    """Hologram: only the edges shine, and it fades with the distance to the camera."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    n = t.nodes.new
    out, mix, clear, em = n("ShaderNodeOutputMaterial"), n("ShaderNodeMixShader"), n("ShaderNodeBsdfTransparent"), n("ShaderNodeEmission")
    lw, power, cam, fade, mul, add = n("ShaderNodeLayerWeight"), n("ShaderNodeMath"), n("ShaderNodeCameraData"), n("ShaderNodeMapRange"), n("ShaderNodeMath"), n("ShaderNodeMath")
    em.inputs[0].default_value = (*hexc(colour), 1)
    em.inputs[1].default_value = strength
    lw.inputs[0].default_value = .5
    power.operation, power.inputs[1].default_value = "POWER", 2.6
    add.operation, add.inputs[1].default_value = "ADD", body
    fade.inputs["From Min"].default_value, fade.inputs["From Max"].default_value = near, far
    fade.inputs["To Min"].default_value, fade.inputs["To Max"].default_value = 1, 0
    mul.operation = "MULTIPLY"
    L = t.links.new
    L(lw.outputs["Facing"], power.inputs[0]); L(power.outputs[0], add.inputs[0]); L(add.outputs[0], mul.inputs[0])
    L(cam.outputs["View Distance"], fade.inputs["Value"]); L(fade.outputs[0], mul.inputs[1])
    L(mul.outputs[0], mix.inputs[0]); L(clear.outputs[0], mix.inputs[1]); L(em.outputs[0], mix.inputs[2]); L(mix.outputs[0], out.inputs[0])
    return m


def halo(at, size, colour, strength, power=2.0):
    """A soft round light in the air, always behind everything."""
    m = bpy.data.materials.new("halo")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    n, L = t.nodes.new, t.links.new
    out, add, clear, em, tc, gr, mul, pw = (n(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeAddShader", "ShaderNodeBsdfTransparent", "ShaderNodeEmission", "ShaderNodeTexCoord",
                                                           "ShaderNodeTexGradient", "ShaderNodeMath", "ShaderNodeMath"))
    gr.gradient_type = "SPHERICAL"
    pw.operation, pw.inputs[1].default_value = "POWER", power
    mul.operation, mul.inputs[1].default_value = "MULTIPLY", strength
    em.inputs[0].default_value = (*hexc(colour), 1)
    L(tc.outputs["Object"], gr.inputs[0]); L(gr.outputs[1], pw.inputs[0]); L(pw.outputs[0], mul.inputs[0]); L(mul.outputs[0], em.inputs[1])
    L(clear.outputs[0], add.inputs[0]); L(em.outputs[0], add.inputs[1]); L(add.outputs[0], out.inputs[0])
    o = mesh("halo", [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], m, smooth=False)
    o.location, o.scale = at, (size, 1, size)
    o.visible_diffuse = o.visible_glossy = False
    return o


def mesh(name, verts, faces, m, coll=None, smooth=True, uvs=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.materials.append(m)
    if uvs:
        layer = me.uv_layers.new(name="uv")
        for loop in me.loops:
            layer.data[loop.index].uv = uvs[loop.vertex_index]
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.update()
    o = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(o)
    return o


def grid_faces(rows, cols):
    f = []
    for i in range(rows - 1):
        for j in range(cols):
            a, b = i * cols + j, i * cols + (j + 1) % cols
            f.append((a, b, b + cols, a + cols))
    return f


def blob(name, at, size, m, e1=.6, e2=.6, rot=(0, 0, 0), bend=None, coll=None, n=48):
    """Superellipsoid: e = 1 is a ball, e near 0.2 a box with round edges. bend(x, y, z in -1…1) -> x, y, z may change the form."""
    p = lambda v, e: math.copysign(abs(v) ** e, v)
    vs = []
    for i in range(n + 1):
        a = -math.pi / 2 + math.pi * i / n
        for j in range(2 * n):
            b = 2 * math.pi * j / (2 * n)
            q = (p(math.cos(a), e1) * p(math.cos(b), e2), p(math.cos(a), e1) * p(math.sin(b), e2), p(math.sin(a), e1))
            q = bend(*q) if bend else q
            vs.append((q[0] * size[0], q[1] * size[1], q[2] * size[2]))
    o = mesh(name, vs, grid_faces(n + 1, 2 * n), m, coll)
    o.location, o.rotation_euler = at, [math.radians(r) for r in rot]
    return o


def limb(name, a, b, profile, m, coll=None, n=40, flat=1.0):
    """A turned shape from point a to point b; profile = [(place 0…1, radius), …], rounded between the points."""
    a, b = Vector(a), Vector(b)
    d = b - a
    q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    pts = smooth_line([(t * d.length, r) for t, r in profile], 6)
    vs = [(r * math.cos(2 * math.pi * j / n), flat * r * math.sin(2 * math.pi * j / n), z) for z, r in pts for j in range(n)]
    faces = grid_faces(len(pts), n) + [tuple(range(n))[::-1], tuple((len(pts) - 1) * n + j for j in range(n))]
    o = mesh(name, vs, faces, m, coll)
    o.matrix_world = Matrix.Translation(a) @ q
    return o


def smooth_line(p, k):
    """Catmull-Rom line through the points."""
    out = []
    p = [tuple(x) for x in p]
    for i in range(len(p) - 1):
        p0, p1, p2, p3 = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        for s in range(k):
            t = s / k
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out + [p[-1]]


def tube(name, pts, radius, m, coll=None, n=12, uv=False):
    """A pipe along points; radius is a number or a function of the place 0…1."""
    pts = [Vector(p) for p in pts]
    r = radius if callable(radius) else (lambda t: radius)
    up, vs, uvs, way = Vector((.13, .2, 1)).normalized(), [], [], 0.0
    side = None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        side = (d.cross(up) if side is None else side - d * side.dot(d)).normalized()
        top = side.cross(d)
        way += (p - pts[i - 1]).length if i else 0
        for j in range(n):
            a = 2 * math.pi * j / n
            vs.append(p + (side * math.cos(a) + top * math.sin(a)) * r(i / (len(pts) - 1)))
            uvs.append((abs(2 * j / n - 1), way))
    faces = grid_faces(len(pts), n) + [tuple(range(n))[::-1], tuple((len(pts) - 1) * n + j for j in range(n))]
    return mesh(name, vs, faces, m, coll, uvs=uvs if uv else None)


def ball(name, at, r, m, coll=None, n=20):
    return blob(name, at, (r, r, r), m, 1, 1, coll=coll, n=n)


def letter(text, at, size, m, turn=90):
    c = bpy.data.curves.new("letter", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.bevel_depth = text, size, "CENTER", "CENTER", size * .05, size * .02
    c.materials.append(m)
    o = bpy.data.objects.new("letter", c)
    o.location, o.rotation_euler = at, (math.radians(turn), 0, 0)
    bpy.context.scene.collection.objects.link(o)
    return o


def light(kind, at, to, power, colour, size=1.0, size_y=None):
    d = bpy.data.lights.new("l", kind)
    d.energy, d.color = power, hexc(colour)
    if kind == "AREA":
        d.size = size
        if size_y:
            d.shape, d.size_y = "RECTANGLE", size_y
    else:
        d.shadow_soft_size = size
    o = bpy.data.objects.new("l", d)
    o.location = at
    o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o)
    return o


def camera(at, to, height, focus=None, fstop=4.0, shift_y=0.0):
    """Camera whose picture is `height` metres high at the point it looks at."""
    c = bpy.data.cameras.new("c")
    o = bpy.data.objects.new("c", c)
    o.location = at
    d = Vector(to) - Vector(at)
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    c.sensor_fit, c.sensor_height = "VERTICAL", 24
    c.lens = 24 * d.length / height
    c.shift_y = shift_y
    if focus:
        c.dof.use_dof, c.dof.focus_distance, c.dof.aperture_fstop = True, (Vector(focus) - Vector(at)).length, fstop
    s = bpy.context.scene
    s.collection.objects.link(o)
    s.camera = o


def render(path, width, samples, exposure=0.0):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    p = bpy.context.preferences.addons["cycles"].preferences
    p.compute_device_type = "OPTIX"
    p.get_devices()
    for d in p.devices:
        d.use = d.type == "OPTIX"
    s.cycles.device = "GPU"
    s.cycles.samples, s.cycles.use_denoising, s.cycles.denoiser = samples, True, "OPENIMAGEDENOISE"
    s.cycles.transparent_max_bounces = 64
    s.cycles.max_bounces, s.cycles.sample_clamp_indirect = 8, 6
    s.render.threads_mode, s.render.threads = "FIXED", 4
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = width, round(width * 297 / 210), 100
    s.view_settings.view_transform, s.view_settings.look, s.view_settings.exposure = "AgX", "AgX - Medium High Contrast", exposure
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
