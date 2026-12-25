/* The gear that is in the world now: every machine keeps its own list, from the game's spawns. */
#include "works.h"

Track g_tracks[MAX_TRACKS];
#define LOOK_EVERY 0.25f /* seconds between checks that they are still there */

Track* TrackOf(uint32_t entity)
{
    if (entity != 0) for (int i = 0; i < MAX_TRACKS; i++) if (g_tracks[i].entity == entity) return &g_tracks[i];
    return NULL;
}

/* Whether anything of it runs here. The rest is the game's own business once HellForge has added it. */
static int Special(const Item* it)
{
    return it->swaps_n > 0 || it->jump[0] > 0.0f || it->brace > 0.0f || it->clip >= 0 || it->spare >= 0 || it->looks_n > 0 || it->bare || it->solids_n > 0 || it->feeds_n > 0 || it->mounts_n > 0 || it->crewed;
}

void TracksSpawned(HfMod* mod, const HfSpawnEvent* e)
{
    Item* it = NULL;
    for (int i = 0; i < g_item_count && it == NULL; i++) if (g_items[i]->entity == e->resource && e->resource != 0) it = g_items[i];
    if (it == NULL || !Special(it) || TrackOf(e->entity) != NULL) return;
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity != 0) continue;
        *t = (Track){.entity = e->entity, .network = e->network, .item = it, .mine = e->authority != 0, .since_shot = 1000.0f, .fuel = it->jump[2], .rounds = -1};
        HF_API(mod)->log(mod, "%s: here, entity %u, %s", it->key, e->entity, t->mine ? "ours" : "another machine's");
        return;
    }
    HF_API(mod)->log(mod, "%s: too much gear at once, so its extras do not run", it->key);
}

void TracksTick(HfMod* mod, float dt)
{
    const HfApi* hf = HF_API(mod);
    static float clock;
    clock += dt;
    int look = clock >= LOOK_EVERY;
    if (look) clock = 0.0f;
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity == 0) continue;
        t->age += dt;
        if (!look) continue;
        if (TypeOf(mod, t->entity, &t->unit) != t->item->entity)
        {
            if (t->age < 2.0f && t->unit == 0) continue; /* not registered yet */
            WearsOff(mod, t, 0);
            memset(t, 0, sizeof *t);
            continue;
        }
        t->mine = hf->is_authority(mod, t->entity) != 0;
        if (t->carrier != 0 && TrackOf(t->carrier) == NULL) t->carrier = 0;
        for (int k = 0; k < MAX_TRACKS && t->carrier == 0 && (t->item->swaps_n > 0 || t->item->brace > 0.0f || t->item->crewed); k++)
        {
            const Track* v = &g_tracks[k];
            if (v->entity == 0 || v->item->mounts_n == 0 || !Carries(mod, v->entity, t->entity)) continue;
            t->carrier = v->entity;
            hf->log(mod, "%s: on %s", t->item->key, v->item->key);
        }
    }
}

void TracksClear(HfMod* mod, int world_gone)
{
    for (int i = 0; i < MAX_TRACKS; i++) if (g_tracks[i].entity != 0) WearsOff(mod, &g_tracks[i], world_gone);
    memset(g_tracks, 0, sizeof g_tracks);
}
