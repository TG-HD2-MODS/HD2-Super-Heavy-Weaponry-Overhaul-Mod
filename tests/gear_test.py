"""tools/gear.py has to notice each of these mistakes. Usage: gear_test.py <HellForge>."""
import shutil, sys, tempfile
from pathlib import Path
root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "tools"))
import gear

game = gear.Game(sys.argv[1])
MISTAKES = [("part minigun_mech EXO45_PATRIOT_EXOSUIT", "part minigun_mech EXO51_LUMBERER_EXOSUIT", "premium"),
            ("gun hand_cannon P2_PEACEMAKER", "gun hand_cannon P4_SENATOR", "premium"),
            ("call mortar380_call AM12_MORTAR_SENTRY", "call mortar380_call AFLAM40_FLAME_SENTRY", "premium"),
            ("round belt_ap 241", "round belt_ap 314", "premium"),
            ("  mount 0 @minigun_arm", "  mount 0 @siege_gun", "does not fit slot 0"),
            ("  seat 2 @fortress_left", "  seat 1 @fortress_left", "leaves empty"),
            ("part fortress_rear 0xA970CBA66FBEAA11", "part fortress_rear 0x439F9E65C18567DA", "no seat of its own"),
            ("holds PACKAGE_PELICAN_GUNSHIP", "round spare 312", "not held"),
            ("round belt_ball 241", "round belt_ball 241\nround lonely 241", "nothing uses it")]
bad = 0
unlisted = gear.Gear(root / "gear/siege-burner")
unlisted.data = {"patches": []}
if not any("package of the mod's own" in b for b in gear.check(game, unlisted)):
    bad += 1
    print("NOT NOTICED: a mod without a package")
for old, new, says in MISTAKES:
    with tempfile.TemporaryDirectory() as d:
        copy = Path(d) / "gear"
        shutil.copytree(root / "gear/super-heavy", copy)
        text = (copy / "gear.txt").read_text()
        assert text.count(old) >= 1, old
        (copy / "gear.txt").write_text(text.replace(old, new, 1))
        if not any(says in b for b in gear.check(game, gear.Gear(copy))):
            bad += 1
            print(f"NOT NOTICED: {new}")
print(f"gear check: {len(MISTAKES) + 1 - bad} of {len(MISTAKES) + 1} mistakes noticed")
sys.exit(bad > 0)
