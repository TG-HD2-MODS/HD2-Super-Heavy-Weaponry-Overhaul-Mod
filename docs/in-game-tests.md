# Tests to do in the game

Nothing in this repo has run in the game yet. The first test uses Shipyard and the free Drill Hall only. Leave the Flagship until that works, because what it costs can't be refunded.

## First test, about ten minutes, in this order

1. Open Ship Management. Is there a SHIPS tab right of the game's three tabs, in line with them, and does it cover anything? Does it click without the game's own menu reacting? Drag it with the right mouse button to a better place and note the numbers `tab_x` and `tab_y` from Shipyard's settings file, so they become the default.
2. Click it. Does the ship menu open over the terminal, with a free mouse, previews on hover, and does Esc close only the menu? Compare it with the Change Ship Name screen: sizes, letters, colours, how blurred the background is. If the tab fails, F4 opens the same menu.
3. Shipyard and Drill Hall only: pick Drill Hall, close the terminal. Does the hall appear, are the floor and walls solid, is it lit?
4. Walk to the war table and the armory. Do they open? Then switch TERMINALS AND CREW to left below in the OPTIONS tab and try the places.
5. Stand on a hellpod's place, go down, launch a mission, come back. Are you brought aboard again?
6. Switch hellpods to moved aboard, and launch once more. The launch scene is the part most likely to look wrong.
7. Pick Super Destroyer. Is everything back where it was?
8. Flagship: does the menu show the right balances, does holding PURCHASE take 200 medals and 60 super samples once each, is it still owned after a restart, does it load, are the aircraft the right way up and on the floor?
9. The three orbital strikes on any mission: look, damage, spread.
10. The Flagship's modelled rooms (restyled in Pre-Release Build 8): load time, frame rate, and the glowing and see-through materials (lamps, screens, windows, trophy glass, hangar force field), which use the same plain material as the walls and will probably look flat.
11. The glass strips in the floor of the hellpod bay and the bridge: can you see through them or do they look solid, and is a planet visible under the rooms? If they look solid, the tiles go back in.
12. Hangar parking: does each aircraft fit its 29 by 29 m place, 20 m high, nose to the stern? The sizes are guesses.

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

- The purchase ids in the profile are 1401366435 (the 200 medals) and 1516339137 (the 60 super samples).
- A profile with everything unlocked owns the ship.
- The game's own `shiplight` unit is loaded and can be used as a lamp.
- The strikes' codes don't clash with a stratagem of the game (chosen from memory).

## Needs the game's files

- **The ship from outside.** Find which unit is the Super Destroyer in orbit, then see if it can be swapped. The `outside` word in ship.txt is read but does nothing yet. The hull model is ready: `art/flagship/models/flagship-outside.glb`, about 3,700 m long, so its scale has to be tried too.
- **Eagle One in the hangar.** Its place is kept free. Its model's id has to be looked up in the game's files.
- Reading the game's ship level (the hall test's other route), only if the rooms by code don't hold up.

## Needs a second player

- The host's ship is shown to a friend, also one who hasn't bought it and one who joins late.
- Stations and hellpods moved by the host are seen in the same place by the friend.

## Needs a decision or a mod by others

- Eight players: the flagship has eight places. Working pods five to eight need Complex Operations, and more than four players need the 8 Player Mod on everyone's PC. Neither has been tried with Shipyard.

