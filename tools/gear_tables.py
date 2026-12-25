#!/usr/bin/env python3
"""Writes the tables that let a gear.txt use HellForge's own names. Usage: gear_tables.py <HellForge> <out file>.

Fields come from the SDK's component records (WeaponMagazine.capacity), names from its content list (ITEM_R63_DILIGENCE).
The file is made at every build and never kept: it always fits the SDK the mod is built with."""
import re, sys
from pathlib import Path

SKIP = {"FALSE", "TRUE"}


def fields(text):
    """[(component, field, how many)] of every single value or array of values a mod can set."""
    out = []
    for m in re.finditer(r"typedef struct Hf(\w+)\s*\{(.*?)\n\} Hf\1;", text, re.S):
        body = re.sub(r"/\*.*?\*/", "", m[2], flags=re.S)
        for name, count in re.findall(r"\b\w+\s+(\w+)(?:\[(\d+)\])?\s*;", body):
            if re.search(rf"#define HF_TYPE_{m[1]}_{name} HF_TYPE_\w+", text) and f"#define Hf{m[1]}_INFO" in text:
                out.append((m[1], name, int(count or 0)))
    return sorted(set(out), key=lambda f: f"{f[0]}.{f[1]}")


def names(text):
    found = re.findall(r"#define HF_((?:ENTITY|ITEM|DAMAGE|EXPLOSION|PROJECTILE|STRATAGEM|BOOSTER|TRAIT|CATEGORY|BEAM|WEAPON_BEAM|BEHAVIOUR|PACKAGE|TAG|STATUS)_\w+)\s+\(?(?:0x[0-9A-Fa-f]+|\d+)", text)
    return sorted(set(found) - SKIP)


def main(forge, out):
    sdk = Path(forge) / "native/mod-sdk"
    known = fields((sdk / "hellforge_components.h").read_text())
    named = names((sdk / "hellforge_content.h").read_text() + (sdk / "hellforge_mod.h").read_text())
    lines = ["/* Made by tools/gear_tables.py. */", "const FieldName kFields[] = {"]
    for c, f, n in known:
        at = f"HF_FIELD_AT({c}, {f}, 0)" if n else f"HF_FIELD({c}, {f})"
        lines.append(f'    {{"{c}.{f}", {at}, sizeof(Hf{c}), {n or 1}}},')
    lines += ["};", "const int kFieldCount = sizeof kFields / sizeof kFields[0];", "const ConstName kNames[] = {"]
    lines += [f'    {{"{n}", (uint64_t)HF_{n}}},' for n in named]
    lines += ["};", "const int kNameCount = sizeof kNames / sizeof kNames[0];", ""]
    Path(out).write_text("\n".join(lines))
    print(f"tables: {len(known)} fields, {len(named)} names")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
