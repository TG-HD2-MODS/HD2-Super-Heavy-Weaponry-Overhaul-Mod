"""Shared mesh builder, materials and studio setup for the flagship mockups. Runs inside Blender's Python (bpy)."""
import math, random
import bpy, numpy as np

MATS = {  # name: (base color sRGB hex, metallic, roughness, emission strength)
    "gunmetal": ("35332F", .55, .48, 0), "plate": ("5E5B55", .5, .42, 0), "charcoal": ("1A1917", .4, .6, 0),
    "steel": ("8E8C88", .9, .32, 0), "yellow": ("BC951F", .1, .45, 0), "white": ("B6B4AC", .1, .5, 0),
    "window": ("F1E9D8", 0, .3, 2.2), "lamp": ("F0EDE6", 0, .3, 14), "amber": ("FFB347", 0, .3, 5), "engine": ("9CC8FF", 0, .3, 30),
    "bridgeglass": ("5FA8B4", 0, .25, .9), "carpet": ("1B2F66", 0, .85, 0), "padding": ("5A1713", 0, .8, 0), "brass": ("A8842A", .5, .45, 0),
    "holo": ("4FB4FF", 0, .3, 5), "red": ("861C17", .1, .5, 0), "floor": ("3B3935", .4, .38, 0),
    "glass": ("AFC6DA", 0, .05, 0), "cloth": ("1B2F63", 0, .8, 0), "olive": ("3B3820", .2, .6, 0),
    "rubber": ("121211", 0, .8, 0), "forcefield": ("5FB0FF", 0, .3, 1.2),
}
GRIME = {"size": 5.0, "flow": (1, 1, .22), "amount": .5}   # patch size in meters, how streaks stretch, strength
NAMES = list(MATS)
IDX = {n: i for i, n in enumerate(NAMES)}


def lin(hexa):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]


def material(name, glow=1.0):
    m = bpy.data.materials.get(name)
    if m: return m
    hexa, metal, rough, emit = MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.cycles.emission_sampling = "NONE"   # lamps light the scene; bright faces are only seen
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    rgb = (*lin(hexa), 1)
    b.inputs["Base Color"].default_value = rgb
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = rgb
        b.inputs["Emission Strength"].default_value = emit * glow
    elif name == "glass":
        b.inputs["Alpha"].default_value = .07
    else:
        # per-panel tint from the mesh's color attribute
        att = nt.nodes.new("ShaderNodeVertexColor"); att.layer_name = "Tint"
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1
        mix.inputs[6].default_value = rgb
        nt.links.new(att.outputs["Color"], mix.inputs[7])
        nt.links.new(grime(nt, mix.outputs[2], b, rough), b.inputs["Base Color"])
    if name == "forcefield": b.inputs["Alpha"].default_value = .25
    return m


def grime(nt, color, bsdf, rough):
    """Soot and oil: broad brown patches and finer streaks that darken the color and dull the shine."""
    new, link = nt.nodes.new, nt.links.new
    geo = new("ShaderNodeNewGeometry"); fac = []
    for size, stretch, lo, hi in ((1, (1, 1, 1), .46, .72), (.22, GRIME["flow"], .5, .72)):
        mp = new("ShaderNodeMapping"); link(geo.outputs["Position"], mp.inputs[0]); mp.inputs["Scale"].default_value = [k / (GRIME["size"] * size) for k in stretch]
        n = new("ShaderNodeTexNoise"); n.inputs["Detail"].default_value = 5; n.inputs["Roughness"].default_value = .62; n.inputs["Scale"].default_value = 1; link(mp.outputs[0], n.inputs["Vector"])
        r = new("ShaderNodeMapRange"); r.inputs[1].default_value, r.inputs[2].default_value = lo, hi; link(n.outputs[0], r.inputs[0]); fac.append(r.outputs[0])
    top = new("ShaderNodeMath"); top.operation = "MAXIMUM"; link(fac[0], top.inputs[0]); link(fac[1], top.inputs[1])
    amt = new("ShaderNodeMath"); amt.operation = "MULTIPLY"; link(top.outputs[0], amt.inputs[0]); amt.inputs[1].default_value = GRIME["amount"]
    mix = new("ShaderNodeMix"); mix.data_type = "RGBA"; link(amt.outputs[0], mix.inputs[0]); link(color, mix.inputs[6]); mix.inputs[7].default_value = (*(.022, .016, .011), 1)
    dull = new("ShaderNodeMapRange"); link(amt.outputs[0], dull.inputs[0]); dull.inputs[3].default_value, dull.inputs[4].default_value = rough, min(rough + .45, .95); link(dull.outputs[0], bsdf.inputs["Roughness"])
    return mix.outputs[2]


class Mesh:
    """Collects flat-shaded polygons, then becomes one object."""
    def __init__(self, seed=1):
        self.v, self.f, self.m, self.t = [], [], [], []
        self.r = random.Random(seed)

    def poly(self, verts, faces, mat, tint=None, jitter=.12):
        o = len(self.v)
        self.v += [tuple(p) for p in verts]
        k = tint if tint is not None else 1 - self.r.random() * jitter * 2
        for f in faces:
            self.f.append([o + i for i in f]); self.m.append(IDX[mat]); self.t.append(k)

    def box(self, c, s, mat="gunmetal", ch=0.0, yaw=0.0, taper=(1, 1), tilt=None, shift=(0, 0), **kw):
        """c = middle of the bottom face, s = size; ch chamfers the top edge; taper scales the top; tilt(x, y) adds height."""
        hx, hy, h = s[0] / 2, s[1] / 2, s[2]
        tx, ty = hx * taper[0], hy * taper[1]
        ca, sa = math.cos(yaw), math.sin(yaw)
        rings = [(hx, hy, 0, 0, 0)]
        if ch:
            rings += [(tx, ty, h - ch, *shift), (max(tx - ch, .01), max(ty - ch, .01), h, *shift)]
        else:
            rings += [(tx, ty, h, *shift)]
        vs = []
        for rx, ry, z, ox, oy in rings:
            for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                x, y = a * rx + ox, b * ry + oy
                X, Y = c[0] + x * ca - y * sa, c[1] + x * sa + y * ca
                vs.append((X, Y, c[2] + z + (tilt(X, Y) if tilt else 0)))
        n = len(rings)
        fs = [(3, 2, 1, 0)] + [(4 * k + i, 4 * k + (i + 1) % 4, 4 * k + 4 + (i + 1) % 4, 4 * k + 4 + i)
                               for k in range(n - 1) for i in range(4)] + [tuple(range(4 * n - 4, 4 * n))]
        self.poly(vs, fs, mat, **kw)

    def cyl(self, a, b, r0, r1=None, mat="steel", n=16, caps=True, **kw):
        a, b = np.array(a, float), np.array(b, float)
        r1 = r0 if r1 is None else r1
        d = (b - a) / np.linalg.norm(b - a)
        u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u)
        w = np.cross(d, u)
        ang = [2 * math.pi * i / n for i in range(n)]
        vs = [a + r0 * (math.cos(t) * u + math.sin(t) * w) for t in ang] + [b + r1 * (math.cos(t) * u + math.sin(t) * w) for t in ang]
        fs = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        if caps: fs += [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
        self.poly(vs, fs, mat, **kw)

    def tube(self, a, b, r_out, r_in, mat="steel", n=24, **kw):
        """Hollow ring from a to b."""
        a, b = np.array(a, float), np.array(b, float)
        d = (b - a) / np.linalg.norm(b - a)
        u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u)
        w = np.cross(d, u)
        ang = [2 * math.pi * i / n for i in range(n)]
        ring = lambda p, r: [p + r * (math.cos(t) * u + math.sin(t) * w) for t in ang]
        vs = ring(a, r_out) + ring(b, r_out) + ring(b, r_in) + ring(a, r_in)
        fs = [(k * n + i, k * n + (i + 1) % n, ((k + 1) % 4) * n + (i + 1) % n, ((k + 1) % 4) * n + i) for k in range(4) for i in range(n)]
        self.poly(vs, fs, mat, **kw)

    def quad(self, p, mat, **kw):
        self.poly(p, [tuple(range(len(p)))], mat, **kw)

    def extrude(self, outline, lo, hi, mat, inset=0, axis="x", **kw):
        """A closed (a, b) outline pushed from lo to hi along an axis."""
        put = {"x": lambda a, b, t: (t, a, b), "y": lambda a, b, t: (a, t, b), "z": lambda a, b, t: (a, b, t)}[axis]
        n = len(outline)
        vs = [put(a, b, lo) for a, b in outline] + [put(a, b, hi) for a, b in outline]
        fs = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        self.poly(vs, fs, mat, **kw)

    def loft(self, sections, mat, close=True, **kw):
        n = len(sections[0]); vs = [p for s in sections for p in s]
        fs = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(len(sections) - 1) for i in range(n)]
        if close: fs += [tuple(range(n))[::-1], tuple(range((len(sections) - 1) * n, len(sections) * n))]
        self.poly(vs, fs, mat, **kw)

    def add(self, other, at=(0, 0, 0), yaw=0.0, mirror=False, scale=1.0):
        o = len(self.v); ca, sa = math.cos(yaw), math.sin(yaw)
        for x, y, z in other.v:
            x, y, z = x * scale, y * scale, z * scale
            if mirror: x = -x
            self.v.append((at[0] + x * ca - y * sa, at[1] + x * sa + y * ca, at[2] + z))
        self.f += [[o + i for i in (f[::-1] if mirror else f)] for f in other.f]
        self.m += other.m; self.t += other.t

    def mirrored(self):
        self.add(Mesh_copy(self), mirror=True)
        return self

    def object(self, name, fix=True):
        me = bpy.data.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        used = sorted(set(self.m)); remap = {u: i for i, u in enumerate(used)}
        for u in used: me.materials.append(material(NAMES[u]))
        me.polygons.foreach_set("material_index", [remap[m] for m in self.m])
        col = me.color_attributes.new("Tint", "FLOAT_COLOR", "CORNER")
        t = np.repeat(np.array(self.t), [len(f) for f in self.f])
        col.data.foreach_set("color", np.stack([t, t, t, np.ones_like(t)], 1).ravel())
        # box-projected UVs, one repeat every 4 m
        v = np.array(self.v); uv = me.uv_layers.new(name="UVMap"); out = []
        for f in self.f:
            p = v[f]; n = np.abs(np.cross(p[1] - p[0], p[-1] - p[0])); ax = int(np.argmax(n)); out.append(np.delete(p, ax, 1) / 4)
        uv.data.foreach_set("uv", np.concatenate(out).ravel())
        me.update()
        if fix:
            import bmesh
            bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        return ob


def Mesh_copy(m):
    c = Mesh(); c.v, c.f, c.m, c.t = list(m.v), list(m.f), list(m.m), list(m.t)
    return c


FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def text(name, body, size, loc, rot, mat="white", depth=0.0, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT"); cu.body = body; cu.size = size; cu.extrude = depth
    cu.align_x = align; cu.align_y = "CENTER"; cu.resolution_u = 3
    try: cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    except Exception: pass
    ob = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(ob)
    ob.location, ob.rotation_euler = loc, rot
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    out = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(out)
    out.location, out.rotation_euler = loc, rot
    bpy.data.objects.remove(ob); me.materials.clear(); me.materials.append(material(mat))
    c = me.color_attributes.new("Tint", "FLOAT_COLOR", "CORNER"); c.data.foreach_set("color", np.ones(len(c.data) * 4))
    return out


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def light(kind, loc, energy, color=(1, 1, 1), size=1.0, target=None, rot=None, size_y=None, spot=None):
    l = bpy.data.lights.new("L", kind); l.energy = energy; l.color = color
    if kind == "SUN": l.angle = size
    elif kind == "AREA":
        l.size = size
        if size_y: l.shape = "RECTANGLE"; l.size_y = size_y
    else: l.shadow_soft_size = size
    if spot: l.spot_size = spot; l.spot_blend = .5
    o = bpy.data.objects.new("L", l); bpy.context.scene.collection.objects.link(o); o.location = loc
    if target is not None: aim(o, target)
    elif rot: o.rotation_euler = rot
    return o


def aim(o, target):
    from mathutils import Vector
    o.rotation_euler = (Vector(target) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()


def render(path, cam, target, lens=35, size=(1600, 1000), samples=64, exposure=0.0, ortho=None, look="AgX - Medium High Contrast"):
    s = bpy.context.scene
    cd = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cd); s.collection.objects.link(co)
    co.location = cam; aim(co, target); cd.lens = lens; cd.clip_end = 1e6; cd.clip_start = .1
    if ortho: cd.type = "ORTHO"; cd.ortho_scale = ortho
    s.camera = co
    s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = samples
    s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = .03; s.cycles.sample_clamp_indirect = 4
    s.render.resolution_x, s.render.resolution_y = size
    s.view_settings.view_transform = "AgX"
    try: s.view_settings.look = look
    except Exception: pass
    s.view_settings.exposure = exposure
    s.render.image_settings.file_format = "PNG"; s.render.filepath = path
    bpy.ops.render.render(write_still=True)


def export(path, objects, joined=True):
    """Writes a .glb; joined puts everything in one mesh node called "body", which the ship framework expects."""
    if joined:
        copies = []
        for o in objects:
            c = o.copy(); c.data = o.data.copy(); bpy.context.scene.collection.objects.link(c); copies.append(c)
            if not c.data.uv_layers: c.data.uv_layers.new(name="UVMap")
        bpy.ops.object.select_all(action="DESELECT")
        for c in copies: c.select_set(True)
        bpy.context.view_layer.objects.active = copies[0]; bpy.ops.object.join(); b = copies[0]; b.name = b.data.name = "body"
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        export(path, [b], False); bpy.data.objects.remove(b); return
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", use_selection=True, export_yup=True,
                              export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_apply=True)
