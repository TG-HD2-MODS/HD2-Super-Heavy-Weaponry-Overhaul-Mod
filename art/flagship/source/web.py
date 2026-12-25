"""Small .glb files for the phone page: 16-bit positions, color per corner, no normals (the page shades flat)."""
import json, struct, sys
from kit import *


def write(path, nodes):
    blob, views, acc, meshes, gn = bytearray(), [], [], [], []
    mats = [{"name": "lit", "pbrMetallicRoughness": {"metallicFactor": .35, "roughnessFactor": .55}, "doubleSided": True}, {"name": "glow", "extensions": {"KHR_materials_unlit": {}}, "doubleSided": True},
            {"name": "clear", "alphaMode": "BLEND", "pbrMetallicRoughness": {"baseColorFactor": [1, 1, 1, .22], "metallicFactor": 0, "roughnessFactor": .1}, "doubleSided": True}]
    def add(a, target, comp, kind, stride=None, norm=False, mm=None):
        blob.extend(b"\0" * (-len(blob) % 4)); v = {"buffer": 0, "byteOffset": len(blob), "byteLength": a.nbytes, "target": target}
        if stride: v["byteStride"] = stride
        views.append(v); blob.extend(a.tobytes()); d = {"bufferView": len(views) - 1, "componentType": comp, "count": len(a) if kind != "SCALAR" else a.size, "type": kind}
        if norm: d["normalized"] = True
        if mm is not None: d["min"], d["max"] = mm
        acc.append(d); return len(acc) - 1
    tris = 0
    for name, obs in nodes:
        P, C, K = [], [], []
        for o in obs:
            me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles)
            li = np.empty(n * 3, int); me.loop_triangles.foreach_get("loops", li); mi = np.empty(n, int); me.loop_triangles.foreach_get("material_index", mi)
            vi = np.empty(len(me.loops), int); me.loops.foreach_get("vertex_index", vi); co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
            M = np.array(o.matrix_world); co = co @ M[:3, :3].T + M[:3, 3]
            t = np.empty(len(me.loops) * 4); me.color_attributes["Tint"].data.foreach_get("color", t); t = t.reshape(-1, 4)[li, 0]
            names = [m.name for m in me.materials]; base = np.array([lin(MATS[k][0]) for k in names]); kind = np.array([2 if k in ("glass", "forcefield") else 1 if MATS[k][3] else 0 for k in names])
            m3 = np.repeat(mi, 3); P.append(co[vi[li]]); C.append(base[m3] * np.minimum(t, 1.2)[:, None]); K.append(kind[m3])
        P, C, K = np.concatenate(P), np.concatenate(C), np.concatenate(K); P = P[:, [0, 2, 1]] * [1, 1, -1]   # Y up
        lo, hi = P.min(0), P.max(0); s = (hi - lo).max(); prims = []
        for k in range(3):
            q = K == k
            if not q.any(): continue
            p = np.round((P[q] - lo) / s * 65535).astype(np.uint16); c = np.round(np.clip(C[q], 0, 1) ** (1 / 1) * 255).astype(np.uint8)
            row = np.concatenate([p.view(np.uint8).reshape(-1, 6), c], 1); u, idx = np.unique(row.view([("", np.uint8)] * 9), return_inverse=True); u = u.view(np.uint8).reshape(-1, 9)
            pp = np.zeros((len(u), 4), np.uint16); pp[:, :3] = np.ascontiguousarray(u[:, :6]).view(np.uint16).reshape(-1, 3); cc = np.full((len(u), 4), 255, np.uint8); cc[:, :3] = u[:, 6:]
            a = {"POSITION": add(pp, 34962, 5123, "VEC3", 8, True, ([0, 0, 0], (pp[:, :3].max(0) / 1).astype(int).tolist())), "COLOR_0": add(cc, 34962, 5121, "VEC4", 4, True)}
            ix = idx.ravel(); ix = ix.astype(np.uint16 if len(u) < 65535 else np.uint32); prims.append({"attributes": a, "indices": add(ix, 34963, 5123 if ix.dtype == np.uint16 else 5125, "SCALAR"), "material": k}); tris += len(ix) // 3
        meshes.append({"primitives": prims}); gn.append({"name": name, "mesh": len(meshes) - 1, "translation": lo.tolist(), "scale": [float(s)] * 3})
    blob.extend(b"\0" * (-len(blob) % 4))
    j = json.dumps({"asset": {"version": "2.0"}, "extensionsUsed": ["KHR_mesh_quantization", "KHR_materials_unlit"], "extensionsRequired": ["KHR_mesh_quantization"], "scene": 0, "scenes": [{"nodes": list(range(len(gn)))}], "nodes": gn, "meshes": meshes, "materials": mats, "accessors": acc, "bufferViews": views, "buffers": [{"byteLength": len(blob)}]}, separators=(",", ":")).encode()
    j += b" " * (-len(j) % 4)
    open(path, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(j) + len(blob)) + struct.pack("<II", len(j), 0x4E4F534A) + j + struct.pack("<II", len(blob), 0x004E4942) + bytes(blob))
    print(path, tris, "triangles")


if __name__ == "__main__":
    out = sys.argv[1]
    if "decks" not in sys.argv:
      reset(); import exterior
      ex = exterior.objects(); gun = exterior.gun_object(); gun.location = (0, 0, 0)
      d = exterior.destroyer().object("sd"); d.location = (1000, 1300, -40); extra = [d]
      for loc in ((1080, 760, 80), (-900, 1500, 60), (-1050, 500, -90)):
          c = d.copy(); bpy.context.scene.collection.objects.link(c); c.location = loc; extra.append(c)
      bpy.context.view_layer.update(); write(out + "/outside.glb", [("flagship", ex), ("destroyers", extra), ("bowgun", [gun])])
      export(out + "/flagship-bow-gun.glb", [gun])
      export(out + "/flagship-hull.glb", ex); gun.location = exterior.PIVOT; bpy.context.view_layer.update(); export(out + "/flagship-outside.glb", ex + [gun])
    if "outside" in sys.argv: sys.exit()   # the deck colors are kit.py's own: build decks in a run that has not loaded exterior.py
    reset(); import interior
    obs, ce, tx, xs = interior.build(); bpy.context.view_layer.update()
    write(out + "/decks.glb", [("rooms", list(obs.values()) + tx), ("ceilings", list(ce.values())), ("extras", list(xs.values()))])
