/* The start: finding the gear files among the session's mods, and handing the game's events on. */
#include "works.h"

static void Clear(HfMod* mod, int world_gone)
{
    TracksClear(mod, world_gone);
    StrikesClear();
    GuardClear(mod);
    g_body = g_held = 0;
    g_held_type = 0;
}

static void Tick(HfMod* mod, float dt, void* user)
{
    (void)user;
    ContentIcons(mod);
    if (HF_API(mod)->game_state(mod) == HF_STATE_MISSION)
    {
        TracksTick(mod, dt);
        ArmsTick(mod, dt);
        MovesTick(mod, dt);
        SeatsTick(mod, dt);
        WearsTick(mod, dt);
        GuardTick(mod, dt);
        StrikesTick(mod, dt);
    }
    HudTick(mod, dt);
}

static void OnState(HfMod* mod, const HfStateEvent* e, void* user)
{
    (void)user;
    if (e->from == HF_STATE_MISSION || e->to == HF_STATE_PREPARE_MISSION) Clear(mod, 1);
}
static void OnSpawn(HfMod* mod, const HfSpawnEvent* e, void* user)
{
    (void)user;
    if (e->resource == HELLDIVER && e->authority) { g_body = e->entity; g_held = 0; g_held_type = 0; }
    TracksSpawned(mod, e);
}
static void OnWeapon(HfMod* mod, const HfWeaponEvent* e, void* user)
{
    (void)mod; (void)user;
    g_held = e->entity;
    g_held_type = e->resource;
    if (e->avatar != 0) g_body = e->avatar;
}
static void OnStratagem(HfMod* mod, const HfStratagemEvent* e, void* user) { (void)user; StrikesUsed(mod, e); }
static void OnExplosion(HfMod* mod, const HfExplosionEvent* e, void* user) { (void)user; StrikesBlast(mod, e); }
static void OnDamage(HfMod* mod, HfDamagePreEvent* e, void* user) { (void)user; GuardDamage(mod, e); }
static void OnMessage(HfMod* mod, const HfMessageEvent* e, void* user) { (void)user; StrikesMessage(mod, e); }
static void OnRows(HfMod* mod, HfEvent event, void* user) { (void)event; (void)user; ContentRows(mod); }
static void OnEntities(HfMod* mod, HfEvent event, void* user) { (void)event; (void)user; ContentEntities(mod); }

typedef struct Found { char mod[96]; char* text; } Found;
static int ByMod(const void* a, const void* b) { return strcmp(((const Found*)a)->mod, ((const Found*)b)->mod); }

/* In the order of the mods' ids, so that every machine of a game adds the same things in the same order. */
static void FindGear(const HfApi* hf, HfMod* mod)
{
    static Found found[MAX_GEAR];
    int n = 0;
    HfModInfo info = {.size = sizeof info};
    for (uint32_t i = 0; hf->mods(mod, i, &info); i++)
    {
        char* text = info.folder != NULL && info.folder[0] != 0 && info.id != NULL ? ReadText(info.folder, "gear.txt", 1u << 20) : NULL;
        if (text == NULL) continue;
        if (n == MAX_GEAR || strlen(info.id) >= sizeof found[n].mod) { hf->log(mod, "%s: no room for its gear", info.id); free(text); continue; }
        strcpy(found[n].mod, info.id);
        found[n++].text = text;
    }
    qsort(found, (size_t)n, sizeof found[0], ByMod);
    for (int i = 0; i < n; i++)
    {
        char why[256];
        Gear* g = &g_gear[g_gear_count];
        memset(g, 0, sizeof *g);
        strcpy(g->mod, found[i].mod);
        if (GearParse(g, found[i].text, why, sizeof why)) { g_gear_count++; hf->log(mod, "%s: %d things in its gear.txt", g->mod, g->count); }
        else hf->log(mod, "%s: its gear.txt is REFUSED: %s", found[i].mod, why);
        free(found[i].text);
    }
}

HF_MOD_EXPORT int hellforge_mod_init(const HfApi* hf, HfMod* mod)
{
    if (hf->version < 23 || hf->size < offsetof(HfApi, find_entities) + sizeof hf->find_entities) return 1;
    hf->log(mod, "Siegeworks, Pre-Release Build %d", WORKS_BUILD);
    FindGear(hf, mod);
    if (g_gear_count == 0) { hf->log(mod, "no gear is installed, so there is nothing to do"); return 0; }
    ContentAdd(hf, mod);
    ArmsHook(hf, mod);
    HudAdd(hf, mod);
    hf_on_projectiles_ready(mod, OnRows, NULL);
    hf_on_entities_ready(mod, OnEntities, NULL);
    hf_on_state(mod, OnState, NULL, 0);
    hf_on_spawn(mod, OnSpawn, NULL, 0);
    hf_on_weapon(mod, OnWeapon, NULL, 0);
    hf_on_stratagem(mod, OnStratagem, NULL, 0);
    hf_on_explosion(mod, OnExplosion, NULL, 0);
    hf_on_damage_pre(mod, OnDamage, NULL, 0);
    hf_subscribe_(mod, HF_ON_MESSAGE, HF_LISTENER_(OnMessage), NULL, 0);
    hf_on_game_thread(mod, Tick, NULL);
    return 0;
}
