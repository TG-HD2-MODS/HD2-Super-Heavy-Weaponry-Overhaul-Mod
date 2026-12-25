/* More seats on a vehicle. The game fixes how many a kind of vehicle has, but a manned gun is a thing of its own with a seat of
 * its own, and a vehicle carries whatever is on its mounts. So a seat is a manned gun on a slot the game leaves empty. The game's
 * own numbers say where it sits; every machine then looks whether it does, and puts it there if not. */
#include "works.h"

#define LOOK_EVERY 0.5f
#define MAX_TRIES 4
#define NOBODY 0x7FFFu   /* a network id: none */
#define FAR_OFF 0.5f     /* metres: a gun on a vehicle that moves may lag behind by a little */
#define SAME_WAY 0.97f   /* the cosine of about 14 degrees */

void SeatsAdd(const HfApi* hf, HfMod* mod, const Item* vehicle)
{
    static const HfField nodes[5] = {HF_FIELD(Mount, slot0_attach_node), HF_FIELD(Mount, slot1_attach_node), HF_FIELD(Mount, slot2_attach_node), HF_FIELD(Mount, slot3_attach_node), HF_FIELD(Mount, slot4_attach_node)};
    static const HfField places[6] = {HF_FIELD_AT(Attachable, offset, 0), HF_FIELD_AT(Attachable, offset, 1), HF_FIELD_AT(Attachable, offset, 2),
                                      HF_FIELD_AT(Attachable, rotation_offset, 0), HF_FIELD_AT(Attachable, rotation_offset, 1), HF_FIELD_AT(Attachable, rotation_offset, 2)};
    for (int i = 0; i < vehicle->mounts_n; i++)
    {
        const Mounted* m = &vehicle->mounts[i];
        if (!m->seat) continue;
        const float to[6] = {m->at[0], m->at[1], m->at[2], 0.0f, 0.0f, m->turn};
        HfValue node = HF_U32((uint32_t)(hf->resource_hash(m->node) >> 32));
        int refused = hf->set_field(mod, vehicle->entity, &nodes[m->slot], &node) != 0;
        for (int k = 0; k < 6; k++) { HfValue v = HF_F32(to[k]); refused += hf->set_field(mod, m->ref.item->entity, &places[k], &v) != 0; }
        if (refused > 0) hf->log(mod, "%s: %d numbers of the seat %s were NOT set: %s", vehicle->key, refused, m->ref.item->key, hf->last_log(mod));
    }
}

static const Mounted* SeatOf(const Track* t)
{
    const Track* v = TrackOf(t->carrier);
    for (int i = 0; v != NULL && i < v->item->mounts_n; i++) if (v->item->mounts[i].seat && v->item->mounts[i].ref.item == t->item) return &v->item->mounts[i];
    return NULL;
}

/* Compares where it is with where it belongs, and moves it there. It rides on the vehicle's node, so that place is fixed from then on. */
static void Seat(HfMod* mod, Track* t, const Mounted* m)
{
    const HfApi* hf = HF_API(mod);
    HfFn_UnitFromHandle there = hf_fn_UnitFromHandle(mod);
    HfFn_UnitWorldPose pose = hf_fn_UnitWorldPose(mod);
    HfFn_UnitHasNode has = hf_fn_UnitHasNode(mod);
    HfFn_UnitNode node_of = hf_fn_UnitNode(mod);
    HfFn_UnitSetLocalPose place = hf_fn_UnitSetLocalPose(mod);
    const uint32_t vehicle = TrackOf(t->carrier)->unit, name = (uint32_t)(hf->resource_hash(m->node) >> 32);
    if (there == NULL || pose == NULL || has == NULL || node_of == NULL || place == NULL) { t->seated = -1; return; }
    if (vehicle == 0 || t->unit == 0 || there(vehicle) == NULL || there(t->unit) == NULL) return;
    if (!has(vehicle, name)) { t->seated = -1; hf->log(mod, "%s: its vehicle does NOT have a node %s, so it stays where the game put it", t->item->key, m->node); return; }
    float on[16], is[16];
    const float* p = pose(vehicle, (int32_t)node_of(vehicle, name));
    if (p == NULL) return;
    memcpy(on, p, sizeof on);
    if ((p = pose(t->unit, 0)) == NULL) return;
    memcpy(is, p, sizeof is);
    const float a = m->turn * 0.017453293f, c = cosf(a), s = sinf(a);
    float off = 0.0f, same = 0.0f;
    for (int k = 0; k < 3; k++)
    {
        float d = on[12 + k] + m->at[0] * on[k] + m->at[1] * on[4 + k] + m->at[2] * on[8 + k] - is[12 + k];
        off += d * d;
        same += (c * on[4 + k] - s * on[k]) * is[4 + k];
    }
    off = sqrtf(off);
    if (off < FAR_OFF && same > SAME_WAY)
    {
        t->seated = 1;
        hf->log(mod, "%s: seat ready on slot %u, %.2f m off, corrected %d times", t->item->key, m->slot, (double)off, t->seat_tries);
        return;
    }
    if (t->seat_tries == MAX_TRIES) { t->seated = -1; hf->log(mod, "%s: does NOT stay in its place, %.2f m off, facing %.2f", t->item->key, (double)off, (double)same); return; }
    t->seat_tries++;
    const float local[16] = {c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, m->at[0], m->at[1], m->at[2], 1};
    place(t->unit, 0, local);
}

void SeatsTick(HfMod* mod, float dt)
{
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity == 0 || t->carrier == 0 || t->seated != 0 || !t->item->crewed || (t->seat_clock += dt) < LOOK_EVERY) continue;
        const Mounted* m = SeatOf(t);
        t->seat_clock = 0.0f;
        if (m == NULL) t->seated = -1; /* an arm or cannon: the game knows where it goes */
        else Seat(mod, t, m);
    }
}

/* The vehicle a track belongs to: its carrier, or itself when it carries seats. 0: neither. */
static uint32_t VehicleOf(const Track* t)
{
    if (t->carrier != 0) return t->item->crewed ? t->carrier : 0;
    for (int i = 0; i < t->item->mounts_n; i++) if (t->item->mounts[i].seat) return t->entity;
    return 0;
}

int SeatsSameVehicle(uint32_t target, uint32_t network)
{
    const Track* t = network != NOBODY ? TrackOf(target) : NULL;
    const uint32_t vehicle = t != NULL ? VehicleOf(t) : 0;
    for (int i = 0; vehicle != 0 && i < MAX_TRACKS; i++) if (g_tracks[i].entity != 0 && g_tracks[i].network == network && VehicleOf(&g_tracks[i]) == vehicle) return 1;
    return 0;
}
