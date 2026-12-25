/* Jump jets, and legs that stand still while a big gun fires. Both write the vehicle's own velocity in the game's motion records,
 * on the machine that drives it. That a set byte in the record lets a walker leave the ground, and that the game clears it on
 * landing, was learned from the EXOLab mod. */
#include "works.h"

#define AIRBORNE 0x0D  /* the motion record's byte: 1 while it is off the ground */
#define KEY_JUMP 0x20  /* Space */
#define PUSH 4.0f      /* how fast the jets reach their speed, a second */
#define LEAST_FUEL 0.25f

static void Jump(HfMod* mod, Track* t, float dt)
{
    const float* j = t->item->jump;
    Body b;
    int aboard = Aboard(mod, t->entity);
    if (!BodyOf(mod, t->entity, &b)) return;
    int up = b.record[AIRBORNE] != 0, want = aboard && !MenuOpen(mod) && KeyDown(KEY_JUMP);
    if (want && t->fuel > (t->flying ? 0.0f : LEAST_FUEL * j[2]))
    {
        float yaw;
        if (!t->flying)
        {
            HF_API(mod)->log(mod, "%s: jump, fuel %.1f s", t->item->key, (double)t->fuel);
            b.velocity[2] = fmaxf(b.velocity[2], j[0] * 0.5f);
        }
        t->flying = 1;
        b.record[AIRBORNE] = 1;
        float k = fminf(1.0f, PUSH * dt);
        b.velocity[2] += (j[0] - b.velocity[2]) * k;
        if (Facing(mod, t->unit, NULL, &yaw))
        {
            float ahead = KeyDown('S') ? -0.5f * j[1] : KeyDown('W') ? j[1] : 0.0f;
            b.velocity[0] += (-sinf(yaw) * ahead - b.velocity[0]) * k;
            b.velocity[1] += (cosf(yaw) * ahead - b.velocity[1]) * k;
        }
        t->fuel = fmaxf(0.0f, t->fuel - dt);
    }
    else
    {
        t->flying = 0;
        if (!up) t->fuel = fminf(j[2], t->fuel + dt * j[2] / j[3]); /* only on its feet */
    }
    if (aboard) HudFuel(t->fuel / j[2]);
}

void MovesTick(HfMod* mod, float dt)
{
    for (int i = 0; i < MAX_TRACKS; i++)
    {
        Track* t = &g_tracks[i];
        if (t->entity == 0 || !t->mine) continue;
        if (t->item->jump[0] > 0.0f) Jump(mod, t, dt);
        if (t->brace > 0.0f && t->item->mounts_n > 0)
        {
            Body b;
            t->brace -= dt;
            if (BodyOf(mod, t->entity, &b) && b.record[AIRBORNE] == 0) b.velocity[0] = b.velocity[1] = 0.0f;
        }
    }
}
