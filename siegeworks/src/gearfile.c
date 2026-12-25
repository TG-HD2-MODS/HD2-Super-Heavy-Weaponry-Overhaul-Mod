/* gear.txt: a line opens an item (`round KEY BASE`), the lines after it say what is different. Anything that is not understood
 * refuses the whole file, with the line. */
#include "works.h"

Item* g_items[MAX_ITEMS];
int g_item_count;
Gear g_gear[MAX_GEAR];
int g_gear_count;

#define MAX_WORDS 24
typedef struct Line { char* word[MAX_WORDS]; int n, at; const Gear* gear; int first; char* why; size_t why_size; } Line;

static int Refuse(Line* l, const char* text, const char* what)
{
    if (l->why[0] == 0) snprintf(l->why, l->why_size, "line %d: %s %s", l->at, text, what);
    return 0;
}

/* Splits a line where it stands. "..." is one word. 0: a quote that never ends or too many words. */
static int Split(char* s, Line* l)
{
    l->n = 0;
    for (;;)
    {
        while (*s == ' ' || *s == '\t' || *s == '\r') s++;
        if (*s == 0 || *s == '#') return 1;
        if (l->n == MAX_WORDS) return 0;
        if (*s == '"')
        {
            l->word[l->n++] = ++s;
            while (*s != 0 && *s != '"') s++;
            if (*s == 0) return 0;
            *s++ = 0;
            if (*s != 0 && *s != ' ' && *s != '\t' && *s != '\r') return 0;
        }
        else
        {
            l->word[l->n++] = s;
            while (*s != 0 && *s != ' ' && *s != '\t' && *s != '\r') s++;
            if (*s == 0) return 1;
            *s++ = 0;
        }
    }
}

static int Number(Line* l, int i, double low, double high, double* out)
{
    char* end;
    if (i >= l->n) return Refuse(l, "a number is missing after", l->word[0]);
    double v = strtod(l->word[i], &end);
    if (end == l->word[i] || *end != 0 || !(v >= low && v <= high)) return Refuse(l, "not a number that fits:", l->word[i]);
    *out = v;
    return 1;
}
static int Floats(Line* l, int from, int count, double low, double high, float* out)
{
    double v;
    for (int i = 0; i < count; i++) { if (!Number(l, from + i, low, high, &v)) return 0; out[i] = (float)v; }
    return 1;
}
static int Text(Line* l, int i, char* out, size_t size)
{
    if (i >= l->n || l->word[i][0] == 0) return Refuse(l, "a text is missing after", l->word[0]);
    if (strlen(l->word[i]) >= size) return Refuse(l, "too long:", l->word[i]);
    strcpy(out, l->word[i]);
    return 1;
}

static int CompareName(const void* key, const void* row) { return strcmp(key, ((const ConstName*)row)->name); }
static int CompareField(const void* key, const void* row) { return strcmp(key, ((const FieldName*)row)->name); }

static Item* OfFile(const Line* l, const char* key)
{
    for (int i = l->first; i < g_item_count; i++) if (!strcmp(g_items[i]->key, key)) return g_items[i];
    return NULL;
}

/* @key of an item above, a number or 0x... of the game's, or one of HellForge's names, whose kind (`ROUND`) may be left out. */
static int Reference(Line* l, int i, const char* kind, Ref* out)
{
    char full[128];
    if (i >= l->n) return Refuse(l, "something is missing after", l->word[0]);
    const char* w = l->word[i];
    memset(out, 0, sizeof *out);
    if (w[0] == '@') return (out->item = OfFile(l, w + 1)) != NULL ? 1 : Refuse(l, "nothing above is called", w);
    if (w[0] >= '0' && w[0] <= '9')
    {
        char* end;
        out->value = strtoull(w, &end, !strncmp(w, "0x", 2) ? 16 : 10);
        return *end == 0 && out->value != 0 ? 1 : Refuse(l, "not an id:", w);
    }
    const ConstName* found = NULL;
    if (kind != NULL && snprintf(full, sizeof full, "%s_%s", kind, w) < (int)sizeof full) found = bsearch(full, kNames, (size_t)kNameCount, sizeof kNames[0], CompareName);
    if (found == NULL) found = bsearch(w, kNames, (size_t)kNameCount, sizeof kNames[0], CompareName);
    if (found == NULL) return Refuse(l, "HellForge has no name", w);
    out->value = found->value;
    return 1;
}

/* Component.field, or Component.field.2 for the third of a row of values. */
static int FieldOf(Line* l, const char* word, Edit* e)
{
    char name[96];
    long at = 0;
    if (strlen(word) >= sizeof name) return Refuse(l, "no such field:", word);
    strcpy(name, word);
    char* dot = strrchr(name, '.');
    if (dot != NULL && dot[1] >= '0' && dot[1] <= '9') { at = strtol(dot + 1, NULL, 10); *dot = 0; }
    const FieldName* f = bsearch(name, kFields, (size_t)kFieldCount, sizeof kFields[0], CompareField);
    if (f == NULL || at < 0 || at >= f->count) return Refuse(l, "no such field:", word);
    e->field = f->field;
    e->field.offset = (uint16_t)(f->field.offset + at * f->field.size);
    e->field.line = (uint32_t)l->at;
    e->record = f->record;
    e->name = f->name;
    return 1;
}

static int NeedKind(Line* l, const Item* it, unsigned kinds) { return kinds >> it->kind & 1 ? 1 : Refuse(l, "does not belong here:", l->word[0]); }
#define OF(k) (1u << (k))
#define ENTITIES (OF(K_PART) | OF(K_GUN))
#define ROWS (OF(K_HURT) | OF(K_BLAST) | OF(K_ROUND) | OF(K_BEAM))

static int EditLine(Line* l, Item* it)
{
    const char* w = l->word[0];
    if (!NeedKind(l, it, ENTITIES | ROWS)) return 0;
    if (it->edits_n == MAX_EDITS) return Refuse(l, "too many changes for", it->key);
    if (l->n != 3) return Refuse(l, "a field and a value belong after", w);
    Edit* e = &it->edits[it->edits_n];
    if (!FieldOf(l, l->word[1], e)) return 0;
    static const char* const rows[] = {[K_HURT] = "DamageInfo.", [K_BLAST] = "ExplosionSettings.", [K_ROUND] = "ProjectileSettings.", [K_BEAM] = "BeamSettings."};
    if ((ROWS >> it->kind & 1) && strncmp(e->name, rows[it->kind], strlen(rows[it->kind])) != 0) return Refuse(l, "that field is not in its table:", l->word[1]);
    if (!strcmp(w, "take"))
    {
        e->op = EDIT_TAKE;
        if (!(ENTITIES >> it->kind & 1)) return Refuse(l, "only guns and parts can", w);
        if (!Reference(l, 2, "ENTITY", &e->ref)) return 0;
    }
    else if (!strcmp(w, "scale"))
    {
        e->op = EDIT_SCALE;
        if (!Number(l, 2, 0.0, 1000.0, &e->number)) return 0;
        if (e->field.type == HF_TYPE_U64) return Refuse(l, "an id cannot be scaled:", l->word[1]);
    }
    else
    {
        char* end;
        e->op = EDIT_SET;
        e->number = strtod(l->word[2], &end);
        if (*end != 0 || end == l->word[2])
        {
            if (!Reference(l, 2, NULL, &e->ref)) return 0;
        }
        else if (e->field.type != HF_TYPE_F32 && e->number != floor(e->number)) return Refuse(l, "a whole number belongs in", l->word[1]);
    }
    it->edits_n++;
    return 1;
}

static int KeyCode(const char* w)
{
    if (w[0] != 0 && w[1] == 0 && ((w[0] >= 'A' && w[0] <= 'Z') || (w[0] >= '0' && w[0] <= '9'))) return w[0];
    return 0;
}

static int StageLine(Line* l, Item* it)
{
    static const char* const shapes[SHAPE_COUNT] = {"point", "scatter", "line", "across", "ring"};
    static const char* const whats[WHAT_COUNT] = {"blast", "shell", "burn"};
    static const char* const kinds[WHAT_COUNT] = {"EXPLOSION", "PROJECTILE", "STATUS"};
    double v;
    if (it->stages_n == MAX_STAGES) return Refuse(l, "too many stages in", it->key);
    if (l->n != 9) return Refuse(l, "a stage is: stage START SHAPE A B COUNT EVERY WHAT WHICH, not", l->word[0]);
    Stage* s = &it->stages[it->stages_n];
    if (!Floats(l, 1, 1, 0, 300, &s->at)) return 0;
    for (s->shape = 0; s->shape < SHAPE_COUNT && strcmp(l->word[2], shapes[s->shape]) != 0;) s->shape++;
    if (s->shape == SHAPE_COUNT) return Refuse(l, "no such shape:", l->word[2]);
    if (!Floats(l, 3, 1, 0, 400, &s->a) || !Floats(l, 4, 1, 0, 400, &s->b)) return 0;
    if (!Number(l, 5, 1, 400, &v)) return 0;
    s->count = (int)v;
    if (!Floats(l, 6, 1, 0, 60, &s->every)) return 0;
    for (s->what = 0; s->what < WHAT_COUNT && strcmp(l->word[7], whats[s->what]) != 0;) s->what++;
    if (s->what == WHAT_COUNT) return Refuse(l, "no such effect:", l->word[7]);
    if (!Reference(l, 8, kinds[s->what], &s->ref)) return 0;
    if (s->ref.item != NULL && s->ref.item->kind != (s->what == WHAT_BLAST ? K_BLAST : K_ROUND)) return Refuse(l, "the wrong kind of item:", l->word[8]);
    if (s->what == WHAT_BURN && s->ref.item != NULL) return Refuse(l, "only the game's own statuses burn, not", l->word[8]);
    it->stages_n++;
    return 1;
}

static int Property(Line* l, Item* it)
{
    const char* w = l->word[0];
    double v;
#define IS(name, kinds) (!strcmp(w, name) && (NeedKind(l, it, kinds) || (l->n = -1)))
#define WRONG (l->n < 0)
    if (!strcmp(w, "set") || !strcmp(w, "scale") || !strcmp(w, "take")) return EditLine(l, it);
    if (IS("title", ENTITIES | OF(K_CALL) | OF(K_BOOSTER) | OF(K_ROUND))) return !WRONG && Text(l, 1, it->title, sizeof it->title);
    if (IS("about", ENTITIES | OF(K_CALL) | OF(K_BOOSTER))) return !WRONG && Text(l, 1, it->about, sizeof it->about);
    if (IS("named", ENTITIES)) return !WRONG && Text(l, 1, it->named, sizeof it->named);
    if (IS("damage", OF(K_BLAST) | OF(K_ROUND) | OF(K_BEAM) | OF(K_GUN))) return !WRONG && Reference(l, 1, "DAMAGE", &it->hurt);
    if (IS("radius", OF(K_BLAST))) return !WRONG && Floats(l, 1, 3, 0, 200, it->radius);
    if (IS("size", OF(K_BEAM))) return !WRONG && Floats(l, 1, 2, 0, 1000, it->radius);
    if (IS("hits", OF(K_ROUND))) return !WRONG && Reference(l, 1, "EXPLOSION", &it->hits);
    if (IS("ends", OF(K_ROUND))) return !WRONG && Reference(l, 1, "EXPLOSION", &it->ends);
    if (IS("looks", OF(K_ROUND))) return !WRONG && Reference(l, 1, "PROJECTILE", &it->looks_like);
    if (IS("beams", ENTITIES)) { if (WRONG || !Reference(l, 1, NULL, &it->beams)) return 0; return it->beams.item != NULL && it->beams.item->kind == K_BEAM ? 1 : Refuse(l, "not one of the file's beams:", l->word[1]); }
    if (IS("fires", OF(K_GUN))) return !WRONG && Reference(l, 1, "PROJECTILE", &it->fires);
    if (IS("sounds", OF(K_GUN))) return !WRONG && Reference(l, 1, "ITEM", &it->sounds);
    if (IS("model", OF(K_PART))) return !WRONG && Reference(l, 1, "ENTITY", &it->model);
    if (IS("mount", OF(K_PART)))
    {
        if (WRONG || !Number(l, 1, 0, 15, &v)) return 0;
        if (it->mounts_n == MAX_MOUNTS) return Refuse(l, "too many mounts on", it->key);
        it->mounts[it->mounts_n].slot = (uint32_t)v;
        return Reference(l, 2, "ENTITY", &it->mounts[it->mounts_n++].ref);
    }
    if (IS("seat", OF(K_PART)))
    {
        if (WRONG) return 0;
        if (l->n != 8) return Refuse(l, "a seat is: seat SLOT @PART NODE X Y Z TURN, not", w);
        if (it->mounts_n == MAX_MOUNTS) return Refuse(l, "too many mounts on", it->key);
        Mounted* m = &it->mounts[it->mounts_n++];
        m->seat = 1;
        if (!Number(l, 1, 0, 4, &v) || !Reference(l, 2, "ENTITY", &m->ref) || !Text(l, 3, m->node, sizeof m->node) || !Floats(l, 4, 3, -50, 50, m->at) || !Floats(l, 7, 1, -360, 360, &m->turn)) return 0;
        m->slot = (uint32_t)v;
        return m->ref.item != NULL && m->ref.item->kind == K_PART ? 1 : Refuse(l, "a seat takes a part of the file, not", l->word[2]);
    }
    if (IS("flies", OF(K_PART))) return !WRONG && Reference(l, 1, "BEHAVIOUR", &it->flies);
    if (IS("flight", OF(K_FLIGHT)))
    {
        if (WRONG || !Floats(l, 1, 6, 0, 600, it->flight) || !Number(l, 7, 0, 100000, &v)) return 0;
        it->reserve = (uint32_t)v;
        return 1;
    }
    if (IS("code", OF(K_CALL)))
    {
        if (WRONG || !Text(l, 1, it->code, sizeof it->code)) return 0;
        size_t n = strlen(it->code);
        return n >= 3 && n <= 9 && strspn(it->code, "UDLR") == n ? 1 : Refuse(l, "a code is 3 to 9 of U, D, L and R, not", it->code);
    }
    if (IS("cooldown", OF(K_CALL))) return !WRONG && Floats(l, 1, 1, 1, 3600, &it->cooldown);
    if (IS("uses", OF(K_CALL))) { if (WRONG || !Number(l, 1, -1, 99, &v)) return 0; it->uses = (int)v; return 1; }
    if (IS("icon", OF(K_BOOSTER) | OF(K_CALL))) { Ref r; if (WRONG || !Reference(l, 1, it->kind == K_CALL ? "STRATAGEM" : NULL, &r)) return 0; it->icon = r.value; return 1; }
    if (IS("untag", ENTITIES)) { Ref r; if (WRONG || !Reference(l, 1, "TAG", &r)) return 0; it->untag |= r.value; return 1; }
    if (IS("drops", OF(K_CALL)))
    {
        if (WRONG || l->n < 2 || l->n > 9) return Refuse(l, "1 to 8 things belong after", w);
        for (it->drops_n = 0; it->drops_n < l->n - 1; it->drops_n++)
            if (!strcmp(l->word[it->drops_n + 1], "-")) memset(&it->drops[it->drops_n], 0, sizeof it->drops[0]);
            else if (!Reference(l, it->drops_n + 1, "ENTITY", &it->drops[it->drops_n])) return 0;
        return 1;
    }
    if (IS("needs", OF(K_CALL))) return !WRONG && Reference(l, 1, "ITEM", &it->needs);
    if (IS("runs", OF(K_CALL))) { if (WRONG || !Reference(l, 1, NULL, &it->runs)) return 0; return it->runs.item != NULL && it->runs.item->kind == K_STRIKE ? 1 : Refuse(l, "not a strike:", l->word[1]); }
    if (IS("traits", OF(K_CALL)))
    {
        Ref r;
        if (WRONG) return 0;
        for (int i = 1; i < l->n; i++) { if (!Reference(l, i, "TRAIT", &r)) return 0; it->traits |= (uint32_t)r.value; }
        return 1;
    }
    if (IS("category", OF(K_CALL))) { Ref r; if (WRONG || !Reference(l, 1, "CATEGORY", &r)) return 0; it->category = (uint32_t)r.value; return 1; }
    if (IS("beacon", OF(K_CALL))) { Ref r; if (WRONG || !Reference(l, 1, "BEAM", &r)) return 0; it->beacon = (uint32_t)r.value; return 1; }
    if (IS("swap", ENTITIES))
    {
        if (WRONG) return 0;
        if (it->swaps_n == MAX_SWAPS) return Refuse(l, "too many rounds to swap on", it->key);
        Swap* s = &it->swaps[it->swaps_n++];
        if (!Text(l, 1, s->name, sizeof s->name) || !Reference(l, 2, "PROJECTILE", &s->round) || !Floats(l, 3, 1, 0, 60, &s->every) || !Number(l, 4, 1, 100, &v)) return 0;
        s->cost = (int)v;
        return 1;
    }
    if (IS("swap_key", ENTITIES))
    {
        if (WRONG || l->n < 2) return Refuse(l, "a key is missing after", w);
        it->swap_key = KeyCode(l->word[1]);
        if (it->swap_key == 0) return Refuse(l, "a key is one of A to Z and 0 to 9, not", l->word[1]);
        return Floats(l, 2, 1, 0, 10, &it->swap_time);
    }
    if (IS("clip", ENTITIES)) { if (WRONG || !Number(l, 1, 1, 2047, &v)) return 0; it->clip = (int)v; return 1; }
    if (IS("spare", ENTITIES)) { if (WRONG || !Number(l, 1, 0, 999, &v)) return 0; it->spare = (int)v; return 1; }
    if (IS("jump", OF(K_PART))) return !WRONG && Floats(l, 1, 4, 0.1, 60, it->jump);
    if (IS("brace", OF(K_PART))) return !WRONG && Floats(l, 1, 1, 0.1, 30, &it->brace);
    if (IS("wears", ENTITIES))
    {
        if (WRONG) return 0;
        if (it->looks_n == MAX_LOOKS) return Refuse(l, "too many models on", it->key);
        Look* k = &it->looks[it->looks_n++];
        return Text(l, 1, k->unit, sizeof k->unit) && Text(l, 2, k->node, sizeof k->node) && Floats(l, 3, 3, -50, 50, k->at) && Floats(l, 6, 1, -360, 360, &k->yaw) && Floats(l, 7, 1, 0.01, 100, &k->scale);
    }
    if (IS("bare", ENTITIES)) { if (WRONG) return 0; it->bare = 1; return 1; }
    if (IS("solid", OF(K_PART)))
    {
        if (WRONG) return 0;
        if (it->solids_n == MAX_SOLIDS) return Refuse(l, "too many solid boxes on", it->key);
        Solid* s = &it->solids[it->solids_n++];
        if (!Floats(l, 1, 3, -50, 50, s->at) || !Floats(l, 4, 3, 0.05, 50, s->half) || !Floats(l, 7, 1, -360, 360, &s->yaw)) return 0;
        for (int k = 0; k < 3; k++) s->half[k] *= 0.5f;
        return 1;
    }
    if (IS("feeds", OF(K_PART))) { if (WRONG || !Floats(l, 1, 4, 0.01, 100, it->feeds)) return 0; it->feeds_n = (int)it->feeds[3]; return 1; }
    if (IS("armor", OF(K_PART))) return !WRONG && Floats(l, 1, 1, 0.2, 1, &it->armor);
    if (IS("slow", OF(K_PART))) return !WRONG && Floats(l, 1, 1, 0.3, 1, &it->slow);
    if (IS("steady", OF(K_BOOSTER))) return !WRONG && Floats(l, 1, 2, 0.1, 1, it->steady);
    if (IS("warn", OF(K_STRIKE))) return !WRONG && Floats(l, 1, 1, 0, 60, &it->warn) && Text(l, 2, it->warning, sizeof it->warning);
    if (IS("stage", OF(K_STRIKE))) return !WRONG && StageLine(l, it);
    if (IS("sticks", OF(K_STRIKE))) { if (WRONG) return 0; it->sticks = 1; return 1; }
    if (IS("after", OF(K_STRIKE))) { if (WRONG || !Reference(l, 1, NULL, &it->after)) return 0; return it->after.item != NULL && it->after.item->kind == K_BLAST ? 1 : Refuse(l, "not one of the file's blasts:", l->word[1]); }
#undef IS
#undef WRONG
    return l->n < 0 ? 0 : Refuse(l, "not understood:", w);
}

static int Open(Line* l, Kind kind, const char* base, Item** out)
{
    if (l->n < 2) return Refuse(l, "a name is missing after", l->word[0]);
    const char* key = l->word[1];
    if (strlen(key) >= KEY_SIZE || strspn(key, "abcdefghijklmnopqrstuvwxyz0123456789_") != strlen(key)) return Refuse(l, "a name is small letters, digits and _, not", key);
    if (OfFile(l, key) != NULL) return Refuse(l, "there are two called", key);
    if (g_item_count == MAX_ITEMS) return Refuse(l, "no room for another item:", key);
    Item* it = calloc(1, sizeof *it);
    if (it == NULL) return Refuse(l, "out of memory at", key);
    it->kind = kind;
    it->line = l->at;
    it->scale = it->armor = it->slow = 1.0f;
    it->clip = it->spare = -1;
    strcpy(it->key, key);
    snprintf(it->name, sizeof it->name, "%s/%s", l->gear->mod, key);
    if (base != NULL && !Reference(l, 2, base, &it->base)) { free(it); return 0; }
    if (it->base.item != NULL) { free(it); return Refuse(l, "a base is one of the game's own, not", l->word[2]); }
    double v = 1.0;
    if (kind == K_HURT && l->n > 3 && !Number(l, 3, 0.05, 20, &v)) { free(it); return 0; }
    it->scale = (float)v;
    g_items[g_item_count++] = it;
    *out = it;
    return 1;
}

/* Where a seat sits is kept in its part, so a part can be one seat only. */
static int Seats(Line* l, const Item* it)
{
    int seats = 0;
    for (int i = 0; i < it->mounts_n; i++)
    {
        const Mounted* m = &it->mounts[i];
        for (int k = 0; k < i; k++) if (it->mounts[k].slot == m->slot) return Refuse(l, "two things on one slot of", it->key);
        seats += m->seat;
        for (int n = l->first; m->seat && n < g_item_count; n++)
            for (int k = 0; k < g_items[n]->mounts_n; k++)
                if (&g_items[n]->mounts[k] != m && g_items[n]->mounts[k].ref.item == m->ref.item) return Refuse(l, "each seat needs a part of its own, and there are two of", m->ref.item->key);
    }
    for (int i = 0; seats > 0 && i < it->mounts_n; i++) if (it->mounts[i].ref.item != NULL) it->mounts[i].ref.item->crewed = 1;
    return 1;
}

static int Complete(Line* l, const Item* it)
{
    l->at = it->line;
    if (!Seats(l, it)) return 0;
    if (it->kind == K_CALL && it->runs.item == NULL && it->drops_n == 0) return Refuse(l, "this call neither drops nor runs anything:", it->key);
    if (it->kind == K_CALL && (it->title[0] == 0 || it->code[0] == 0)) return Refuse(l, "a title or a code is missing on", it->key);
    if (it->kind == K_GUN && it->title[0] == 0) return Refuse(l, "a title is missing on", it->key);
    if (it->kind == K_STRIKE && it->stages_n == 0) return Refuse(l, "this strike has no stage:", it->key);
    if (it->swaps_n > 0 && it->swap_key == 0) return Refuse(l, "a swap_key is missing on", it->key);
    if (it->after.item != NULL)
        for (int i = 0; i < it->stages_n; i++) if (it->stages[i].ref.item == it->after.item) return Refuse(l, "this strike would start itself again and again:", it->key);
    return 1;
}

int GearParse(Gear* gear, const char* text, char* why, size_t why_size)
{
    static const struct { const char* word; Kind kind; const char* base; } opens[] = {
        {"hurt", K_HURT, "DAMAGE"}, {"blast", K_BLAST, "EXPLOSION"}, {"round", K_ROUND, "PROJECTILE"}, {"beam", K_BEAM, "WEAPON_BEAM"}, {"flight_plan", K_FLIGHT, "BEHAVIOUR"},
        {"part", K_PART, "ENTITY"}, {"gun", K_GUN, "ITEM"}, {"call", K_CALL, "STRATAGEM"}, {"booster", K_BOOSTER, "BOOSTER"}, {"strike", K_STRIKE, NULL}};
    Line l = {.gear = gear, .first = g_item_count, .why = why, .why_size = why_size};
    Item* it = NULL;
    double v;
    int good = 1;
    char* all = malloc(strlen(text) + 1);
    if (all == NULL) return 0;
    strcpy(all, text);
    why[0] = 0;
    for (char *s = all, *next; good && s != NULL; s = next)
    {
        next = strchr(s, '\n');
        if (next != NULL) *next++ = 0;
        l.at++;
        if (!Split(s, &l)) { good = Refuse(&l, "a quote does not end, or there are too many words", ""); break; }
        if (l.n == 0) continue;
        if (!strcmp(l.word[0], "heading")) { good = Text(&l, 1, gear->heading, sizeof gear->heading) && Number(&l, 2, -1000, 1000, &v); gear->order = (int)v; continue; }
        if (!strcmp(l.word[0], "models")) { good = Text(&l, 1, gear->package, sizeof gear->package); continue; }
        if (!strcmp(l.word[0], "holds"))
        {
            for (int i = 1; good && i < l.n; i++)
            {
                Ref r;
                good = gear->holds_n < MAX_HOLDS ? Reference(&l, i, "PACKAGE", &r) : Refuse(&l, "too many packages held at", l.word[i]);
                if (good) gear->holds[gear->holds_n++] = r.value;
            }
            continue;
        }
        size_t k = 0;
        while (k < sizeof opens / sizeof opens[0] && strcmp(l.word[0], opens[k].word) != 0) k++;
        if (k < sizeof opens / sizeof opens[0]) good = Open(&l, opens[k].kind, opens[k].base, &it);
        else good = it != NULL ? Property(&l, it) : Refuse(&l, "nothing is open yet for", l.word[0]);
    }
    if (good && gear->heading[0] == 0) good = Refuse(&l, "the heading is missing", "");
    for (int i = l.first; good && i < g_item_count; i++) good = Complete(&l, g_items[i]);
    free(all);
    if (!good) while (g_item_count > l.first) free(g_items[--g_item_count]);
    gear->first = l.first;
    gear->count = g_item_count - l.first;
    return good;
}
