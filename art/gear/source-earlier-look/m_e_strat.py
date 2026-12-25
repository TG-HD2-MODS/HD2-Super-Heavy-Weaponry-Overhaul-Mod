from kit import *
def siege_burner():
    """two-handed siege bomb in a carry cage. cm. stands upright"""
    # base ring and feet
    lathe([(0,26),(3,29),(8,29),(10,26)],m='gun',axis='z',seg=48)
    for k in range(4):
        a=pi/4+k*pi/2; c,s=cos(a),sin(a); beam((c*24,s*24,5),(c*39,s*39,1.5),9,5,'dark'); cyl(6,2.4,(c*39,s*39,-.6),'z','rubber',seg=24); cyl(2,4,(c*39,s*39,1.6),'z','steel',seg=20)
        cyl(2.0,14,(c*31,s*31,3),'z','steel',seg=18)
    # core: glowing column behind armour staves
    cyl(15.5,66,(0,0,10),'z','orange',seg=48,bevel=0)
    for z in range(14,74,6): lathe([(0,15.5),(0,17.6),(2.6,17.6),(2.6,15.5)],(0,0,z),'z','burnt',40,closed=True,bevel=.4)
    for k in range(8):
        a=k*pi/4; o=prism([(18,10),(24.5,14),(25.5,20),(25.5,64),(22,72),(18,76)],12.5,m='armor' if k%2 else 'gun',bevel=1.0); o.matrix_world=Matrix.Rotation(a,4,'Z')@o.matrix_world
        o=box((5,1.2,24),(0,25.6,42),'dark',bevel=.4); o.matrix_world=Matrix.Rotation(a,4,'Z')@o.matrix_world
        for z in(19,63):
            for x in(-4,4): o=cyl(1.0,1,(x,25.4,z),'y','steel',seg=6,bevel=.1); o.matrix_world=Matrix.Rotation(a,4,'Z')@o.matrix_world
    for z,m in((25,'yellow'),(55,'dark')): 
        lathe([(0,25.0),(0,27.2),(4,27.2),(4,25.0)],(0,0,z),'z',m,8,rot=(0,0,22.5),closed=True,bevel=.5) if m=='dark' else lathe([(0,25.4),(0,28),(3,28),(3,25.4)],(0,0,z),'z',m,8,rot=(0,0,22.5),closed=True,bevel=.4)
    # top cap with detonator
    lathe([(0,24),(4,24),(9,19),(12,19)],(0,0,75),'z','gun',48); lathe([(0,15),(3,15),(6,11)],(0,0,87),'z','dark',40); lathe([(0,9),(3,9),(5,7),(5,0)],(0,0,93),'z','redglow',36)
    for k in range(3):
        a=k*2*pi/3; strut((13*cos(a),13*sin(a),88),(9*cos(a),9*sin(a),101),1.1,'steel')
    lathe([(0,8.2),(0,11),(2,11),(2,8.2)],(0,0,100),'z','yellow',36,closed=True)
    # carry cage: two D handles and posts
    for s in(-1,1):
        pipe([(s*13,-15,18),(s*39,-15,22),(s*39,-15,66),(s*13,-15,70)],2.0,'dark',16); pipe([(s*13,15,18),(s*39,15,22),(s*39,15,66),(s*13,15,70)],2.0,'dark',16)
        cyl(3.0,26,(s*39,-13,44),'y','rubber',seg=24); strut((s*39,-15,44),(s*39,15,44),2,'dark')
        for i in range(5): cyl(3.3,1.2,(s*39,-10.5+i*4.8,44),'y','dark',seg=24,bevel=.3)
    # control panel on the front
    prism([(26,30),(35,33),(35,50),(31,56),(26,56)],22,m='dark',bevel=1.0); box((15,.8,8),(0,35.2,45),'orange',bevel=.3)
    box((17,1,10),(0,34.9,45),'gun',bevel=.4); text('00:30',5.2,(0,35.7,45),'y','dark')
    for i in range(4): box((3,1.2,3),(-7.2+i*4.8,35.2,36.5),('yellow','armor','armor','redglow')[i],bevel=.4)
    strut((9,32,56),(9,32,78),.7,'steel'); ball(1.5,(9,32,79),'redglow')
    # vents of heat and hoses
    hose([(-10,30,56),(-13,28,66),(-9,20,80)],1.4); hose([(4,30,56),(2,29,68),(5,18,82)],1.2,'copper')
    text('SIEGE BURNER',4.2,(0,-25.9,68.2),'-y'); 
    for s in(-1,1): text('60M',6,(s*26.3,0,42),'x' if s>0 else '-x')
    text('DANGER',4,(0,-26.4,42),'-y','yellow')

def pack():
    """ammo-hauler backpack. cm"""
    prism([(-6,0),(6,0),(8,4),(8,60),(5,66),(-6,66)],40,m='dark',bevel=1.5)               # frame plate, back of the wearer at +Y
    for s in(-1,1):
        hose([(s*11,8,58),(s*13,20,62),(s*14,27,46),(s*13,20,22),(s*12,8,10)],2.0,'cloth'); box((6,4,14),(s*14,26.4,44),'cloth',(8,0,0),bevel=1.4); box((5,1.4,3),(s*14,28.6,37),'steel',(-14,0,0),bevel=.4)
    hose([(-20,2,8),(-24,14,8),(-12,24,8),(12,24,8),(24,14,8),(20,2,8)],1.7,'cloth'); box((9,3,5),(0,25.4,8),'steel',bevel=.8)
    # four big ammo crates
    for i,(x,z) in enumerate(((-13,6),(13,6),(-13,36),(13,36))):
        box((24,24,27),(x,-19,z+13.5),'armor',bevel=1.6); box((25,25,3.4),(x,-19,z+23),'dark',bevel=.6)
        for y in(-26,-12): box((24.8,2.6,24),(x,y,z+12),'gun',bevel=.4)
        box((8,1.4,4),(x,-31.6,z+21),'steel',bevel=.5); text(('30MM','120','8.8','HE')[i],5.4,(x,-31.2,z+11),'-y'); s=1 if x>0 else -1; text(('30MM','120','8.8','HE')[i],5,(s*25.2,-19,z+12),'x' if s>0 else '-x')
        stripes(-29,-9,z+1.5,z+4.5,s*25.1,8,s,.2)
    # shell rack on top
    box((46,20,3),(0,-17,67),'dark',bevel=.8)
    for i in range(6): shell(38,3.4,(-19,-25+0*i,72+0*i) if False else (-18+i*7.2,-36,72),'y','light',('yellow','red')[i%2],24)
    for y in(-28,-10): box((46,2.4,4),(0,y,70),'gun',bevel=.5); [tube(3.9,3.45,2.2,(-18+i*7.2,y-1.1,72),m='dark',seg=24,bevel=.1) for i in range(6)]
    # side pipes, winch, light
    for s in(-1,1): pipe([(s*21,-4,2),(s*27.5,-8,6),(s*27.5,-8,62),(s*21,-4,70)],1.3,'gun',14); box((3,3,5),(s*18,-31.8,66),'redglow',bevel=.6)
    prism([(-32,0),(-6,0),(-6,5),(-30,5)],46,m='dark',bevel=1)
    for s in(-1,1): beam((s*16,-6,0),(s*18,-10,-9),4,5,'gun'); box((10,14,2.4),(s*18,-12,-9.6),'rubber',bevel=.8)
def ring(z=0,r=.62):
    lathe([(0,r),(.05,r+.03),(.10,r),(.12,r-.06)],(0,0,z),'z','gun',56,bevel=.008); [bolt((r*.93*cos(k*pi/6),r*.93*sin(k*pi/6),z+.12),.022,'z') for k in range(12)]
def spread(n,r0,r1,z0,rot=pi/4,spade='dark',w=.15):
    """n outrigger legs"""
    for k in range(n):
        a=rot+k*2*pi/n; c,s=cos(a),sin(a); beam((c*r0,s*r0,z0),(c*r1,s*r1,.12),w,w*1.1,'gun',.02); M=Matrix.Translation((c*r1,s*r1,0))@Matrix.Rotation(a-pi/2,4,'Z')
        for o in(box((.42,.36,.07),(0,0,.035),spade,bevel=.02),prism([(-.02,-.02),(.10,-.02),(.16,.26),(.06,.26)],.34,0,spade,bevel=.015),cyl(.05,.30,(0,-.06,.06),'z','yellow',20)): o.matrix_world=M@o.matrix_world
        strut((c*r0*.9,s*r0*.9,z0+.30),(c*(r0+(r1-r0)*.6),s*(r0+(r1-r0)*.6),z0*.52),.035,'steel')
def siege_gun():
    """deployable 120 mm siege gun. metres"""
    from m_c_vehicles import big_gun
    cyl(.55,.26,(0,0,.34),'z','gun',48); ring(.58,.62); spread(4,.45,1.75,.50); cyl(.34,.30,(0,0,.66),'z','dark',40)
    for s in(-1,1): prism([(-.66,.86),(.30,.86),(.42,1.05),(.16,1.70),(-.24,1.76),(-.62,1.30)],.12,s*.46,'armor',bevel=.03); cyl(.17,.10,(s*.52 if s>0 else -.62,-.04,1.52),'x','steel',32)
    box((1.05,.9,.16),(0,-.14,.90),'gun',bevel=.03)
    # shield: angled plates with a sight port
    for s in(-1,1):
        o=box((.92,.07,1.35),(0,0,0),'armor',bevel=.025); o.matrix_world=Matrix.Translation((s*.72,.42,1.50))@Matrix.Rotation(-s*R(20),4,'Z')@Matrix.Rotation(R(14),4,'X')
        o=box((.55,.05,.75),(0,0,0),'gun',bevel=.02); o.matrix_world=Matrix.Translation((s*.74,.49,1.46))@Matrix.Rotation(-s*R(20),4,'Z')@Matrix.Rotation(R(14),4,'X')
        o=box((.60,.09,.10),(0,0,0),'yellow',bevel=.01); o.matrix_world=Matrix.Translation((s*.73,.28,2.12))@Matrix.Rotation(-s*R(20),4,'Z')@Matrix.Rotation(R(14),4,'X')
    # breech and gun
    prism([(-1.25,1.28),(.30,1.28),(.44,1.38),(.44,1.68),(.30,1.78),(-1.10,1.78),(-1.25,1.62)],.46,m='dark',bevel=.035); lathe([(0,.19),(.12,.19),(.14,.14)],(0,-1.38,1.52),m='steel',seg=40); big_gun(0,1.53,.40,3.2,.115)
    for s in(-1,1): cyl(.06,1.5,(s*.14,-.7,1.86),m='gun',seg=24); cyl(.035,.65,(s*.14,.8,1.86),m='steel',seg=20); box((.09,.10,.22),(s*.14,1.42,1.78),'dark',bevel=.012)
    # gunner seat, wheel, sight, ready rack
    box((.36,.34,.07),(-.66,-.72,1.00),'cloth',bevel=.03,seg=3); box((.34,.07,.42),(-.66,-.93,1.24),'cloth',(10,0,0),bevel=.03,seg=3); beam((-.60,-.4,.90),(-.66,-.75,.96),.10,.08,'gun'); tube(.15,.125,.03,(-.66,-.28,1.40),m='steel',seg=36,bevel=.004); strut((-.80,-.27,1.40),(-.52,-.27,1.40),.012,'steel',8); strut((-.66,-.27,1.26),(-.66,-.27,1.54),.012,'steel',8)
    prism([(-.42,1.78),(.14,1.78),(.18,1.88),(.14,2.08),(-.38,2.08)],.17,-.40,'dark',bevel=.02); cyl(.06,.02,(-.40,.17,1.96),m='orange',seg=24)
    box((.62,.92,.12),(1.02,-.72,.42),'dark',bevel=.02); [shell(.82,.095,(.84+.19*(i%2)+.0,-1.12,.58+.21*(i//2)),'y','light',('yellow','red')[i//2],26) for i in range(4)]; pipe([(.72,-1.06,.48),(.72,-1.06,1.06),(1.32,-1.06,1.06),(1.32,-1.06,.48)],.022,'gun',10); pipe([(.72,-.52,.48),(.72,-.52,1.06),(1.32,-.52,1.06),(1.32,-.52,.48)],.022,'gun',10); beam((.5,-.4,.5),(1.0,-.7,.42),.12,.10,'gun')
    for s in(-1,1): text('120',.17,(s*.525,-.33,1.18),'x' if s>0 else '-x',depth=.006)
def ac_nest():
    """autocannon nest. metres"""
    from m_d_mechs import chute
    # crescent of armour plates
    for i in range(7):
        a=R(-78+26*i)+pi/2; h=1.05 if i in(2,3,4) else .90; M=Matrix.Translation((1.35*cos(a),1.35*sin(a),0))@Matrix.Rotation(a-pi/2,4,'Z')
        for o in(prism([(-.06,0),(.16,0),(.05,h),(-.05,h)],.585,0,'armor',bevel=.025),prism([(.13,.16),(.19,.16),(.115,h-.22),(.055,h-.22)],.42,0,'gun',bevel=.02),box((.5,.09,.07),(0,0,h+.01),'yellow' if i%2 else 'dark',bevel=.015),box((.10,.55,.07),(0,-.26,.05),'dark',bevel=.02),beam((0,-.48,.08),(0,-.08,.70),.05,.05,'steel',.008)): o.matrix_world=M@o.matrix_world
        for sx in(-1,1):
            o=bolt((sx*.17,.165,.26),.024,'y'); o.matrix_world=M@o.matrix_world
    cyl(.42,.10,(0,0,0),'z','dark',48); ring(.08,.40); cyl(.13,.72,(0,0,.18),'z','gun',36); spread(3,.18,.80,.40,pi/2+pi/3,w=.09); box((.44,.40,.18),(0,0,.98),'dark',bevel=.03)
    # twin autocannons
    for s in(-1,1):
        x=s*.20; prism([(-.62,1.08),(.40,1.08),(.48,1.16),(.48,1.32),(.36,1.40),(-.55,1.40),(-.62,1.32)],.22,x,'gun',bevel=.02); prism([(-.48,1.14),(.26,1.14),(.26,1.33),(-.48,1.33)],.03,x+s*.12,'armor',bevel=.012)
        lathe([(0,.062),(.18,.062),(.20,.045),(1.55,.036)],(x,.46,1.24),m='gun',seg=30,bevel=.004); o=tube(.075,.05,.62,(x,.60,1.24),m='dark',seg=30,bevel=.006); cut(o,[box((.3,.05,.028),(x,.68+.09*i,1.24),'dark',bevel=0) for i in range(6)]); lathe([(0,.040),(0,.055),(.05,.055),(.05,.040)],(x,1.80,1.24),m='yellow',seg=30,closed=True,bevel=.003); brake(1.90,1.24,.062,.24,'dark',3,x)
        for i in range(9): cyl(.052,.016,(x,1.30+i*.045,1.24),m='steel',seg=22,bevel=.002)
        # ammo cans + chute
        box((.42,.62,.42),(s*.66,-.34,.44),'armor',bevel=.03); box((.44,.64,.06),(s*.66,-.34,.64),'dark',bevel=.012); text('30MM',.13,(s*.875,-.34,.42),'x' if s>0 else '-x',depth=.006); chute([(s*.66,-.22,.62),(s*.70,-.12,1.00),(s*.55,-.04,1.24),(s*.32,.0,1.27)],.16,.07,13)
    # spade grips, seat shield and sight
    for s in(-1,1): beam((s*.12,-.60,1.24),(s*.16,-.80,1.28),.05,.05,'dark',.01); cyl(.026,.17,(s*.16,-.81,1.20),'z','rubber',18)
    box((.10,.05,.05),(0,-.78,1.28),'redglow',bevel=.01); prism([(-.30,1.42),(.04,1.42),(.06,1.62),(-.02,1.66),(-.28,1.62)],.18,0,'dark',bevel=.02); box((.13,.01,.12),(0,.06,1.53),'glass',bevel=0); box((.24,.05,.50),(0,.40,1.52),'armor',(16,0,0),bevel=.015) if False else None
    for s in(-1,1): o=box((.34,.045,.62),(s*.43,.44,1.36),'armor',(12,0,-s*14),bevel=.015)
def mortar():
    """380 mm mortar sentry. metres"""
    cyl(.72,.20,(0,0,.22),'z','gun',56); ring(.40,.72); spread(4,.55,1.55,.36,w=.20); lathe([(0,.62),(.10,.62),(.24,.50)],(0,0,.50),'z','dark',56)
    for s in(-1,1): prism([(-.62,.70),(.62,.70),(.40,1.36),(.16,1.66),(-.16,1.66),(-.44,1.30)],.18,s*.60,'armor',bevel=.035); cyl(.22,.12,(s*.68 if s>0 else -.80,0,1.38),'x','steel',36); cyl(.10,.04,(s*.80 if s>0 else -.84,0,1.38),'x','yellow',24); prism([(-.34,.82),(.34,.82),(.22,1.12),(-.22,1.12)],.04,s*.70,'gun',bevel=.02)
    n=len(PARTS)
    o=lathe([(-.62,0),(-.62,.30),(-.52,.44),(.20,.44),(.26,.38),(1.50,.36),(1.52,.42),(1.78,.42),(1.82,.38),(1.82,.265),(.0,.265),(.0,0)],m='gun',seg=64,bevel=.012)
    for y in(.36,.66,.96,1.22): lathe([(0,.36),(0,.41),(.13,.41),(.13,.36)],(0,y,0),m='armor',seg=56,closed=True)
    lathe([(0,.41),(0,.436),(.09,.436),(.09,.41)],(0,1.60,0),m='yellow',seg=56,closed=True,bevel=.004); lathe([(.86,.255),(1.30,.255),(1.62,.18),(1.82,.06),(1.84,0)],m='red',seg=48,bevel=0)
    for s in(-1,1): cyl(.07,.95,(s*.50,-.45,.0),m='dark',seg=24); cyl(.04,.7,(s*.50,.4,.0),m='steel',seg=20); box((.16,.14,.14),(s*.44,1.08,0),'dark',bevel=.02)
    M=Matrix.Translation((0,0,1.38))@Matrix.Rotation(R(62),4,'X')
    for o in PARTS[n:]: o.matrix_world=M@o.matrix_world
    # sentry head: sensors and slow autoloader with one shell waiting
    box((.34,.30,.26),(-.60,.10,1.84),'dark',bevel=.03); cyl(.075,.04,(-.60,.25,1.86),m='redglow',seg=28); strut((-.70,0,1.95),(-.74,-.04,2.45),.012,'steel',8)
    box((.70,.70,.16),(0,-1.02,.50),'gun',bevel=.03); shell(1.05,.19,(0,-1.02,.60),'z','red','yellow',40); [strut((s*.24,-1.18,.55),(s*.24,-1.18,1.35),.03,'dark') for s in(-1,1)]; tube(.225,.20,.08,(0,-1.02,1.0),'z','dark',40); beam((0,-.6,.5),(0,-.9,.5),.3,.12,'gun')
    for s in(-1,1): text('380',.17,(s*.725,0,.96),'x' if s>0 else '-x',depth=.006)
def shield_relay():
    """bigger shield relay, dome emitter. metres"""
    cyl(.55,.18,(0,0,.24),'z','gun',8,rot=(0,0,22.5)) ; ring(.40,.56); spread(4,.45,1.35,.36,w=.17)
    lathe([(0,.46),(.10,.46),(.42,.34),(.50,.34)],(0,0,.50),'z','armor',8,smooth=False,bevel=.03)
    for k in range(4):
        a=k*pi/2; M=Matrix.Rotation(a,4,'Z')
        for o in(prism([(.30,.52),(.62,.52),(.70,.80),(.54,1.75),(.36,2.05),(.30,1.95),(.40,1.6),(.44,.95),(.32,.80)],.24,0,'armor',bevel=.03),prism([(.655,.86),(.70,.88),(.575,1.60),(.535,1.60)],.12,0,'dark',bevel=.012),prism([(.36,1.92),(.42,1.92),(.33,2.16),(.27,2.10)],.27,0,'yellow',bevel=.015),box((.05,.02,.40),(0,.672,1.22),'blue',(7.4,0,0),bevel=.005)): o.matrix_world=M@o.matrix_world
        hose([(.22*cos(a+.8),.22*sin(a+.8),1.0),(.34*cos(a+.8),.34*sin(a+.8),.80),(.46*cos(a+.8),.46*sin(a+.8),.52)],.028,'rubber')
    cyl(.17,1.0,(0,0,.95),'z','dark',36); [lathe([(0,.16),(0,.255),(.05,.255),(.05,.16)],(0,0,1.05+i*.13),'z','copper' if i%2 else 'steel',44,closed=True) for i in range(6)]
    lathe([(0,.12),(.06,.22),(.12,.22),(.16,.10)],(0,0,1.92),'z','gun',44); ball(.185,(0,0,2.22),'blue',40); [tube(.25,.225,.03,(0,-.015,2.22),'y','steel',48,rot=(0,0,k*60),bevel=.003) for k in range(3)]
    for s in(-1,1): text('SHIELD',.10,(0,s*.60,.33),'y' if s>0 else '-y',depth=.005)
def shield_wall():
    """solid shield wall, three locked panels. metres"""
    for i in(-1,0,1):
        M=Matrix.Translation((i*1.62,-.10*abs(i),0))@Matrix.Rotation(-i*R(10),4,'Z'); n=len(PARTS)
        o=prism([(-.10,.10),(.18,.10),(.22,.55),(.14,1.95),(.02,2.25),(-.10,2.25)],1.56,0,'gun',bevel=.04); cut(o,[box((.70,1,.16),(0,0,1.62),'dark',bevel=0)])
        for z0,z1 in((.24,.80),(.86,1.42)):
            for s in(-1,1): t0=.22-.057*(z0-.55); t1=.22-.057*(z1-.55); prism([(t0-.03,z0),(t0+.06,z0),(t1+.06,z1),(t1-.03,z1)],.70,s*.365,'armor',bevel=.022); [bolt((s*.365+dx,t0+.055,z0+.09),.025,'y') for dx in(-.27,.27)]
        prism([(.12,1.76),(.21,1.76),(.17,2.10),(.06,2.14)],1.46,0,'armor',bevel=.025); box((.78,.05,.24),(0,.185,1.62),'dark',bevel=.02) if False else None; box((.68,.02,.15),(0,.05,1.62),'glass',bevel=0)
        prism([(-.12,2.22),(.05,2.22),(.02,2.32),(-.12,2.32)],1.50,0,'yellow',bevel=.015); prism([(-.16,0),(.30,0),(.24,.14),(-.12,.14)],1.58,0,'dark',bevel=.02)
        for s in(-1,1): beam((s*.55,-.08,1.55),(s*.55,-1.02,.10),.12,.12,'gun',.015); box((.34,.40,.06),(s*.55,-1.04,.03),'dark',bevel=.015); strut((s*.55,-.10,.55),(s*.55,-.72,.52),.035,'steel'); cyl(.055,.34,(s*.55,-1.08,-.02),'z','yellow',20)
        box((1.2,.05,.40),(0,-.13,.80),'dark',bevel=.02); box((.40,.10,.22),(0,-.17,1.22),'armor',bevel=.02)
        for o in PARTS[n:]:
            for k in o.modifiers:
                if k.type=='BOOLEAN': k.object.matrix_world=M@k.object.matrix_world
            o.matrix_world=M@o.matrix_world
        text('0'+str(i+2),.26,tuple(M@Vector((-.50,.262,1.14))),'y',rot=(-3.3,0,-i*10),depth=.012)
    for s in(-1,1): cyl(.07,2.0,(s*.81,.02,.15),'z','steel',28); [lathe([(0,.068),(0,.10),(.20,.10),(.20,.068)],(s*.81,.02,z),'z','dark',28,closed=True) for z in(.35,1.05,1.75)]
D=lambda f,b,az,el,u=1,**k:dict(fn=f,unit=u,bevel=b,view=dict(az=az,el=el,**k),drafts=[(az,el)])
MODELS={'siege_burner':dict(fn=siege_burner,unit=.01,bevel=.6,view=dict(az=62,el=16),drafts=[(62,16)]),'ammo_pack':D(pack,.6,-42,16,.01),
 'siege_gun':D(siege_gun,.02,40,16),'ac_nest':D(ac_nest,.015,-28,22),'mortar':D(mortar,.02,35,14),'shield_relay':D(shield_relay,.02,50,14),'shield_wall':D(shield_wall,.025,55,14)}
