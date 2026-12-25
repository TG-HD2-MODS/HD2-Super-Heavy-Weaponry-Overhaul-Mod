/* The game's own tables, read only (moves.c writes a velocity). Every read of a pointer goes through HellForge's checked read. */
#include "works.h"

uint32_t g_body, g_held;
uint64_t g_held_type;

#define ENTITY_MAP 0xF1AEB0u     /* EntityManager: its map of entity ids */
#define ENTITY_RECORDS 0xF32F18u /* 24 bytes each: +0 resource, +8 entity, +12 unit */

static int Read(HfMod* mod, uintptr_t from, void* to, size_t size) { return from >= 0x10000 && HF_API(mod)->read(from, to, size) == 0; }

/* The game's hash maps: rows of {key, value} from key * multiplier on, until an empty one. */
int MapFind(HfMod* mod, uintptr_t header, uint32_t key, uint32_t* value)
{
    struct { uint64_t rows; uint32_t capacity, empty, multiplier, pad; } h;
    if (!Read(mod, header, &h, sizeof h) || h.rows == 0 || h.capacity == 0 || h.capacity > 1u << 22 || key == h.empty) return 0;
    uint32_t start = key * h.multiplier;
    for (uint32_t i = 0; i < h.capacity; i++)
    {
        uint32_t row[2];
        if (!Read(mod, (uintptr_t)h.rows + (size_t)((start + i) % h.capacity) * sizeof row, row, sizeof row) || row[0] == h.empty) return 0;
        if (row[0] == key) { *value = row[1]; return row[1] != 0xFFFFFFFFu; }
    }
    return 0;
}

uint64_t TypeOf(HfMod* mod, uint32_t entity, uint32_t* unit)
{
    struct { uint64_t resource; uint32_t entity, unit; } d;
    uint32_t at;
    uintptr_t m = (uintptr_t)hf_global_EntityManager(mod);
    if (entity == 0 || m == 0 || !MapFind(mod, m + ENTITY_MAP, entity, &at)) return 0;
    if (!Read(mod, m + ENTITY_RECORDS + (size_t)at * 24u, &d, sizeof d) || d.entity != entity) return 0;
    if (unit != NULL) *unit = d.unit;
    return d.resource;
}

int BodyOf(HfMod* mod, uint32_t entity, Body* out)
{
    const HfMotionManager* m = hf_global_MotionManager(mod);
    if (entity == 0 || m == NULL || m->descriptors == NULL || m->records == NULL || m->positions == NULL || m->count > 200000) return 0;
    for (uint32_t i = 0; i < m->count; i++)
    {
        const uint8_t* d = ((uint8_t* const*)m->descriptors)[i];
        if (d == NULL || !(d[0x14] & 1) || *(const uint32_t*)(d + 8) != entity) continue;
        out->index = i;
        out->record = (uint8_t*)m->records + (size_t)i * 0x84u;
        out->velocity = (float*)out->record;
        out->at = (const float*)((const uint8_t*)m->positions + (size_t)i * 0xA4u);
        return 1;
    }
    return 0;
}

int Carries(HfMod* mod, uint32_t carrier, uint32_t child)
{
    uintptr_t m = (uintptr_t)hf_global_MountManager(mod);
    uint64_t records;
    uint32_t at, on[6];
    if (m == 0 || carrier == 0 || child == 0 || !MapFind(mod, m + 0x20, carrier, &at)) return 0;
    if (!Read(mod, m + 0x48, &records, sizeof records) || !Read(mod, (uintptr_t)records + (size_t)at * sizeof on, on, sizeof on)) return 0;
    for (int i = 0; i < 5; i++) if (on[i] == child) return 1;
    return 0;
}

/* Someone seated moves with what they sit in: their motion record names its index. */
int Aboard(HfMod* mod, uint32_t vehicle)
{
    Body self, it;
    if (!BodyOf(mod, g_body, &self) || !BodyOf(mod, vehicle, &it)) return 0;
    return *(const uint32_t*)(self.record + 0x3C) == it.index;
}

uint32_t Worn(HfMod* mod)
{
    uintptr_t m = (uintptr_t)hf_global_InventoryManager(mod);
    uint64_t records;
    uint32_t at, pack;
    if (m == 0 || g_body == 0 || !MapFind(mod, m + 0x28, g_body, &at)) return 0;
    if (!Read(mod, m + 0x50, &records, sizeof records) || !Read(mod, (uintptr_t)records + (size_t)at * 0x30u + 0x0C, &pack, sizeof pack)) return 0;
    return pack == 0xFFFFFFFFu ? 0 : pack;
}

int MenuOpen(HfMod* mod)
{
    const HfMenuStates* m = hf_global_MenuStates(mod);
    return m == NULL || m->presenter != 0 || m->depth != 0;
}

int IsJoiner(HfMod* mod)
{
    HfSession s = {0};
    HF_API(mod)->session(mod, &s);
    return s.role == HF_SESSION_JOINER;
}

int Facing(HfMod* mod, uint32_t unit, float at[3], float* yaw)
{
    HfFn_UnitFromHandle there = hf_fn_UnitFromHandle(mod);
    HfFn_UnitWorldPose pose = hf_fn_UnitWorldPose(mod);
    const float* p = unit != 0 && there != NULL && pose != NULL && there(unit) != NULL ? pose(unit, 0) : NULL;
    if (p == NULL) return 0;
    if (at != NULL) memcpy(at, p + 12, 3 * sizeof(float));
    if (yaw != NULL) *yaw = atan2f(p[1], p[0]);
    return 1;
}
