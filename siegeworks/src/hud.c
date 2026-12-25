/* A small panel in the game's own look: which round each arm has, what is left for the jets, and a warning before a big strike.
 * It is drawn on the render thread, from a copy. */
#include "works.h"

#define YELLOW HF_RGBA(255, 233, 0, 255)
#define WHITE HF_RGBA(255, 255, 255, 255)
#define GREY HF_RGBA(150, 150, 150, 255)
#define BACK HF_RGBA(0, 0, 0, 120)
#define KEEP 0.15f /* seconds a line stays without being said again */

typedef struct View { char arm[2][80], warning[64]; float changing[2], fuel, arm_for[2], fuel_for, warn_for; } View;
static View g_view;
static char g_lock;
static int g_screen, g_open;
static void Lock(void) { while (__atomic_test_and_set(&g_lock, __ATOMIC_ACQUIRE)) { } }
static void Unlock(void) { __atomic_clear(&g_lock, __ATOMIC_RELEASE); }

void HudArm(int side, const char* name, float changing)
{
    Lock();
    snprintf(g_view.arm[side], sizeof g_view.arm[side], "%s", name);
    g_view.changing[side] = changing;
    g_view.arm_for[side] = KEEP;
    Unlock();
}
void HudFuel(float share) { Lock(); g_view.fuel = share; g_view.fuel_for = KEEP; Unlock(); }
void HudWarn(const char* text, float seconds) { Lock(); snprintf(g_view.warning, sizeof g_view.warning, "%s", text); g_view.warn_for = seconds; Unlock(); }

static void Bar(const HfDraw* d, float x, float y, float wide, float share, HfColour colour)
{
    d->rect(x, y, x + wide, y + 6.0f, HF_RGBA(255, 255, 255, 40), 0, 0.0f);
    d->rect(x, y, x + wide * (share < 0.0f ? 0.0f : share > 1.0f ? 1.0f : share), y + 6.0f, colour, 0, 0.0f);
}

static int Draw(void* user, const HfDraw* d, const HfInput* in, float dt)
{
    (void)user; (void)dt;
    View v;
    if (in->closing) return 0;
    Lock();
    v = g_view;
    Unlock();
    const float mid = d->width * 0.5f, y = 905.0f;
    for (int side = 0; side < 2; side++)
    {
        if (v.arm_for[side] <= 0.0f) continue;
        float x = side == 0 ? mid - 330.0f : mid + 70.0f;
        int busy = v.changing[side] > 0.0f;
        d->rect(x, y - 17.0f, x + 260.0f, y + 17.0f, BACK, 0, 0.0f);
        d->rect(side == 0 ? x : x + 257.0f, y - 17.0f, side == 0 ? x + 3.0f : x + 260.0f, y + 17.0f, YELLOW, 0, 0.0f);
        d->text(x + 130.0f, y, v.arm[side], 19.0f, HF_FACE_TITLE, HF_ALIGN_CENTRE, busy ? GREY : WHITE);
        if (busy) Bar(d, x + 3.0f, y + 11.0f, 254.0f, 1.0f - v.changing[side], YELLOW);
    }
    if (v.fuel_for > 0.0f)
    {
        d->text(mid, y + 34.0f, "JUMP JETS", 15.0f, HF_FACE_TITLE, HF_ALIGN_CENTRE, WHITE);
        Bar(d, mid - 90.0f, y + 47.0f, 180.0f, v.fuel, v.fuel < 0.25f ? HF_RGBA(255, 110, 100, 255) : YELLOW);
    }
    if (v.warn_for > 0.0f)
    {
        char left[96];
        snprintf(left, sizeof left, "%s  %.0f", v.warning, (double)ceilf(v.warn_for));
        float wide = d->text_width(left, 30.0f, HF_FACE_TITLE) + 60.0f;
        d->rect(mid - wide * 0.5f, 214.0f, mid + wide * 0.5f, 262.0f, HF_RGBA(0, 0, 0, 170), YELLOW, 2.0f);
        d->text(mid, 238.0f, left, 30.0f, HF_FACE_TITLE, HF_ALIGN_CENTRE, YELLOW);
    }
    return 1;
}

void HudAdd(const HfApi* hf, HfMod* mod)
{
    HfScreen s = {.size = sizeof s, .name = "Siegeworks panel", .draw = Draw};
    g_screen = hf->add_screen(mod, &s);
    if (g_screen <= 0) hf->log(mod, "panel: NOT there: %s", hf->last_log(mod));
}

void HudTick(HfMod* mod, float dt)
{
    int want;
    Lock();
    for (int i = 0; i < 2; i++) g_view.arm_for[i] -= dt;
    g_view.fuel_for -= dt;
    g_view.warn_for -= dt;
    want = g_view.arm_for[0] > 0.0f || g_view.arm_for[1] > 0.0f || g_view.fuel_for > 0.0f || g_view.warn_for > 0.0f;
    Unlock();
    if (g_screen <= 0 || want == g_open) return;
    g_open = want;
    HF_API(mod)->screen_show(mod, g_screen, want);
}
