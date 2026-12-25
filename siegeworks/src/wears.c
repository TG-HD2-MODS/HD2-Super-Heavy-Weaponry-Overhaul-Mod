/* What a piece of gear has around it: models of ours that move with it, solid boxes where it stands, and ammo it hands out. Each
 * machine puts its own copies there. The solid box and the way it is stretched come from the Developer Section by Riggs and the
 * Deck Crew Modding Team, modified (see NOTICE). */
#include "works.h"

#define UNIT_TYPE 0xE0A48D0BE9A7453Full
#define PARTS "tg/siegeworks/parts"
#define COLLIDER "tg/siegeworks/collider"
/* The collision shape at scale 1: half its length, width and height, and the rounding of its edges. */
#define SHAPE_L 9.963f
#define SHAPE_W 7.97f
#define SHAPE_H 1.0f
#define SHAPE_R 0.015f
#define STANDS 1.0f  /* seconds without moving before its boxes are put up */
#define HIDE_EVERY 1.0f

typedef struct Engine
{
    void* world;
    HfFn_CanGetResource can; HfFn_WorldSpawnUnit spawn; HfFn_UnitFromHandle unit; HfFn_WorldQueueUnitsDestroy destroy; HfFn_WorldLinkUnitHandles link;
    HfFn_UnitSetLocalPose place; HfFn_UnitHasNode has; HfFn_UnitNode node; HfFn_UnitSetUnitVisibility show; HfFn_UnitWorldPose pose;
} Engine;
static int Calls(HfMod* mod, Engine* e)
{
    HfFn_MainWorld world = hf_fn_MainWorld(mod);
    *e = (Engine){world != NULL ? world() : NULL, hf_fn_CanGetResource(mod), hf_fn_WorldSpawnUnit(mod), hf_fn_UnitFromHandle(mod), hf_fn_WorldQueueUnitsDestroy(mod), hf_fn_WorldLinkUnitHandles(mod),
                  hf_fn_UnitSetLocalPose(mod), hf_fn_UnitHasNode(mod), hf_fn_UnitNode(mod), hf_fn_UnitSetUnitVisibility(mod), hf_fn_UnitWorldPose(mod)};
    return e->world && e->can && e->spawn && e->unit && e->destroy && e->link && e->place && e->has && e->node && e->show && e->pose;
}

static uint32_t Spawn(HfMod* mod, const Engine* e, const char* name, const float pose[16])
{
    const uint64_t resource = HF_API(mod)->resource_hash(name), none = 0;
    if (!(e->can(UNIT_TYPE, resource) & 0xFF)) return 0;
    const uint8_t* unit = e->spawn(e->world, &resource, &none, pose, 0, 0, 1, 0);
    uint32_t handle = unit != NULL ? *(const uint32_t*)(unit + 8) : 0;
    return handle != 0 && e->unit(handle) != NULL ? handle : 0;
}

static const Gear* GearOf(const Item* it)
{
    for (int g = 0; g < g_gear_count; g++) for (int i = g_gear[g].first; i < g_gear[g].first + g_gear[g].count; i++) if (g_items[i] == it) return &g_gear[g];
    return NULL;
}

/* Puts its models on. 1: done, or given up for good; 0: its package still loads. */
static int Dress(HfMod* mod, const Engine* e, Track* t)
{
    const HfApi* hf = HF_API(mod);
    const Gear* gear = GearOf(t->item);
    int got = gear != NULL && gear->package[0] != 0 ? hf->load_package(mod, hf->resource_hash(gear->package)) : 0;
    if (got == HF_PACKAGE_LOADING) return 0;
    if (got != HF_PACKAGE_RESIDENT) { hf->log(mod, "%s: keeps the game's look, its models' package did not load", t->item->key); return -1; }
    const float* at = e->pose(t->unit, 0);
    if (at == NULL) return 0;
    for (int i = 0; i < t->item->looks_n; i++)
    {
        const Look* k = &t->item->looks[i];
        uint32_t node = 0, name = (uint32_t)(hf->resource_hash(k->node) >> 32), unit;
        float start[16], a = k->yaw * 0.017453293f, c = cosf(a) * k->scale, s = sinf(a) * k->scale;
        const float local[16] = {c, s, 0, 0, -s, c, 0, 0, 0, 0, k->scale, 0, k->at[0], k->at[1], k->at[2], 1};
        if (strcmp(k->node, "-") != 0)
        {
            if (!e->has(t->unit, name)) { hf->log(mod, "%s: has NO node %s for %s", t->item->key, k->node, k->unit); continue; }
            node = e->node(t->unit, name);
        }
        memcpy(start, local, sizeof start);
        memcpy(start + 12, at + 12, 3 * sizeof(float));
        unit = Spawn(mod, e, k->unit, start);
        if (unit == 0) { hf->log(mod, "%s: its model %s is NOT there", t->item->key, k->unit); continue; }
        e->link(e->world, unit, 0, t->unit, node);
        e->place(unit, 0, local);
        t->units[t->units_n++] = unit;
        t->looks_up++;
    }
    hf->log(mod, "%s: wears %d of %d models", t->item->key, t->looks_up, t->item->looks_n);
    return t->looks_up > 0 ? 1 : -1;
}

static int Wall(HfMod* mod, const Engine* e, Track* t)
{
    const HfApi* hf = HF_API(mod);
    int up = 0;
    float at[3], yaw;
    int got = hf->load_package(mod, hf->resource_hash(PARTS));
    if (got == HF_PACKAGE_LOADING || !Facing(mod, t->unit, at, &yaw)) return 0;
    for (int i = 0; got == HF_PACKAGE_RESIDENT && i < t->item->solids_n; i++)
    {
        const Solid* b = &t->item->solids[i];
        float a = yaw + b->yaw * 0.017453293f, c = cosf(a), s = sinf(a), l = b->half[0] / SHAPE_L, w = b->half[1] / (SHAPE_W + SHAPE_R), h = b->half[2] / (SHAPE_H + SHAPE_R);
        const float pose[16] = {c * l, s * l, 0, 0, -s * w, c * w, 0, 0, 0, 0, h, 0, at[0] + cosf(yaw) * b->at[0] - sinf(yaw) * b->at[1], at[1] + sinf(yaw) * b->at[0] + cosf(yaw) * b->at[1], at[2] + b->at[2], 1};
        uint32_t unit = Spawn(mod, e, COLLIDER, pose);
        if (unit != 0) { t->units[t->units_n++] = unit; up++; }
    }
    hf->log(mod, "%s: %d of %d solid boxes stand", t->item->key, up, t->item->solids_n);
    return 1;
}

/* Spare magazines and rounds of a weapon together, -1 when it has none. */
static int64_t Ammo(HfMod* mod, uint32_t weapon)
{
    const HfWeaponMagazines* m = hf_global_WeaponMagazines(mod);
    uint32_t at;
    if (m == NULL || m->live == NULL || !MapFind(mod, (uintptr_t)m + 0x20, weapon, &at)) return -1;
    const int32_t* row = (const int32_t*)((const uint8_t*)m->live + (size_t)at * 12u);
    return (int64_t)row[0] * 100000 + row[1];
}

/* Fills up the gun this player holds, when they stand close. A gun that was full costs nothing. */
static void Feed(HfMod* mod, Track* t, float dt)
{
    const float* f = t->item->feeds;
    HfFn_WeaponRefill refill = hf_fn_WeaponRefill(mod);
    Body self;
    float at[3];
    if (refill == NULL || t->fed >= t->item->feeds_n || (t->feed_clock += dt) < f[1]) return;
    if (g_held == 0 || !Facing(mod, t->unit, at, NULL) || !BodyOf(mod, g_body, &self)) return;
    float x = self.at[0] - at[0], y = self.at[1] - at[1], z = self.at[2] - at[2];
    if (x * x + y * y + z * z > f[0] * f[0]) return;
    int64_t before = Ammo(mod, g_held);
    t->feed_clock = 0.0f;
    refill(0, g_held, f[2]);
    if (before >= 0 && Ammo(mod, g_held) == before) return;
    t->fed++;
    HF_API(mod)->log(mod, "%s: ammo handed out, %d of %d", t->item->key, t->fed, t->item->feeds_n);
}

void WearsTick(HfMod* mod, float dt)
{
    Engine e;
    int calls = -1;
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity == 0 || t->unit == 0) continue;
        const Item* it = t->item;
        if (it->feeds_n > 0) Feed(mod, t, dt);
        if (it->looks_n == 0 && it->solids_n == 0) continue;
        if (calls < 0) calls = Calls(mod, &e);
        if (!calls || e.unit(t->unit) == NULL) continue;
        if (it->looks_n > 0 && t->dressed == 0 && t->age > 0.3f) t->dressed = Dress(mod, &e, t);
        if (it->bare && t->dressed > 0 && (t->hide_clock -= dt) <= 0.0f) { t->hide_clock = HIDE_EVERY; e.show(t->unit, 0, 1); } /* the game may show it again */
        if (it->solids_n > 0 && !t->walled)
        {
            float at[3];
            if (!Facing(mod, t->unit, at, NULL)) continue;
            float moved = fabsf(at[0] - t->last[0]) + fabsf(at[1] - t->last[1]) + fabsf(at[2] - t->last[2]);
            t->still = moved < 0.01f ? t->still + dt : 0.0f;
            memcpy(t->last, at, sizeof t->last);
            if (t->still > STANDS) t->walled = Wall(mod, &e, t);
        }
    }
}

void WearsOff(HfMod* mod, Track* t, int world_gone)
{
    Engine e;
    uint32_t left[MAX_LOOKS + MAX_SOLIDS];
    int n = 0;
    if (t->units_n > 0 && !world_gone && Calls(mod, &e))
    {
        for (int i = 0; i < t->units_n; i++) if (e.unit(t->units[i]) != NULL) left[n++] = t->units[i];
        if (n > 0) e.destroy(e.world, left, (uint32_t)n);
    }
    t->units_n = 0;
}
