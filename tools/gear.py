#!/usr/bin/env python3
"""Checks gear mods for Siegeworks before they are built. Usage: gear.py <HellForge> <gear folder>...

siegeworks itself checks the words of a gear.txt; this checks what only HellForge's own lists can tell: that nothing copies
a premium item, that every arm fits its mount and every seat an empty one, that what a round or blast sounds and looks like is loaded, that every new
gun has its model in hellforge-data.json, that the mod brings a package of its own, and that no two call-in codes get in each other's way."""
import json, re, shlex, sys
from pathlib import Path

KINDS = {"hurt": "DAMAGE", "blast": "EXPLOSION", "round": "PROJECTILE", "beam": "WEAPON_BEAM", "flight_plan": "BEHAVIOUR",
         "part": "ENTITY", "gun": "ITEM", "call": "STRATAGEM", "booster": "BOOSTER", "strike": None}
DROPS_MOST = 8
# The mounts the game leaves empty, for seats, from the entity data of game build 25480438.
EMPTY = {0x16474112801385B6: {2, 3, 4},                                            # Bastion. The Maelstrom has none
         0xCC21C7FFD3EBEFB9: {1, 2, 3, 4}, 0xE9CD1D0D118886AF: {1, 2, 3, 4},      # FRV, and the one of Super Earth's cities
         0x79E4B3D2DA5E45E3: {2, 3, 4}, 0xC2D449ECF7FACAB1: {2, 3, 4},            # Patriot, Emancipator
         0x75BE82ED8592A6B3: {1, 2, 3, 4}, 0xEF3A4136B21592CB: {1, 2, 3, 4}}      # Pelicans
MANNED = {0x0E977C49DB7604F9, 0xA970CBA66FBEAA11}  # guns with a seat of their own: the Heavy Machine Gun emplacement, called down and found on maps


def murmur(text):
    """The game's 64-bit name hash."""
    data, m, mask = text.encode(), 0xC6A4A7935BD1E995, (1 << 64) - 1
    h = len(data) * m & mask
    whole = len(data) // 8 * 8
    for i in range(0, whole, 8):
        k = int.from_bytes(data[i:i + 8], "little") * m & mask
        h = (h ^ (k ^ k >> 47) * m & mask) * m & mask
    if len(data) > whole:
        h = (h ^ int.from_bytes(data[whole:], "little")) * m & mask
    h = (h ^ h >> 47) * m & mask
    return h ^ h >> 47


class Game:
    """What HellForge's lists say about the game."""

    def __init__(self, forge):
        forge = Path(forge)
        header = (forge / "native/mod-sdk/hellforge_content.h").read_text()
        self.names = {m[1]: int(m[2], 0) for m in re.finditer(r"#define HF_(\w+)\s+\(?(0x[0-9A-Fa-f]+|\d+)", header)}
        refs = json.loads((forge / "mappings/references.json").read_text())
        sold = json.loads((forge / "data/paid-items.json").read_text())
        catalog = json.loads((forge / "mappings/catalog.json").read_text())
        paid = set(sold["paid"]) | {int(k) for k in sold["gated"]}
        self.sold_items = {n for n, v in catalog["items"].items() if int(v["id"], 0) in paid}
        self.sold_calls = set()
        for name, v in catalog["stratagems"].items():
            stable = re.search(r"stable id ([0-9a-f]{8})", v.get("note", ""))
            if stable and int(stable[1], 16) in sold["stratagems"]:
                self.sold_calls.add(int(v["id"], 0))
                self.sold_items.add(name)
        sold_entities = {int(v["id"], 0) for n, v in catalog["entities"].items() if self.sold(n)}
        weapons = refs["mountedWeapons"]
        self.mounts = {}
        for s in refs["mountSlots"]:
            self.mounts[(int(s["resource"], 0), s["slot"])] = {int(weapons[w]["resource"], 0) for w in s["allowed"]}
            if self.sold(s["vehicle"]):
                sold_entities |= {int(s["resource"], 0), int(weapons[s["default"]]["resource"], 0)}
        self.sold_entities = sold_entities
        self.rounds = {p["type"]: p for p in refs["projectiles"]}
        self.blasts = {e["type"]: e for e in refs["explosions"]}

    def sold(self, label):
        """Whether a label such as "GP-20 Ultimatum (impact)" is a premium item's."""
        return any(label == s or label.startswith((s + " ", s + "/")) for s in self.sold_items)


class Gear:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.id = json.loads((self.folder / "hellforge-mod.json").read_text())["id"]
        data = self.folder / "hellforge-data.json"
        self.data = json.loads(data.read_text()) if data.exists() else {"patches": []}
        self.items, self.holds, item = [], [], None
        for line in (self.folder / "gear.txt").read_text().splitlines():
            words = shlex.split(line, comments=True)
            if not words:
                continue
            if words[0] == "holds":
                self.holds += words[1:]
            elif words[0] in KINDS:
                item = {"kind": words[0], "key": words[1], "base": words[2] if len(words) > 2 else None, "lines": []}
                self.items.append(item)
            elif item:
                item["lines"].append(words)


def check(game, gear):
    bad = []
    keys = {i["key"]: i for i in gear.items}

    def value(word, kind):
        """The game's id behind a word, or None for one of the file's own."""
        if word.startswith("@"):
            return None
        if word[0].isdigit():
            return int(word, 0)
        return game.names.get(word, game.names.get(f"{kind}_{word}"))

    def refuse(item, text):
        bad.append(f"{gear.folder.name}: {item['key']}: {text}")

    loaded = {value(w, "PACKAGE") for w in gear.holds}
    units = {}
    for patch in gear.data["patches"]:
        loaded |= {int(a, 16) for a in patch.get("archives", [])}
        for r in patch["resources"]:
            if r.get("type") == "unit":
                units[r["name"]] = (int(r["copy"], 0), len(patch.get("archives", [])))
    used = set()
    for item in gear.items:
        kind, base = item["kind"], item["base"] and value(item["base"], KINDS[item["kind"]])
        used |= {w[1:] for words in item["lines"] for w in words[1:] if w.startswith("@")}
        uses = [("PROJECTILE", w[1]) for w in item["lines"] if w[0] in ("fires", "looks")] + [("PROJECTILE", w[2]) for w in item["lines"] if w[0] == "swap"]
        uses += [("EXPLOSION", w[1]) for w in item["lines"] if w[0] in ("hits", "ends")] + [("EXPLOSION", w[8]) for w in item["lines"] if w[0] == "stage" and w[7] == "blast"]
        uses += [("ENTITY", w) for words in item["lines"] if words[0] == "drops" for w in words[1:] if w != "-"] + [("ENTITY", w[2]) for w in item["lines"] if w[0] in ("mount", "seat", "take")]
        uses += [("ITEM", w[1]) for w in item["lines"] if w[0] in ("needs", "sounds")] + [(KINDS[kind], item["base"])] * (base is not None)
        for what, word in uses:
            v = value(word, what)
            if v is None:
                continue
            label = game.rounds.get(v, {}) if what == "PROJECTILE" else game.blasts.get(v, {})
            owners = label.get("owners") or [label.get("label", "")]
            if what == "ENTITY" and v in game.sold_entities or what == "STRATAGEM" and v in game.sold_calls or what == "ITEM" and any(
                    game.names.get(n) == v and n[5:] in {re.sub(r"[ /]", "_", re.sub(r"[-.&()']", "", s)).upper() for s in game.sold_items} for n in game.names if n.startswith("ITEM_")):
                refuse(item, f"{word} is a premium item, so nothing may be made from it")
            if what in ("PROJECTILE", "EXPLOSION") and all(game.sold(o) for o in owners):
                refuse(item, f"{what.lower()} {word} belongs to {owners[0]}, a premium item")
            packages = [label["package"]] if label.get("package") else label.get("packages", [])
            if what in ("PROJECTILE", "EXPLOSION") and kind != "strike" and packages and not any(int(p, 0) in loaded for p in packages):
                refuse(item, f"{what.lower()} {word} needs package {packages[0]}, which is not held")
        if kind == "gun":
            entity = game.names.get("ENTITY_" + item["base"].removeprefix("ITEM_"))
            copy, archives = units.pop(f"{gear.id}/{item['key']}", (None, 0))
            if copy is None or copy != entity or not archives:
                refuse(item, "its model is not in hellforge-data.json, or is another gun's")
        for words in item["lines"]:
            if words[0] == "seat":
                if int(words[1]) not in EMPTY.get(base, ()):
                    refuse(item, f"slot {words[1]} is not one the game leaves empty, so it cannot take a seat")
                if value(keys[words[2][1:]]["base"], "ENTITY") not in MANNED:
                    refuse(item, f"{words[2]} has no seat of its own")
            if words[0] != "mount":
                continue
            arm = keys[words[2][1:]] if words[2].startswith("@") else None
            weapon = value(arm["base"] if arm else words[2], "ENTITY")
            fits = game.mounts.get((base, int(words[1])))
            if fits is not None and weapon not in fits:
                refuse(item, f"{words[2]} does not fit slot {words[1]}")
            if fits is None and base not in (game.names["ENTITY_PELICAN_TRANSPORT"],):
                refuse(item, f"nothing is known of slot {words[1]}")
    for item in gear.items:
        if item["key"] not in used and item["kind"] not in ("call", "gun", "booster") and not any(w[0] == "after" for w in item["lines"]):
            refuse(item, "nothing uses it")
    if not any("package" in p for p in gear.data["patches"]):
        bad.append(f"{gear.folder.name}: hellforge-data.json has no package of the mod's own, and HellForge shows siegeworks only mods that have one")
    bad += [f"{gear.folder.name}: the model {u} belongs to no gun" for u in units]
    return bad


def main(forge, folders):
    game, all_gear = Game(forge), [Gear(f) for f in folders]
    bad = [b for g in all_gear for b in check(game, g)]
    codes = [(w[1], i["key"]) for g in all_gear for i in g.items for w in i["lines"] if w[0] == "code"]
    for n, (a, first) in enumerate(codes):
        bad += [f"the codes of {first} and {second} get in each other's way" for b, second in codes[n + 1:] if a.startswith(b) or b.startswith(a)]
    print("\n".join(bad) or "gear ok: " + ", ".join(f"{g.id} {len(g.items)} items" for g in all_gear))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]) if len(sys.argv) > 2 else __doc__)
