/* Siegeworks: heavy gear from text files. Every mod with a gear.txt gets its weapons, vehicles, stratagems and strikes added
 * through HellForge, and what HellForge has no call for (arms that swap rounds, jump jets, bracing, timed strikes, bombs that
 * stick, solid walls, worn armor, extra seats) runs here. MAKING-GEAR.md explains the file. */
#ifndef WORKS_H
#define WORKS_H
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "hellforge_mod.h"
#include "hellforge_content.h"

#define WORKS_BUILD 2
#define MAX_ITEMS 320
#define MAX_EDITS 28
#define MAX_MOUNTS 6
#define MAX_STAGES 10
#define MAX_SWAPS 5
#define MAX_LOOKS 4
#define MAX_SOLIDS 8
#define KEY_SIZE 40

typedef struct FieldName { const char* name; HfField field; size_t record; int count; } FieldName; /* record: its record's bytes */
typedef struct ConstName { const char* name; uint64_t value; } ConstName;
extern const FieldName kFields[]; extern const int kFieldCount;
extern const ConstName kNames[]; extern const int kNameCount;

typedef enum Kind { K_NONE, K_HURT, K_BLAST, K_ROUND, K_BEAM, K_FLIGHT, K_PART, K_GUN, K_CALL, K_BOOSTER, K_STRIKE } Kind;

struct Item;
typedef struct Ref { struct Item* item; uint64_t value; } Ref; /* another item of the file, or one of the game's ids. Both empty: none */

typedef enum EditOp { EDIT_SET, EDIT_SCALE, EDIT_TAKE } EditOp;
typedef struct Edit { EditOp op; HfField field; size_t record; const char* name; double number; Ref ref; int written; double last; } Edit;

typedef enum Shape { SHAPE_POINT, SHAPE_SCATTER, SHAPE_LINE, SHAPE_ACROSS, SHAPE_RING, SHAPE_COUNT } Shape;
typedef enum What { WHAT_BLAST, WHAT_SHELL, WHAT_BURN, WHAT_COUNT } What;
typedef struct Stage { float at, a, b, every; int count; Shape shape; What what; Ref ref; } Stage; /* seconds, metres */

typedef struct Swap { char name[32]; Ref round; float every; int cost; } Swap; /* every: seconds between shots, cost: rounds a shot */
typedef struct Look { char unit[96], node[32]; float at[3], yaw, scale; } Look;
typedef struct Solid { float at[3], half[3], yaw; } Solid;
/* seat: a manned gun on a slot the game leaves empty, at a place of the vehicle's node (metres; turn: degrees, 0 faces its front). */
typedef struct Mounted { uint32_t slot; Ref ref; int seat; char node[32]; float at[3], turn; } Mounted;

typedef struct Item
{
    Kind kind;
    char key[KEY_SIZE], name[128];      /* name: the mod's id and the key, what HellForge knows it by */
    int line;
    Ref base;
    float scale;                        /* a hurt's */
    char title[64], about[320], named[24], code[12];
    Ref hurt, hits, ends, looks_like, fires, sounds, flies, needs, runs, drops[8];
    Ref model;                          /* whose model a part has in place of its base's */
    Ref beams;                          /* the beam it fires in place of its base's */
    int drops_n;
    float radius[3];                    /* a blast: full, outer, shockwave. A beam: width, length */
    float flight[6];                    /* hold, orbit radius, orbit height, face target, burst, aim height */
    uint32_t reserve;
    float cooldown;
    int uses;
    uint32_t traits, category, beacon;
    uint64_t icon;                      /* a booster's. A call's: the stratagem of the game whose icon it has */
    uint64_t untag;                     /* tags of its base a part loses */
    Edit edits[MAX_EDITS]; int edits_n;
    Mounted mounts[MAX_MOUNTS]; int mounts_n;
    int crewed;                         /* a part of a vehicle with seats of ours */
    /* what runs here */
    Swap swaps[MAX_SWAPS]; int swaps_n; int swap_key; float swap_time;
    float jump[4];                      /* up and forward speed (m/s), seconds of fuel, seconds to fill it */
    int clip, spare;                    /* the most rounds in its magazine and the most spare ones. -1: as many as the game gives it */
    float brace;                        /* seconds a shot of this arm holds its vehicle still */
    Look looks[MAX_LOOKS]; int looks_n, bare; /* models of ours it wears; bare: its own is hidden */
    Solid solids[MAX_SOLIDS]; int solids_n;
    float feeds[4]; int feeds_n;        /* metres, seconds, share of a resupply, how often */
    float armor, slow;                  /* a worn pack: what is left of the damage, and of the sprint */
    float steady[2];                    /* a booster: what is left of blast damage, and of recoil */
    float warn; char warning[64];
    Stage stages[MAX_STAGES]; int stages_n; int sticks; Ref after;
    /* what HellForge gave: a type, an item or an entity. 0: not added */
    uint64_t id;
    uint64_t entity;                    /* a gun's or part's entity resource */
    HfMountDef mount_defs[MAX_MOUNTS + 1]; HfEntityDef def;
    uint64_t payload[8];
} Item;

#define MAX_HOLDS 48
typedef struct Gear { char mod[96], heading[64], package[96]; int order, first, count; uint64_t holds[MAX_HOLDS]; int holds_n; } Gear; /* holds: game packages its rounds and arms need */
#define MAX_GEAR 16
extern Item* g_items[MAX_ITEMS]; extern int g_item_count;
extern Gear g_gear[MAX_GEAR]; extern int g_gear_count;

/* gearfile.c: adds a file's items to g_items. 0 and a reason: nothing of it was added */
int GearParse(Gear* gear, const char* text, char* why, size_t why_size);

/* content.c */
void ContentAdd(const HfApi* hf, HfMod* mod);
void ContentRows(HfMod* mod);       /* rounds, blasts and damage are in their tables */
void ContentEntities(HfMod* mod);   /* entity records can be written */
void ContentIcons(HfMod* mod);      /* every update: the calls' icons, once the game has loaded its stratagems */
uint64_t RefId(Ref ref);            /* 0: none, or that item was not added */
int RefGood(Ref ref);               /* 0: it names an item that was not added */

/* platform.c */
char* ReadText(const char* folder, const char* file, size_t most); /* to free() */
char* ReadOff(void);                /* the player's list of keys to leave out, to free() */
int KeyDown(int key);               /* a virtual key, while the game has the keyboard */

/* world.c: entities as the game keeps them */
#define HELLDIVER 0x4D1C334D294DFA97ull
typedef struct Body { uint32_t index; float* velocity; const float* at; uint8_t* record; } Body;
extern uint32_t g_body;             /* this player's Helldiver */
extern uint32_t g_held; extern uint64_t g_held_type; /* what it holds */
int MapFind(HfMod* mod, uintptr_t header, uint32_t key, uint32_t* value);
int BodyOf(HfMod* mod, uint32_t entity, Body* out); /* 0: it is gone, or it does not move */
uint64_t TypeOf(HfMod* mod, uint32_t entity, uint32_t* unit);
int Carries(HfMod* mod, uint32_t carrier, uint32_t child); /* on one of its mounts */
int Aboard(HfMod* mod, uint32_t vehicle);  /* this player drives or rides it */
uint32_t Worn(HfMod* mod);          /* this player's backpack */
int MenuOpen(HfMod* mod);
int IsJoiner(HfMod* mod);
int Facing(HfMod* mod, uint32_t unit, float at[3], float* yaw); /* radians */

/* tracks.c: our own things that are in the world now */
typedef struct Track
{
    uint32_t entity, network, unit;
    Item* item;
    int mine;                       /* this machine simulates it */
    int picked; float changing;     /* arms.c */
    float since_shot, brace; volatile int shots, lost; int rounds; /* rounds: in the magazine at the last update, -1 not known */
    uint32_t carrier;
    int seated, seat_tries; float seat_clock; /* seats.c. seated: 1 it is where it belongs, -1 given up */
    float fuel; int flying, held_key;  /* moves.c */
    uint32_t units[MAX_LOOKS + MAX_SOLIDS]; int units_n, looks_up, dressed, walled; float hide_clock, still, last[3]; /* wears.c. dressed: 1 yes, -1 it stays as it is */
    float feed_clock; int fed;
    float age;
} Track;
#define MAX_TRACKS 128
extern Track g_tracks[MAX_TRACKS];
Track* TrackOf(uint32_t entity);
void TracksSpawned(HfMod* mod, const HfSpawnEvent* e);
void TracksTick(HfMod* mod, float dt);
void TracksClear(HfMod* mod, int world_gone);

/* arms.c, moves.c, wears.c, guard.c */
void ArmsHook(const HfApi* hf, HfMod* mod);
void ArmsTick(HfMod* mod, float dt);
void ArmsPicked(HfMod* mod, uint32_t network, int picked); /* another machine's */
void MovesTick(HfMod* mod, float dt);
void WearsTick(HfMod* mod, float dt);
void WearsOff(HfMod* mod, Track* t, int world_gone);
void GuardTick(HfMod* mod, float dt);
void GuardDamage(HfMod* mod, HfDamagePreEvent* e);
void GuardClear(HfMod* mod);

/* seats.c: guns with a seat of their own on a vehicle */
void SeatsAdd(const HfApi* hf, HfMod* mod, const Item* vehicle);
void SeatsTick(HfMod* mod, float dt);
int SeatsSameVehicle(uint32_t target, uint32_t network); /* both are parts of one vehicle with seats of ours */

/* strikes.c */
int StrikesUsed(HfMod* mod, const HfStratagemEvent* e);
void StrikesBlast(HfMod* mod, const HfExplosionEvent* e);
void StrikesTick(HfMod* mod, float dt);
void StrikesClear(void);
void StrikePlace(const Stage* s, int n, uint32_t seed, float hx, float hy, float out[2]); /* a stage's nth spot, from the middle */

/* messages between the machines of a game */
#define MSG_STRIKE 0x53574B31u
#define MSG_PICK 0x53574B32u
#define MSG_WARN 0x53574B33u
typedef struct StrikeMsg { uint32_t magic, which, seed; float at[3], hx, hy; } StrikeMsg;
typedef struct PickMsg { uint32_t magic, network; int32_t picked; } PickMsg;
typedef struct WarnMsg { uint32_t magic, which; } WarnMsg;
uint32_t KeyHash(const char* text);
Item* ItemByHash(uint32_t hash);
void StrikesMessage(HfMod* mod, const HfMessageEvent* e);

/* hud.c: the small panel over the game */
void HudAdd(const HfApi* hf, HfMod* mod);
void HudTick(HfMod* mod, float dt);
void HudArm(int side, const char* name, float changing); /* side 0 left, 1 right; for this update */
void HudFuel(float share);
void HudWarn(const char* text, float seconds);
#endif
