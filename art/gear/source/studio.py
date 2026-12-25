"""join, bake, export and render"""
import bpy, math, os, time, json
from mathutils import Vector, Matrix
import kit
def join(name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in kit.PARTS: o.select_set(True)
    bpy.context.view_layer.objects.active=next(o for o in kit.PARTS if o.type=='MESH')
    bpy.context.view_layer.update()
    # convert each (apply modifiers), then join
    bpy.ops.object.convert(target='MESH'); sel=[o for o in bpy.context.selected_objects if o.type=='MESH']
    bpy.context.view_layer.objects.active=sel[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active
    for x in [x for x in bpy.data.objects if x is not o]: bpy.data.objects.remove(x)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.name=name; o.data.name=name
    return o
def normalise(o,unit):
    """scale to a unit-radius model centred on the origin. returns size in metres"""
    c=[v.co.copy() for v in o.data.vertices]; lo=Vector([min(v[i] for v in c) for i in range(3)]); hi=Vector([max(v[i] for v in c) for i in range(3)])
    s=2.0/(hi-lo).length*1.0; mid=(lo+hi)/2
    o.data.transform(Matrix.Scale(s,4)@Matrix.Translation(-mid)); o.data.update()
    z=(lo.z-mid.z)*s; H=(hi.z-lo.z)*s
    for m in o.data.materials:
        g=m.node_tree.nodes.get('GROUND')
        if g and kit.DUST[1]:
            for i,k in enumerate((z,z+H*kit.DUST[1],.85,0)): g.inputs[i+1].default_value=k
    return [round((hi[i]-lo[i])*unit,3) for i in range(3)], unit/s, z
def cycles(spp,denoise=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=denoise
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.045; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=2; s.cycles.glossy_bounces=3
    s.render.threads_mode='AUTO'; return s
def area(loc,size,power,col=(1,1,1),target=(0,0,0)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=power; l.color=col
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o)
def render(o,path,az=35,el=14,lens=70,dist=None,res=(1200,750),spp=30,floor=None,fill=.86,shift=(0,0),bg=(.036,.034,.033)):
    """az: degrees round from the right side (+X) toward the front (+Y)"""
    s=cycles(spp); s.render.resolution_x,s.render.resolution_y=res; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=.36
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.70,.66,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16
    a,e=math.radians(az),math.radians(el); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))
    cam=bpy.data.cameras.new('c'); cam.lens=lens; co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); s.camera=co
    co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.view_layer.update()
    # frame: project the vertices and fit
    M=co.rotation_euler.to_matrix().transposed(); P=[M@v.co for v in o.data.vertices]
    tw=36/lens/2; th=tw*res[1]/res[0]; cx=(min(p.x for p in P)+max(p.x for p in P))/2; cy=(min(p.y for p in P)+max(p.y for p in P))/2
    D=max(max(p.z+abs(p.x-cx)/(tw*fill),p.z+abs(p.y-cy)/(th*fill)) for p in P)
    co.location=co.rotation_euler.to_matrix()@Vector((cx+shift[0],cy+shift[1],D))
    r=co.rotation_euler.to_matrix()@Vector((1,0,0)); b=-d
    # studio sweep
    z=floor if floor is not None else -.9
    fm=bpy.data.materials.new('floor'); fm.use_nodes=True; q=fm.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value=(*bg,1); q.inputs['Roughness'].default_value=.42
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,z)); bpy.context.object.data.materials.append(fm)
    hb=Vector((b.x,b.y,0)).normalized(); bk=hb*16
    bpy.ops.mesh.primitive_plane_add(size=60,location=(bk.x,bk.y,z)); p=bpy.context.object; p.rotation_euler=(-hb).to_track_quat('Z','Y').to_euler(); wm=fm.copy(); wm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*[c*.12 for c in bg],1); wm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9; p.data.materials.append(wm)
    side=Vector((r.x,r.y,0)).normalized(); fwd=-hb
    area(fwd*1.6+side*-2.2+Vector((0,0,3.0)),(2.2,1.4),190,(1,.96,.90))              # key
    area(hb*2.2+side*2.4+Vector((0,0,1.7)),(.7,2.6),170,(.86,.92,1))                 # cool rim
    area(hb*2.0+side*-2.6+Vector((0,0,1.2)),(.6,2.2),165,(1,.70,.40))                 # warm rim
    area(fwd*3.0+side*1.8+Vector((0,0,.5)),(3,2),46,(.9,.96,1))                       # fill
    area(Vector((0,0,3.4)),(3.4,1.0),70)                                               # top strip
    s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=92; s.render.filepath=path; t=time.time(); bpy.ops.render.render(write_still=True); print('render',round(time.time()-t))
def bake(o,size=1536,spp=4):
    """bake colour and AO/roughness/metal to two textures and swap in one plain material (plus glow)"""
    t=time.time(); s=cycles(spp,False); s.cycles.use_adaptive_sampling=False
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    if o.data.uv_layers: 
        while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name='UVMap')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0008,area_weight=0); bpy.ops.object.mode_set(mode='OBJECT')
    print('uv',round(time.time()-t)); im={}
    glow={m.name:kit.PAL[m.name][4] for m in o.data.materials}
    for kind in('col','orm'):
        img=im[kind]=bpy.data.images.new(kind,size,size); 
        if kind=='orm': img.colorspace_settings.name='Non-Color'
        for m in o.data.materials:
            N=m.node_tree.nodes; L=m.node_tree.links; bs=N['BS']; out=next(n for n in N if n.type=='OUTPUT_MATERIAL')
            for x in [n for n in N if n.label=='tmp']: N.remove(x)
            em=N.new('ShaderNodeEmission'); em.label='tmp'; ti=N.new('ShaderNodeTexImage'); ti.label='tmp'; ti.image=img; 
            for n in N: n.select=False
            ti.select=True; N.active=ti
            def link(src,dst):
                if src.links: L.new(src.links[0].from_socket,dst)
                else:
                    v=src.default_value; dst.default_value=v if not hasattr(v,'__len__') else tuple(v)
            if kind=='col': link(bs.inputs['Base Color'],em.inputs[0])
            else:
                cb=N.new('ShaderNodeCombineColor'); cb.label='tmp'; ao=N.new('ShaderNodeAmbientOcclusion'); ao.label='tmp'; ao.samples=6; ao.inputs['Distance'].default_value=.3
                L.new(ao.outputs['AO'],cb.inputs[0]); link(bs.inputs['Roughness'],cb.inputs[1]); link(bs.inputs['Metallic'],cb.inputs[2]); L.new(cb.outputs[0],em.inputs[0])
            L.new(em.outputs[0],out.inputs[0])
        bpy.ops.object.bake(type='EMIT',margin=4)
    # new materials
    def pbr(name,g=None):
        m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
        a=N.new('ShaderNodeTexImage'); a.image=im['col']; L.new(a.outputs[0],b.inputs['Base Color'])
        q=N.new('ShaderNodeTexImage'); q.image=im['orm']; sp=N.new('ShaderNodeSeparateColor'); L.new(q.outputs[0],sp.inputs[0]); L.new(sp.outputs[1],b.inputs['Roughness']); L.new(sp.outputs[2],b.inputs['Metallic'])
        gr=bpy.data.node_groups.get('glTF Material Output') or bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree')
        if not len(gr.interface.items_tree): gr.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
        gn=N.new('ShaderNodeGroup'); gn.node_tree=gr; L.new(sp.outputs[0],gn.inputs[0])
        if g: b.inputs['Emission Color'].default_value=(*kit.PAL[g][0],1); b.inputs['Emission Strength'].default_value=3
        return m
    base=pbr('body'); new=[]; 
    for i,m in enumerate(o.data.materials): new.append(pbr('glow_'+m.name,m.name) if glow[m.name] else base)
    for i,m in enumerate(new): o.data.materials[i]=m
    print('bake',round(time.time()-t))
def export(o,path,scale):
    o.scale=(scale,)*3; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_image_format='JPEG',export_jpeg_quality=82,export_apply=False,export_cameras=False,export_lights=False,export_yup=True)
    o.scale=(1,)*3
