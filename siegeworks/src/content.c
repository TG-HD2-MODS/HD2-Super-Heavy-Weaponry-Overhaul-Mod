/* What the gear files describe, given to HellForge. An item HellForge refuses is left out, with what needs it, and the rest goes on. */
#include "works.h"

int RefGood(Ref ref) { return ref.item == NULL || ref.item->id != 0; }
uint64_t RefId(Ref ref)
{
    if (ref.item == NULL) return ref.value;
    return ref.item->kind == K_GUN || ref.item->kind == K_PART ? ref.item->entity : ref.item->id;
}
static const char* Said(const char* text) { return text[0] != 0 ? text : NULL; }

/* The first thing it is made of that was not added, or NULL. */
static const char* Missing(const Item* it)
{
    const Ref* const refs[] = {&it->hurt, &it->hits, &it->ends, &it->looks_like, &it->fires, &it->flies, &it->runs, &it->after, &it->beams};
    for (size_t i = 0; i < sizeof refs / sizeof refs[0]; i++) if (!RefGood(*refs[i])) return refs[i]->item->key;
    for (int i = 0; i < it->mounts_n; i++) if (!RefGood(it->mounts[i].ref)) return it->mounts[i].ref.item->key;
    for (int i = 0; i < it->drops_n; i++) if (!RefGood(it->drops[i])) return it->drops[i].item->key;
    for (int i = 0; i < it->swaps_n; i++) if (!RefGood(it->swaps[i].round)) return it->swaps[i].round.item->key;
    for (int i = 0; i < it->stages_n; i++) if (!RefGood(it->stages[i].ref)) return it->stages[i].ref.item->key;
    for (int i = 0; i < it->edits_n; i++) if (!RefGood(it->edits[i].ref)) return it->edits[i].ref.item->key;
    return NULL;
}

static HfValue ValueOf(const Edit* e)
{
    uint64_t id = RefId(e->ref);
    int named = e->ref.item != NULL || e->ref.value != 0;
    HfValue v = {.type = e->field.type, .number = named ? (double)id : e->number, .u64 = named ? id : (uint64_t)e->number};
    return v;
}

/* The numbers set and taken, for HellForge to write whenever the game loads its entity data. One it refuses is left out and named, and the rest stays. */
static void Change(const HfApi* hf, HfMod* mod, const Item* it)
{
    for (int i = 0; i < it->edits_n; i++)
    {
        const Edit* e = &it->edits[i];
        HfValue v = ValueOf(e);
        int refused = e->op == EDIT_SET ? hf->set_field(mod, it->entity, &e->field, &v) : e->op == EDIT_TAKE ? hf->copy_field(mod, it->entity, RefId(e->ref), &e->field) : 0;
        if (refused != 0) hf->log(mod, "%s: %s was NOT changed: %s", it->key, e->name, hf->last_log(mod));
    }
}

static void Untag(const HfApi* hf, HfMod* mod, const Item* it)
{
    for (int bit = 0; bit < 64; bit++)
        if ((it->untag >> bit & 1) && hf->set_tag(mod, it->entity, 1ull << bit, 0) != 0) hf->log(mod, "%s: tag %d was NOT taken off: %s", it->key, bit, hf->last_log(mod));
}

static void AddPart(const HfApi* hf, HfMod* mod, Item* it)
{
    for (int i = 0; i < it->mounts_n; i++) it->mount_defs[i] = (HfMountDef){.slot = it->mounts[i].slot, .resource = RefId(it->mounts[i].ref)};
    it->def = (HfEntityDef){.size = sizeof it->def, .name = it->name, .base = it->base.value, .own_all = 1, .mount = it->mounts_n > 0 ? it->mount_defs : NULL, .behaviour_id = (uint32_t)RefId(it->flies), .model_from = RefId(it->model),
                            .title = Said(it->title), .designation = Said(it->named), .description = Said(it->about)};
    it->id = it->entity = hf->register_entity(mod, &it->def);
    if (it->id != 0) { Change(hf, mod, it); Untag(hf, mod, it); SeatsAdd(hf, mod, it); }
}

static void AddGun(const HfApi* hf, HfMod* mod, Item* it)
{
    HfWeapon w = {.size = sizeof w, .base = (uint32_t)it->base.value, .unit = it->name, .designation = Said(it->named), .name = it->title, .description = Said(it->about), .own_all = 1,
                  .projectile = (uint32_t)RefId(it->fires), .sound_from = (uint32_t)it->sounds.value, .beam = (uint32_t)RefId(it->beams)};
    it->id = hf->add_weapon(mod, &w);
    it->entity = it->id != 0 ? hf->weapon_entity((uint32_t)it->id) : 0;
    if (it->entity == 0) it->id = 0;
    else { Change(hf, mod, it); Untag(hf, mod, it); }
}

static void AddCall(const HfApi* hf, HfMod* mod, Item* it, uint32_t under, int place)
{
    static const uint64_t quiet[1] = {0x09F0FA5A99510465ull}; /* what the smoke strike sends, without what it would drop */
    HfStratagem s = {.size = sizeof s, .base = (uint32_t)it->base.value, .name = it->name, .title = it->title, .description = Said(it->about), .code = it->code, .cooldown = it->cooldown, .uses = it->uses,
                     .payload = quiet, .payload_count = 1, .loads_item = (uint32_t)it->needs.value, .category = it->category, .beam = it->beacon, .flags = it->traits, .selection_category = under, .selection_order = place};
    if (it->drops_n > 0)
    {
        for (int i = 0; i < it->drops_n; i++) it->payload[i] = RefId(it->drops[i]);
        s.payload = it->payload;
        s.payload_count = (uint32_t)it->drops_n;
    }
    it->id = hf->add_stratagem(mod, &s);
}

static void AddItem(const HfApi* hf, HfMod* mod, Item* it, uint32_t under, int place)
{
    switch (it->kind)
    {
    case K_HURT:
    {
        HfDamage d = {sizeof d, .base = (uint32_t)it->base.value, .name = it->name, .scale = it->scale};
        it->id = hf->add_damage(mod, &d);
        break;
    }
    case K_BLAST:
    {
        HfExplosion e = {sizeof e, .base = (uint32_t)it->base.value, .name = it->name, .damage = (uint32_t)RefId(it->hurt), .inner_radius = it->radius[0], .outer_radius = it->radius[1], .shockwave_radius = it->radius[2]};
        it->id = hf->add_explosion(mod, &e);
        break;
    }
    case K_ROUND:
    {
        HfProjectile p = {sizeof p, .base = (uint32_t)it->base.value, .name = it->name, .damage = (uint32_t)RefId(it->hurt), .visual_from = (uint32_t)RefId(it->looks_like), .impact_explosion = (uint32_t)RefId(it->hits),
                          .expiry_explosion = (uint32_t)RefId(it->ends), .title = Said(it->title)};
        it->id = hf->add_projectile(mod, &p);
        break;
    }
    case K_BEAM:
    {
        HfBeam b = {sizeof b, .base = (uint32_t)it->base.value, .name = it->name, .damage = (uint32_t)RefId(it->hurt), .radius = it->radius[0], .length = it->radius[1]};
        it->id = hf->add_beam(mod, &b);
        break;
    }
    case K_FLIGHT:
    {
        const float* f = it->flight;
        HfBehaviour b = {sizeof b, .base = (uint32_t)it->base.value, .hold_seconds = f[0], .orbit_radius = f[1], .orbit_height = f[2], .face_target = f[3] > 0.0f, .burst_seconds = f[4], .reserve_rounds = it->reserve, .aim_height = f[5]};
        it->id = hf->add_behaviour(mod, &b);
        break;
    }
    case K_PART: AddPart(hf, mod, it); break;
    case K_GUN: AddGun(hf, mod, it); break;
    case K_CALL: AddCall(hf, mod, it, under, place); break;
    case K_BOOSTER:
    {
        HfBooster b = {sizeof b, .base = (uint32_t)it->base.value, .name = it->name, .title = Said(it->title), .description = Said(it->about), .icon = it->icon};
        it->id = hf->add_booster(mod, &b);
        break;
    }
    case K_STRIKE: it->id = 1; break; /* ours: nothing of it is HellForge's */
    default: break;
    }
}

/* The player's own list: a key a line. */
static int LeftOut(const char* list, const char* key)
{
    size_t n = strlen(key);
    for (const char* s = list; s != NULL && (s = strstr(s, key)) != NULL; s += n)
        if ((s == list || strchr(" \t\r\n", s[-1]) != NULL) && (s[n] == 0 || strchr(" \t\r\n", s[n]) != NULL)) return 1;
    return 0;
}

void ContentAdd(const HfApi* hf, HfMod* mod)
{
    char* off = ReadOff();
    uint32_t headings[MAX_GEAR];
    int places[MAX_GEAR];
    for (int g = 0; g < g_gear_count; g++)
    {
        const Gear* gear = &g_gear[g];
        char name[128];
        int added = 0, place = 0;
        uint32_t under = 0;
        snprintf(name, sizeof name, "%s/heading", gear->mod);
        HfStratagemCategory c = {sizeof c, .name = name, .title = gear->heading, .sort_order = gear->order};
        for (int k = 0; k < g && under == 0; k++) if (!strcmp(g_gear[k].heading, gear->heading)) { under = headings[k]; place = places[k]; } /* gear of one heading stands together */
        if (under == 0) under = hf->add_stratagem_category(mod, &c);
        for (int i = gear->first; i < gear->first + gear->count; i++)
        {
            Item* it = g_items[i];
            const char* missing = Missing(it);
            if (LeftOut(off, it->key)) { hf->log(mod, "%s: left out, it is in off.txt", it->key); continue; }
            if (missing != NULL) { hf->log(mod, "%s: NOT ADDED, it needs %s", it->key, missing); continue; }
            AddItem(hf, mod, it, under, it->kind == K_CALL ? place++ : 0);
            if (it->id == 0) hf->log(mod, "%s: NOT ADDED: %s", it->key, hf->last_log(mod));
            else added++;
            if (it->id != 0 && it->kind >= K_PART && it->kind != K_STRIKE) hf->log(mod, "%s: %s, id %llx", it->key, it->title[0] ? it->title : "part", (unsigned long long)it->id);
        }
        headings[g] = under;
        places[g] = place;
        hf->log(mod, "%s: %d of %d things added", gear->heading, added, gear->count);
    }
    free(off);
}

static double Get(const uint8_t* at, const HfField* f)
{
    union { uint8_t b; uint16_t s; uint32_t u; int32_t i; float f; } v = {0};
    memcpy(&v, at, f->size < sizeof v ? f->size : sizeof v);
    return f->type == HF_TYPE_F32 ? (double)v.f : f->type == HF_TYPE_I32 ? (double)v.i : f->type == HF_TYPE_U8 ? (double)v.b : f->type == HF_TYPE_U16 ? (double)v.s : (double)v.u;
}
static void Put(uint8_t* at, const HfField* f, double value)
{
    union { uint8_t b; uint16_t s; uint32_t u; int32_t i; float f; } v = {0};
    double most = f->type == HF_TYPE_U8 ? 255.0 : f->type == HF_TYPE_U16 ? 65535.0 : f->type == HF_TYPE_I32 ? 2147483647.0 : 4294967295.0;
    if (f->type == HF_TYPE_F32) v.f = (float)value;
    else
    {
        value = floor(value + 0.5);
        value = value > most ? most : value;
        if (f->type == HF_TYPE_I32) v.i = (int32_t)value;
        else if (value < 0.0) v.u = 0;
        else if (f->type == HF_TYPE_U8) v.b = (uint8_t)value;
        else if (f->type == HF_TYPE_U16) v.s = (uint16_t)value;
        else v.u = (uint32_t)value;
    }
    memcpy(at, &v, f->size < sizeof v ? f->size : sizeof v);
}

/* A value times the file's number. The game may load its data again: then the value is the game's once more, and only then is it scaled again. */
static void Scale(HfMod* mod, Item* it, Edit* e, uint8_t* record)
{
    uint8_t* at = record + e->field.offset;
    double was = Get(at, &e->field);
    if (e->written && was == e->last) return;
    double now = was * e->number;
    if (e->field.type != HF_TYPE_F32 && was >= 1.0 && now < 1.0) now = 1.0; /* a third of 2 magazines is still one */
    Put(at, &e->field, now);
    e->last = Get(at, &e->field);
    e->written = 1;
    HF_API(mod)->log(mod, "%s: %s.%u %g -> %g", it->key, e->name, e->field.offset, was, e->last);
}

/* A strike is added on the smoke strike, the only base known to bring nothing of its own down, so it gets its icon from here. */
#define VANILLA_ROWS 0x37CB600u /* game.dll: a pointer to each stratagem's row, by type */
#define ROW_ICON 0xB0
void ContentIcons(HfMod* mod)
{
    static int done;
    static float waited;
    const HfApi* hf = HF_API(mod);
    if (done) return;
    uintptr_t game = hf->module_base("game.dll", NULL);
    int left = 0;
    for (int i = 0; i < g_item_count; i++)
    {
        const Item* it = g_items[i];
        uint64_t from = 0, icon = 0;
        uint32_t type = 0;
        if (it->kind != K_CALL || it->id == 0 || it->icon == 0) continue;
        uint8_t* row = (uint8_t*)hf->stratagem_row((uint32_t)it->id);
        if (row == NULL) { left++; continue; }
        if (game == 0 || it->icon > 149 || hf->read(game + VANILLA_ROWS + (uintptr_t)it->icon * 8u, &from, sizeof from) != 0 || hf->read((uintptr_t)from, &type, sizeof type) != 0 || type != it->icon
            || hf->read((uintptr_t)from + ROW_ICON, &icon, sizeof icon) != 0 || icon == 0) hf->log(mod, "%s: keeps its base's icon", it->key);
        else memcpy(row + ROW_ICON, &icon, sizeof icon);
    }
    waited += 1.0f / 60.0f;
    done = left == 0 || waited > 600.0f;
}

static int g_rows, g_entities; /* what is loaded */

/* A part that fires a beam of the file's: which type its base fires is only in its record, so the rest of that beam's row is copied now. */
static void Beams(HfMod* mod)
{
    const HfApi* hf = HF_API(mod);
    HfFn_BeamInfoOf row_of = hf_fn_BeamInfoOf(mod);
    if (!g_rows || !g_entities) return;
    for (int i = 0; i < g_item_count; i++)
    {
        const Item* it = g_items[i];
        const Item* beam = it->beams.item;
        if (it->kind != K_PART || it->id == 0 || beam == NULL) continue;
        uint32_t* type = hf->record(mod, it->entity, HfBeamWeapon_INFO, sizeof(HfBeamWeapon)); /* the record starts with the type */
        HfBeamSettings* to = (HfBeamSettings*)hf->beam_row((uint32_t)beam->id);
        if (type != NULL && *type == beam->id) continue;
        const HfBeamSettings* from = type != NULL && *type > 0 && *type < 31 && row_of != NULL ? row_of(*type) : NULL;
        if (to == NULL || from == NULL) { hf->log(mod, "%s: its base's beam is NOT known, so it stays", it->key); continue; }
        memcpy((uint8_t*)to + 4, (const uint8_t*)from + 4, sizeof *to - 4);
        if (beam->radius[0] > 0.0f) to->radius = beam->radius[0];
        if (beam->radius[1] > 0.0f) to->length = beam->radius[1];
        if (RefId(beam->hurt) != 0) to->damage = (uint32_t)RefId(beam->hurt);
        hf->log(mod, "%s: its beam is like %u, %.0f m long, damage %u", it->key, *type, (double)to->length, to->damage);
        *type = (uint32_t)beam->id;
    }
}

void ContentRows(HfMod* mod)
{
    g_rows = 1;
    const HfApi* hf = HF_API(mod);
    for (int i = 0; i < g_item_count; i++)
    {
        Item* it = g_items[i];
        if (it->id == 0 || it->edits_n == 0 || it->kind < K_HURT || it->kind > K_BEAM) continue;
        uint32_t id = (uint32_t)it->id;
        uint8_t* row = (uint8_t*)(it->kind == K_HURT ? hf->damage_row(id) : it->kind == K_BLAST ? hf->explosion_row(id) : it->kind == K_ROUND ? hf->projectile_row(id) : hf->beam_row(id));
        if (row == NULL) { hf->log(mod, "%s: its row is NOT there, so its numbers are the base's", it->key); continue; }
        for (int k = 0; k < it->edits_n; k++)
        {
            Edit* e = &it->edits[k];
            if (e->op == EDIT_SCALE) { Scale(mod, it, e, row); continue; }
            HfValue v = ValueOf(e);
            hf->log(mod, "%s: %s.%u %g -> %g", it->key, e->name, e->field.offset, Get(row + e->field.offset, &e->field), v.number);
            Put(row + e->field.offset, &e->field, v.number);
        }
    }
    Beams(mod);
}

void ContentEntities(HfMod* mod)
{
    g_entities = 1;
    const HfApi* hf = HF_API(mod);
    for (int i = 0; i < g_item_count; i++)
    {
        Item* it = g_items[i];
        if (it->entity == 0) continue;
        for (int k = 0; k < it->edits_n; k++)
        {
            Edit* e = &it->edits[k];
            if (e->op != EDIT_SCALE) continue;
            uint8_t* record = hf->record(mod, it->entity, e->field.component, e->field.layout, (uint32_t)e->record);
            if (record == NULL) hf->log(mod, "%s: %s is NOT there to scale: %s", it->key, e->name, hf->last_log(mod));
            else Scale(mod, it, e, record);
        }
    }
    Beams(mod);
    for (int g = 0; g < g_gear_count; g++)
        for (int k = 0; k < g_gear[g].holds_n; k++)
            if (hf->load_package(mod, g_gear[g].holds[k]) == 0) hf->log(mod, "package %016llx is NOT held: %s", (unsigned long long)g_gear[g].holds[k], hf->last_log(mod));
}
