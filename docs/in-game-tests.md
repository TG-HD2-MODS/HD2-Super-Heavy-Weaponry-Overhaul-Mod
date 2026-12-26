# Tests to do in the game

The ship has had its first run in the game. The gear loads too; it was tried once, with the models of normal gear.

## The ship: what has been seen in the game

**2026-12-25, Shipyard Build 3, Drill Hall Build 3, Flagship Build 8.** The player's words: "all 3 work really well". The logs of that run show:

- The SHIPS tab opened over Ship Management and opened the ship menu. F4 opened it too.
- Drill Hall: its room, 10 solid boxes and 9 lamps up in 0.1 seconds, and all nine stations moved aboard. Three menus opened there, the armory's among them.
- Flagship: 16 rooms, 372 solid boxes and 240 lamps up in 0.6 seconds, flown twice, once straight from the Drill Hall.
- Going back put all nine stations back and took all 628 units away. No errors and no crash.
- The Pelican was missing: HellForge would not load the package its model is in. Shipyard Build 4 asks the game for it instead.
- The galactic map, opened from a new ship, took the camera down to the map on the old bridge. Shipyard Build 5 brings the new ship down around the map while it is open and takes the old one out of sight.
- The Buzzard was missing because the Buzzard Port mod was not switched on.

**2026-12-25, Shipyard Build 6, Flagship Build 10.** The game crashed five seconds after the player was aboard. The cause was Shipyard's list of the units in the ship's world (`survey:`): some of the game's units have no place, and asking one for it crashed the game. Fixed in Build 7. Up to there the log shows all 16 rooms, 509 solid boxes, 16 glows and 240 lamps up in about a second, the stations moved, and the Pelican, Eagle One and the Buzzard in the hangar.

**2026-12-25, Shipyard Build 7, Flagship Build 10.** Eight minutes, closed normally, no crash. The log shows:

- All 16 rooms with 16 glows and 240 lamps up twice, and the three aircraft in the hangar.
- About 115 to 125 frames a second aboard, worked out from HellForge's own once-a-frame counts. Short stutters would not show in that.
- The galactic map opened and closed three times from the Flagship, 1,513 units of the old ship sunk and put back each time. An operation was chosen there. No mission was launched.
- The list of units came out: 5,337 of 476 kinds. The hull is `content/env_ship/hangar/se_destroyer_shiphub` (E16FE7E3D573D361) at 0 0 20, one of it, with `shiphub_collision` at 7.5 -4 14 and its support cannons as units of their own. Crew, weapons, stratagem props and parked vehicles were not among the units that were sunk.
- Bug: from the hellpods below, "Go back up" failed five times in 7.5 seconds, and the ship was put away. Picking it again worked. The log does not say why. Three of the five tries fell while Shipyard's menu was open. Build 8 does not try while a menu is open, tries for longer and logs where the player is.
- The player asked for a larger war table of the Flagship's own, in the place of the made-up one on the bridge. Shipyard Build 8 and Flagship Build 11.

## The ship: next test, about ten minutes

With Shipyard Build 8, Flagship Build 11 and Buzzard Port switched on.

1. The large war table on the bridge. Is the planet's hologram over it, large, and is the game's small table gone? Can you use it from every side? Open the map, look around, zoom out, pick a planet, close it. Does the map fit the table, does the camera glide there and back smoothly, is anything of the old bridge left in view, and is the light in the room the same? Once more on the Drill Hall, which has the game's own table. The log has `table:`, `map:` and `map survey:` lines with the camera's place and timing.
2. Walk to the hangar. Are the Pelican, Eagle One and the Buzzard there, the right way up, on the floor and inside their 29 by 29 m places? The log names each one.
3. Stand on a hellpod's place, go down, launch a mission, come back. Are you brought aboard again?
4. On that mission, call the three orbital strikes: look, damage, spread.
5. Look through the glass strips in the floor of the hellpod bay and the bridge. Can you see through them, and is a planet visible under the rooms? If they look solid, the tiles go back in.
6. Is the Flagship still owned after the game has been closed and started again?
7. Walk through all 16 finished rooms. Are the screens lit, the glass see-through and the holograms there? Is anything in the way that you cannot see, or can you walk through something you do see? Does the frame rate hold, the hangar and the gun decks above all? The rooms are 2.6 million triangles and about 372 MB on the graphics card. The log counts the glows that came up, 16 of 16.
8. Later: switch hellpods to moved aboard and launch once more. The launch scene is the part most likely to look wrong.

The log also has a `frame rate:` line for every 15 seconds aboard, with where the player was.

## The gear, first test

Separate from the ship. Siegeworks and Super Heavy Gear only.

First, the models, new in Siegeworks Pre-Release Build 5 and Super Heavy Gear Pre-Release Build 7. (Super Heavy Gear Build 5 never loaded: it asked for animations under names the game does not have.)

- Guns: is it our model, in the armory and in the hands? Do both hands sit on it, does aiming look over its rail, does the flash come from the tip of its barrel? Reload once: the box, drum and shells should move with the hands, and the Sawn-Off should break open.
- Mechs: do the legs walk without sliding apart (the Bulwark has four), do the arms aim, does the flash come from the barrels? Do the miniguns spin, does the Grasshopper's drum turn when 1 or 2 is pressed, and do its flames show only while it jumps?
- Tanks: do the wheels and tracks turn, does the turret sit on its ring, do the barrels go up and down without leaving it?
- Dropship: do the engines tilt together, does the flame come out of the front pair, do the claws let go, do the chin guns hang under the nose and aim?
- Emplacements: is the gunner in the seat with the hands on the grips? Mortar: does the tube tip and kick?
- Packs: does the Ammo Hauler lose its outer boxes as well when it hands out ammo?

1. Start the game, go to the ship and stop there. The log of Siegeworks should say how many things were added, with no `NOT` and no `REFUSED`. This one step tells the most: whatever HellForge refuses is named with its reason.
2. Is the heading SUPER HEAVY on the stratagem screen, and are the guns and grenades in the armory?
3. A mission with the hand cannon, the cluster grenade, the shoulder tank cannon and the Spinal Lance. Do the magazines hold 4, do the bomblets scatter, does the line lie straight ahead of the throw?
4. The Bulwark mech: does key 1 change the shell, does each round leave with the right blast, do the legs stop?
5. The Grasshopper mech: does Space lift it, how high, does it land on its feet, do 1 and 2 swap?
6. The Phalanx and the dropship. Then the shield wall: does it stop you, an enemy, a bullet?
7. The Land Fortress, best with a friend at the wheel:
   - Do three guns stand on the decks, one facing left, one right, one back? The log says `seat ready` for each, and how far off it was.
   - Can you reach the prompt of each gun from the deck or the ground, get in, aim and fire, and get out again?
   - Drive with someone on a gun. Do gun and gunner come along, and does the tank still move and steer as it should?
   - Does firing past the hull hurt the tank? What happens to the guns and the gunner when the tank blows up?

HellForge refuses all new stratagems together if one of them copies something players cannot pick. If the whole heading is missing, the log names the reason, and `off.txt` leaves that one out.

If the game closes at the start, leave pieces out with `off.txt` (see the Siegeworks README), mechs first.

## Checks to make from the logs of that test

- The purchase ids in the profile are 1401366435 (the 200 medals) and 1516339137 (the 60 super samples).
- A profile with everything unlocked owns the ship.
- The strikes' codes don't clash with a stratagem of the game (chosen from memory).

## Needs the game's files

- **The ship from outside.** The hull model is finished. The unit it has to take the place of is `content/env_ship/hangar/se_destroyer_shiphub` (E16FE7E3D573D361), found in the game on 2026-12-25. The `outside` word in ship.txt is read but does nothing yet.
- Reading the game's ship level (the hall test's other route), only if the rooms by code don't hold up.

## Needs a second player

- The host's ship is shown to a friend, also one who hasn't bought it and one who joins late.
- Stations and hellpods moved by the host are seen in the same place by the friend.

## Needs a decision or a mod by others

- Eight players: the flagship has eight places. Working pods five to eight need Complex Operations, and more than four players need the 8 Player Mod on everyone's PC. Neither has been tried with Shipyard.

