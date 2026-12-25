# Plan of action

Updated 2026-12-25. ✓ done, ▶ under way, ○ to do.

## The goal

One overhaul with a wide variety of heavy gear, and a flagship that is to a Super Destroyer what the Executor is to an Imperial Star Destroyer.

- **Strong with drawbacks.** Everything hits harder than normal gear, and is slow, heavy or short on ammo. The normal gear is untouched.
- **All 33 pieces of gear stay in.** The ones HellForge can't do yet wait at the end. No new enemies.
- **It looks like Super Earth made it.** See [the look](style.md).
- **More ships later.** The ship menu takes new ships as add-ons, without new code.

## Where it stands

| Part | Done | Not yet |
|---|---|---|
| Ship menu (Shipyard) | Menu, buying, swapping, checks outside the game | Any run in the game |
| Flagship inside | 16 rooms, 8 hellpod places, 4 working stations, hangar | Any run in the game; Eagle One; a use for the newer rooms |
| Flagship outside | Finished hull model | Showing it in orbit |
| Flagship strikes | Broadside, Siege Shell and Fire Curtain are written | Any run in the game; two more strikes |
| Heavy gear | 33 models in the game's style | Versions light enough for the game; all stats and code |

## The steps

The order is a proposal. Steps 1 and 2 don't depend on each other and run side by side.

### 1. Prove the ship swap in the game ▶

- ✓ Shipyard Build 3, Drill Hall Build 3 and Flagship Build 8
- ○ Fly the free Drill Hall: menu, solid floor, war table, launch, return, going back ([the test](in-game-tests.md))
- ○ Fix what that shows
- ○ The same with the Flagship, then its three strikes

**Done when** a mission can be launched from the Flagship and brings you back aboard. Everything else about the ship builds on this. If rooms added by code don't hold up, the other way is to edit the ship's level.

### 2. Finished gear models ▶

- ✓ Concept models of the first ideas
- ✓ Work out the style from the game's own models
- ✓ One gun, one mech and one tank at finished quality
- ✓ The other 30 in the same style
- ○ Changes after looking at all 33
- ○ Bring each one down to a triangle count the game can carry, with the game's own paint material

**Done when** the first three are approved. The rest follow in the order of steps 3 to 5.

### 3. First gear build ○

The gear that only needs new stats and blasts. It can be tested with the look of the weapon it is based on, so it doesn't wait for step 2.

- ○ Three to start: shoulder-fired tank cannon, hand cannon, bunker-buster charge
- ○ The rest of [Easy](#easy), a few at a time
- ○ A "Super Heavy" heading on the stratagem screen
- ○ New models put in as they are finished

**Done when** each one is fun, strong and clearly pays for its strength.

### 4. Finish the flagship ○

- ○ Find the ship seen in orbit and swap in the flagship's hull
- ○ Eagle One in the hangar
- ○ The Spinal Lance and Final Protocol strikes
- ○ Set the price and the name
- ○ Give the newer rooms something to do
- ○ Two-player test: the host's ship, moved stations, late joiners

### 5. The hard gear ○

- ○ Mechs: double minigun, howitzer, flame and thermite
- ○ Tanks: twin-cannon siege tank, rocket artillery tank
- ○ Heavy dropship, solid shield wall, heavy crew booster
- ○ Siege Burner, as a separate add-on
- ○ A "Super Heavy Ordnance" warbond page once there is enough to fill it

### 6. Release ○

- ○ Balance pass over everything together
- ○ Co-op test
- ○ First GitHub release, with the to-do list and the credits from the README in its description

## Every idea

The numbers are first proposals, compared with the weapon each is based on, and change after testing. ★ marks the ideas that came after the first round. Each picture is a concept model.

### Easy

Made from parts the game already has, with new stats, rounds and blasts.

| Idea | Kind | How it works | Drawback |
|---|---|---|---|
| [Shoulder-fired tank cannon](pictures/gear/tank_cannon.jpg) | Support weapon | Recoilless Rifle with the Bastion tank's blast | 3 shells instead of 6, half again the reload time |
| [Handheld gatling autocannon](pictures/gear/gatling_ac.jpg) | Support weapon | Maxigun firing autocannon rounds | Slow spin-up, slow walk while firing, a third of the rounds |
| [Heavy laser](pictures/gear/heavy_laser.jpg) ★ | Support weapon | Laser Cannon with a longer, wider beam at double damage | Overheats twice as fast, 2 heat sinks |
| [Belt-fed battle rifle](pictures/gear/belt_rifle.jpg) | Primary | A battle rifle with a 150-round magazine | Two-handed, slow to aim, 6-second reload |
| [Heavy slug cannon](pictures/gear/slug_cannon.jpg) | Primary | Slugger with a round at 2.5 times the damage | 4 shots, slow round, heavy recoil |
| [Drum-fed explosive shotgun](pictures/gear/drum_shotgun.jpg) | Primary | Breaker firing small explosive rounds | Hurts you up close, 3 spare drums |
| [Hand cannon](pictures/gear/hand_cannon.jpg) | Secondary | Senator at double damage | 4 shots, heavy recoil |
| [Sawn-off grenade launcher](pictures/gear/sawnoff_gl.jpg) | Secondary | Grenade Pistol with blasts half again as wide | 5 spare rounds, short range |
| [Bunker-buster charge](pictures/gear/bunker_buster.jpg) | Grenade | Thermite copy with a large armor-piercing blast | Carry 2 |
| [Cluster grenade](pictures/gear/cluster_grenade.jpg) | Grenade | Pineapple copy with stronger fragments | Carry 3, fragments hit friends too |
| [Big sticky bomb](pictures/gear/sticky_bomb.jpg) | Grenade | Thermite copy with a huge blast | Carry 2, 6-second fuse, short throw |
| [Ammo-hauler backpack](pictures/gear/ammo_pack.jpg) | Backpack | Supply Pack with twice the boxes | Slower sprint, 8-minute cooldown |
| [Deployable siege gun](pictures/gear/siege_gun.jpg) | Emplacement | Anti-Tank Emplacement firing 120mm blasts | Half the shells, very slow to turn |
| [Autocannon nest](pictures/gear/ac_nest.jpg) ★ | Emplacement | HMG Emplacement firing autocannon rounds | Slow to turn, no cover from behind |
| [380mm mortar sentry](pictures/gear/mortar.jpg) ★ | Sentry | Mortar Sentry lobbing 380mm blasts | One shell every 8 seconds, long minimum range, 12 shells |
| [Bigger shield](pictures/gear/shield_relay.jpg) | Stratagem | Shield Relay with a larger, tougher dome | Half the lifetime |
| [Heavy Bastion](pictures/gear/heavy_bastion.jpg) ★ | Tank | Bastion with more health and a larger shell blast | A third slower, 1 use |
| [Selectable ammo](pictures/gear/ammo_trio.jpg) ★ | Our own guns | High-explosive, armor-piercing or fire rounds, with a picker screen of our own | Special rounds cost a third of the ammo |

### Hard

Needs a new model in the game, a lot of our own code, or research that may fail.

| Idea | Kind | What it needs |
|---|---|---|
| [Siege Burner](pictures/gear/siege_burner.jpg) | Stratagem | A heavier Stone Burner, see below |
| [Full broadside](pictures/gear/broadside.jpg) | Flagship strike | Written, not run in game |
| [Spinal cannon](pictures/gear/spinal.jpg) that carves a line | Flagship strike | The blasts are simple; a visible giant beam needs a new effect |
| [Final Protocol](pictures/gear/final_protocol.jpg) | Flagship strike | Every gun aboard on one target, once a mission; needs a big show of effects |
| Flagship over the battlefield | Ship | Our own flight code; the largest ship the game will draw is unknown |
| [Twin-cannon siege tank](pictures/gear/siege_tank.jpg) | Tank | A second barrel is a new vehicle model, which HellForge only partly supports |
| [Rocket artillery tank](pictures/gear/rocket_tank.jpg) | Tank | Testing whether a tank's gun can fire rockets in an arc |
| [Double-minigun mech](pictures/gear/mech_minigun.jpg) | Mech | New weapon arms. Drawback: slow walk, no close defense |
| [Howitzer mech](pictures/gear/mech_howitzer.jpg) that plants its feet | Mech | A howitzer arm, and code for the planting. Drawback: can't move while firing |
| Jump mech | Mech | Code for the jump pack, and arms that swap between three weapons each. Drawback: jumping burns fuel, swapping takes a moment |
| [Flame and thermite mech](pictures/gear/mech_flame.jpg) | Mech | Flame arms. Drawback: short range, fuel runs dry |
| [Heavy dropship](pictures/gear/dropship.jpg) ★ | Transport | The flagship's own armed dropship for mechs and tanks. Drawback: slow to arrive, can be shot down |
| [Solid shield wall](pictures/gear/shield_wall.jpg) | Stratagem | A new model with collision |
| [Heavy crew booster](pictures/gear/booster.jpg) ★ | Booster | Squad-wide help against recoil and knockdown |

More that could follow: a slow siege frame for mechs, reactor heat for energy weapons, weak-spot rounds, and crates that repair and refill vehicles.

### Waiting for HellForge

| Idea | Why it waits | Until then |
|---|---|---|
| [Heavy armor sets](pictures/gear/armor_set.jpg) and perks | HellForge can't add armor | The heavy crew booster |
| [Land fortress](pictures/gear/fortress.jpg) with a turret for each squadmate | No way found to add seats to a vehicle | The Heavy Bastion |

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
| Spinal Lance | The bow cannon carves a line of blasts | 2 uses, long warm-up | Idea |
| Final Protocol | Every gun aboard on one target | 1 use, 20-second warning | Idea |

## The Siege Burner

A bigger take on the Stone Burner: 60 m deadly radius instead of 40, 20 seconds of burning ground instead of 11.5, and 2 uses a mission. HellForge's game version doesn't have the Stone Burner, so the blast starts from the Hellbomb, and the burning field and the remote are our own code. Its look and sound should be read from each player's own Steam copy; those files still have to be found.

HellForge lets only owners of a premium item use what is built on it, and that lock covers a whole mod. So the Siege Burner is a separate add-on, and the rest stays open to everyone.

## Open decisions

| Decision | Now | Needed by |
|---|---|---|
| The flagship's price | 200 medals and 60 super samples, a placeholder | Step 4, before anyone buys it for real |
| The flagship's name | "SES Super Earth" on the hull, a placeholder | Step 4 |
| Who can use the flagship's strikes | Anyone who bought them, from any ship | Step 4 |

## Known limits and risks

- **Mechs:** the game has room for 6 more mech types across all installed mods. EXOLab uses all 6, so our mechs and EXOLab won't work side by side for now.
- **Launch and return scenes** are made for the normal ship and may look wrong from the flagship.
- **The ship from outside** may turn out not to be swappable.
- **Size:** how much the rooms cost in loading time and frame rate is unknown.
- **Weapons based on premium warbond items** only show up for their owners, so free weapons make better bases.

## How the work is kept

- Builds are named "Pre-Release Build N", counted separately for each part.
- This plan and [the in-game tests](in-game-tests.md) are updated with each build.
- Finished models go in `art/`. Concept models are left out of the repo to keep it small; the scripts in `art/gear/source/` make them again.
