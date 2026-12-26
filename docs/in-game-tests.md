# Tests to do in the game

The ship has had its first run in the game. The gear has not run yet.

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

## The ship: next test, about ten minutes

With Shipyard Build 7, Flagship Build 10 and Buzzard Port switched on.

1. Open the galactic map from the Flagship, look around, pick a planet, close it. Do the ship's own rooms stay around the map, is anything of the old bridge left in view, and are you back where you stood? Once more on the Drill Hall. The log says `map: open` with how many units of the old ship went out of sight, and `map: closed`.
2. Walk to the hangar. Are the Pelican, Eagle One and the Buzzard there, the right way up, on the floor and inside their 29 by 29 m places? The log names each one.
3. Stand on a hellpod's place, go down, launch a mission, come back. Are you brought aboard again?
4. On that mission, call the three orbital strikes: look, damage, spread.
5. Look through the glass strips in the floor of the hellpod bay and the bridge. Can you see through them, and is a planet visible under the rooms? If they look solid, the tiles go back in.
6. Is the Flagship still owned after the game has been closed and started again?
7. Walk through all 16 finished rooms. Are the screens lit, the glass see-through and the holograms there? Is anything in the way that you cannot see, or can you walk through something you do see? Does the frame rate hold, the hangar and the gun decks above all? The rooms are 2.6 million triangles and about 372 MB on the graphics card. The log counts the glows that came up, 16 of 16.
8. Later: switch hellpods to moved aboard and launch once more. The launch scene is the part most likely to look wrong.

Once a session the log also lists every kind of unit in the ship's world (the `survey:` lines). That list shows which one is the Super Destroyer's hull.

## The gear, first test

Separate from the ship. Siegeworks and Super Heavy Gear only.

1. Start the game, go to the ship and stop there. The log of Siegeworks should say how many things were added, with no `NOT` and no `REFUSED`. This one step tells the most: whatever HellForge refuses is named with its reason.
2. Is the heading SUPER HEAVY on the stratagem screen, and are the guns and grenades in the armory?
3. A mission with the hand cannon, the cluster grenade, the shoulder tank cannon and the Spinal Lance. Do the magazines hold 4, do the bomblets scatter, does the line lie straight ahead of the throw?
4. The Bulwark mech: does key 1 change the shell, does each round leave with the right blast, do the legs stop?
5. The Grasshopper mech: does Space lift it, how high, does it land on its feet, do 1 and 2 swap?
6. The Phalanx and the dropship. Then the shield wall: does it stop you, an enemy, a bullet?
7. The Land Fortress, best with a friend at the wheel:
   - Do three guns stand on the roof, one facing left, one right, one back? The log says `seat ready` for each, and how far off it was.
   - Can you reach the prompt of each gun from the roof or the ground, get in, aim and fire, and get out again?
   - Drive with someone on a gun. Do gun and gunner come along, and does the tank still move and steer as it should?
   - Does firing past the hull hurt the tank? What happens to the guns and the gunner when the tank blows up?

HellForge refuses all new stratagems together if one of them copies something players cannot pick. If the whole heading is missing, the log names the reason, and `off.txt` leaves that one out.

If the game closes at the start, leave pieces out with `off.txt` (see the Siegeworks README), mechs first.

## Checks to make from the logs of that test

- The survey lines: which of the game's hulls is there, and where (names under "Needs the game's files").
- The purchase ids in the profile are 1401366435 (the 200 medals) and 1516339137 (the 60 super samples).
- A profile with everything unlocked owns the ship.
- The strikes' codes don't clash with a stratagem of the game (chosen from memory).

## Needs the game's files

- **The ship from outside.** The hull model is finished. The unit it has to take the place of is most likely one of these: `content/env_ship/hangar/se_destroyer_shiphub` (E16FE7E3D573D361), `content/objectives/obj_common/ship_hub/ship_destroyer` (A59A0883898E8B0B) or `content/env_space/ships/se_destroyer/se_destroyer` (EC7B25612DC06DD3). The survey tells which. The `outside` word in ship.txt is read but does nothing yet.
- Reading the game's ship level (the hall test's other route), only if the rooms by code don't hold up.

## Needs a second player

- The host's ship is shown to a friend, also one who hasn't bought it and one who joins late.
- Stations and hellpods moved by the host are seen in the same place by the friend.

## Needs a decision or a mod by others

- Eight players: the flagship has eight places. Working pods five to eight need Complex Operations, and more than four players need the 8 Player Mod on everyone's PC. Neither has been tried with Shipyard.

