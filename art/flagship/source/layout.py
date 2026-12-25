"""The flagship's deck plan. Meters, Z up, +Y toward the bow, origin on the floor at the bridge's aft door."""
import json, sys

ROOMS = {  # name: x0, x1, y0, y1, floor z, ceiling height (clear inside sizes)
    "bridge":      (-20, 20,    0,   36,  0, 14),
    "concourse":   (-12, 12,  -90,    0,  0, 16),
    "armory":      (-46, -14, -40,   -8,  0, 10),
    "engineering": (14, 46,   -40,   -8,  0, 14),
    "barracks":    (-46, -14, -84,  -52,  0, 10),
    "trophy_hall": (14, 46,   -84,  -52,  0, 10),
    "hellpod_bay": (-28, 28, -146,  -92, -4, 22),
    "hangar":      (-45, 45, -270, -150, -4, 28),
    "gun_deck_port": (-70, -48, -262, -158, -4, 14),
    "gun_deck_starboard": (48, 70, -262, -158, -4, 14),
    "briefing":    (-62, -22,  -4,   36,  0, 12),
    "war_council": (22, 62,    -4,   36,  0, 12),
    "firing_range": (-96, -48, -40,  -8,  0, 10),
    "cryo_bay":    (-92, -48, -84,  -52,  0, 10),
    "workshop":    (48, 92,   -40,   -8,  0, 12),
    "broadcast":   (48, 92,   -84,  -52,  0, 12),
}
DOORS = [  # from, to, center x, y, floor z, width, height, wall runs along
    ("bridge", "concourse", 0, 0, 0, 8, 6, "x"),
    ("concourse", "armory", -13, -24, 0, 8, 6, "y"),
    ("concourse", "engineering", 13, -24, 0, 8, 6, "y"),
    ("concourse", "barracks", -13, -68, 0, 8, 6, "y"),
    ("concourse", "trophy_hall", 13, -68, 0, 8, 6, "y"),
    ("concourse", "hellpod_bay", 0, -91, 0, 14, 8, "x"),
    ("hellpod_bay", "hangar", 0, -148, -4, 16, 9, "x"),
    ("hangar", "gun_deck_port", -46.5, -210, -4, 10, 6, "y"),
    ("hangar", "gun_deck_starboard", 46.5, -210, -4, 10, 6, "y"),
    ("bridge", "briefing", -21, 2.8, 0, 4, 4.4, "y"),
    ("bridge", "war_council", 21, 2.8, 0, 4, 4.4, "y"),
    ("armory", "firing_range", -47, -24, 0, 8, 6, "y"),
    ("barracks", "cryo_bay", -47, -68, 0, 8, 6, "y"),
    ("engineering", "workshop", 47, -24, 0, 8, 5, "y"),
    ("trophy_hall", "broadcast", 47, -68, 0, 8, 6, "y"),
]
STATIONS = {  # each station's middle, floor level
    "spawn": (0, 4, 0), "war_table": (0, 15, 0), "armory": (-30, -24, 0),
    "ship_management": (30, -14, 0), "stratagem_loadout": (0, -103, -4),
}
STAND = {  # where the player stands to use it
    "war_table": (0, 10.8, 0), "armory": (-27.8, -24, 0), "ship_management": (30, -12.4, .25), "stratagem_loadout": (0, -104.8, -4),
}
PARKING = {  # clear spots in the hangar: center, heading (0 = nose to the bow), clear width, length, height
    "pelican": ((23, -181, -4), 180, 29, 29, 20), "eagle_1": ((-23, -181, -4), 180, 29, 29, 20),
    "buzzard": ((-23, -239, -4), 180, 29, 29, 20), "spare": ((23, -239, -4), 180, 29, 29, 20),
}
HELLPODS = [(sx * 11, y, -4) for y in (-110, -119, -128, -137) for sx in (-1, 1)]

if __name__ == "__main__":
    json.dump({"units": "meters, Z up, +Y to the bow, origin on the floor at the bridge's aft door",
               "rooms": {k: dict(zip(("x0", "x1", "y0", "y1", "floor", "height"), v)) for k, v in ROOMS.items()},
               "doors": [dict(zip(("from", "to", "x", "y", "floor", "width", "height", "wall_along"), d)) for d in DOORS],
               "stations": STATIONS, "stand": STAND, "parking": {k: dict(zip(("at", "heading", "width", "length", "height"), v)) for k, v in PARKING.items()}, "hellpods": HELLPODS}, open(sys.argv[1], "w"), indent=1)
