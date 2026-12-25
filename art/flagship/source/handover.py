"""Turns the room models into the ship framework's art folder: models, solids, lamps and one plain texture set per material."""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.argv = ["x"]
import types
bpy_stub = types.ModuleType("bpy"); sys.modules.setdefault("bpy", bpy_stub)
from kit import MATS

shutil.rmtree(out, ignore_errors=True); (out / "textures").mkdir(parents=True)
used = set()
for g in sorted(src.glob("deck-*.glb")):
    shutil.copy(g, out / (g.stem[5:] + ".glb"))
    b = g.read_bytes(); n = int.from_bytes(b[12:16], "little"); used |= {m["name"] for m in json.loads(b[20:20 + n])["materials"]}
solids = json.loads((src / "solids.json").read_text())
(out / "solids.json").write_text(json.dumps([{k: s[k] for k in ("center", "half", "yaw", "pitch")} for r, v in solids.items() if r != "standins" for s in v]))
by_room = {}
for l in json.loads((src / "lamps.json").read_text()): by_room.setdefault(l["room"], []).append(l)
lamps = []   # the framework takes 256 at most: an equal share for each room, spread evenly
for v in by_room.values():
    v.sort(key=lambda l: (l["at"][1], l["at"][0])); n = min(256 // len(by_room), len(v)); lamps += [v[i * len(v) // n] for i in range(n)]
(out / "lamps.json").write_text(json.dumps([l["at"] for l in lamps]))
rng = np.random.default_rng(3); N = 512
low = np.asarray(Image.fromarray((rng.random((16, 16)) * 255).astype("uint8")).resize((N, N), Image.BICUBIC), float) / 255 - .5
grain = rng.random((N, N)) - .5
yy, xx = np.mgrid[0:N, 0:N]
scratch = np.zeros((N, N))
for _ in range(60):
    y, x, l = rng.integers(0, N), rng.integers(0, N), rng.integers(10, 90); scratch[y, np.arange(x, x + l) % N] = rng.random() * .5
for name in sorted(used):
    hexa, metal, rough, emit = MATS[name]; c = np.array([int(hexa[i:i + 2], 16) for i in (0, 2, 4)], float)
    k = 0 if emit else 1
    shade = 1 + k * (low * .16 + grain * .05 + scratch * .18)
    dirt = k * np.clip((low + grain * .12 - .06) * 2.2, 0, .5)[..., None]   # soot in the low patches, as in the mockup pictures
    a = np.clip(c * shade[..., None] * (1 - dirt) + np.array([40, 34, 28.]) * dirt, 0, 255).astype("uint8"); r = np.clip(rough + k * (low * .18 - scratch * .15), .05, 1)
    Image.fromarray(a).save(out / "textures" / f"{name}_albedo.png")
    Image.fromarray(np.stack([np.full((N, N), metal * 255), r * 255, np.full((N, N), 255.)], -1).astype("uint8")).save(out / "textures" / f"{name}_mra.png")
    Image.fromarray(np.full((N, N, 3), (128, 128, 255), "uint8")).save(out / "textures" / f"{name}_normal.png")
print(len(used), "materials", len(lamps), "lamps", sum(len(v) for v in solids.values()), "solids")
