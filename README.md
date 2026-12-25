# Helldiver Super Heavy Weaponry Overhaul

Heavy weapons, vehicles, stratagems and a flagship for Helldivers 2, on HellForge. Everything new hits harder than normal gear and pays for it by being slow, heavy or short on ammo. The normal gear stays as it is.

**Status:** early work in progress. The ship menu and the flagship's rooms are built but have not run in the game yet. The heavy gear exists as models only. There is no release yet.

**The plan: [docs/plan.md](docs/plan.md).** It has every idea, what is done, what comes next and what is still open.

![The flagship from the bow](docs/pictures/flagship/1-bow.jpg)

| | | |
|---|---|---|
| ![Twin-cannon siege tank](docs/pictures/gear/siege_tank.jpg) | ![Howitzer mech](docs/pictures/gear/mech_howitzer.jpg) | ![Handheld gatling autocannon](docs/pictures/gear/gatling_ac.jpg) |

These are concept models. They are being rebuilt at finished quality.

## The parts

| Part | What it is | Status |
|---|---|---|
| [Shipyard](shipyard/README.md) | A ship menu in Ship Management. It swaps the inside of the Super Destroyer for another ship, and sells ships | Pre-Release Build 3, not run in game |
| [Flagship](ships/flagship/README.md) | A 3,600 m flagship: sixteen rooms, eight hellpod places, a hangar and three orbital strikes | Pre-Release Build 8, not run in game |
| [Drill Hall](ships/drill-hall/README.md) | A small free ship for testing, and the example to copy for new ships | Pre-Release Build 3, not run in game |
| Heavy gear | 34 weapons, vehicles, stratagems and extras | Concept models |

Flagship and Drill Hall **require** Shipyard. Everything targets HellForge 0.6.0-nightly.20261221 (SDK 23, game build 25480438). In co-op everyone needs the same mods.

## What is where

| Folder | |
|---|---|
| `docs/` | [the plan](docs/plan.md), [the tests to do in game](docs/in-game-tests.md), [the look](docs/style.md) and pictures |
| `shipyard/` | the ship menu and ship swapping, with its source in `src/` |
| `ships/` | the ships. They are mods without code; [MAKING-A-SHIP.md](shipyard/MAKING-A-SHIP.md) explains how to add one |
| `tools/` | `ship.py` makes, checks and packs ships, `hologram.py` draws their previews |
| `tests/` | `run.sh <HellForge source folder>` runs every check outside the game and builds `shipyard.dll` |
| `art/` | the models of the flagship's outside, and the Blender scripts for the flagship and the gear |

`shipyard.dll` is not in the repo. `tests/run.sh` builds it.

## Credits

- Made by TG.
- Shipyard is built on the [Developer Section](https://github.com/riggs11/deck-crew-developer-section) by **Riggs**, its original author, and the **Deck Crew Modding Team**: standing on solid floors and walls, the teleport, moving the ship's stations, and places that open menus. This is a modified version of those parts, not the original. See [LICENSE](shipyard/LICENSE) and [NOTICE](shipyard/NOTICE).
- The stencil lettering on the gear is Saira Stencil One by Omnibus-Type, under the [SIL Open Font License](art/gear/source/stencil-OFL.txt).
- Runs on HellForge.
