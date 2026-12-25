from kit import *
from m_c_vehicles import hull, big_gun, hatch_round, mg
from m_d_mechs import gatling, chute
def era(x,y,z,nx,ny,sx,sy,rot=(0,0,0),m='gun',t=.07):
    """grid of armour bricks, centred at x,y,z in the local frame of rot"""
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(R(rot[2]),4,'Z')@Matrix.Rotation(R(rot[1]),4,'Y')@Matrix.Rotation(R(rot[0]),4,'X')
    for i in range(nx):
        for j in range(ny): o=box((sx*.92,sy*.92,t),((i-(nx-1)/2)*sx,(j-(ny-1)/2)*sy,0),m,bevel=.018); o.matrix_world=M@o.matrix_world
def heavy_bastion():
    """one very big gun, very thick front. metres"""
    d=hull(-3.45,3.55,4.0,0,0,deck=1.72)
    # casemate: slab-fronted fighting compartment
    prism([(-1.95,d-.05),(1.70,d-.05),(1.86,d+.22),(.98,d+1.12),(-1.45,d+1.12),(-1.95,d+.55)],2.9,m='armor',bevel=.05)
    for s in(-1,1):
        prism([(-1.80,d),(1.42,d),(1.52,d+.18),(.86,d+.92),(-1.35,d+.92),(-1.80,d+.48)],.20,s*1.52,'gun',bevel=.04)
        for i in range(4): prism([(-1.55+i*.70,d+.10),(-.93+i*.70,d+.10),(-.93+i*.70,d+.74-.10*(i==3)),(-1.55+i*.70+.25*(i==0),d+.74)],.10,s*1.66,'armor',bevel=.025)
        text('16',.42,(s*1.72,-.55 ,d+.42),'x' if s>0 else '-x',depth=.012)
        for i in range(4): cyl(.06,.26,(s*(1.15+.09*(i%2)),.62-.17*i,d+1.10),'y','dark',seg=18,rot=(30,0,-s*40))
    era(-.98,1.44,d+.70,2,3,.42,.36,(-45,0,0)); era(.98,1.44,d+.70,2,3,.42,.36,(-45,0,0))
    # gun in a round armoured ball mount
    prism([(1.35,d+.10),(1.95,d+.16),(2.12,d+.32),(2.12,d+.72),(1.92,d+.90),(1.10,d+.94)],1.02,m='gun',bevel=.06); cyl(.40,.34,(0,2.0,d+.52),m='dark',seg=48,bevel=.04); big_gun(0,d+.52,2.2,3.5,.185)
    for k in range(10): bolt((.34*cos(k*pi/5),2.34,d+.52+.34*sin(k*pi/5)),.03,'y')
    # side cannon sponson, roof kit
    z=d+1.12; hatch_round(-.72,-.55,z,.32); hatch_round(.72,-.85,z,.27); mg(-.72,.12,z+.42,1.1); prism([(-.10,z),(.55,z),(.55,z+.30),(.44,z+.38),(-.10,z+.38)],.46,.66,'dark',bevel=.03); box((.34,.02,.18),(.66,.56,z+.2),'glass',bevel=0); box((.09,.04,.08),(.66,.57,z+.2),'redglow',bevel=.01)
    era(0,2.62,1.575,8,1,.42,.62,(-25,0,0),'gun',.09); o=box((3.4,.12,.03),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((0,3.0,1.42))@Matrix.Rotation(R(-28),4,'X')
    for s in(-1,1): strut((s*1.2,-1.4,z),(s*1.22,-1.6,z+.8),.012,'steel',8); hatch((s*1.6,-2.6,d+.02),(.42,.85),'z','gun',.024)
    seam([(-1.3,-.05,z+.012),(1.3,-.05,z+.012)],.011); box((1.6,.42,.44),(0,-2.16,d+.30),'gun',bevel=.04); [box((.06,.46,.48),(x,-2.16,d+.30),'yellow',bevel=.01) for x in(-.5,.5)]
    prism([(3.42,.30),(3.86,.18),(3.92,.32),(3.70,.92),(3.50,.96)],3.0,m='dark',bevel=.03)   # dozer lip
    for i in range(7): prism([(3.74,.14),(4.02,.08),(3.96,.26),(3.80,.42)],.24,-1.26+i*.42,'steel',bevel=.015)
def rocket_tank():
    """rocket artillery tank. metres"""
    d=hull(-3.45,3.55,4.0,0,0,deck=1.55)
    cyl(1.15,.16,(0,-.75,d-.02),'z','dark',56); box((2.0,2.0,.24),(0,-.75,d+.22),'gun',bevel=.05)
    # cab blister up front
    prism([(1.2,d-.05),(2.35,d-.05),(1.75,d+.44),(1.2,d+.48)],2.6,m='armor',bevel=.05); [box((.62,.02,.18),(x,2.0,d+.26),'glass',(-51,0,0),bevel=0) for x in(-.75,0,.75)]; [prism([(1.95,d+.16),(2.18,d+.14),(1.80,d+.46),(1.66,d+.46)],.08,x,'gun',bevel=.012) for x in(-1.13,-.38,.38,1.13)]
    n=len(PARTS)
    # two boxes of 380-class rockets on an elevating frame
    for s in(-1,1):
        x=s*.98; box((1.50,2.9,1.50),(x,.35,.95),'armor',bevel=.06); box((1.56,.22,1.56),(x,1.72,.95),'dark',bevel=.04); box((1.56,.18,1.56),(x,.55,.95),'gun',bevel=.03); box((1.56,.18,1.56),(x,-.70,.95),'gun',bevel=.03)
        for i in range(3):
            for j in range(3):
                X=x+(i-1)*.46; Z=.95+(j-1)*.46; tube(.205,.175,.12,(X,1.78,Z),m='steel',seg=36,bevel=.008); cyl(.175,.02,(X,1.80,Z),m='dark',seg=32,bevel=0); lathe([(-.30,.15),(-.05,.14),(.12,.08),(.20,.0)],(X,1.86,Z),m='red' if (i+j)%2 else 'light',seg=32,bevel=0)
                lathe([(0,.18),(.10,.20),(.10,.13),(0,.11)],(X,-1.20,Z),'y','burnt',28,closed=True)
        text('RL-9',.34,(s*1.735,-.05,1.02),'x' if s>0 else '-x',depth=.01); stripes(.72,1.56,.34,.52,s*1.735,6,s,.012); 
        for y in(-.35,1.2): tube(.08,.05,.05,(x,y,1.70),'x','steel',18)
    box((.44,2.2,.90),(0,.30,.85),'dark',bevel=.04); prism([(-1.0,-.05),(1.2,-.05),(1.2,.22),(-1.0,.22)],3.2,m='gun',bevel=.04)
    M=Matrix.Translation((0,-1.45,d+.62))@Matrix.Rotation(R(24),4,'X')
    for o in PARTS[n:]: o.matrix_world=M@o.matrix_world
    for s in(-1,1): prism([(-1.80,d+.30),(-.95,d+.30),(-1.22,d+.82),(-1.62,d+.82)],.16,s*.34,'gun',bevel=.03); strut((s*.62,-.15,d+.30),(s*.62,.10,d+1.10),.09,'dark'); strut((s*.62,.02,d+.85),(s*.62,.20,d+1.42),.055,'steel')
    cyl(.10,1.0,(-.5,-1.42,d+.66),'x','steel',28)
    # blast deflector, stabiliser legs, sensor mast
    o=box((3.3,.10,.75),(0,-3.30,d+.30),'gun',(-28,0,0),bevel=.03); [box((.08,.16,.70),(x,-3.36,d+.30),'dark',(-28,0,0),bevel=.015) for x in(-1.2,-.4,.4,1.2)]
    for s in(-1,1): beam((s*2.05,-3.2,1.0),(s*2.55,-3.55,.30),.20,.20,'gun',.02); cyl(.10,.60,(s*2.55,-3.55,.02),'z','steel',28); cyl(.28,.07,(s*2.55,-3.55,-.02),'z','dark',36); cyl(.14,.2,(s*2.55,-3.55,.45),'z','yellow',28)
    cyl(.06,.55,(1.25,1.45,d+.44),'z','dark',20); box((.42,.16,.26),(1.25,1.45,d+1.08),'dark',bevel=.03); box((.30,.02,.14),(1.25,1.54,d+1.08),'orange',bevel=0); hatch_round(-.70,1.45,d+.46,.24)
def dropship():
    """heavy dropship: twin-boom hauler with four tilting engines. metres, ~26 m long"""
    # fuselage: hunched cockpit head, spine, open clamp belly
    prism([(4.6,.2),(9.4,.0),(11.6,.5),(12.2,1.25),(11.2,2.2),(9.6,3.1),(7.4,3.7),(4.6,3.8)],4.2,m='armor',bevel=.18)
    prism([(5.0,.0),(9.6,-.35),(11.2,.1),(11.9,.75),(9.4,.5),(5.0,.5)],3.3,m='gun',bevel=.12)
    prism([(-10.2,2.1),(5.2,1.9),(5.2,4.0),(3.6,4.5),(-8.6,4.4),(-10.2,3.6)],3.4,m='gun',bevel=.16); prism([(-9.4,3.9),(4.6,4.1),(3.4,4.9),(-8.0,4.8)],2.3,m='armor',bevel=.14)
    # faceted canopy
    for (y0,z0),(y1,z1),w in (((9.75,3.02),(11.12,2.25),2.9),((11.28,2.12),(12.05,1.39),2.9)):
        d=Vector((0,y1-y0,z1-z0)).normalized(); q=Vector((0,-d.z,d.y)); p0,p1=Vector((0,y0,z0)),Vector((0,y1,z1)); P=[p0-q*.2,p1-q*.2,p1+q*.10,p0+q*.10]; prism([(p.y,p.z) for p in P],w,m='glass',bevel=.03)
        P=[p0-q*.2-d*.10,p1-q*.2+d*.08,p1+q*.17+d*.08,p0+q*.17-d*.10]; [prism([(p.y,p.z) for p in P],.15,x,'dark',bevel=.03) for x in(-1.5,-.5,.5,1.5)]; [prism([(p.y,p.z) for p in (c-q*.2-d*.08,c-q*.2+d*.08,c+q*.16+d*.08,c+q*.16-d*.08)],3.1,m='dark',bevel=.03) for c in(p0,p1)]
    for s in(-1,1):
        for y in(5.6,8.2): seam([(s*2.125,y,.35),(s*2.125,y,3.1)],.03)
        for y in(-7.6,-5.2,-3.6,1.6): seam([(s*2.60,y,1.05),(s*2.60,y,2.12)],.025)
        for y in(-8,-4,0): seam([(s*1.17,y,4.0),(s*1.17,y,4.75)],.03); hatch((s*1.73,y+1.6,3.1),(1.3,.8),'x' if s>0 else '-x','armor',.06)
        for y in(3.0,-7.2): seam([(s*3.0,y-1.0,3.56),(s*3.0,y+1.0,3.56)],.03); hatch((s*3.75,y-.3,3.56),(.8,.9),'z','gun',.05)
    for y in(-6,-1.2,2.6): seam([(-1.1,y,4.87),(1.1,y,4.87)],.03)
    for y in(6.4,8.0): seam([(-2.0,y,3.74-(.0 if y<7.4 else .16)),(2.0,y,3.74-(.0 if y<7.4 else .16))],.03)
    for s in(-1,1):
        prism([(5.0,.9),(8.8,.7),(10.6,1.1),(9.4,2.5),(7.2,3.2),(5.0,3.3)],.35,s*2.15,'gun',bevel=.09); text('SE-7',.95,(s*2.34,7.0,2.05),'x' if s>0 else '-x',depth=.03); [box((.16,.36,.22),(s*1.5,11.62,.62+.0*i),'white',bevel=.04) for i in(0,)]
        # booms and cargo clamps: the belly is a gantry
        prism([(-9.6,1.0),(4.8,.8),(4.8,2.1),(-9.0,2.3)],.95,s*2.1,'armor',bevel=.12); stripes(-3.2,1.2,1.15,1.75,s*2.59,10,s,.03)
        for y in(-6.5,-1.2,3.2):
            beam((s*2.3,y,1.3),(s*2.75,y,-.5),.55,.40,'gun',.06); beam((s*2.75,y,-.45),(s*2.1,y,-1.5),.50,.34,'dark',.05); cyl(.30,.75,(s*2.75-.375,y,-.48),'x','steel',28); prism([(y-.45,-1.75),(y+.45,-1.75),(y+.45,-1.42),(y-.45,-1.42)],.9,s*1.9,'yellow',bevel=.05)
        # wings/pylons and engines, front pair and rear pair
        for y,L,sc in((3.0,5.6,1.0),(-7.2,5.2,1.12)):
            plan([(0,-1.5),(s*3.0,-1.0),(s*3.0,1.0),(0,1.7)][::s],.55,'armor',(s*1.6,y,3.0),bevel=.10); box((1.6,.5,.2),(s*3.1,y+.2,3.62),'yellow',bevel=.03); X=s*5.4; n=len(PARTS)
            # nacelle, vertical thrust, rounded-square body
            prism([(-1.55*sc,.9),(-1.05*sc,1.9),(1.05*sc,1.9),(1.65*sc,.9),(1.55*sc,-.9),(1.15*sc,-1.25),(-1.15*sc,-1.25),(-1.55*sc,-.9)],2.3*sc,0,'armor',bevel=.22); box((2.44*sc,1.5*sc,1.7),(0,0,.25),'gun',bevel=.14)
            for i in range(4): box((1.7*sc,.14,.24),(0,-.75*sc+i*.5*sc,1.92),'dark',(35,0,0),bevel=.03)
            lathe([(0,1.10*sc),(-.5,1.08*sc),(-1.25,.80*sc),(-1.25,.70*sc),(-.4,.92*sc),(0,.92*sc)],(0,0,-1.15),'z','burnt',52,closed=True,bevel=.03); cyl(.80*sc,.12,(0,0,-1.75),'z','blue',44,bevel=0)
            for k in range(12): a=k*pi/6; o=beam((1.12*sc*cos(a),1.12*sc*sin(a),-1.3),(.84*sc*cos(a),.84*sc*sin(a),-2.35),.36*sc,.07,'dark',.02); 
            box((.30,.5,.12),(s*1.22*sc,.55,1.0),'redglow' if s<0 else 'green',bevel=.03)
            M=Matrix.Translation((X,y,2.9))@Matrix.Rotation(R(-9),4,'X')
            for o in PARTS[n:]: o.matrix_world=M@o.matrix_world
            cyl(.42,1.2,(s*3.9 if s>0 else -5.1,y,3.0),'x','steel',32)
        # rear fins
        prism([(-10.0,3.6),(-7.6,3.9),(-9.4,7.0),(-10.8,7.0)],.32,s*1.5,'armor',bevel=.08); prism([(-10.86,6.2),(-9.0,6.2),(-9.4,7.03),(-10.84,7.03)],.36,s*1.5,'yellow',bevel=.04)
        # chin and side guns
        gatling(s*1.15,11.0,-.35,6,.20,1.9,.07); box((.7,1.5,.7),(s*1.15,10.5,-.25),'gun',bevel=.08)
        box((1.0,2.4,1.0),(s*2.75,5.9,.1),'gun',bevel=.1); [tube(.17,.13,.12,(s*2.75+dx,7.05,.1+dz),m='steel',seg=24,bevel=.01) for dx in(-.24,.24) for dz in(-.24,.24)]; [cyl(.12,.1,(s*2.75+dx,7.03,.1+dz),m='red',seg=20,bevel=.02) for dx in(-.24,.24) for dz in(-.24,.24)]
    # tail
    prism([(-11.6,2.5),(-10.0,2.2),(-10.0,3.7),(-11.2,3.6)],2.6,m='dark',bevel=.1); vents(5,(0,-11.45,2.6),(0,.05,.2),(2.0,.12,.10),'burnt'); [hatch((x,y,4.86),(1.0,1.3),'z','gun',.07) for x in(-.55,.55) for y in(-6.5,-2.8,.6)]; box((.5,1.6,.35),(0,2.4,4.75),'dark',bevel=.06); strut((0,-5,4.8),(0,-5.6,6.6),.05,'steel',10); cyl(.7,.25,(0,-1.0,4.85),'z','dark',40); ball(.55,(0,-1.0,5.1),'gun',32)
    # cargo hanging in the clamps: a sealed vehicle pod
    prism([(-7.6,-1.4),(4.2,-1.4),(4.5,-1.0),(4.2,.9),(-7.6,.9),(-7.9,.5)],3.3,m='dark',bevel=.14)
    for y in(-6.9,-4.9,-2.9,-.9,1.1,3.1): prism([(y-.16,-1.5),(y+.16,-1.5),(y+.16,1.0),(y-.16,1.0)],3.45,m='gun',bevel=.04)
    [text('HEAVY CARGO',.72,(s*1.685,-2.2 if s>0 else -2.2,-.25),'x' if s>0 else '-x','yellow',depth=.03) for s in(-1,1)] if False else None
def fortress():
    """land fortress with a turret for each squadmate. metres"""
    for y0 in(-5.6,.9):
        for s in(-1,1): track(y0+.7,y0+4.1,.62,s*2.75,1.05,.66,.22,wheels=4); prism([(y0-.1,1.35),(y0+4.9,1.35),(y0+5.25,1.0),(y0+5.3,1.15),(y0+4.6,1.72),(y0+.2,1.72),(y0-.3,1.2)],1.25,s*2.75,'gun',bevel=.04); [prism([(y0+.35+i*1.1,.62),(y0+1.38+i*1.1,.62),(y0+1.38+i*1.1,1.42),(y0+.35+i*1.1,1.42)],.12,s*3.34,'armor',bevel=.03) for i in range(4)]
    prism([(-6.0,.75),(5.4,.62),(6.4,1.45),(5.2,2.1),(-5.8,2.1),(-6.2,1.4)],4.4,m='gun',bevel=.08); prism([(-5.6,1.95),(5.3,1.95),(4.1,3.0),(-5.0,3.0),(-5.7,2.5)],5.6,m='armor',bevel=.08)
    era(0,4.85,2.55,10,2,.50,.60,(-41,0,0),'gun',.12); o=box((5.2,.16,.05),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((0,5.55,1.96))@Matrix.Rotation(R(-40),4,'X')
    prism([(5.6,.42),(6.5,.25),(6.6,.5),(6.3,1.4),(5.9,1.4)],5.2,m='dark',bevel=.05); [prism([(6.35,.2),(6.85,.12),(6.75,.42),(6.45,.7)],.34,-2.25+i*.5,'steel',bevel=.02) for i in range(10)]
    def turret(x,y,z,k,rot,kind):
        n=len(PARTS); cyl(1.0,.14,(0,0,0),'z','dark',48); T=[(-.95,-1.05),(-.6,-1.35),(.6,-1.35),(.95,-1.05),(1.08,.25),(.62,.98),(-.62,.98),(-1.08,.25)]; plan(T,.32,'armor',(0,0,.12),bevel=.04); plan(T,.38,'armor',(0,0,.46),bevel=.04,top=.80); plan([(a*.96,b*.96) for a,b in T],.05,'dark',(0,0,.42),bevel=0); hatch_round(-.32,-.45,.84,.24); prism([(.65,.12),(1.15,.18),(1.24,.30),(1.24,.56),(1.05,.72),(.6,.74)],1.0,m='gun',bevel=.04)
        if kind=='gun': cyl(.22,.2,(0,1.18,.43),m='dark',seg=36); big_gun(0,.43,1.3,2.9,.115)
        if kind=='ac':
            for s in(-1,1): lathe([(0,.09),(.3,.09),(.35,.06),(2.0,.05)],(s*.28,1.15,.43),m='gun',seg=28,bevel=.005); tube(.10,.07,.7,(s*.28,1.5,.43),m='dark',seg=28,bevel=.008); brake(3.1,.43,.08,.3,'dark',3,s*.28); lathe([(0,.05),(0,.075),(.07,.075),(.07,.05)],(s*.28,2.95,.43),m='yellow',seg=28,closed=True,bevel=.004)
        if kind=='gat': gatling(0,1.2,.43,6,.17,1.7,.06)
        if kind=='rkt': box((1.5,1.5,.62),(0,.1,1.16),'dark',(10,0,0),bevel=.05); [tube(.13,.10,.10,(-.54+i*.36,.80,1.12+.28*j),m='steel',seg=24,rot=(10,0,0),bevel=.008) for i in range(4) for j in range(2)]; [cyl(.10,.06,(-.54+i*.36,.80,1.12+.28*j),m='red',seg=20,rot=(10,0,0),bevel=.01) for i in range(4) for j in range(2)]
        text(k,.30,(0,-1.41,.32),'-y',depth=.012); M=Matrix.Translation((x,y,z))@Matrix.Rotation(R(rot),4,'Z')
        for o in PARTS[n:]:
            for q in o.modifiers:
                if q.type=='BOOLEAN': q.object.matrix_world=M@q.object.matrix_world
            o.matrix_world=M@o.matrix_world
    # deck and flank detail
    for s in(-1,1):
        for y in(-4.2,-1.4,1.6,3.6): seam([(s*1.25,y,3.01),(s*2.7,y,3.01)],.016); seam([(s*2.82,y,2.0),(s*2.82,y,2.95)],.016)
        for y in(-2.8,.2,2.6): hatch((s*2.80,y,2.45),(1.2,.55),'x' if s>0 else '-x','gun',.04)
        for y in(-1.6,.6,2.0): tube(.13,.08,.06,(s*2.3,y,3.03),'x','steel',seg=18)
        cyl(.06,3.4,(s*2.66,-1.6,3.08),'y','steel',seg=12); text('HEAVY',.42,(s*2.42 if False else s*2.86,1.2,1.92),'x' if s>0 else '-x',depth=.012) if False else None
    # central tower
    prism([(-2.2,2.9),(1.2,2.9),(.7,4.5),(-1.8,4.5)],2.7,m='armor',bevel=.08); [prism([(-1.8,3.2),(.7,3.2),(.45,4.2),(-1.6,4.2)],.10,s*1.36,'gun',bevel=.03) for s in(-1,1)]; [text('LF-1',.55,(s*1.42,-.55,3.7),'x' if s>0 else '-x',depth=.015) for s in(-1,1)]; [box((.5,.04,.20),(x,.88,4.0),'glass',(17,0,0),bevel=0) for x in(-.85,-.28,.28,.85)]
    turret(0,2.75,3.0,'1',0,'gun'); turret(0,-.6,4.5,'2',0,'ac'); turret(-1.75,-3.6,3.0,'3',38,'gat'); turret(1.75,-3.6,3.0,'4',-38,'rkt')
    for s in(-1,1): [lathe([(0,.17),(.8,.17),(.8,.13),(.1,.13)],(s*(.5+.45*i),-5.3,2.95),'z','burnt',28,rot=(12,0,0)) for i in(0,1)]; strut((s*1.2,-1.7,4.5),(s*1.25,-1.95,5.9),.015,'steel',8); box((.42,.1,.18),(s*2.0,5.72,1.72),'white',bevel=.02); [box((.5,.06,.06),(s*2.86,-5.0+i*.0,1.9+.3*i),'steel',bevel=.01) for i in range(0)]; box((.3,.08,.14),(s*2.2,-6.0,1.75),'redglow',bevel=.02)
V=dict(az=48,el=16,lens=60)
MODELS={'heavy_bastion':dict(fn=heavy_bastion,unit=1,bevel=.03,view=V,drafts=[(48,16)]),'rocket_tank':dict(fn=rocket_tank,unit=1,bevel=.03,view=V,drafts=[(48,16)]),
 'fortress':dict(fn=fortress,unit=1,bevel=.04,view=V,drafts=[(48,16)]),'dropship':dict(fn=dropship,unit=1,bevel=.08,view=dict(az=52,el=10,lens=60),drafts=[(52,10)])}
