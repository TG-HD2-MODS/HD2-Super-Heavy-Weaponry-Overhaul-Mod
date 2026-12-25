"""usage: python build.py name[,name] [draft|full]"""
import sys, json, time, bpy, kit, studio, os, importlib
MODELS={}
for f in sorted(os.listdir(os.path.dirname(os.path.abspath(__file__)))):
    if f.startswith('m_') and f.endswith('.py'):
        try: MODELS.update(importlib.import_module(f[:-3]).MODELS)
        except Exception as e: print('Error in',f,repr(e)[:300])
OLIVE={'bunker_buster','mortar','sawnoff_gl','cluster_grenade','sticky_bomb','rocket_tank'}   # the game keeps olive for explosives
GROUND={'siege_tank':.34,'heavy_bastion':.34,'rocket_tank':.36,'fortress':.22,'mech_minigun':.26,'mech_howitzer':.26,'mech_flame':.26,'siege_gun':.3,'ac_nest':.35,'mortar':.35,'shield_relay':.3,'shield_wall':.35,'siege_burner':.25,'heavy_bot':.25,'armor_set':.2,'final_protocol':.2}
GUNS={'belt_rifle','gatling_ac','heavy_laser','slug_cannon','drum_shotgun','hand_cannon','tank_cannon'}   # the game's handheld weapons are a darker charcoal
WIDER=1.05   # the slight extra bulk TG asked for
def run(n,mode):
    d=MODELS[n]; t=time.time(); kit.reset(d['bevel']); kit.TINT.clear(); kit.TINT.update({'armor':'olive'} if n in OLIVE else {'armor':'charcoal'} if n in GUNS else {}); kit.CHIP[0]=.28 if n in GUNS|OLIVE else .6; kit.DUST[:]=[.55 if n in GUNS else 1.0,GROUND.get(n,0)]; d['fn'](); o=studio.join(n); [setattr(v.co,'x',v.co.x*WIDER) for v in o.data.vertices]; size,sc,floor=studio.normalise(o,d['unit'])
    tris=sum(len(p.vertices)-2 for p in o.data.polygons); print(n,'size m',size,'tris',tris,'build',round(time.time()-t))
    v=d.get('view',{})
    if mode=='draft':
        for i,(az,el) in enumerate(d.get('drafts',[(v.get('az',35),v.get('el',14))])[:1]):
            studio.render(o,f'out/{n}_d{i}.jpg',**{**v,'az':az,'el':el},res=(800,500),spp=8,floor=floor)
            for x in [x for x in bpy.data.objects if x is not o]: bpy.data.objects.remove(x)
    else:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{n}.blend'),compress=True)
        studio.render(o,f'out/{n}.jpg',**v,floor=floor)
        for x in [x for x in bpy.data.objects if x is not o]: bpy.data.objects.remove(x)
        studio.bake(o); studio.export(o,f'out/{n}.glb',sc); json.dump({'size':size,'tris':tris},open(f'out/{n}.json','w'))
    print(n,'total',round(time.time()-t))
if __name__=='__main__':
    names=list(MODELS) if sys.argv[1]=='all' else sys.argv[1].split(',')
    for n in names: run(n,sys.argv[2] if len(sys.argv)>2 else 'draft')
