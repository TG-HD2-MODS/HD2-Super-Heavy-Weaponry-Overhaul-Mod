"""Version B bombs, packs, armour. cm unless noted."""
from kit import *
import kit
from kit import _mark
from m_z_se import plate,slots,label,skull,loop,latch,_front,AXS,moved_,octo
from m_h_extra import _add_cape
Z=lambda a:Matrix.Rotation(a,4,'Z')
def oct_(r,h,z,m='armor',top=1.0,b=.6,c=.41):
    """octagonal slab, flats toward the axes"""
    return plan([(r,-r*c),(r,r*c),(r*c,r),(-r*c,r),(-r,r*c),(-r,-r*c),(-r*c,-r),(r*c,-r)],h,m,(0,0,z),bevel=b,top=top)
def siege_burner():
    oct_(31,5,0,'gun'); oct_(28,5,5,'armor',.94)
    for k in range(4):
        n=len(PARTS); plan([(-7,24),(7,24),(7,40),(4,43),(-4,43),(-7,40)],3.4,'light',(0,0,0),bevel=.5); box((9,10,1.6),(0,33,4),'gun',bevel=.3); cyl(2,7,(0,38,1.4),'z','steel',22); beam((0,33,4),(0,25,22),4,3,'gun',.5); moved_(n,Z(pi/4+k*pi/2))
    # burning core between four slab staves
    cyl(15,60,(0,0,10),'z','orange',44,bevel=0); [tube(17.4,15,2.4,(0,0,z),'z','burnt',44,bevel=.3) for z in range(13,70,6)]
    for k in range(4):
        n=len(PARTS); _front([(-13.5,10),(13.5,10),(13.5,62),(8,72),(-8,72),(-13.5,62)],17.5,24,'armor',.6); _front([(-10.5,34),(10.5,34),(10.5,60),(6.6,67),(-6.6,67),(-10.5,60)],24,25,'light' if k%2 else 'gun',.35); _front([(-10.5,13),(10.5,13),(10.5,31),(-10.5,31)],24,25,'gun' if k%2 else 'light',.35)
        box((21,.3,1.4),(0,24.2,32.5),'yellow',bevel=0); bolts([(sx*12,24.2,z) for sx in(-1,1) for z in(14,58)],.9,'y')
        if k==0:   # timer
            box((17,3,13),(0,25.6,51),'dark',bevel=.6); box((13.6,.6,7),(0,27.2,53),'orange',bevel=.2); text('00:30',4.6,(0,27.6,53),'y','dark'); [box((2.8,1,2.2),(-5.4+3.6*i,27,46.8),('yellow','armor','armor','redglow')[i],bevel=.3) for i in range(4)]; text('CAUTION',2.6,(0,25.1,26),'y','dark'); [box((9-i*1.6,.2,.6),(0,25.1,22.6-1.6*i),'dark',bevel=0) for i in range(3)]
        else:
            _mark(None,11,(0,25.2,51),'y','dark' if k%2 else 'stencil',.2,(0,0,0)); text('60M',5,(0,25.2,21.6),'y','stencil' if k%2 else 'dark')
            [box((1.6,.25,7),(sx*8+0,25.1,43),'yellow',(0,18,0),bevel=0) for sx in(-1,1)]
        moved_(n,Z(pi/2*k)); n=len(PARTS)
        strut((0,24.5,12),(0,24.5,66),1.3,'steel'); moved_(n,Z(pi/4+k*pi/2))
    oct_(24,6,72,'gun',.92); oct_(19,8,78,'armor',.80); lathe([(0,11),(2,11),(5,8),(5,0)],(0,0,86),'z','redglow',40); [strut((13*cos(a),13*sin(a),85),(12*cos(a),12*sin(a),96),1.2,'steel') for a in(.6,2.17,3.74,5.31)]; tube(13.4,10.4,2.4,(0,0,95.5),'z','gun',44); tube(13.6,13.2,.9,(0,0,96.2),'z','yellow',44,bevel=0)
    for s in(-1,1):    # flat carry frames, one each side, for two people
        for y in(-13,13): beam((s*24,y,20),(s*41,y,24),3.4,3.2,'gun',.5); beam((s*41,y,22.6),(s*41,y,63.4),3.4,3.2,'gun',.5); beam((s*41,y,62),(s*24,y,66),3.4,3.2,'gun',.5)
        cyl(2.3,26,(s*41,-13,43),'y','rubber',26); [tube(2.6,2,1,(s*41,-9+4.4*i,43),'y','dark',26,bevel=.15) for i in range(5)]
def pack():
    """ammo hauler: slab cases on a frame, open rack of shells"""
    plan([(-19,-5),(19,-5),(21,-2),(21,5),(17,8),(-17,8),(-21,5),(-21,-2)],66,'gun',(0,0,0),bevel=.6)
    for s in(-1,1): hose([(s*11,8,58),(s*13,20,62),(s*14,27,46),(s*13,20,22),(s*12,8,10)],2.0,'cloth'); box((6,3,14),(s*14,26.4,44),'dark',(8,0,0),bevel=.6); box((5,1.4,3),(s*14,28.4,37),'steel',(-14,0,0),bevel=.3); beam((s*19.6,-2,2),(s*19.6,-2,66),2.4,3,'light',.3)
    for i,z in enumerate((4,35)):
        for s in(-1,1):
            x=s*12.6; n=len(PARTS); prism([(-31,z),(-6,z),(-6,z+28),(-29,z+28),(-31,z+26)],24,x,'armor',bevel=.6); box((24.4,25.4,.7),(x,-18.4,z+21.5),'dark',bevel=0)
            plate([(-29,z+2.5),(-29,z+18),(-10,z+18),(-8,z+16),(-8,z+2.5)],24.6,s,.9,'light' if (i+s)%2 else 'gun',.5); t='dark' if (i+s)%2 else 'stencil'; text(('30','120','8.8','HE')[i*2+(s>0)],6,(s*25.6,-20.5,z+11),AXS(s),t,depth=.05); label(-12.6,z+6,4.4,25.5,s,.1); slots(-27,z+4,3,1.8,.8,4,25.5,s,.12,t) if False else None
            _front([(x-9.6,z+3),(x+9.6,z+3),(x+9.6,z+18),(x-9.6,z+18)],-31.8,-30.9,'gun',.3); _mark(None,6,(x,-32,z+11.5),'-y','stencil',.1,(0,0,0)); [box((.9,.2,4.6),(x+sx*(6+1.6*k),-31.9,z+11),'light',(0,-18,0),bevel=0) for sx in(-1,1) for k in(0,1)]; [box((3.4,1.4,4.4),(x+sx*6,-31.4,z+22),'steel',bevel=.35) for sx in(-1,1)]; box((18,.3,.8),(x,-31.95,z+4.6),'yellow',bevel=0)
    box((49,25,3),(0,-18,65),'gun',bevel=.5); [box((49,2.4,5),(0,y,68),'armor',bevel=.4) for y in(-26,-11)]; [loop((s*8,-30.4,64),(s*20,-30.4,64),(0,-3.4,0),.8,'steel') for s in(-1,1)]
    for i in range(6): shell(38,3.3,(-19+i*7.6,-37,72.6),'y','light' if i%2 else 'red','yellow',26)
    for y in(-26,-11): box((48,1.6,1.4),(0,y,76.6),'dark',bevel=.2)
def bunker_buster():
    """breaching charge: octagonal slab body on four clamp legs"""
    lathe([(0,3),(1,6),(4,7),(4,0)],(0,0,0),'z','steel',44); oct_(8.6,20,4,'armor',1,.35); oct_(9.0,1.0,9,'yellow',1,.05); oct_(8.9,1.4,20.5,'dark',1,.1)
    for k in range(4):
        n=len(PARTS); _front([(-3.0,11.4),(3.0,11.4),(3.0,18.6),(2.2,19.6),(-2.2,19.6),(-3.0,18.6)],8.6,9.1,'light',.12); _mark(None,3.2,(0,9.2,16.4),'y','dark',.06,(0,0,0)); text('BREACH',1.1,(0,9.2,12.9),'y','dark',depth=.03); moved_(n,Z(k*pi/2)); n=len(PARTS)
        prism([(7.4,3),(10.6,3),(10.9,7),(9.9,21),(8.6,23.4),(7.4,23.4)],3.0,m='gun',bevel=.25); prism([(9.6,8),(15.8,.8),(17.6,.8),(17.2,2.2),(10.6,10.6)],1.9,m='armor',bevel=.2); plan([(-2.4,-2.4),(2.4,-2.4),(2.4,2.4),(-2.4,2.4)],.9,'light',(0,17,0),bevel=.15); cyl(.7,4.4,(0,17,-1),'z','steel',16); strut((0,10.6,18),(0,14.6,4.4),.55,'steel',14); box((3.1,.2,.6),(0,10.45,15.6),'yellow',(-4,0,0),bevel=0); moved_(n,Z(k*pi/2+pi/4))
    oct_(8.4,3,24,'gun',.78,.3); oct_(6.2,4,27,'dark',.9,.3); prism([(5.4,27.4),(6.9,27.4),(6.3,30.6),(5.2,30.6)],6,m='gun',bevel=.15); box((4.4,.3,1.7),(0,6.75,29),'redglow',(8,0,0),bevel=.05); [cyl(.5,.5,(-1.6+1.6*i,2.4,30.9),'z',('orange','yellow','orange')[i],18) for i in range(3)]
    for s in(-1,1): beam((s*4.6,-1.4,30),(s*4.6,-1.4,37),1.4,1.2,'gun',.2)
    cyl(1.0,9,(-4.5,-1.4,36.6),'x','rubber',24); [tube(1.15,.9,.5,(-3+1.4*i,-1.4,36.6),'x','dark',24,bevel=.06) for i in range(5)]
def cluster_grenade():
    """six chamfered bomblets a deck in an open slab frame"""
    cyl(1.8,14,(0,0,1),'z','gun',32)
    for j in range(2):
        for k in range(6):
            n=len(PARTS); z=1.7+j*6.0; lathe([(0,1.15),(.5,1.6),(3.4,1.6),(4.4,1.0),(4.9,1.0),(4.9,0)],(0,3.55,z),'z','armor' if (j+k)%2 else 'light',8,bevel=.1); tube(1.68,1.4,.5,(0,3.55,z+2.1),'z','yellow',8,bevel=0); cyl(.42,.35,(0,3.55,z+4.9),'z','red',14,bevel=.04); moved_(n,Z(k*pi/3+j*pi/6))
    for z,h in((0,1.3),(7.1,.7),(13.4,1.2)): o=oct_(5.7,h,z,'gun',1,.12); cut(o,cyl(5.0 if z else .1,3,(0,0,z-1),'z','gun',40,bevel=0)) if z else None
    for k in range(4): n=len(PARTS); _front([(-1.0,.6),(1.0,.6),(1.0,14.2),(-1.0,14.2)],5.3,6.0,'armor',.12); box((1.0,.1,3.2),(0,6.05,10.4),'light',bevel=.03); [box((1.3,.06,.35),(0,6.05,3+.8*i),'yellow',(0,-24,0),bevel=0) for i in range(3)]; moved_(n,Z(k*pi/2+pi/4))
    oct_(5.6,1.2,14.6,'armor',.86,.15); oct_(4.0,1.6,15.8,'gun',.8,.15); lathe([(0,1.9),(1.8,1.9),(2.2,1.5),(2.2,0)],(0,0,17.3),'z','dark',32); cyl(.55,.35,(0,0,19.5),'z','redglow',18)
    prism([(-1.2,18.6),(3.2,18.6),(6.4,15.4),(7.3,8.2),(6.8,8.0),(5.8,14.9),(2.9,17.8),(-1.2,17.8)],1.7,m='light',bevel=.12); box((.9,.08,3.4),(0,7.16,11.4),'dark',(-6.4,0,0),bevel=0); tube(1.4,1.12,.28,(-2.4,-1.4,18.2),'x','steel',28,bevel=.05); cyl(.2,4.4,(-2.4,-1.0,18.2),'x','steel',12)
def sticky_bomb():
    """tar charge: ribbed adhesive pads clamped in an armoured shell"""
    n=len(PARTS); ball(7.0,(0,0,17),'rubber',44)
    for k in range(6):
        n=len(PARTS)
        for a in(-46,46): 
            q=len(PARTS); _front([(-2.9,-2.9),(2.9,-2.9),(2.4,2.9),(-2.4,2.9)] if a>0 else [(-2.4,-2.9),(2.4,-2.9),(2.9,2.9),(-2.9,2.9)],6.6,8.1,'dark',.35); [box((5.0-.3*abs(i),.5,.5),(0,8.2,i*1.1),'rubber',bevel=.12) for i in(-2,-1,0,1,2)]; moved_(q,Matrix.Translation((0,0,17))@Matrix.Rotation(R(a),4,'X'))
        moved_(n,Z(k*pi/3))
    oct_(8.9,3.6,15.2,'armor',1,.3); oct_(9.1,.6,16.7,'yellow',1,0)
    for k in range(4): n=len(PARTS); _front([(-2.6,-1.5),(2.6,-1.5),(2.6,1.5),(-2.6,1.5)],8.8,9.4,'light' if k!=2 else 'dark',.12); (_mark(None,2.2,(0,9.5,0),'y','dark',.05,(0,0,0)) if k!=2 else (box((3.8,.2,1.7),(0,9.45,0),'orange',bevel=0),text('15 S',1.3,(0,9.6,0),'y','dark'))); moved_(n,Matrix.Translation((0,0,17))@Z(k*pi/2-pi/2*0)); 
    for k in range(4): n=len(PARTS); beam((0,8.4,18.5),(0,4.4,25),1.5,.8,'gun',.15); beam((0,8.4,15.5),(0,3.2,8),1.5,.8,'gun',.15); moved_(n,Z(k*pi/2+pi/4))
    oct_(5.0,1.6,24.2,'gun',.85,.2); oct_(3.6,2.4,25.8,'armor',.85,.2); cyl(1.9,.8,(0,0,28.1),'z','redglow',28); tube(3.0,2.3,.8,(0,0,28),'z','steel',32)
    oct_(4.6,2,6.4,'gun',1,.2); cyl(1.6,14,(0,0,-7),'z','gun',28); oct_(2.3,9.6,-4.4,'dark',1,.3); [oct_(2.5,.6,-3.6+1.7*i,'rubber',1,.12) for i in range(5)]; oct_(2.7,1.8,-8.4,'light',1,.2); tube(1.1,.8,.3,(0,0,-9.4),'x','steel',24,bevel=.04)
def booster():
    """crew booster: flat field case, four injectors"""
    prism([(-9,0),(10,0),(10,3.4),(8,5.4),(-9,5.4)],36,m='armor',bevel=.45); _front([(-18,5),(18,5),(18,26),(14,30),(-14,30),(-18,26)],-9,-5,'armor',.45); _front([(-16,20),(16,20),(16,25.2),(13.2,28),(-13.2,28),(-16,25.2)],-5,-4.5,'gun',.2); text('HEAVY CREW',2.1,(-1.0,-4.4,24.6),'y'); box((30,.2,.5),(0,-4.45,21.2),'yellow',bevel=0)
    for i in range(4):
        x=-12.3+8.2*i; oct_l=len(PARTS); oct_(3.2,3,5.4,'gun',1,.2); cyl(2.4,9,(0,0,8),'z','orange',36,bevel=0); [box((1.0,1.0,8.4),(2.3*sx,2.3*sy,12.4),'armor',(0,0,45),bevel=.12) for sx in(-1,1) for sy in(-1,1)]; oct_(3.2,3.4,16.6,'light',1,.2); oct_(3.25,.5,17.4,'yellow',1,0); oct_(2.4,1.6,20,'dark',.8,.2); cyl(.32,3.6,(0,0,21.6),'z','steel',14,bevel=0); _mark(None,1.7,(0,3.3,18.8),'y','dark',.04,(0,0,0)); moved_(oct_l,Matrix.Translation((x,0,0)))
        box((4.6,.6,1.9),(x,10.1,1.9),'gun',bevel=.15); box((2.8,.3,.7),(x,10.5,1.9),'green' if i<3 else 'redglow',bevel=0)
    for s in(-1,1): beam((s*9,-7,29),(s*9,-7,35),2,1.8,'gun',.25); box((2.6,3,3),(s*17.4,8,2.6),'steel',bevel=.3)
    cyl(1.4,18,(-9,-7,34.6),'x','rubber',26); [tube(1.6,1.3,.6,(-6+2.2*i,-7,34.6),'x','dark',26,bevel=.08) for i in range(6)]
def armor_set():
    """super heavy trooper, metres. Smooth layered plates over a dark undersuit, yellow trim lines, cape"""
    def seg(a,b,r0,r1,m,sg=28): strut(a,b,r0,m,sg,r2=r1)
    for s in(-1,1):
        x=s*.155
        # boots and greaves
        prism([(-.13,0),(.17,0),(.20,.03),(.18,.075),(.07,.13),(-.11,.13),(-.14,.05)],.125,x,'dark',bevel=.018,seg=3); prism([(.05,.035),(.185,.03),(.165,.085),(.06,.13)],.135,x,'armor',bevel=.012)
        seg((x,-.02,.10),(x,-.025,.47),.062,.078,'rubber'); 
        prism([(-.085,.13),(.045,.125),(.085,.20),(.095,.40),(.07,.475),(-.07,.45),(-.115,.36)],.158,x,'armor',bevel=.03,seg=3); prism([(.055,.17),(.092,.21),(.102,.38),(.085,.44),(.05,.44)],.095,x,'light',bevel=.012); box((.10,.006,.010),(x,.100,.405),'yellow',(-4,0,0),bevel=0); plate([(-.07,.20),(-.085,.36),(.0,.40),(.03,.22)],.155+.075,s,.012,'gun',.006,.006)
        prism([(.035,.455),(.10,.455),(.125,.51),(.115,.575),(.06,.60),(.02,.57)],.125,x,'armor',bevel=.02,seg=3); prism([(.10,.475),(.13,.505),(.123,.555),(.095,.57)],.07,x,'gun',bevel=.008)
        # thighs
        seg((x,-.015,.50),(s*.125,-.005,.95),.078,.105,'rubber'); prism([(-.05,.60),(.075,.60),(.115,.70),(.12,.87),(.08,.93),(-.03,.90)],.175,s*.158,'armor',bevel=.032,seg=3); prism([(.09,.66),(.122,.70),(.128,.83),(.10,.88)],.09,s*.150,'gun',bevel=.01); box((.10,.006,.010),(s*.150,.126,.855),'yellow',bevel=0); box((.05,.10,.13),(s*.262,.0,.82),'dark',bevel=.014); box((.05,.012,.09),(s*.268,.056,.82),'gun',bevel=.004)
    # hips, belt, belly
    plan([(-.15,-.09),(.15,-.09),(.185,-.04),(.185,.05),(.14,.10),(-.14,.10),(-.185,.05),(-.185,-.04)],.14,'rubber',(0,0,.90),bevel=.02,top=.92); prism([(.075,.80),(.115,.83),(.128,.96),(.08,.97)],.11,m='armor',bevel=.012)
    plan([(-.15,-.11),(.15,-.11),(.195,-.05),(.195,.06),(.14,.12),(-.14,.12),(-.195,.06),(-.195,-.05)],.055,'dark',(0,0,1.0),bevel=.012); [box((.062,.05,.082),(q,.135,1.005),'armor' if abs(q)>.08 else 'gun',bevel=.010) for q in(-.135,-.065,.065,.135)]; box((.05,.03,.045),(0,.132,1.028),'steel',bevel=.006)
    lathe([(0,.155),(.10,.150),(.2,.165)],(0,.0,1.05),'z','rubber',40); [plan([(-.11,.09-.0),(.11,.09),(.13,.05),(.13,-.02),(-.13,-.02),(-.13,.05)],.042,'gun',(0,.052,1.068+.05*i),bevel=.010) for i in range(3)]
    # chest: layered, tapering to the waist, collar
    for dz,m,g in((0,'armor',1.0),):
        prism([(-.13,1.24),(.09,1.22),(.165,1.30),(.19,1.42),(.165,1.52),(.07,1.60),(-.12,1.60),(-.16,1.46)],.40,m=m,bevel=.045,seg=3)
    for s in(-1,1):
        o=prism([(.10,1.30),(.178,1.315),(.207,1.42),(.180,1.515),(.09,1.555)],.165,s*.098,'gun' if False else 'armor',bevel=.022,seg=3); prism([(.12,1.365),(.206,1.375),(.212,1.42),(.202,1.455),(.12,1.47)],.115,s*.102,'light',bevel=.008); box((.12,.006,.009),(s*.10,.201,1.478),'yellow',(28,0,0),bevel=0); prism([(-.10,1.24),(.08,1.22),(.13,1.30),(.0,1.34),(-.12,1.33)],.05,s*.195,'gun',bevel=.014)
    prism([(.10,1.215),(.16,1.225),(.185,1.30),(.10,1.31)],.20,m='gun',bevel=.014); _mark(None,.045,(-.10,.214,1.418),'y','dark',.003,(0,0,0)); text('07',.045,(.10,.214,1.418),'y','dark',depth=.003)
    lathe([(0,.165),(.05,.150),(.10,.118),(.10,.10)],(0,-.01,1.57),'z','armor',40,bevel=.004)
    # helmet: smooth dome, brow, dark visor, breather, side discs, yellow crest
    H=1.665; ball(.122,(0,-.012,H+.125),'armor',40,(.96,1.12,1.0)); lathe([(0,.098),(.07,.116),(.13,.120)],(0,-.008,H),'z','armor',40,bevel=.004)
    prism([(.05,H+.085),(.128,H+.082),(.136,H+.112),(.128,H+.150),(.05,H+.155)],.200,m='glass',bevel=.014); prism([(.03,H+.146),(.139,H+.146),(.128,H+.176),(.03,H+.196)],.212,m='armor',bevel=.013,seg=3)
    prism([(.04,H-.01),(.118,H-.005),(.146,H+.03),(.137,H+.080),(.04,H+.088)],.135,m='armor',bevel=.016,seg=3); prism([(.10,H+.010),(.150,H+.026),(.147,H+.060),(.10,H+.070)],.055,m='dark',bevel=.006); [box((.022,.004,.004),(0,.151,H+.032+.009*i),'steel',bevel=0) for i in range(3)]; [cyl(.018,.012,(s*.047,.134,H+.038),m='steel',seg=20,bevel=0) for s in(-1,1)]
    [lathe([(0,.040),(.014,.040),(.02,.030),(.02,0)],(s*.112,-.015,H+.095),AXS(s),'gun',30,bevel=0) for s in(-1,1)]; prism([(-.13,H+.17),(-.08,H+.232),(.0,H+.256),(.08,H+.232),(.122,H+.182),(.12,H+.170),(.07,H+.215),(-.07,H+.215)],.030,m='yellow',bevel=.004)
    for s in(-1,1):
        # arms: undersuit, big layered pauldron, bracer, glove
        S=Vector((s*.27,-.01,1.49)); E=Vector((s*.345,-.03,1.20)); W=Vector((s*.355,.095,.965))
        ball(.085,S,'rubber',26); seg(S,E,.062,.052,'rubber'); ball(.054,E,'rubber',22); seg(E,W,.052,.042,'rubber')
        for i,(w,h,dz,m) in enumerate(((.20,.13,.020,'armor'),(.175,.10,-.075,'gun'),(.155,.09,-.150,'armor'))):
            o=prism([(-.115,-h*.5),(-.125,h*.15),(-.075,h*.62),(.075,h*.62),(.125,h*.15),(.115,-h*.5)],w,0,m,bevel=.028 if i==0 else .016,seg=3); o.matrix_world=Matrix.Translation((s*(.315+.018*i),-.01,1.545+dz))@Matrix.Rotation(s*R(20+4*i),4,'Y')@o.matrix_world
        o=box((.012,.21,.010),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((s*.402,-.01,1.512))@Matrix.Rotation(s*R(20),4,'Y'); _mark(None,.075,(s*.418,-.01,1.555),AXS(s),'stencil',.004,(0,0,0))
        D=(W-E); beam(E+D*.12,E+D*.90,.112,.118,'armor',.026); beam(E+D*.24+Vector((s*.054,0,0)),E+D*.80+Vector((s*.054,0,0)),.066,.020,'light',.006); beam(E+D*.70+Vector((0,.045,.02)),E+D*.76+Vector((0,.045,.02)),.10,.03,'yellow',.003)
        box((.062,.072,.080),(s*.357,.112,.925),'dark',(26,0,0),bevel=.018); [strut((s*.357+(-.024+.016*i),.142,.900),(s*.357+(-.024+.016*i),.128,.855),.0085,'rubber',10) for i in range(4)]; beam((s*.357,.118,.952),(s*.357,.150,.915),.06,.016,'gun',.004)
    # power pack
    prism([(-.30,1.20),(-.16,1.17),(-.16,1.56),(-.25,1.56),(-.30,1.48)],.28,m='gun',bevel=.018); vents(5,(0,-.302,1.26),(0,0,.035),(.17,.012,.015),'dark'); [cyl(.045,.30,(s*.17,-.22,1.20),'z','armor',28) for s in(-1,1)]
    bm=bmesh.new(); nx,nz=44,28; g=[[bm.verts.new(((i/nx-.5)*(.38+.28*(j/nz)),-.325-.08*(j/nz)-.020*sin(i*.95+j*.05)*(.2+j/nz),1.53-1.28*(j/nz)-.018*sin(i*2.3)*(j==nz))) for i in range(nx+1)] for j in range(nz+1)]
    for j in range(nz):
        for i in range(nx): bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    _add_cape(bm); [box((.05,.05,.03),(s*.155,-.30,1.555),'yellow',(20,0,0),bevel=.006) for s in(-1,1)]
C=lambda f,az,el,b=.3,u=.01: dict(fn=f,unit=u,bevel=b,view=dict(az=az,el=el))
MODELS={'siege_burner':C(siege_burner,58,14,.5),'ammo_pack':C(pack,-42,14,.4),'bunker_buster':C(bunker_buster,62,14,.2),'cluster_grenade':C(cluster_grenade,55,14,.1),'sticky_bomb':C(sticky_bomb,62,8,.15),'booster':C(booster,68,16,.25),'armor_set':C(armor_set,60,6,.008,1)}
