"""Hard-surface modelling kit for the Super Heavy Weaponry mockups (Blender 5, run with the bpy module).
Axes: forward = +Y, up = +Z, right = +X (same as the game). Profiles are given as (y, z) and extruded along X."""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
from math import sin, cos, pi, radians as R

PARTS=[]; BEV=0.0; _m={}; TINT={}; DUST=[1.0,0]   # TINT swaps a paint for one model; DUST=[amount, ground dirt on/off]
def reset(bevel):
    global BEV
    bpy.ops.wm.read_factory_settings(use_empty=True)
    PARTS.clear(); _m.clear(); BEV=bevel

# ---------- materials ----------
#          colour (linear)      metal rough wear  glow
PAL={
 # sampled from pictures of the game's own guns and tank: warm charcoal, never blue
 'dark':((.0085,.0082,.0076),  .30,.49,.55,0),   # near-black receiver coating
 'gun':((.0265,.0250,.0225),   .42,.45,.62,0),   # warm gunmetal
 'armor':((.050,.0455,.039),    .10,.58,.80,0),   # Super Earth charcoal paint
 'charcoal':((.037,.0345,.0305), .10,.53,.75,0),   # handheld weapon bodies
 'light':((.145,.137,.122),     .06,.54,.80,0),   # worn pale panel
 'olive':((.046,.040,.0115),    .05,.60,.70,0),   # olive drab, explosive launchers only
 'yellow':((.44,.265,.016),     .05,.55,.90,0),   # muted mustard, thin lines and bands
 'red'  :((.23,.018,.012),      .05,.52,.70,0),
 'steel':((.33,.325,.315),      1.0,.34,.15,0),
 'burnt':((.105,.075,.062),     1.0,.42,.25,0),
 'brass':((.46,.27,.085),       1.0,.33,.10,0),
 'copper':((.46,.17,.075),      1.0,.35,.10,0),
 'rubber':((.016,.016,.017),    0.0,.82,.00,0),
 'cloth':((.046,.041,.029),     0.0,.95,.00,0),
 'stencil':((.54,.53,.49),      0.0,.60,.00,0),
 'glass':((.01,.03,.04),        0.3,.08,.00,0),
 'white':((.72,.84,1.0),        0,.4,0,5),
 'blue' :((.05,.34,1.0),        0,.4,0,1.5),
 'orange':((1.0,.23,.015),      0,.4,0,.62),
 'redglow':((.95,.02,.006),     0,.4,0,.62),
 'green':((.10,.85,.18),        0,.4,0,.6),
 'chitin':((.150,.048,.016),     .0,.36,.25,0),
 'shell':((.050,.022,.014),     .0,.30,.40,0),
 'flesh':((.40,.115,.050),      .0,.42,.00,0),
 'bone' :((.52,.40,.24),        .0,.50,.00,0),
}
CHIP=[.6]
def mat(n):
    n=TINT.get(n,n)
    if n in _m: return _m[n]
    col,met,rou,wear,glow=PAL[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; m.diffuse_color=(*col,1)
    t=m.node_tree; N=t.nodes; L=t.links; N.clear()
    def nd(ty,**k):
        x=N.new(ty)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def math_(op,a,b,clamp=False):
        x=nd('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b)):
            if hasattr(v,'links'): L.new(v,x.inputs[i])
            elif v is not None: x.inputs[i].default_value=v
        return x.outputs[0]
    def rng(v,a,b,c,d):
        x=nd('ShaderNodeMapRange'); L.new(v,x.inputs[0])
        for i,k in enumerate((a,b,c,d)): x.inputs[i+1].default_value=k
        return x.outputs[0]
    def mix(f,a,b):
        x=nd('ShaderNodeMix',data_type='RGBA')
        for s,v in ((x.inputs[0],f),(x.inputs[6],a),(x.inputs[7],b)):
            if hasattr(v,'links'): L.new(v,s)
            else: s.default_value=v if not isinstance(v,tuple) else (*v,1)
        return x.outputs[2]
    out=nd('ShaderNodeOutputMaterial'); bs=nd('ShaderNodeBsdfPrincipled'); bs.name='BS'
    L.new(bs.outputs[0],out.inputs[0])
    geo=nd('ShaderNodeNewGeometry'); tc=nd('ShaderNodeTexCoord')
    def noise(s,d=4,r=.6):
        x=nd('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=s; x.inputs['Detail'].default_value=d
        x.inputs['Roughness'].default_value=r; L.new(tc.outputs['Object'],x.inputs['Vector']); return x.outputs[0]
    big=noise(3.2,5); fine=noise(26,6,.7)
    # blotchy tone
    tone=rng(big,.3,.7,.82,1.16)
    v=nd('ShaderNodeVectorMath',operation='SCALE'); v.inputs[0].default_value=col; L.new(tone,v.inputs['Scale'])
    c=v.outputs[0]; metal=met; rough=rng(fine,.3,.7,max(.05,rou-.09),min(1,rou+.09))
    if not glow:
        ao=nd('ShaderNodeAmbientOcclusion',samples=4); ao.inputs['Distance'].default_value=.10
        g=rng(ao.outputs['AO'],.42,.98,1,0)
        c=mix(math_('MULTIPLY',g,.72),c,(.010,.008,.006))
        rough=math_('ADD',rough,math_('MULTIPLY',g,.22),True)
        if wear:
            bv=nd('ShaderNodeBevel',samples=4); bv.inputs['Radius'].default_value=.0055
            d=nd('ShaderNodeVectorMath',operation='DOT_PRODUCT')
            L.new(bv.outputs[0],d.inputs[0]); L.new(geo.outputs['Normal'],d.inputs[1])
            e=rng(d.outputs['Value'],.995,.90,0,1)
            w=math_('MULTIPLY',e,rng(fine,.38,.56,0,wear),True)
            # sparse scratches/chips on the flats
            chips=math_('MULTIPLY',rng(noise(95,4,.6),.60,.64,0,1),rng(big,.50,.62,0,CHIP[0]*wear))
            w=math_('MAXIMUM',w,chips,True)
            c=mix(w,c,(.46,.45,.43))
            metal=math_('MAXIMUM',w,met); rough=math_('SUBTRACT',rough,math_('MULTIPLY',w,.12),True)
        if n not in('chitin','shell','flesh','bone','glass','stencil'):
            # dust: settles on upward faces and in blotches, plus a dirt line rising from the ground on vehicles
            sx=nd('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'],sx.inputs[0]); up=rng(sx.outputs[2],.1,.95,.26,.62)
            blot=rng(noise(5.5,7,.72),.40,.62,0,1); du=math_('MULTIPLY',up,blot)
            oz=nd('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],oz.inputs[0])
            gr=nd('ShaderNodeMapRange'); gr.name='GROUND'; L.new(oz.outputs[2],gr.inputs[0])
            for i,k in enumerate((-9,-8,.0,0)): gr.inputs[i+1].default_value=k
            gd=math_('MULTIPLY',gr.outputs[0],rng(noise(9,6,.7),.34,.62,.25,1))
            mp=nd('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(38,38,2.2); L.new(tc.outputs['Object'],mp.inputs[0])
            sn=nd('ShaderNodeTexNoise'); sn.inputs['Scale'].default_value=1; sn.inputs['Detail'].default_value=3; L.new(mp.outputs[0],sn.inputs['Vector'])
            st=math_('MULTIPLY',rng(sn.outputs[0],.52,.64,0,.72),rng(big,.42,.60,0,1)); c=mix(st,c,(.007,.006,.005))   # dark streaks
            f=math_('MULTIPLY',math_('MAXIMUM',math_('MULTIPLY',du,0.8*DUST[0]),gd),1.0,True)
            c=mix(f,c,(.092,.069,.047)); rough=math_('ADD',rough,math_('MULTIPLY',f,.35),True)
            metal=math_('MULTIPLY',metal,math_('SUBTRACT',1.0,f,True)) if hasattr(metal,'links') or metal else metal
    for s,vv in ((bs.inputs['Base Color'],c),(bs.inputs['Metallic'],metal),(bs.inputs['Roughness'],rough)):
        if hasattr(vv,'links'): L.new(vv,s)
        else: s.default_value=vv
    if glow:
        bs.inputs['Emission Color'].default_value=(*col,1); bs.inputs['Emission Strength'].default_value=glow
    _m[n]=m; return m

# ---------- primitives ----------
def _add(bm,m,bevel=None,seg=2,smooth=True,angle=40,name='p'):
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth=smooth
    me.materials.append(mat(m))
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    b=BEV if bevel is None else bevel
    if b>0:
        k=o.modifiers.new('b','BEVEL'); k.width=b; k.segments=seg; k.limit_method='ANGLE'
        k.angle_limit=R(angle); k.harden_normals=True; k.use_clamp_overlap=True
    else: me.set_sharp_from_angle(angle=R(angle))
    PARTS.append(o); return o
def _place(o,loc=(0,0,0),rot=(0,0,0)):
    o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(R(rot[2]),4,'Z')@Matrix.Rotation(R(rot[1]),4,'Y')@Matrix.Rotation(R(rot[0]),4,'X')@o.matrix_world
    return o
def box(size,loc=(0,0,0),m='armor',rot=(0,0,0),bevel=None,taper=(1,1),shift=(0,0),**k):
    """taper: scale of the top face in x,y; shift: its offset"""
    bm=bmesh.new(); x,y,z=(s/2 for s in size); vs=[]
    for zz,tx,ty,sx,sy in ((-z,1,1,0,0),(z,taper[0],taper[1],*shift)):
        vs+=[bm.verts.new((a*x*tx+sx,b*y*ty+sy,zz)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for f in ((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): bm.faces.new([vs[i] for i in f])
    return _place(_add(bm,m,bevel,**k),loc,rot)
def prism(pts,w,x=0,m='armor',loc=(0,0,0),rot=(0,0,0),bevel=None,inset=None,**k):
    """side profile [(y,z)..] extruded w wide, centred on x. inset=(dw,dscale) not used"""
    bm=bmesh.new(); a=[bm.verts.new((-w/2,p[0],p[1])) for p in pts]; b=[bm.verts.new((w/2,p[0],p[1])) for p in pts]
    bm.faces.new(a); bm.faces.new(b); n=len(pts)
    for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    return _place(_add(bm,m,bevel,**k),(loc[0]+x,loc[1],loc[2]),rot)
def plan(pts,h,m='armor',loc=(0,0,0),rot=(0,0,0),bevel=None,top=1.0,**k):
    """plan outline [(x,y)..] extruded h up from loc; top = scale of the top outline"""
    bm=bmesh.new(); a=[bm.verts.new((p[0],p[1],0)) for p in pts]; b=[bm.verts.new((p[0]*top,p[1]*top,h)) for p in pts]
    bm.faces.new(a); bm.faces.new(b); n=len(pts)
    for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    return _place(_add(bm,m,bevel,**k),loc,rot)
AX={'y':(0,0,0),'x':(0,0,-90),'z':(90,0,0),'-y':(0,0,180),'-x':(0,0,90),'-z':(-90,0,0)}
def lathe(prof,loc=(0,0,0),axis='y',m='gun',seg=40,rot=(0,0,0),bevel=None,closed=False,**k):
    """revolve [(along, radius)..] around an axis starting at loc. closed=True joins last to first (hollow parts)"""
    bm=bmesh.new(); rings=[]
    for a,r in prof:
        rings.append([bm.verts.new((0,a,0))] if r<=1e-6 else [bm.verts.new((r*cos(2*pi*i/seg),a,r*sin(2*pi*i/seg))) for i in range(seg)])
    n=len(prof)
    for j in range(n if closed else n-1):
        A,B=rings[j],rings[(j+1)%n]
        for i in range(seg):
            q=[A[i%len(A)],A[(i+1)%len(A)],B[(i+1)%len(B)],B[i%len(B)]]; q=list(dict.fromkeys(q))
            if len(q)>2: bm.faces.new(q)
    if not closed:
        for g in (rings[0],rings[-1]):
            if len(g)>1: bm.faces.new(g)
    k.setdefault('angle',28)
    o=_place(_add(bm,m,bevel,**k),(0,0,0),AX[axis]); return _place(o,loc,rot)
def cyl(r,l,loc=(0,0,0),axis='y',m='gun',seg=32,r2=None,**k): return lathe([(0,r),(l,r if r2 is None else r2)],loc,axis,m,seg,**k)
def tube(r,ri,l,loc=(0,0,0),axis='y',m='gun',seg=40,**k): return lathe([(0,r),(l,r),(l,ri),(0,ri)],loc,axis,m,seg,closed=True,**k)
def ball(r,loc,m='gun',seg=24,sz=(1,1,1)):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r)
    for v in bm.verts: v.co=Vector((v.co.x*sz[0],v.co.y*sz[1],v.co.z*sz[2]))
    return _place(_add(bm,m,0,angle=180),loc)
def hose(pts,r,m='rubber',res=10,seg=4,cyclic=False):
    c=bpy.data.curves.new('h','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=seg; c.resolution_u=res; c.use_fill_caps=True
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyclic
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('h',c); c.materials.append(mat(m)); bpy.context.scene.collection.objects.link(o); PARTS.append(o); return o
def pipe(pts,r,m='gun',seg=10):
    """straight-segment pipe with ball joints"""
    for a,b in zip(pts,pts[1:]): strut(a,b,r,m,seg)
    for p in pts[1:-1]: ball(r,p,m,12)
def strut(a,b,r,m='gun',seg=16,r2=None,bevel=0):
    a,b=Vector(a),Vector(b); d=b-a
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length)
    o=_add(bm,m,bevel); o.matrix_world=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); return o
def beam(a,b,w,h,m='armor',bevel=None,up='X'):
    """box running from a to b; w across, h in the other direction"""
    a,b=Vector(a),Vector(b); d=b-a; o=box((w,h,d.length),m=m,bevel=bevel)
    o.matrix_world=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); return o
def cut(o,cutters):
    for c in (cutters if isinstance(cutters,(list,tuple)) else [cutters]):
        PARTS.remove(c); c.hide_render=True
        k=o.modifiers.new('c','BOOLEAN'); k.object=c; k.operation='DIFFERENCE'; k.solver='EXACT'
        bpy.context.view_layer.objects.active=o
        # cut before bevel so the cut edges are bevelled too
        while o.modifiers.find(k.name)>0 and o.modifiers[o.modifiers.find(k.name)-1].type=='BEVEL':
            o.modifiers.move(o.modifiers.find(k.name),o.modifiers.find(k.name)-1)
    return o
SKULL=[[(-.30,-.50),(.30,-.50),(.34,-.22),(.50,-.10),(.52,.22),(.34,.46),(.12,.54),(-.12,.54),(-.34,.46),(-.52,.22),(-.50,-.10),(-.34,-.22)],
 [(-.36,.10),(-.30,-.10),(-.10,-.04),(-.08,.10)],[(.36,.10),(.30,-.10),(.10,-.04),(.08,.10)],[(0,-.08),(-.07,-.22),(.07,-.22)],[(-.14,-.50),(-.11,-.36),(-.08,-.50)],[(.14,-.50),(.11,-.36),(.08,-.50)]]
def text(s,size,loc,face='x',m='stencil',depth=None,align='CENTER',rot=(0,0,0),bold=True):
    """small stencil marking the way the game does it: modest size, and a skull after the longer names"""
    size*=.74; k=m=='stencil' and len(s)>=5 and align=='CENTER'
    if k: _mark(None,size,loc,face,m,depth,rot,dx=len(s)*size*.31+size*.35); 
    return _mark(s,size,loc,face,m,depth,rot,align,dx=-size*.55 if k else 0)
def _mark(s,size,loc,face,m,depth,rot,align='CENTER',dx=0):
    """stencil marking. face: x (right side), -x (left side), z (top, reads facing +Y), y (front), -y (back)"""
    if s is None:
        c=bpy.data.curves.new('t','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth or size*.012
        for P in SKULL:
            q=c.splines.new('POLY'); q.points.add(len(P)-1); q.use_cyclic_u=True
            for pt,(x,y) in zip(q.points,P): pt.co=(x*size*.95,y*size*.95,0,1)
    else: c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=depth or size*.012; c.space_character=1.06
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'stencil.ttf')
    if s and os.path.exists(f): c.font=bpy.data.fonts.load(f,check_existing=True)
    c.materials.append(mat(m)); o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o)
    M={'x':Matrix(((0,0,1),(1,0,0),(0,1,0))),'-x':Matrix(((0,0,-1),(-1,0,0),(0,1,0))),'z':Matrix(((0,1,0),(1,0,0),(0,0,1))) ,
       'y':Matrix(((-1,0,0),(0,0,1),(0,1,0))),'-y':Matrix(((1,0,0),(0,-1,0),(0,0,1)))}
    if face=='z': b=Matrix.Rotation(0,3,'X')
    elif face=='-y': b=Matrix(((1,0,0),(0,0,-1),(0,1,0)))
    else: b=M[face]
    o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(R(rot[2]),4,'Z')@Matrix.Rotation(R(rot[1]),4,'Y')@Matrix.Rotation(R(rot[0]),4,'X')@b.to_4x4()@Matrix.Translation((dx,0,0))
    PARTS.append(o); return o

# ---------- details ----------
def bolt(loc,r,axis='x',m='steel',h=None,seg=6): return cyl(r,h or r*.7,loc,axis,m,seg=seg,bevel=r*.15)
def bolts(ps,r,axis='x',m='steel'): return [bolt(p,r,axis,m) for p in ps]
def rail(y0,y1,z,w,m='dark',x=0,pitch=None):
    """picatinny rail along Y"""
    h=w*.22; box((w*.72,y1-y0,h),(x,(y0+y1)/2,z+h/2),m,bevel=0); p=pitch or w*.5; n=int((y1-y0)/p)
    for i in range(n):
        y=y0+(i+.5)*(y1-y0)/n
        prism([(-p*.27,0),(p*.27,0),(p*.27,h),(-p*.27,h)],w,x,m,(0,y,z+h),bevel=h*.18,seg=1)
def vents(n,loc,step,size,m='rubber',rot=(0,0,0)):
    for i in range(n): box(size,tuple(loc[j]+step[j]*i for j in range(3)),m,rot,bevel=min(size)*.2,seg=1)
def ribs(n,y0,step,r,l,m='gun',x=0,z=0,seg=40,bevel=None): 
    for i in range(n): cyl(r,l,(x,y0+i*step,z),'y',m,seg=seg,bevel=bevel)
def handle(y,z,h,m='rubber',w=3.0,d=4.2,lean=18,x=0):
    """pistol grip hanging from z"""
    s=math.tan(R(lean))*h
    prism([(y,z),(y+d,z),(y+d-s*.55,z-h*.45),(y+d-s,z-h),(y-s-d*.12,z-h),(y-s*.5-d*.02,z-h*.45)],w,x,m,bevel=w*.22,seg=3)
    for i in range(5):
        k=.25+i*.13; prism([(y-s*k+d*.12,z-h*k),(y-s*k+d*.88,z-h*k),(y-s*k+d*.86,z-h*(k+.06)),(y-s*k+d*.10,z-h*(k+.06))],w*1.07,x,'dark',bevel=w*.05,seg=1)
def guard(y,z,l,h,w=1.4,t=.45,m='dark'):
    """trigger guard and trigger"""
    hose_=[(y,z),(y+l*.12,z-h),(y+l*.85,z-h),(y+l,z)]
    for (a,b),(c,d) in zip(hose_,hose_[1:]): beam((0,a,b),(0,c,d),w,t,m,bevel=t*.25)
    prism([(y+l*.42,z),(y+l*.58,z),(y+l*.50,z-h*.45),(y+l*.60,z-h*.78),(y+l*.50,z-h*.78),(y+l*.36,z-h*.42)],w*.5,0,'steel',bevel=t*.15)
def stripes(y0,y1,z0,z1,x,n,face=1,t=.05,m='yellow',m2='dark'):
    """hazard stripes on a side panel at x"""
    box((t,y1-y0,z1-z0),(x,(y0+y1)/2,(z0+z1)/2),m2,bevel=0); w=(y1-y0)/n; h=z1-z0; s=min(h,w)
    for i in range(n):
        a=y0+i*w; 
        prism([(a,z0),(a+w*.5,z0),(min(a+w*.5+s*.5,y1),z1),(min(a+s*.5,y1),z1)],t,x+face*t*.6,m,bevel=0)
def round_(l,r,loc,axis='y',tip='copper',case='brass',seg=14,rot=(0,0,0)):
    """one cartridge, base at loc"""
    lathe([(0,r*.86),(l*.03,r),(l*.05,r),(l*.07,r*.88),(l*.09,r*.98),(l*.55,r*.95),(l*.63,r*.66),(l*.70,r*.64)],loc,axis,case,seg,rot,bevel=0)
    lathe([(l*.70,r*.60),(l*.82,r*.48),(l*.93,r*.24),(l,0)],loc,axis,tip,seg,rot,bevel=0)
def shell(l,r,loc,axis='y',body='armor',band='yellow',seg=32,rot=(0,0,0),case=True):
    """big artillery shell, base at loc"""
    a=.42*l if case else 0
    if case: lathe([(0,r*1.04),(l*.02,r*1.04),(l*.03,r*.95),(l*.05,r),(a,r*.98)],loc,axis,'brass',seg,rot,bevel=0)
    P=[(a,r*.94),(l*.60,r*.94),(l*.74,r*.82),(l*.86,r*.55),(l*.93,r*.32)]
    lathe(P,loc,axis,body,seg,rot,bevel=0); lathe([(l*.93,r*.30),(l*.97,r*.22),(l,r*.10)],loc,axis,'steel',seg,rot,bevel=0)
    lathe([(a+l*.05,r*.95),(a+l*.05,r*.965),(a+l*.10,r*.965),(a+l*.10,r*.95)],loc,axis,band,seg,rot,bevel=0)
def mirror(fn,*a,**k):
    """call fn(side) for side in -1,1"""
    for s in (-1,1): fn(s,*a,**k)
def brake(y,z,r,l,m='gun',n=3,x=0):
    """slab-sided muzzle brake with ports, bore along Y"""
    o=prism([(0,-r*.7),(l*.12,-r*1.05),(l*.9,-r*1.05),(l,-r*.8),(l,r*.8),(l*.9,r*1.05),(l*.12,r*1.05),(0,r*.7)],r*2.4,x,m,(0,y,z),bevel=r*.2)
    c=[cyl(r*.62,l*1.2,(x,y-l*.1,z),'y',m,seg=28,bevel=0)]
    for i in range(n): c.append(box((r*4,l/n*.48,r*1.15),(x,y+l*(i+.55)/n,z),m,rot=(-18,0,0),bevel=0))
    cut(o,c); return o
def track(y0,y1,r,x,w,z=0,pitch=.17,links=True,wheels=5,m='dark',top=None):
    """tank track, centres of end wheels at y0,y1, wheel radius r"""
    top=top or r; L=y1-y0; per=2*L+2*pi*r; n=int(per/pitch); 
    for i in range(n):
        s=i*per/n
        if s<L: p=(y0+s,z-r); a=0
        elif s<L+pi*r: t=(s-L)/r; p=(y1+r*sin(t),z-r*cos(t)); a=t
        elif s<2*L+pi*r: p=(y1-(s-L-pi*r),z+r); a=pi
        else: t=(s-2*L-pi*r)/r; p=(y0-r*sin(t),z+r*cos(t)); a=pi+t
        if links:
            box((w,pitch*.86,.045),(x,p[0],p[1]),m,(math.degrees(a),0,0),bevel=.008,seg=1)
            n_=(sin(a),-cos(a)); box((w*.9,pitch*.28,.04),(x,p[0]+n_[0]*.035,p[1]+n_[1]*.035),m,(math.degrees(a),0,0),bevel=.006,seg=1)
    for i in range(wheels):
        y=y0+L*i/(wheels-1); rr=r*.88
        lathe([(-w*.36,rr*.93),(-w*.33,rr),(w*.33,rr),(w*.36,rr*.93)],(x,y,z),'x','rubber',36,bevel=0)
        for s in(-1,1):
            lathe([(0,rr*.74),(w*.06,rr*.70),(w*.03,rr*.42),(w*.10,rr*.36),(w*.10,0)],(x+s*w*.35,y,z),'x' if s>0 else '-x','armor',32,bevel=0)
            for k in range(8): bolt((x+s*w*.38,y+rr*.56*cos(k*pi/4),z+rr*.56*sin(k*pi/4)),rr*.055,'x' if s>0 else '-x','steel')

def seam(pts,r=.12,m='dark',cyclic=False):
    """thin dark panel line laid on a surface"""
    for a,b in zip(pts,pts[1:]+([pts[0]] if cyclic else [])): strut(a,b,r,m,6)
def hatch(loc,size,face='x',m='armor',r=.6,screws=True):
    """raised access panel with corner screws. size=(along, up)"""
    a,b=size; t=min(a,b)*.05; s=-1 if face[0]=='-' else 1; f=face[-1]
    d={'x':(t*2,a,b),'y':(a,t*2,b),'z':(a,b,t*2)}[f]; box(d,loc,m,bevel=t*.6)
    if screws:
        for i in(-1,1):
            for j in(-1,1):
                o={'x':(s*t,i*a*.4,j*b*.36),'y':(i*a*.4,s*t,j*b*.36),'z':(i*a*.4,j*b*.4,s*t)}[f]
                bolt(tuple(loc[k]+o[k] for k in range(3)),r,face,'steel')
