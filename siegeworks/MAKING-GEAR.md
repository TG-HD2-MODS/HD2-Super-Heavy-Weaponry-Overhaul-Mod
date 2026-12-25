# Making gear for Siegeworks

A set of gear is a HellForge mod of three files and no code:

| File | |
|---|---|
| `hellforge-mod.json` | the manifest, with `"requires": { "tg.siegeworks": {} }` |
| `gear.txt` | the gear, explained below |
| `hellforge-data.json` | a package of the mod's own, and a copy of the model of each gun it adds |

**The package is needed even if it holds nothing useful.** HellForge only shows a mod to other mods when it has code, stats or a package of its own. [Siege Burner](../gear/siege-burner/hellforge-data.json) is the smallest example.

Check it with `python3 tools/gear.py <HellForge source folder> <your folder>`. Siegeworks checks the words again when the game starts and refuses the whole file if one is wrong, naming the line.

## How gear.txt reads

```
heading "MY GEAR" 50

hurt big_hurt 445 1.3
blast big_blast 176
  damage @big_hurt
  radius 5 11 16
round big_shell 13
  hits @big_blast
```

- A line opens an item: its kind, a name of your own (small letters, digits and `_`) and what it copies. The lines after it say what is different. Indenting is only for the eye.
- `@name` is another item **above** it in the file.
- Everything else is one of the game's: a number, `0x...`, or HellForge's name for it, such as `TD220_BASTION_MK_XVI`. The names are in HellForge's `hellforge_content.h`, without the `HF_ENTITY_` in front.
- `#` starts a comment. Text with spaces goes in `"..."`.
- Copy free gear only. HellForge shows what is built on a premium item only to its owners, and `gear.py` refuses it.

## At the top of the file

| Line | |
|---|---|
| `heading TEXT ORDER` | the heading on the stratagem screen. Sets with the same text share one |
| `models PACKAGE` | your package with the models `wears` uses |
| `holds PACKAGE...` | the game's packages your rounds, blasts and arms come from, kept loaded so they are seen and heard. `gear.py` says which are missing |

## The kinds of item

| Kind | Copies | Its own words |
|---|---|---|
| `hurt NAME DAMAGE SCALE` | a kind of damage, times a number | |
| `blast NAME EXPLOSION` | a blast | `damage`, `radius FULL OUTER SHOCKWAVE` |
| `round NAME PROJECTILE` | a round | `damage`, `hits BLAST`, `ends BLAST` (when it runs out), `looks ROUND`, `title` |
| `beam NAME BEAM` | a beam | `damage`, `size WIDTH LENGTH` |
| `flight_plan NAME BEHAVIOUR` | how an aircraft or its gun acts | `flight HOLD ORBIT_RADIUS ORBIT_HEIGHT FACE_TARGET BURST AIM_HEIGHT ROUNDS` |
| `part NAME ENTITY` | anything that is no hand weapon: vehicles, arms, sentries, backpacks, support weapons, hellpod racks | below |
| `gun NAME ITEM` | a primary, secondary or grenade for the armory | `fires ROUND`, `sounds ITEM`, and below |
| `call NAME STRATAGEM` | a stratagem | below |
| `booster NAME BOOSTER` | a booster | `title`, `about`, `icon`, `steady BLAST RECOIL` (what is left of blast damage and of recoil) |
| `strike NAME` | nothing: a strike on a timer | below |

`title`, `about` and `named` (the short name, such as `EXO-155`) go on guns and parts.

## Changing numbers

| Line | |
|---|---|
| `set FIELD VALUE` | the value itself, or an `@item` |
| `scale FIELD NUMBER` | the game's own value times the number |
| `take FIELD ENTITY` | the value another entity has |

A field is a record and its field, such as `WeaponMagazine.capacity`. The third of a row of values is `DamageInfo.armor_penetration.2`. All of them are in HellForge's `hellforge_components.h`. Use `scale` when you don't know the game's value.

## Words for guns and parts

| Line | |
|---|---|
| `mount SLOT PART` | puts an arm, turret or cannon on a vehicle |
| `seat SLOT PART NODE X Y Z TURN` | an extra seat: a manned gun on a slot the game leaves empty. See below |
| `beams BEAM` | the beam it fires |
| `flies PLAN` | an aircraft's flight plan, or how its gun aims |
| `model ENTITY` | the model of another entity, for aircraft. Ground vehicles ignore it |
| `clip N`, `spare N` | the most rounds in the magazine, and spare magazines. For guns whose magazine is a part the player picks, where no field sets it |
| `swap TEXT ROUND SECONDS COST` | a weapon this arm or gun changes to: the seconds between its shots and the rounds each one takes. Up to 5 |
| `swap_key KEY SECONDS` | the key, A to Z or 0 to 9, and how long changing takes |
| `brace SECONDS` | each shot of this arm holds its vehicle still that long |
| `jump UP FORWARD FUEL FILL` | jets: speeds in m/s, seconds of fuel, and seconds to fill up on the ground |
| `feeds METRES SECONDS SHARE TIMES` | fills up the gun of a player who stands close |
| `solid X Y Z WIDE DEEP HIGH TURN` | a solid box, in metres from its middle, put up once it stands still |
| `armor SHARE`, `slow SHARE` | for a backpack: what is left of the damage and of the sprint |
| `wears MODEL NODE X Y Z TURN SIZE` | a model of yours that moves with a node of it (`-` for the whole) |
| `untag TAG` | takes a tag of its base off, such as `NO_KILL_CREDIT` |
| `bare` | hides its own model, when yours is on |

Swapping changes the round, not the gun: give the arm the fastest rate of fire any of its weapons needs, and let `SECONDS` slow the others down. Keep the game's own weapon as the base of the arm, because the sound and muzzle flash stay.

## Extra seats

The number of seats a vehicle has is fixed in the game. A manned gun brings its own, so an extra seat is a manned gun that rides on the vehicle.

```
part left_gun 0xA970CBA66FBEAA11
part my_tank TD220_BASTION_MK_XVI
  seat 2 @left_gun attach -1.5 -1.7 2.05 90
```

- `0xA970CBA66FBEAA11` is the Heavy Machine Gun emplacement as it stands on maps, without a hellpod. Give each seat a part of its own, because its place is kept there.
- X is to the right, Y to the front and Z up, in metres from the node. TURN is in degrees to the left: 0 looks ahead, 90 left, -90 right, 180 back. Leave about 2 by 3 m for each gun.
- The node `attach` of the Bastion is in its middle, 1.16 m above the ground. Its roof is 2.05 m above that, from 1.2 to 4.5 m behind it and 2.1 m to each side.
- Empty slots: 2, 3 and 4 on the Bastion, the Patriot and the Emancipator, 1 to 4 on the FRV and the Pelicans. The Maelstrom has none.
- A vehicle with such seats and the guns on it can't hurt each other.
- The log says for each seat how far off it was and whether it was moved to its place.

## Words for a call

| Line | |
|---|---|
| `code URDDL` | 3 to 9 arrows. `gear.py` refuses two codes that start the same way |
| `cooldown SECONDS`, `uses N` | |
| `drops THING CARRIER` | what comes down and what brings it. A vehicle: `@my_mech PELICAN_TRANSPORT`. A hellpod: `@my_sentry 0x73F8498BFFDCF415`. An aircraft with nothing under it: `- @my_dropship` |
| `needs ITEM` | the item whose files it loads, for support weapons and backpacks |
| `runs STRIKE` | a strike of the file instead. Copy `ORBITAL_SMOKE_STRIKE`: other strikes still bring their own shells |
| `icon STRATAGEM` | the icon of another of the game's stratagems |
| `category`, `beacon`, `traits` | as the stratagem screen shows it |

## Words for a strike

| Line | |
|---|---|
| `stage START SHAPE A B COUNT EVERY WHAT WHICH` | from START seconds, COUNT times, EVERY seconds apart |
| `warn SECONDS TEXT` | a countdown on everyone's screen |
| `after BLAST` | it starts by itself where that blast of the file goes off |
| `sticks` | it rides on the enemy it started on |

| Shape | A | B |
|---|---|---|
| `point` | | |
| `scatter` | within this many metres | |
| `line` | length, straight away from the thrower | width |
| `across` | length, from side to side | width |
| `ring` | radius | how far off it |

WHAT is `blast`, `shell` (a round that falls from above) or `burn`, which sets a status on everyone within A metres, B strong.

A bomb that sticks is a grenade with a tiny blast of its own, and a strike `after` that blast that `sticks`. `bunker_buster` in [Super Heavy Gear](../gear/super-heavy/gear.txt) does this.
