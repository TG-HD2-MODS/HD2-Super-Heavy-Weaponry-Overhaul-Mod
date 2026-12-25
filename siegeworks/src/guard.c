/* What is worn on the back and what a booster does, for this machine's own Helldiver: less damage at the price of a slower sprint,
 * and blasts and recoil that shake it less. A vehicle with seats of ours does not hurt itself. */
#include "works.h"

#define CHECK_EVERY 0.25f
#define MAX_CALMED 32

static float g_share = 1.0f, g_slow = 1.0f, g_blast = 1.0f, g_recoil = 1.0f;
static uint64_t g_calmed[MAX_CALMED]; /* guns whose recoil was changed */
static int g_calmed_n;

/* A field of an entity made `share` of what it is without us; 1 puts it back. */
static void Live(HfMod* mod, uint64_t entity, HfField field, float share, const char* what)
{
    const HfApi* hf = HF_API(mod);
    HfLiveValue v;
    int ok = hf->set_live(mod, entity, &field, NULL, 0);
    if (share == 1.0f) return;
    ok = hf->get_live(mod, entity, &field, &v);
    if (ok != 0) { HfValue to = HF_F32(v.now.number * (double)share); ok = hf->set_live(mod, entity, &field, &to, 0); }
    if (ok == 0) hf->log(mod, "%s: could NOT be changed: %s", what, hf->last_log(mod));
}

static void Calm(HfMod* mod)
{
    if (g_recoil == 1.0f || g_held_type == 0 || g_calmed_n == MAX_CALMED) return;
    for (int i = 0; i < g_calmed_n; i++) if (g_calmed[i] == g_held_type) return;
    g_calmed[g_calmed_n++] = g_held_type;
    Live(mod, g_held_type, (HfField)HF_FIELD(WeaponData, recoil_multiplier_horizontal), g_recoil, "recoil");
    Live(mod, g_held_type, (HfField)HF_FIELD(WeaponData, recoil_multiplier_vertical), g_recoil, "recoil");
}

void GuardClear(HfMod* mod)
{
    if (g_slow != 1.0f) Live(mod, HELLDIVER, (HfField)HF_FIELD(Avatar, sprint), 1.0f, "sprint");
    for (int i = 0; i < g_calmed_n; i++)
    {
        Live(mod, g_calmed[i], (HfField)HF_FIELD(WeaponData, recoil_multiplier_horizontal), 1.0f, "recoil");
        Live(mod, g_calmed[i], (HfField)HF_FIELD(WeaponData, recoil_multiplier_vertical), 1.0f, "recoil");
    }
    g_calmed_n = 0;
    g_share = g_slow = g_blast = g_recoil = 1.0f;
}

void GuardTick(HfMod* mod, float dt)
{
    static float clock;
    if ((clock += dt) < CHECK_EVERY) return;
    clock = 0.0f;
    uint64_t pack = TypeOf(mod, Worn(mod), NULL);
    float share = 1.0f, slow = 1.0f, blast = 1.0f, recoil = 1.0f;
    for (int i = 0; i < g_item_count; i++)
    {
        const Item* it = g_items[i];
        if (it->id == 0) continue;
        if (it->kind == K_PART && pack != 0 && it->entity == pack) { share = it->armor; slow = it->slow; }
        if (it->kind == K_BOOSTER && it->steady[0] > 0.0f && HF_API(mod)->booster_active(mod, (uint32_t)it->id)) { blast = it->steady[0]; recoil = it->steady[1]; }
    }
    if (slow != g_slow)
    {
        Live(mod, HELLDIVER, (HfField)HF_FIELD(Avatar, sprint), slow, "sprint");
        HF_API(mod)->log(mod, "worn: %.0f%% of the damage gets through, %.0f%% of the sprint is left", (double)share * 100.0, (double)slow * 100.0);
    }
    g_share = share;
    g_slow = slow;
    g_blast = blast;
    g_recoil = recoil;
    Calm(mod);
}

void GuardDamage(HfMod* mod, HfDamagePreEvent* e)
{
    (void)mod;
    if (e->damage.amount > 0 && (SeatsSameVehicle(e->damage.target, e->damage.dealer) || SeatsSameVehicle(e->damage.target, e->damage.owner))) { e->cancel = 1; return; }
    if (g_body == 0 || e->damage.target != g_body || e->damage.amount <= 0) return; /* -1 kills, and still does */
    float share = g_share * (e->damage.kind == 4 ? g_blast : 1.0f);
    if (share < 1.0f) e->damage.amount = (int32_t)ceilf((float)e->damage.amount * share);
}
