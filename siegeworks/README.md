# Siegeworks

Pre-Release Build 1

Runs heavy gear for Helldivers 2 that is written in plain text files. HellForge can add weapons, vehicles and stratagems. Siegeworks adds what it has no call for: arms that swap weapons, jump jets, legs that brace for a shot, bombs that stick, strikes on a timer, solid walls and worn plates.

**For HellForge 0.6.0-nightly.20261221.** Nothing here has run in the game yet.

Siegeworks does nothing by itself. Install at least one set of gear beside it, such as [Super Heavy Gear](../gear/super-heavy/README.md) or [Siege Burner](../gear/siege-burner/README.md).

## Keys

| Key | What it does |
|---|---|
| 1 | the mech's left arm changes weapon |
| 2 | the mech's right arm changes weapon |
| Space | a mech with jump jets jumps. W and S steer it |
| V | the gun in your hands changes ammo |

They only do something while you use gear that has the feature, and never while a menu is open. A small panel shows what is picked and what is left for the jets.

## Leaving something out

If one piece of gear gives trouble, it can be left out without touching the mod. Make the file `%LOCALAPPDATA%\HellForgeSiegeworks\off.txt` and write its name from `gear.txt` in it, one a line, such as `jump_mech`. What needs it is left out too. In co-op everyone needs the same list.

## When something is wrong

HellForge's log of this mod has a line for everything that was added. A piece that did not work is named there with the reason: look for `NOT` and `REFUSED`. A mistake in a `gear.txt` refuses that file with the line it is on, and other gear goes on.

## With friends

Everyone needs the same mods. Strikes run on the host's machine. Which weapon an arm has is sent to the others.

## Known limits

- **EXOLab and our mechs don't fit together.** The game has room for six more kinds of mech across all mods. EXOLab uses all six, and Super Heavy Gear uses four.
- HellForge can't add armor, so heavy plates are worn as a backpack.
- Seats can't be added to a vehicle.
- An arm that swaps weapons keeps the sound and muzzle flash of the gun it is made from.

## Adding gear

See [MAKING-GEAR.md](MAKING-GEAR.md). Gear needs no code.

## Credits

- Made by TG.
- The solid walls come from the [Developer Section](https://github.com/riggs11/deck-crew-developer-section) by **Riggs** and the **Deck Crew Modding Team**: one hidden box stretched to size. This is a modified version of that part, not the original. See LICENSE and NOTICE.
- How a mech is made to leave the ground was learned from [EXOLab](https://www.nexusmods.com/helldivers2/mods/18972).
- Runs on HellForge.
