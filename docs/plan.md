# Plan of action

Updated 2026-12-25. ✓ done, ▶ under way, ○ to do.

## The goal

One overhaul with a wide variety of heavy gear, and a flagship that is to a Super Destroyer what the Executor is to an Imperial Star Destroyer.

- **Strong with drawbacks.** Everything hits harder than normal gear, and is slow, heavy or short on ammo. The normal gear is untouched.
- **All 33 pieces of gear stay in.** What HellForge can't do, our own framework does or works around. No new enemies.
- **It looks like Super Earth made it.** See [the look](style.md).
- **The new ship replaces the Super Destroyer completely.** The end goal is that nothing of the old ship is left: not under the new one, not on the map, not from outside.
- **More ships later.** The ship menu takes new ships as add-ons, without new code.

## Where it stands

| Part | Done | Not yet |
|---|---|---|
| Ship menu (Shipyard) | Works in the game: menu, swapping, stations, the way back | A mission from the ship and back |
| Flagship inside | Works in the game: 16 rooms, 8 hellpod places, 4 working stations, hangar | The aircraft seen in the hangar; a use for the newer rooms |
| Flagship outside | Finished hull model | Showing it in orbit, with the Super Destroyer gone |
| Flagship strikes | Broadside, Siege Shell and Fire Curtain are written | Any run in the game; two more strikes |
| Gear framework (Siegeworks) | Written, with checks outside the game | Any run in the game |
| Heavy gear | 33 models in the game's style; all of it is written as gear | Any run in the game; the models in the game |

## The steps

The order is a proposal. Steps 1 and 2 don't depend on each other and run side by side.

### 1. Prove the ship swap in the game ▶

- ✓ Shipyard Build 3, Drill Hall Build 3 and Flagship Build 8, all three seen working in the game on 2026-12-25
- ✓ Shipyard Build 4 and Flagship Build 9: the Pelican's model asked of the game, Eagle One, the newest hull on the preview and the shop card
- ✓ Shipyard Build 5: the galactic map opened from a new ship no longer goes to the old bridge. Opened three times in the game without errors
- ▶ Shipyard Build 8 and Flagship Build 11: a war table of the Flagship's own, 2.4 times as large, with the planet's hologram and the galactic map over it. Written and checked outside the game, not seen in it yet
- ✓ Fly both ships: menu, solid floor, stations, going back
- ○ The three aircraft in the hangar ([the test](in-game-tests.md))
- ○ A mission from the Flagship and back, with its three strikes

**Done when** a mission can be launched from the Flagship and brings you back aboard. Everything else about the ship builds on this. Rooms added by code hold up, so the ship's level doesn't have to be edited.

### 2. Finished gear models ▶

- ✓ Concept models of the first ideas
- ✓ Work out the style from the game's own models
- ✓ One gun, one mech and one tank at finished quality
- ✓ The other 30 in the same style
- ○ Changes after looking at all 33
- ✓ Bring each one down to a triangle count the game can carry, with the game's own paint material

**Done when** the first three are approved. The rest follow in the order of steps 3 to 5.

### 3. First gear build ▶

All of the gear. The first builds wore the look of what they are based on; Build 7 has our own models.

- ✓ [Siegeworks](https://github.com/TG-HD2-MODS/HD2-Siegeworks-Framework), our framework for what HellForge has no call for
- ✓ [Super Heavy Gear](../gear/super-heavy/README.md): 22 stratagems, eight guns and grenades and a booster, under a "Super Heavy" heading
- ✓ [Siege Burner](../gear/siege-burner/README.md), as a separate add-on
- ✓ See that all of it is added and nothing is refused: 157 of 157 with Build 7 ([the test](in-game-tests.md#the-gear-first-test))
- ○ Try it piece by piece and fix the numbers
- ✓ Our own models for the guns, grenades, mechs, tanks, turrets, packs and the dropship
- ○ See each model in the game, with its animations
- ▶ The Heavy Dropship brings all of our mechs and tanks in place of the Pelican, drops them and leaves, without the 45 seconds of cover. Written in Build 8, not seen in the game yet
- ▶ **Its own way to play for each piece:** a signature each, no game gear with other numbers. A few showpieces first, then the rest
- ○ Later: polish the animations of the hand-held guns
- ○ Models for what still has the game's look: the tank cannon's shell pack, the Land Fortress's bow gun and deck guns, the Siege Burner

**Done when** each one is fun, strong and clearly pays for its strength.

### 4. Finish the flagship ○

- ○ Find the ship seen in orbit and swap in the flagship's hull
- ✓ Eagle One in the hangar, not seen in the game yet
- ✓ The Spinal Lance and Final Protocol strikes (in Super Heavy Gear, so any ship can call them)
- ○ Set the price and the name
- ✓ The 16 rooms at finished quality, with lit screens, holograms and glass: Flagship Build 10 with Shipyard Build 7, flown at about 115 to 125 frames a second
- ○ Give the newer rooms something to do
- ○ Two-player test: the host's ship, moved stations, late joiners

### The end goal: replace the Super Destroyer completely ○

Today a new ship stands 480 m above the old one, which is still there. The way to be rid of it, to be proven one piece at a time:

- ▶ Take what is seen of the old ship out of sight. Shipyard Build 5 does it while the galactic map is open, which is the first proof
- ○ Put the new ship where the old one is, war table on war table, so the galactic map, the launch and every other scene with a fixed camera fit without a workaround
- ○ Get rid of what stops the player on the old ship. It may not follow when the ship is moved
- ○ The new hull in orbit in place of the old one (step 4)
- ○ The game's own hellpods and launch scene in the new bay
- ○ A way back to the Super Destroyer in the ship menu without loading the ship again

### 5. The hard gear, after the first test ○

Written already, but the most likely to need another try:

- ○ Mechs: do the arms swap, does the jump mech leave the ground and land, does the howitzer brace
- ○ Tanks: do two shells side by side look like two cannons
- ○ Heavy dropship, shield wall, sticking bombs
- ○ A "Super Heavy Ordnance" warbond page once there is enough to fill it

### 6. Release ○

- ○ Balance pass over everything together
- ○ Co-op test
- ○ First GitHub release, with the to-do list and the credits from the README in its description

## Every idea

The numbers are first proposals, compared with the gear each is based on, and change after testing. Everything copies free gear, so nobody needs a warbond. The names link to pictures of the concept models.

| Idea | How you get it | Made from | What Siegeworks adds | Drawback |
|---|---|---|---|---|
| [Howitzer mech](pictures/gear/mech_howitzer.jpg) | Mech, called down | Patriot with the Bastion's cannon for an arm and a heavy rotary | Three shells on key 1; its legs hold still for each shot | Can't walk while it fires |
| Jump mech | Mech, called down | Emancipator with six weapons on two arms | Weapon swapping on 1 and 2, jets on Space | One load of ammo for three guns, a wait at each swap, thinner armor |
| [Double-minigun mech](pictures/gear/mech_minigun.jpg) | Mech, called down | Patriot with two heavy miniguns | It stands still while they fire | Turns slowly, nothing against heavy armor |
| [Flame and thermite mech](pictures/gear/mech_flame.jpg) | Mech, called down | Patriot with arms that throw burning lumps and thermite bolts | - | Reaches 35 m |
| [Heavy dropship](pictures/gear/dropship.jpg) | Two stratagems | The Pelican transport with the gunship's look and a stronger chin gun. One brings a Bastion, one comes alone | - | Long cooldown, can be shot down |
| [Twin-cannon siege tank](pictures/gear/siege_tank.jpg) | Tank, called down | Bastion whose cannon fires two shells side by side | Hands out ammo at its back | Steers slowly, 1 use |
| [Rocket artillery tank](pictures/gear/rocket_tank.jpg) | Tank, called down | Bastion whose cannon fires rockets in an arc, and aims higher | - | Thin armor, no arming within 15 m |
| [Heavy Bastion](pictures/gear/heavy_bastion.jpg) | Tank, called down | Bastion with a 203mm blast, more health and armor | - | Half the speed in loading and steering, 1 use |
| [Land fortress](pictures/gear/fortress.jpg) | Tank, called down | Bastion with twin cannons and a bridge gun | Three more seats, each a manned gun on the roof. Hands out ammo | Barely turns, the roof guns have one load, 1 use |
| [Shoulder-fired tank cannon](pictures/gear/tank_cannon.jpg) | Support weapon | Recoilless Rifle with the Bastion's shell | - | 3 shells, half again the reload time |
| [Handheld gatling autocannon](pictures/gear/gatling_ac.jpg) | Support weapon | Heavy Machine Gun with autocannon rounds and a spin-up | - | You stand still while it fires, 90 rounds |
| [Heavy laser](pictures/gear/heavy_laser.jpg) | Support weapon | Laser Cannon with a beam of our own | Copies the beam's looks once the game has loaded them | Overheats twice as fast, 2 heat sinks |
| [Belt-fed battle rifle](pictures/gear/belt_rifle.jpg) | Primary | Diligence Counter Sniper with 150 rounds and full auto | Four kinds of ammo on V | Slow to aim, 6-second reload |
| [Heavy slug cannon](pictures/gear/slug_cannon.jpg) | Primary | Slugger at 2.5 times the damage | - | 4 shots, slow round, heavy recoil |
| [Drum-fed explosive shotgun](pictures/gear/drum_shotgun.jpg) | Primary | Breaker with three small blasts a shot | Holds it to three spare drums | Hurts you up close |
| [Hand cannon](pictures/gear/hand_cannon.jpg) | Secondary | Peacemaker with one huge round | Holds it to 4 rounds | 4 shots, heavy recoil |
| [Sawn-off grenade launcher](pictures/gear/sawnoff_gl.jpg) | Secondary | Peacemaker with grenades | One or both barrels on V | 6 more grenades, short range |
| [Bunker-buster charge](pictures/gear/bunker_buster.jpg) | Grenade | G-16 Impact | Sticks, waits 2.5 seconds, then goes off | Carry 2 |
| [Big sticky bomb](pictures/gear/sticky_bomb.jpg) | Grenade | G-16 Impact | Sticks to an enemy and rides along for 6 seconds | Carry 2, short throw |
| [Cluster grenade](pictures/gear/cluster_grenade.jpg) | Grenade | G-6 Frag | Scatters 12 bomblets | Carry 3, hits friends too |
| [Selectable ammo](pictures/gear/ammo_trio.jpg) | On the guns | Rounds of the battle rifle and the howitzer | The picker, with a small panel | Special rounds cost three |
| [Ammo-hauler backpack](pictures/gear/ammo_pack.jpg) | Backpack | Supply Pack with 9 boxes | Slows your sprint | Slower, 8-minute cooldown |
| [Heavy armor](pictures/gear/armor_set.jpg) | Stratagem, worn on the back | Supply Pack that holds one box | Takes away damage and sprint while worn | It takes your backpack's place |
| [Heavy crew booster](pictures/gear/booster.jpg) | Booster | Vitality Enhancement | Less blast damage and recoil | Takes a booster slot |
| [Deployable siege gun](pictures/gear/siege_gun.jpg) | Emplacement | HMG Emplacement with 120mm shells | - | 15 shells, very slow to turn |
| [Autocannon nest](pictures/gear/ac_nest.jpg) | Emplacement | HMG Emplacement with autocannon rounds and thick armor | - | Slow to turn, no cover from behind |
| [380mm mortar sentry](pictures/gear/mortar.jpg) | Sentry | Mortar Sentry with 380mm blasts | - | One shell every 8 seconds, 12 shells |
| [Bigger shield](pictures/gear/shield_relay.jpg) | Stratagem | Shield Generator Relay | - | Half the lifetime |
| [Solid shield wall](pictures/gear/shield_wall.jpg) | Stratagem | Shield Generator Relay, small dome | Three solid boxes, ammo behind them | Blocks your way too |
| [Siege Burner](pictures/gear/siege_burner.jpg) | Stratagem, own add-on | The Hellbomb's blast and the napalm barrage's fires | The timer, the rings of fire, the burning field | 2 uses, 12 seconds to run |
| [Full broadside](pictures/gear/broadside.jpg) | Flagship strike | Heavy shells raking a line | Part of the Flagship | Wide spread |
| [Spinal cannon](pictures/gear/spinal.jpg) | Stratagem | A run of blasts and fires, 150 m long | The timer and the line. The beam itself isn't drawn yet | 2 uses |
| [Final Protocol](pictures/gear/final_protocol.jpg) | Stratagem | A drilling missile's blast and two rings of shells | The timer, and a countdown for everyone | 1 use, 20 seconds of warning |

More that could follow: a slow siege frame for mechs, reactor heat for energy weapons, weak-spot rounds, crates that repair and refill vehicles, and the flagship over the battlefield.

### Where HellForge stops, and what we do instead

| Roadblock | Way around it | How sure |
|---|---|---|
| A mech arm is one gun | The game asks which round an arm fires. Siegeworks answers with the picked one, holds back shots that come too soon and charges each round's price | Good: HellForge names both places in the game |
| No call for jumping | Siegeworks writes the mech's speed and marks it as off the ground, as EXOLab does | Fair: EXOLab does it in game, ours hasn't run |
| No sticky or delayed grenades | The grenade makes a tiny blast. Siegeworks sees it, finds the enemy next to it and sets the real one off later | Good |
| No strikes with a shape or a clock | Siegeworks places each blast itself, on the host | Good: the parts are HellForge's own |
| No solid models | A hidden box from the Developer Section, stretched to size | Fair: it holds players. Whether it stops enemies and bullets is unknown |
| No new armor sets | A stratagem brings plates to strap on, which lower the damage before it lands | Good |
| No new seats | A manned gun has a seat of its own, so Siegeworks puts one on each empty mount of the vehicle | Fair: the game mounts a sentry on the Supply FRV the same way, but not yet a gun with a seat |
| A tank's look can't be swapped by HellForge | Siegeworks can hang our models on a vehicle and hide its own | Fair: no gear uses it until the models are light enough |
| Some guns take their magazine from a part the player picks | Siegeworks takes out what is too much | Good |
| Room for six more kinds of mech in all mods | We use four, so two are left | Certain |

## The flagship

- **Size:** 3,600 m long, about 21 times a Super Destroyer by the wikis' 170 m. The real size still has to be measured in the game.
- **Rooms:** bridge, concourse, armory, engineering, barracks, trophy hall, briefing hall, war council, firing range, cryo and medical bay, stratagem workshop, broadcast studio, hellpod bay, hangar and two gun decks. [Map of the decks](pictures/flagship/decks/map.jpg).
- **Hangar:** the Pelican, Eagle One, the Buzzard (needs the [Buzzard Port](https://github.com/TG-HD2-MODS/HD2-Buzzard-Port-Mod) mod) and one free place.
- **Hellpods:** eight places. The game takes four players; more needs a separate mod on everyone's PC.
- **How it is swapped in:** the rooms are added by code above the normal ship, which stays as it is, so no restart should be needed.

| Strike | What it does | Drawback | Status |
|---|---|---|---|
| Flagship Broadside | 3 salvos of 10 heavy shells raking a line | 4-minute cooldown, wide spread | Written |
| Siege Shell | One huge shell | 3-minute cooldown, 40 m shockwave | Written |
| Fire Curtain | A wall of napalm across your throw | Blocks your own path too | Written |
| Spinal Lance | The bow cannon carves a line of blasts | 2 uses, 3-second warm-up | Written, in Super Heavy Gear |
| Final Protocol | A drilling missile and every gun aboard on one target | 1 use, 20-second warning | Written, in Super Heavy Gear |

## The Siege Burner

A bigger take on the Stone Burner: 60 m deadly radius instead of 40, 20 seconds of burning ground instead of 11.5, and 2 uses a mission. HellForge's game version doesn't have the Stone Burner, so the blast starts from the Hellbomb and the burning field is our own code. For now it is called like an orbital; the remote comes later. Its look and sound should be read from each player's own Steam copy; those files still have to be found.

HellForge lets only owners of a premium item use what is built on it, and that lock covers a whole mod. So the Siege Burner is a separate add-on, and the rest stays open to everyone.

## Open decisions

| Decision | Now | Needed by |
|---|---|---|
| The flagship's price | 200 medals and 60 super samples, a placeholder | Step 4, before anyone buys it for real |
| The flagship's name | "SES Super Earth" on the hull, a placeholder | Step 4 |
| Who can use the flagship's strikes | Anyone who bought them, from any ship | Step 4 |

## Known limits and risks

- **Extra seats:** manned guns on a moving tank are something the game never does itself. The first test shows whether the gunner rides along.
- **Mechs:** the game has room for 6 more mech types, and we use 4.
- **Launch and return scenes** are made for the normal ship and may look wrong from the flagship.
- **The ship from outside** may turn out not to be swappable.
- **Size:** how much the rooms cost in loading time and frame rate is unknown.
- **Premium warbond items** are never a base, because HellForge shows what is built on them only to their owners. Siegeworks' `tools/gear.py` refuses them.

## How the work is kept

- Builds are named "Pre-Release Build N", counted separately for each part.
- This plan and [the in-game tests](in-game-tests.md) are updated with each build.
- Finished models go in `art/`. Concept models are left out of the repo to keep it small; the scripts in `art/gear/source/` make them again.
