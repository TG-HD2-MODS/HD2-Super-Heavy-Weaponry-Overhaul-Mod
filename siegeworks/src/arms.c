/* Guns that swap rounds, and shots that brace what they are mounted on. The game asks which round a weapon fires, and it is told
 * the picked one; a shot that comes sooner than that round allows does not leave, and its round is given back. */
#include "works.h"

#define TELL_AGAIN 10.0f /* seconds: for players who joined later */

static HfFn_WeaponProjectileType g_type;
static HfFn_ProjectileFire g_fire;

static uint32_t TypeHook(uint64_t unused, uint32_t weapon)
{
    const Track* t = TrackOf(weapon);
    if (t != NULL && t->item->swaps_n > 0)
    {
        uint32_t type = (uint32_t)RefId(t->item->swaps[t->picked].round);
        if (type != 0) return type;
    }
    return g_type(unused, weapon);
}

static void FireHook(void* projectiles, uint32_t weapon, uint8_t r8, uint64_t r9, uint32_t s5, uint32_t type, uint64_t s7, uint32_t s8, float s9, float s10, float s11)
{
    Track* t = TrackOf(weapon);
    if (t != NULL && (t->item->swaps_n > 0 || t->item->brace > 0.0f))
    {
        const Swap* s = t->item->swaps_n > 0 ? &t->item->swaps[t->picked] : NULL;
        if (s != NULL && t->mine && (t->changing > 0.0f || t->since_shot < s->every * 0.97f)) { t->lost++; return; }
        t->since_shot = 0.0f;
        t->shots++;
        if (t->item->brace > 0.0f) t->brace = t->item->brace;
    }
    g_fire(projectiles, weapon, r8, r9, s5, type, s7, s8, s9, s10, s11);
}

void ArmsHook(const HfApi* hf, HfMod* mod)
{
    int swaps = 0, braces = 0;
    for (int i = 0; i < g_item_count; i++) if (g_items[i]->id != 0) { swaps |= g_items[i]->swaps_n > 0; braces |= g_items[i]->brace > 0.0f; }
    if (swaps && hf_hook_WeaponProjectileType(mod, TypeHook, &g_type, 0) != 0) hf->log(mod, "arms: rounds can NOT be swapped: %s", hf->last_log(mod));
    if ((swaps || braces) && hf_hook_ProjectileFire(mod, FireHook, &g_fire, 0) != 0) hf->log(mod, "arms: shots are NOT counted, so nothing is timed or braced: %s", hf->last_log(mod));
}

/* Spare magazines, then the rounds in the magazine, where the game keeps them. NULL: it has none, or they are not there. */
static int32_t* Magazine(HfMod* mod, uint32_t weapon)
{
    HfWeaponMagazines* m = hf_global_WeaponMagazines(mod);
    uint32_t at;
    if (m == NULL || m->live == NULL || !MapFind(mod, (uintptr_t)m + 0x20, weapon, &at)) return NULL;
    return (int32_t*)((uint8_t*)m->live + (size_t)at * 12u);
}

/* A shot costs what its round costs, and one that did not leave costs nothing. */
static void Count(HfMod* mod, Track* t)
{
    int shots = t->shots, lost = t->lost;
    t->shots -= shots;
    t->lost -= lost;
    int32_t* rounds = t->mine ? Magazine(mod, t->entity) : NULL;
    if (rounds++ == NULL) { t->rounds = -1; return; }
    if (t->rounds >= 0 && (shots > 0 || lost > 0) && *rounds <= t->rounds) /* more: it was just reloaded */
    {
        int left = t->rounds - shots * t->item->swaps[t->picked].cost;
        *rounds = left > 0 ? left : 0;
    }
    t->rounds = *rounds;
}

/* Some guns take their magazine from the part the player put on them, so no field of theirs says how big it is: what is too much is taken out. */
static void Cap(HfMod* mod, const Track* t)
{
    int32_t* magazine = t->mine && (t->item->clip >= 0 || t->item->spare >= 0) ? Magazine(mod, t->entity) : NULL;
    if (magazine == NULL) return;
    if (t->item->spare >= 0 && magazine[0] > t->item->spare) magazine[0] = t->item->spare;
    if (t->item->clip >= 0 && magazine[1] > t->item->clip) magazine[1] = t->item->clip;
}

static void Tell(HfMod* mod, const Track* t)
{
    PickMsg m = {MSG_PICK, t->network, t->picked};
    HfSession s = {0};
    HF_API(mod)->session(mod, &s);
    if (s.role != HF_SESSION_SOLO && HF_API(mod)->send(mod, HF_TO_ALL, &m, sizeof m) != 0) HF_API(mod)->log(mod, "%s: the others were not told: %s", t->item->key, HF_API(mod)->last_log(mod));
}

void ArmsPicked(HfMod* mod, uint32_t network, int picked)
{
    (void)mod;
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity != 0 && t->network == network && !t->mine && picked >= 0 && picked < t->item->swaps_n) t->picked = picked;
    }
}

static int Side(const Track* t) /* 0 left, 1 right */
{
    const Track* v = TrackOf(t->carrier);
    for (int i = 0; v != NULL && i < v->item->mounts_n; i++) if (RefId(v->item->mounts[i].ref) == t->item->entity) return v->item->mounts[i].slot == 0 ? 0 : 1;
    return 1;
}

void ArmsTick(HfMod* mod, float dt)
{
    static float again;
    int late = (again += dt) >= TELL_AGAIN, menu = -1;
    if (late) again = 0.0f;
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity == 0) continue;
        t->since_shot += dt;
        if (t->item->brace > 0.0f && t->brace > 0.0f) /* handed to what carries it, which keeps it in moves.c */
        {
            Track* v = TrackOf(t->carrier);
            if (v != NULL) v->brace = fmaxf(v->brace, t->brace);
            t->brace = 0.0f;
        }
        Cap(mod, t);
        if (t->item->swaps_n == 0) { t->shots = 0; continue; }
        Count(mod, t);
        if (t->changing > 0.0f) t->changing -= dt;
        if (late && t->mine && t->picked != 0) Tell(mod, t);
        if (!t->mine || !(t->carrier != 0 ? Aboard(mod, t->carrier) : t->entity == g_held)) { t->held_key = 1; continue; }
        if (menu < 0) menu = MenuOpen(mod);
        int down = KeyDown(t->item->swap_key);
        if (down && !t->held_key && !menu && t->changing <= 0.0f)
        {
            t->picked = (t->picked + 1) % t->item->swaps_n;
            t->changing = t->item->swap_time;
            HF_API(mod)->log(mod, "%s: %s", t->item->key, t->item->swaps[t->picked].name);
            Tell(mod, t);
        }
        t->held_key = down;
        char label[80];
        snprintf(label, sizeof label, "[%c] %s", t->item->swap_key, t->item->swaps[t->picked].name);
        HudArm(Side(t), label, t->item->swap_time > 0.0f && t->changing > 0.0f ? t->changing / t->item->swap_time : 0.0f);
    }
}
