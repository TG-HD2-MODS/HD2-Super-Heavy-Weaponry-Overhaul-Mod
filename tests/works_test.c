/* Runs Siegeworks and the real gear files against a stand-in for HellForge and the game: everything is added, called down, driven,
 * swapped, jumped with, thrown and worn. It shows the mod's own logic is right, not that the game does what the stand-in does. */
#include <stdarg.h>
#include "works.h"

int hellforge_mod_init(const HfApi* hf, HfMod* mod);
extern int g_test_key;
static HfApi api;
static struct { const HfApi* hf; } mod_object;
#define MOD ((HfMod*)&mod_object)
static int bad, quiet = 1;
#define CHECK(x) do { if (!(x)) { bad++; printf("FAILED line %d: %s\n", __LINE__, #x); } } while (0)

static HfListener listeners[32];
static HfTickCallback tick;
static HfEventCallback rows_ready, entities_ready;
static uint32_t state = HF_STATE_SHIP, role = HF_SESSION_SOLO;
static char last[600]; static int complaints;
static void Log(HfMod* m, const char* f, ...)
{
    va_list a;
    va_start(a, f); vsnprintf(last, sizeof last, f, a); va_end(a);
    int wrong = strstr(last, "NOT") != NULL || strstr(last, "REFUSED") != NULL || strstr(last, "refused") != NULL;
    complaints += wrong;
    if (!quiet || wrong) printf("  log: %s\n", last);
}
static const char* LastLog(HfMod* m) { return "(why)"; }
static int On(HfMod* m, HfEvent e, HfEventCallback c, void* u) { if (e == HF_EVENT_PROJECTILES_READY) rows_ready = c; if (e == HF_EVENT_ENTITIES_READY) entities_ready = c; return 0; }
static int Subscribe(HfMod* m, uint32_t k, HfListener l, void* u, int32_t p) { CHECK(k < 32); listeners[k] = l; return 1; }
static int OnThread(HfMod* m, HfTickCallback c, void* u) { tick = c; return 1; }
static uint32_t GameState(HfMod* m) { return state; }
static void Session(HfMod* m, HfSession* s) { s->role = role; }
static uint64_t Hash(const char* n) { uint64_t h = 1469598103934665603ull; while (*n) h = (h ^ (uint8_t)*n++) * 1099511628211ull; return h; }

static HfModInfo mods[6]; static uint32_t mods_n;
static int Mods(HfMod* m, uint32_t i, HfModInfo* o) { CHECK(o->size == sizeof *o); if (i >= mods_n) return 0; *o = mods[i]; o->size = sizeof *o; return 1; }

/* ---- what is added: every name once, bases there, HellForge's own limits */
static char names[600][128]; static int names_n;
static void Name(const char* n) { CHECK(n != NULL && n[0] != 0 && strlen(n) < 128); for (int i = 0; i < names_n; i++) CHECK(strcmp(names[i], n) != 0); strcpy(names[names_n++], n); }
static uint8_t hurts[128][256], blasts[128][256], shots[128][1024]; static HfBeamSettings beams[8], game_beam;
static uint32_t n_hurt, n_blast, n_shot, n_beam, n_call, n_head, n_plan, n_boost, n_part, n_gun; static char codes[64][12];
static HfStratagem calls[64]; static uint64_t payloads[64][8];
static uint32_t AddDamage(HfMod* m, const HfDamage* d) { Name(d->name); CHECK(d->base != 0 && d->scale > 0 && n_hurt < 128); return 700 + n_hurt++; }
static uint32_t AddBlast(HfMod* m, const HfExplosion* e) { Name(e->name); CHECK(e->base != 0 && e->inner_radius <= e->outer_radius && n_blast < 128); return 500 + n_blast++; }
static uint32_t AddShot(HfMod* m, const HfProjectile* p) { Name(p->name); CHECK(p->base != 0 && n_shot < 128); return 360 + n_shot++; }
static uint32_t AddBeam(HfMod* m, const HfBeam* b) { Name(b->name); return 31 + n_beam++; }
static uint32_t AddPlan(HfMod* m, const HfBehaviour* b) { CHECK(b->base != 0 && n_plan < 8); return 90 + n_plan++; }
static uint32_t AddBooster(HfMod* m, const HfBooster* b) { Name(b->name); CHECK(b->title != NULL && n_boost < 10); return 60 + n_boost++; }
static uint32_t AddHeading(HfMod* m, const HfStratagemCategory* c) { Name(c->name); CHECK(c->title[0] != 0); return 40 + n_head++; }
static uint32_t AddCall(HfMod* m, const HfStratagem* s)
{
    Name(s->name);
    CHECK(s->base != 0 && s->code != NULL && s->title != NULL && s->payload_count >= 1 && n_call < 48 && s->selection_category == 40);
    for (uint32_t i = 0; i < n_call; i++) CHECK(strcmp(codes[i], s->code) != 0);
    strcpy(codes[n_call], s->code);
    calls[n_call] = *s;
    memcpy(payloads[n_call], s->payload, s->payload_count * sizeof(uint64_t));
    for (uint32_t i = 0; i < s->payload_count; i++) CHECK(s->payload[i] != 0 || (i == 0 && s->payload_count == 2)); /* no cargo under a dropship */
    return 150 + n_call++;
}
static struct Entity { uint64_t id, base; const HfEntityDef* def; } entities[80];
static uint64_t Register(HfMod* m, const HfEntityDef* d) { Name(d->name); CHECK(d->size == sizeof *d && d->base != 0 && n_part < 80); entities[n_part].id = Hash(d->name); entities[n_part].def = d; entities[n_part].base = d->base; return entities[n_part++].id; }
static uint32_t AddWeapon(HfMod* m, const HfWeapon* w) { CHECK(w->base != 0 && w->name[0] && w->unit != NULL); entities[n_part].id = Hash(w->unit); Name(w->unit); n_part++; return 0x80000000u + n_gun++; }
static uint64_t WeaponEntity(uint32_t w) { static uint64_t of[32]; uint32_t i = w - 0x80000000u; if (of[i] == 0) of[i] = entities[n_part - 1].id; return of[i]; }
static int fields;
static int SetTag(HfMod* m, uint64_t e, uint64_t tag, int present) { CHECK(e != 0 && tag == HF_TAG_NO_KILL_CREDIT && !present); fields++; return 0; }
/* the game's own stratagems, and ours once they are loaded */
static uint8_t game_rows[150][400], our_rows[64][400], *game_dll; static int calls_loaded;
static uintptr_t Base(const char* n, size_t* size) { return (uintptr_t)game_dll; }
static uintptr_t CallRow(uint32_t t) { return calls_loaded ? (uintptr_t)our_rows[t - 150] : 0; }
static struct { uint64_t entity; const char* component; uint32_t offset; double number; } set_to[900]; static int set_n; /* every number set */
static int SetField(HfMod* m, uint64_t e, const HfField* f, const HfValue* v)
{
    CHECK(e != 0 && f->size > 0 && v->type == f->type && set_n < 900);
    set_to[set_n].entity = e; set_to[set_n].component = f->component; set_to[set_n].offset = f->offset; set_to[set_n++].number = v->number;
    fields++;
    return 0;
}
static double SetTo(uint64_t e, HfField f) { for (int i = 0; i < set_n; i++) if (set_to[i].entity == e && !strcmp(set_to[i].component, f.component) && set_to[i].offset == f.offset) return set_to[i].number; return -12345; }
static int CopyField(HfMod* m, uint64_t e, uint64_t from, const HfField* f) { CHECK(e != 0 && from != 0); fields++; return 0; }
/* one record for each entity and component, all of its values as floats of 10, or 10 whole ones */
static struct Rec { uint64_t entity; const char* component; uint8_t bytes[65536]; } records[200]; static int records_n;
static void* Record(HfMod* m, uint64_t e, const char* c, uint32_t layout, uint32_t size)
{
    CHECK(size <= 65536);
    for (int i = 0; i < records_n; i++) if (records[i].entity == e && !strcmp(records[i].component, c)) return records[i].bytes;
    CHECK(records_n < 200);
    struct Rec* r = &records[records_n++];
    r->entity = e; r->component = c;
    for (int i = 0; i < 16384; i++) ((float*)r->bytes)[i] = 10.0f;
    *(uint32_t*)r->bytes = 7; /* a beam weapon's record starts with its type */
    return r->bytes;
}
static uintptr_t HurtRow(uint32_t i) { CHECK(i >= 700 && i < 700 + n_hurt); return (uintptr_t)hurts[i - 700]; }
static uintptr_t BlastRow(uint32_t i) { CHECK(i >= 500 && i < 500 + n_blast); return (uintptr_t)blasts[i - 500]; }
static uintptr_t ShotRow(uint32_t i) { CHECK(i >= 360 && i < 360 + n_shot); return (uintptr_t)shots[i - 360]; }
static uintptr_t BeamRow(uint32_t i) { return (uintptr_t)&beams[i - 31]; }
static void* BeamInfoOf(uint32_t t) { CHECK(t == 7); return &game_beam; }
static int Read(uintptr_t a, void* b, size_t n) { CHECK(a > 0x10000); memcpy(b, (void*)a, n); return 0; }
static int packages = HF_PACKAGE_RESIDENT;
static int Load(HfMod* m, uint64_t p) { CHECK(p != 0); return packages; }

/* ---- the world: up to 60 entities; an entity's number is also its row in every table, its unit's handle is 1000 more */
#define ROOM 64
static uint8_t* manager; static struct { uint64_t rows; uint32_t capacity, empty, multiplier, pad; } map;
static uint32_t map_rows[ROOM][2];
static uint8_t mounts_blob[0x100], bags_blob[0x100]; static uint32_t mounted[ROOM][6]; static uint8_t bags[ROOM][0x30];
static HfWeaponMagazines magazines; static int32_t live[ROOM][3];
static HfMotionManager motion; static uint8_t descriptor[ROOM][0x20]; static void* descriptors[ROOM]; static uint8_t motions[ROOM][0x84]; static uint8_t places[ROOM][0xA4];
static float poses[ROOM][16];
static HfMenuStates menu; static HfLocalUser me;
static int others; /* whose they are: entities from this number on belong to another machine */
static int Authority(HfMod* m, uint32_t e) { return (int)e < others; }
static float* Speed(uint32_t e) { return (float*)motions[e]; }
static void Put(uint32_t e, uint64_t type, float x, float y, float z)
{
    uint8_t* d = manager + 0xF32F18 + e * 24;
    memcpy(d, &type, 8); memcpy(d + 8, &e, 4); uint32_t unit = 1000 + e; memcpy(d + 12, &unit, 4);
    map_rows[e][0] = e; map_rows[e][1] = e;
    memcpy(descriptor[e] + 8, &e, 4); descriptor[e][0x14] = 1;
    const float pose[16] = {1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1};
    memcpy(poses[e], pose, 64); memcpy(places[e], pose + 12, 12); memset(motions[e], 0, 0x84); *(uint32_t*)(motions[e] + 0x3C) = 0xFFFFFFFF;
    HfSpawnEvent s = {{sizeof s, HF_ON_SPAWN}, .entity = e, .resource = type, .network = 5000 + e, .authority = Authority(MOD, e)};
    listeners[HF_ON_SPAWN](MOD, &s.info, NULL);
}
static void Remove(uint32_t e) { map_rows[e][0] = 0xFFFFFFFE; memset(manager + 0xF32F18 + e * 24, 0, 24); descriptor[e][0x14] = 0; }
static void Hold(uint32_t e, uint64_t type) { HfWeaponEvent w = {{sizeof w, HF_ON_WEAPON}, .entity = e, .resource = type}; listeners[HF_ON_WEAPON](MOD, &w.info, NULL); }

static uint8_t world[16], box[64][64]; static int boxes, gone, linked;
static void* World(void) { return world; }
static uint8_t Can(uint64_t t, uint64_t r) { return 1; }
static void* SpawnUnit(void* w, const uint64_t* r, const uint64_t* n, const float* p, uint32_t a, uint64_t b, uint8_t c, uint64_t d) { CHECK(w == world && p[15] == 1.0f); uint32_t h = 2000 + (uint32_t)boxes; memcpy(box[boxes] + 8, &h, 4); return box[boxes++]; }
static void* Unit(uint32_t h) { if (h >= 2000) return box[h - 2000]; return h > 1000 && h < 1000 + ROOM && map_rows[h - 1000][0] == h - 1000 ? poses[h - 1000] : NULL; }
static const float* Pose(uint32_t h, int32_t n) /* node 1 is a metre above the unit */
{
    static float up[16];
    CHECK(Unit(h) != NULL);
    if (n == 0) return poses[h - 1000];
    memcpy(up, poses[h - 1000], sizeof up); up[14] += 1.0f;
    return up;
}
static void Destroy(void* w, const uint32_t* u, uint32_t n) { gone += (int)n; }
static void Link(void* w, uint32_t c, int32_t cn, uint32_t p, uint32_t n) { linked++; }
static uint32_t rides_on[ROOM]; static int placed, stuck, no_node; /* what a gun is mounted on; stuck: the game puts it back each time */
static void SetPose(uint32_t u, int32_t n, const float* p)
{
    if (u >= 2000) return;
    CHECK(n == 0 && rides_on[u - 1000] != 0);
    placed++;
    if (stuck) return;
    const float* v = poses[rides_on[u - 1000]]; float* to = poses[u - 1000];
    for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) to[r * 4 + c] = p[r * 4] * v[c] + p[r * 4 + 1] * v[4 + c] + p[r * 4 + 2] * v[8 + c] + p[r * 4 + 3] * v[12 + c];
    to[14] += 1.0f;
}
static uint8_t HasNode(uint32_t u, uint32_t n) { return !no_node; }
static uint32_t Node(uint32_t u, uint32_t n) { return 1; }
static void Show(uint32_t u, uint8_t v, uint8_t r) {}
static int refills;
static void Refill(uint64_t x, uint32_t w, float share) { refills++; live[w][0]++; }

/* the gun as the game fires it: asks for the type, then fires; what leaves is counted and the round is spent */
static HfFn_WeaponProjectileType type_hook; static HfFn_ProjectileFire fire_hook;
static uint32_t own_type = 9, left_type; static int left_n;
static uint32_t OwnType(uint64_t x, uint32_t w) { return own_type; }
static void OwnFire(void* p, uint32_t w, uint8_t a, uint64_t b, uint32_t c, uint32_t type, uint64_t d, uint32_t e, float f, float g, float h) { left_type = type; left_n++; }
static void Shoot(uint32_t w) { fire_hook(NULL, w, 0, 0, 0, type_hook(0, w), 0, 0, 0, 0, 0); live[w][1]--; }
static int Hook(HfMod* m, const char* n, void* d, void** o, int32_t p)
{
    if (!strcmp(n, "WeaponProjectileType")) { type_hook = (HfFn_WeaponProjectileType)d; *o = (void*)OwnType; }
    else if (!strcmp(n, "ProjectileFire")) { fire_hook = (HfFn_ProjectileFire)d; *o = (void*)OwnFire; }
    else CHECK(!"a known hook");
    return 0;
}
static uintptr_t Function(HfMod* m, const char* n)
{
    static const struct { const char* name; void* fn; } all[] = {{"MainWorld", (void*)World}, {"CanGetResource", (void*)Can}, {"WorldSpawnUnit", (void*)SpawnUnit}, {"UnitFromHandle", (void*)Unit}, {"UnitWorldPose", (void*)Pose},
        {"WorldQueueUnitsDestroy", (void*)Destroy}, {"WorldLinkUnitHandles", (void*)Link}, {"UnitSetLocalPose", (void*)SetPose}, {"UnitHasNode", (void*)HasNode}, {"UnitNode", (void*)Node}, {"UnitSetUnitVisibility", (void*)Show},
        {"WeaponRefill", (void*)Refill}, {"BeamInfoOf", (void*)BeamInfoOf}};
    for (size_t i = 0; i < sizeof all / sizeof all[0]; i++) if (!strcmp(all[i].name, n)) return (uintptr_t)all[i].fn;
    printf("no function %s\n", n); bad++;
    return 0;
}
static uintptr_t Global(HfMod* m, const char* n)
{
    static void* cell[7];
    const struct { const char* name; void* object; } all[7] = {{"EntityManager", manager}, {"MotionManager", &motion}, {"MountManager", mounts_blob}, {"InventoryManager", bags_blob}, {"WeaponMagazines", &magazines}, {"MenuStates", &menu}, {"LocalUser", &me}};
    for (int i = 0; i < 7; i++) if (!strcmp(all[i].name, n)) { cell[i] = all[i].object; return (uintptr_t)&cell[i]; }
    printf("no global %s\n", n); bad++;
    return 0;
}

/* ---- what the host may do, messages, the panel */
static struct { uint32_t id; float at[3]; } booms[400]; static int booms_n, falls, waits, burns;
static int Boom(HfMod* m, uint32_t t, const float p[3])
{
    CHECK(role != HF_SESSION_JOINER && t != 0);
    if (waits > 0) { waits--; return HF_ACT_WAITING; }
    if (booms_n < 400) { booms[booms_n].id = t; memcpy(booms[booms_n].at, p, 12); }
    booms_n++;
    HfExplosionEvent e = {{sizeof e, HF_ON_EXPLOSION}, .type = t, .position = {p[0], p[1], p[2]}};
    listeners[HF_ON_EXPLOSION](MOD, &e.info, NULL);
    return HF_ACT_REQUESTED;
}
static int Fall(HfMod* m, uint32_t t, const float p[3], const float d[3]) { falls++; return HF_ACT_REQUESTED; }
static int Status(HfMod* m, uint32_t e, uint32_t s, float b) { burns++; return HF_ACT_REQUESTED; }
static uint32_t enemy;
static uint32_t Find(HfMod* m, const HfEntityQuery* q, HfFoundEntity* out, uint32_t room)
{
    if (enemy == 0) return 0;
    const float* p = poses[enemy] + 12;
    if (hypotf(p[0] - q->centre[0], p[1] - q->centre[1]) > q->radius) return 0;
    memset(out, 0, sizeof *out); out->entity = enemy; memcpy(out->position, p, 12);
    return 1;
}
static uint8_t sent[128]; static uint32_t sent_n; static uint64_t sent_to; static int sends;
static int Send(HfMod* m, uint64_t to, const void* d, uint32_t n) { CHECK(role != HF_SESSION_SOLO && n <= 128); memcpy(sent, d, n); sent_n = n; sent_to = to; sends++; return 0; }
static void Deliver(void) { HfMessageEvent e = {.info = {sizeof e, HF_ON_MESSAGE}, .bytes = sent_n}; memcpy(e.data, sent, sent_n); listeners[HF_ON_MESSAGE](MOD, &e.info, NULL); }
static uint32_t booster_on; static int BoosterActive(HfMod* m, uint32_t b) { return b == booster_on && b != 0; }
static double sprint = 1.0, recoil = 1.0;
static int GetLive(HfMod* m, uint64_t e, const HfField* f, HfLiveValue* v) { memset(v, 0, sizeof *v); v->now = (HfValue)HF_F32(1.0); return 1; }
static int SetLive(HfMod* m, uint64_t e, const HfField* f, const HfValue* v, uint32_t flags) { double n = v != NULL ? v->number : 1.0; if (e == HELLDIVER) sprint = n; else recoil = n; return 1; }

static HfScreen screen; static int shown;
static int AddScreen(HfMod* m, const HfScreen* s) { CHECK(s->size == sizeof *s); screen = *s; return 1; }
static void ScreenShow(HfMod* m, int id, int open) { CHECK(id == 1); shown = open; }
static char seen[2000];
static void Rect(float a, float b, float c, float d, HfColour f, HfColour o, float t) { CHECK(a <= c + 0.01f && b <= d); }
static float Wide(const char* t, float size, uint32_t face) { return (float)strlen(t) * size * 0.6f; }
static float Text(float x, float y, const char* t, float size, uint32_t face, uint32_t align, HfColour c) { CHECK(x > 0 && x < 1920 && y > 0 && y < 1080); strncat(seen, t, sizeof seen - strlen(seen) - 2); strcat(seen, "|"); return Wide(t, size, face); }
static HfDraw draw = {.size = sizeof draw, .width = 1920, .height = 1080, .pixels = 1, .rect = Rect, .text = Text, .text_width = Wide};
static int Sees(const char* t) { HfInput in = {.size = sizeof in}; seen[0] = 0; if (shown) screen.draw(MOD, &draw, &in, 0.016f); return strstr(seen, t) != NULL; }

static void Run(float seconds) { for (float t = 0; t < seconds; t += 1.0f / 60.0f) tick(MOD, 1.0f / 60.0f, NULL); }
static void Press(int key) { g_test_key = key; Run(0.05f); g_test_key = 0; Run(0.05f); }
static void State(uint32_t to) { HfStateEvent e = {{sizeof e, HF_ON_STATE}, state, to}; state = to; listeners[HF_ON_STATE](MOD, &e.info, NULL); }
static Item* Get(const char* key) { for (int i = 0; i < g_item_count; i++) if (!strcmp(g_items[i]->key, key)) return g_items[i]; printf("no item %s\n", key); bad++; return g_items[0]; }
static void Throw(const char* call, float x, float y) { HfStratagemEvent e = {{sizeof e, HF_ON_STRATAGEM}, .type = (uint32_t)Get(call)->id, .position = {x, y, 5}}; listeners[HF_ON_STRATAGEM](MOD, &e.info, NULL); }
static int Booms(const char* blast) { int n = 0; for (int i = 0; i < booms_n && i < 400; i++) n += booms[i].id == Get(blast)->id; return n; }
static int Hit(uint32_t target, int amount, uint32_t kind) { HfDamagePreEvent d = {.damage = {.info = {sizeof d, HF_ON_DAMAGE_PRE}, .target = target, .amount = amount, .kind = kind}}; listeners[HF_ON_DAMAGE_PRE](MOD, &d.damage.info, NULL); return d.damage.amount; }

static int Harms(uint32_t target, uint32_t dealer, uint32_t owner) { HfDamagePreEvent d = {.damage = {.info = {sizeof d, HF_ON_DAMAGE_PRE}, .target = target, .amount = 50, .dealer = dealer, .owner = owner}}; listeners[HF_ON_DAMAGE_PRE](MOD, &d.damage.info, NULL); return !d.cancel; }

static void Refused(const char* text, const char* part)
{
    static Gear g; char why[256] = ""; int before = g_item_count;
    memset(&g, 0, sizeof g); strcpy(g.mod, "t");
    int ok = GearParse(&g, text, why, sizeof why);
    CHECK(!ok && strstr(why, part) != NULL && g_item_count == before);
    if (ok || !strstr(why, part)) printf("   got: %s\n", why);
}

static void Mission(void) { State(HF_STATE_PREPARE_MISSION); State(HF_STATE_MISSION); Put(1, HELLDIVER, 0, 0, 5); }

int main(int argc, char** argv)
{
    if (getenv("VERBOSE")) quiet = 0;
    manager = calloc(1, 0xF32F18 + 24 * ROOM + 64);
    map.rows = (uint64_t)(uintptr_t)map_rows; map.capacity = ROOM; map.empty = 0xFFFFFFFF; map.multiplier = 1;
    for (int i = 0; i < ROOM; i++) { map_rows[i][0] = 0xFFFFFFFE; for (int k = 0; k < 6; k++) mounted[i][k] = 0xFFFFFFFF; memset(bags[i], 0xFF, 0x30); descriptors[i] = descriptor[i]; }
    memcpy(manager + 0xF1AEB0, &map, sizeof map); memcpy(mounts_blob + 0x20, &map, sizeof map); memcpy(bags_blob + 0x28, &map, sizeof map); memcpy((uint8_t*)&magazines + 0x20, &map, sizeof map);
    void* p = mounted; memcpy(mounts_blob + 0x48, &p, 8); p = bags; memcpy(bags_blob + 0x50, &p, 8); magazines.live = live;
    motion.count = ROOM; motion.descriptors = descriptors; motion.records = motions; motion.positions = places;
    me.peer = 77; others = ROOM; game_beam.length = 200; game_beam.radius = 0.05f; game_beam.damage = 1;
    for (int i = 0; i < 128; i++) for (int k = 0; k < 64; k++) { ((float*)hurts[i])[k] = 10; ((float*)blasts[i])[k] = 10; ((float*)shots[i])[k] = 10; }

    game_dll = malloc(0x37CB600 + 150 * 8);
    for (uint32_t i = 0; i < 150; i++) { void* row = game_rows[i]; memcpy(row, &i, 4); uint64_t icon = 9000 + i; memcpy(game_rows[i] + 0xB0, &icon, 8); memcpy(game_dll + 0x37CB600 + i * 8, &row, 8); }
    mod_object.hf = &api;
    api = (HfApi){.version = 23, .size = sizeof api};
    api.log = Log; api.last_log = LastLog; api.on = On; api.subscribe = Subscribe; api.on_game_thread = OnThread; api.game_state = GameState; api.session = Session; api.resource_hash = Hash; api.mods = Mods;
    api.add_damage = AddDamage; api.add_explosion = AddBlast; api.add_projectile = AddShot; api.add_beam = AddBeam; api.add_behaviour = AddPlan; api.add_booster = AddBooster; api.add_stratagem_category = AddHeading;
    api.add_stratagem = AddCall; api.register_entity = Register; api.add_weapon = AddWeapon; api.weapon_entity = WeaponEntity; api.set_field = SetField; api.copy_field = CopyField; api.set_tag = SetTag; api.module_base = Base; api.stratagem_row = CallRow; api.record = Record;
    api.damage_row = HurtRow; api.explosion_row = BlastRow; api.projectile_row = ShotRow; api.beam_row = BeamRow; api.read = Read; api.load_package = Load; api.is_authority = Authority; api.function = Function; api.global = Global;
    api.hook_function = Hook; api.spawn_explosion = Boom; api.spawn_projectile = Fall; api.apply_status = Status; api.find_entities = Find; api.send = Send; api.booster_active = BoosterActive; api.get_live = GetLive; api.set_live = SetLive;
    api.add_screen = AddScreen; api.screen_show = ScreenShow;

#define H "heading \"X\" 1\n"
    Refused("", "heading"); Refused(H "round a 13\n  hits @b\n", "line 3"); Refused(H "round a 13\nround a 13\n", "two called"); Refused(H "sett x\n", "nothing is open"); Refused(H "round a 13\n  set DamageInfo.stagger 5\n", "not in its table");
    Refused(H "round a 13\n  set ProjectileSettings.nothing 5\n", "no such field"); Refused(H "round a 13\n  cooldown 5\n", "does not belong"); Refused(H "round a 13\n  title \"x\n", "quote"); Refused(H "call a ORBITAL_LASER\n  title \"x\"\n  code UDL\n", "neither drops");
    Refused(H "call a ORBITAL_LASER\n  code UXD\n", "a code is"); Refused(H "blast a 63\nstrike s\n  after @a\n  stage 0 point 0 0 1 0 blast @a\n", "again and again"); Refused(H "part a 5\n  swap \"x\" 13 1 1\n", "swap_key"); Refused(H "hurt a 5 nan\n", "not a number");
    Refused(H "round a 13\n  set ProjectileSettings.lifetime.9999999999999999999 1\n", "no such field"); Refused(H "strike s\n  stage 0 point 0 0 1 0 blast\n", "a stage is"); Refused(H "round A 13\n", "small letters");
    Refused(H "part a 5\npart b 6\n  seat 2 @a attach 0 0 1\n", "a seat is"); Refused(H "part b 6\n  seat 2 7 attach 0 0 1 90\n", "a part of the file"); Refused(H "part a 5\npart b 6\n  seat 5 @a attach 0 0 1 90\n", "not a number");
    Refused(H "part a 5\npart b 6\n  seat 2 @a attach 0 0 1 90\n  seat 3 @a attach 0 0 1 90\n", "a part of its own"); Refused(H "part a 5\npart b 6\n  mount 2 7\n  seat 2 @a attach 0 0 1 90\n", "two things on one slot");

    mods[0] = (HfModInfo){.id = "tg.super-heavy-gear", .folder = argv[1]};
    mods[1] = (HfModInfo){.id = "tg.siegeworks", .folder = "siegeworks"};
    mods[2] = (HfModInfo){.id = "tg.siege-burner", .folder = argv[2]};
    mods_n = 3;
    CHECK(hellforge_mod_init(&api, MOD) == 0);
    CHECK(g_gear_count == 2 && !strcmp(g_gear[0].mod, "tg.siege-burner") && n_head == 1);
    int not_added = 0;
    for (int i = 0; i < g_item_count; i++) if (g_items[i]->id == 0) not_added++;
    CHECK(not_added == 0);
    rows_ready(MOD, HF_EVENT_PROJECTILES_READY, NULL);
    entities_ready(MOD, HF_EVENT_ENTITIES_READY, NULL);
    CHECK(complaints == 0);
    CHECK(fabsf(beams[0].length - 300) < 0.1f && beams[0].damage == Get("heavy_beam_hurt")->id && *(uint32_t*)Record(MOD, Get("heavy_laser")->entity, HfBeamWeapon_INFO, 4) == 31);
    /* the game loads its data again: nothing is scaled twice */
    {
        const Item* it = Get("howitzer_mech"); const Edit* e = &it->edits[0]; float* v = (float*)((uint8_t*)Record(MOD, it->entity, e->field.component, e->field.layout, 4) + e->field.offset);
        double once = e->field.type == HF_TYPE_F32 ? *v : *(int32_t*)v; entities_ready(MOD, HF_EVENT_ENTITIES_READY, NULL);
        CHECK((e->field.type == HF_TYPE_F32 ? *v : *(int32_t*)v) == once && e->written);
    }

    Run(1); calls_loaded = 1; Run(0.1f);
    CHECK(*(uint64_t*)(our_rows[Get("spinal_call")->id - 150] + 0xB0) == 9000 + HF_STRATAGEM_ORBITAL_LASER && *(uint64_t*)(our_rows[Get("tank_cannon_call")->id - 150] + 0xB0) == 0);

    /* the jump mech: its arms find it, 1 and 2 swap them, Space jumps, and only for who sits in it */
    Mission();
    Item *jump = Get("jump_mech"), *left = Get("jump_left"), *right = Get("jump_right");
    Put(10, jump->entity, 3, 0, 5); Put(11, left->entity, 3, 0, 7); Put(12, right->entity, 3, 0, 7);
    mounted[10][0] = 11; mounted[10][1] = 12; live[11][1] = live[12][1] = 900;
    Run(0.6f);
    CHECK(TrackOf(11)->carrier == 10 && TrackOf(12)->carrier == 10);
    Press('1'); Press(0x20); CHECK(TrackOf(11)->picked == 0 && Speed(10)[2] == 0 && !Sees("AUTOCANNON"));
    *(uint32_t*)(motions[1] + 0x3C) = 10; /* seated */
    Run(0.1f); CHECK(Sees("[1] AUTOCANNON") && Sees("[2] ROTARY CANNON") && Sees("JUMP JETS"));
    Press('1'); CHECK(TrackOf(11)->picked == 1 && TrackOf(12)->picked == 0 && Sees("FLAMETHROWER"));
    left_n = 0; Shoot(11); CHECK(left_n == 0); Run(0.05f); CHECK(live[11][1] == 900); /* still turning: no shot, and the round comes back */
    Run(1.4f); Shoot(11); CHECK(left_n == 1 && left_type == Get("fuel")->id); Run(0.05f); CHECK(live[11][1] == 892);
    Shoot(11); CHECK(left_n == 1); Run(0.05f); CHECK(live[11][1] == 892); /* too soon after the last */
    live[11][1] = 900; Run(0.4f); Shoot(11); Run(0.05f); CHECK(live[11][1] == 892); /* reloaded in between */
    menu.presenter = 3; Press('1'); CHECK(TrackOf(11)->picked == 1); menu.presenter = 0;
    Press('2'); CHECK(TrackOf(12)->picked == 1); Press(0x31); CHECK(TrackOf(11)->picked == 2); Press(0x31); CHECK(TrackOf(11)->picked == 2); /* one change at a time */
    g_test_key = 0x20; Run(1.0f); CHECK(Speed(10)[2] > 7 && Speed(10)[2] < 9.1f && motions[10][0x0D] == 1); Run(3.0f); CHECK(TrackOf(10)->fuel < 0.1f && !TrackOf(10)->flying);
    g_test_key = 0; Run(2.0f); CHECK(TrackOf(10)->fuel < 0.1f); motions[10][0x0D] = 0; Run(15.0f); CHECK(TrackOf(10)->fuel == 3.0f); /* the jets fill on the ground only */
    Shoot(20); CHECK(left_type == own_type); /* a gun of the game's */

    /* the howitzer holds its mech still */
    Put(13, Get("howitzer_mech")->entity, 20, 0, 5); Put(14, Get("howitzer_gun")->entity, 20, 0, 6); mounted[13][0] = 14; live[14][1] = 18; Run(1.0f);
    Shoot(14); Speed(13)[0] = 2; Run(0.1f); CHECK(Speed(13)[0] == 0 && live[14][1] == 17); Speed(13)[0] = 2; Run(1.0f); CHECK(Speed(13)[0] == 0); Run(1.0f); Speed(13)[0] = 2; Run(0.1f); CHECK(Speed(13)[0] == 2);

    /* the fortress: three seats set in the data, looked at in the world, moved when the game has them elsewhere, and safe from their own tank */
    {
        Item *tank = Get("fortress"), *gun[3] = {Get("fortress_left"), Get("fortress_right"), Get("fortress_rear")}, *cannon = Get("twin_cannon");
        const double node = (double)(uint32_t)(Hash("attach") >> 32);
        CHECK(SetTo(tank->entity, (HfField)HF_FIELD(Mount, slot2_attach_node)) == node && SetTo(tank->entity, (HfField)HF_FIELD(Mount, slot4_attach_node)) == node && SetTo(tank->entity, (HfField)HF_FIELD(Mount, slot0_attach_node)) == -12345);
        CHECK(SetTo(gun[0]->entity, (HfField)HF_FIELD_AT(Attachable, offset, 0)) == -1.5 && SetTo(gun[0]->entity, (HfField)HF_FIELD_AT(Attachable, rotation_offset, 2)) == 90 && SetTo(gun[2]->entity, (HfField)HF_FIELD_AT(Attachable, rotation_offset, 2)) == 180);
        Put(20, tank->entity, 40, 0, 0); Put(21, cannon->entity, 40, 0, 2);
        const float turned[16] = {0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 1, 0, 40, 0, 0, 1}; memcpy(poses[20], turned, 64); /* the tank looks along -x */
        for (uint32_t i = 0; i < 3; i++) { Put(22 + i, gun[i]->entity, 40, 0, 1); mounted[20][2 + i] = 22 + i; rides_on[22 + i] = 20; }
        mounted[20][0] = 21; placed = 0; Run(3);
        CHECK(placed == 3 && TrackOf(21)->seated == -1);
        for (uint32_t i = 0; i < 3; i++) CHECK(TrackOf(22 + i)->carrier == 20 && TrackOf(22 + i)->seated == 1 && TrackOf(22 + i)->seat_tries == 1);
        CHECK(fabsf(poses[22][12] - 41.7f) < 0.01f && fabsf(poses[22][13] + 1.5f) < 0.01f && fabsf(poses[22][14] - 3.05f) < 0.01f && poses[22][5] < -0.99f); /* left of the tank, facing left */
        CHECK(poses[24][4] > 0.99f && fabsf(poses[24][12] - 43.7f) < 0.01f); /* behind, facing back */
        CHECK(!Harms(22, 5020, 0x7FFF) && !Harms(22, 5021, 0x7FFF) && !Harms(20, 0x7FFF, 5023) && Harms(22, 5030, 0x7FFF) && Harms(22, 0x7FFF, 0x7FFF) && Harms(1, 5020, 0x7FFF) && Hit(22, -1, 0) == -1);
        /* one the game keeps moving back is left alone after a few tries, and so is one whose vehicle lacks the node */
        int was = complaints, shush = quiet; quiet = 1;
        Remove(24); Run(0.5f); stuck = 1; placed = 0; Put(24, gun[2]->entity, 40, 0, 1); Run(6); CHECK(placed == 4 && TrackOf(24)->seated == -1 && complaints == was + 1);
        Remove(24); Run(0.5f); stuck = 0; no_node = 1; placed = 0; Put(24, gun[2]->entity, 40, 0, 1); Run(6); CHECK(placed == 0 && TrackOf(24)->seated == -1 && complaints == was + 2);
        complaints = was; quiet = shush; no_node = 0;
        for (uint32_t e = 20; e < 25; e++) Remove(e);
        Run(0.5f); CHECK(TrackOf(20) == NULL && TrackOf(22) == NULL);
    }

    /* guns in hand: V, the price of a special round, and small magazines */
    *(uint32_t*)(motions[1] + 0x3C) = 0xFFFFFFFF;
    Item *belt = Get("belt_rifle"), *cannon = Get("hand_cannon");
    Put(15, belt->entity, 0, 0, 6); live[15][1] = 150; Put(16, cannon->entity, 0, 0, 6); live[16][0] = 9; live[16][1] = 15;
    Run(0.5f); CHECK(live[16][0] == 6 && live[16][1] == 4);
    Press('V'); CHECK(TrackOf(15)->picked == 0); Hold(15, belt->entity); Run(0.1f); Press('V'); CHECK(TrackOf(15)->picked == 1 && Sees("[V] ARMOR PIERCING"));
    Run(1.6f); Shoot(15); Run(0.05f); CHECK(left_type == Get("belt_ap")->id && live[15][1] == 147);
    live[15][1] = 2; Run(0.2f); Shoot(15); Run(0.05f); CHECK(live[15][1] == 0);

    /* the shield wall: three boxes once it stands, ammo to who is near, all gone with it */
    boxes = gone = refills = 0; packages = HF_PACKAGE_LOADING;
    Put(17, Get("shield_wall")->entity, 0, 2, 5); Run(3); CHECK(boxes == 0); packages = HF_PACKAGE_RESIDENT; Run(0.1f); CHECK(boxes == 3);
    Run(30); CHECK(refills == 1); memcpy(places[1], (float[3]){50, 0, 5}, 12); Run(30); CHECK(refills == 1); memcpy(places[1], (float[3]){0, 0, 5}, 12); Run(200); CHECK(refills == 6);
    Remove(17); Run(0.5f); CHECK(gone == 3 && TrackOf(17) == NULL);

    /* strikes: the lance's line lies straight ahead of the throw, and the final protocol warns first */
    booms_n = 0; Throw("spinal_call", 0, 40); Run(0.1f); CHECK(Sees("SPINAL LANCE")); Run(10);
    CHECK(Booms("spinal_blast") == 50 && booms_n == 70);
    float low = 1e9f, high = -1e9f; for (int i = 0; i < booms_n; i++) { low = fminf(low, booms[i].at[1]); high = fmaxf(high, booms[i].at[1]); CHECK(fabsf(booms[i].at[0]) < 3.0f); }
    CHECK(high - low > 149 && high - low < 151);
    booms_n = 0; waits = 30; Throw("final_call", 0, 90); Run(19.5f); CHECK(booms_n == 0); Run(8); CHECK(Booms("final_blast") == 1 && booms_n == 24);
    booms_n = burns = 0; enemy = 30; Put(30, 0x1234, 0, 120, 5); Throw("siege_burner_call", 0, 90); Run(40); CHECK(Booms("burner_blast") == 1 && Booms("burner_fire") == 36 && burns == 20);

    /* a bomb that sticks rides on what it hit; bomblets scatter and start nothing new */
    booms_n = 0; HfExplosionEvent tap = {{sizeof tap, HF_ON_EXPLOSION}, .type = (uint32_t)Get("sticky_tap")->id, .creditor = 77, .position = {0, 119, 5}};
    listeners[HF_ON_EXPLOSION](MOD, &tap.info, NULL); Run(3); poses[30][12] = 25; Run(4); CHECK(booms_n == 1 && fabsf(booms[0].at[0] - 25) < 0.01f && fabsf(booms[0].at[1] - 119) < 0.01f);
    booms_n = 0; tap.creditor = 78; listeners[HF_ON_EXPLOSION](MOD, &tap.info, NULL); Run(7); CHECK(booms_n == 0); /* a friend's: their machine does it */
    tap.creditor = 77; tap.type = (uint32_t)Get("crack_blast")->id; listeners[HF_ON_EXPLOSION](MOD, &tap.info, NULL); Run(3); CHECK(booms_n == 12 && Booms("bomblet_blast") == 12);

    /* the plates: less damage, slower; a hit that kills still does, and the others get theirs whole */
    CHECK(Hit(1, 100, 1) == 100);
    Put(18, Get("siege_plates")->entity, 0, 0, 6); { uint32_t e = 18; memcpy(bags[1] + 0x0C, &e, 4); } Run(0.5f);
    CHECK(Hit(1, 100, 1) == 55 && Hit(1, -1, 1) == -1 && Hit(2, 100, 1) == 100 && fabs(sprint - 0.75) < 0.01);
    booster_on = (uint32_t)Get("heavy_crew")->id; Run(0.5f); CHECK(Hit(1, 100, 4) == 28 && fabs(recoil - 0.65) < 0.01);
    memset(bags[1], 0xFF, 0x30); booster_on = 0; Run(0.5f); CHECK(Hit(1, 100, 4) == 100 && sprint == 1.0);
    State(HF_STATE_SHIP); CHECK(recoil == 1.0 && TrackOf(10) == NULL);

    /* a friend who joined: the strike is asked of the host, and another's arm shows what they picked */
    role = HF_SESSION_JOINER; others = 40; Mission(); booms_n = 0;
    Throw("spinal_call", 0, 40); Run(8); CHECK(booms_n == 0 && sent_to == HF_TO_HOST && sent_n == sizeof(StrikeMsg));
    role = HF_SESSION_HOST; Deliver(); Run(8); CHECK(booms_n == 70 && sent_to == HF_TO_ALL && sent_n == sizeof(WarnMsg));
    sent[4] ^= 1; sent_n = sizeof(StrikeMsg); { StrikeMsg s = {MSG_STRIKE, 12345, 0, {0, 0, 0}, 1, 0}; memcpy(sent, &s, sizeof s); } booms_n = 0; Deliver(); Run(8); CHECK(booms_n == 0);
    { StrikeMsg s = {MSG_STRIKE, KeyHash("tg.super-heavy-gear/spinal_run"), 0, {NAN, 0, 0}, 1, 0}; memcpy(sent, &s, sizeof s); } Deliver(); Run(8); CHECK(booms_n == 0);
    Put(41, left->entity, 0, 0, 5); Run(0.5f); { PickMsg k = {MSG_PICK, 5041, 2}; memcpy(sent, &k, sizeof k); sent_n = sizeof k; } Deliver(); CHECK(TrackOf(41)->picked == 2); left_n = 0; Shoot(41); Shoot(41); CHECK(left_n == 2 && left_type == Get("jump_bolt")->id);
    { PickMsg k = {MSG_PICK, 5041, 99}; memcpy(sent, &k, sizeof k); } Deliver(); CHECK(TrackOf(41)->picked == 2);
    sends = 0; Put(11, left->entity, 0, 0, 5); Put(10, jump->entity, 0, 0, 5); *(uint32_t*)(motions[1] + 0x3C) = 10; Run(0.5f); Press('1'); CHECK(sends >= 1 && sends <= 2 && sent_n == sizeof(PickMsg)); sends = 0; Run(21); CHECK(sends == 2 || sends == 3); /* told again every 10 s for who comes later */
    State(HF_STATE_SHIP); Run(1);

    CHECK(complaints <= 1); /* the message that made no sense may be one */
    printf("%s: %d items, %u calls, %u rounds, %u blasts, %u kinds of damage, %d fields\n", bad ? "FAILED" : "works ok", g_item_count, n_call, n_shot, n_blast, n_hurt, fields);
    return bad != 0;
}
