from kit import *
def slug_cannon():
    """heavy single-barrel slug gun, lever breech, huge bore. cm"""
    prism([(-20,-4),(14,-4),(16,-1.5),(16,4.5),(12,6.2),(-15,6.2),(-20,3)],6.6,m='dark',bevel=.6)
    for s in(-1,1): prism([(-15,-2),(6,-2.4),(10,0),(8,4.4),(-12,4.4),(-15,2)],.8,s*3.5,'armor',bevel=.35); bolts([(s*4,y,z) for y,z in((-13,-.6),(-11.6,3.2),(6.6,3.2),(5.4,-1.2))],.45,'x' if s>0 else '-x'); text('4 GA',2.6,(s*3.95,-3,2),'x' if s>0 else '-x'); text('SG-4 SLUG',1.0,(s*3.95,-3,-.6),'x' if s>0 else '-x')
    # octagonal bull barrel, vented rib, muzzle
    lathe([(0,3.6),(50,3.2)],(0,14,1.6),m='gun',seg=8,rot=(0,22.5,0),smooth=False); tube(2.6,2.0,1.2,(0,63.4,1.6),m='steel'); 
    box((1.6,46,.7),(0,38,5.7),'dark',bevel=.1)
    for i in range(9): box((1.2,1.2,1.2),(0,18+i*5,5.0),'dark',bevel=.1)
    brake(60,1.6,3.5,10,'dark',2); lathe([(0,3.4),(0,4.3),(1.4,4.3),(1.4,3.4)],(0,57.5,1.6),m='yellow',seg=40,closed=True)
    # pump/forend and under-tube
    cyl(1.9,40,(0,14,-3.4),m='steel',seg=28); cyl(2.4,2.4,(0,53,-3.4),m='dark',seg=28)
    prism([(24,-7),(42,-7),(44,-5),(44,0),(23,0),(22,-5)],7.2,m='armor',bevel=1.0,seg=3); 
    for i in range(6): box((7.7,1.2,4.6),(0,26.4+i*2.8,-3.6),'rubber',bevel=.35)
    # stock with recoil spring and shell caddy
    cyl(1.8,12,(0,-31,1),m='steel',seg=24); ribs(5,-30,2,2.5,1,'dark',z=1)
    prism([(-50,-10),(-44,-10),(-42,-5),(-30,-2.4),(-30,3.8),(-34,5.2),(-50,4)],4.8,m='armor',bevel=.9); prism([(-53,-10.6),(-49.6,-10.6),(-49.6,4.6),(-53,4)],5.6,m='rubber',bevel=1.1,seg=3)
    for i in range(4): cyl(1.55,6.4,(3.9,-46.4+i*3.6,-4.6),'z','red',22,bevel=.1); cyl(1.62,1.7,(3.9,-46.4+i*3.6,-5.2),'z','brass',22,bevel=.1); 
    box((1.2,15,2),(3.0,-41,-1.6),'dark')
    handle(-16,-3.6,11,w=3.6,d=4.6); guard(-11.6,-3.6,9,4.6); box((.6,8,2.6),(3.95,2.5,-3.4),'rubber') if False else None
    rail(-10,10,6.1,2.8); tube(2.2,1.75,2,(0,-2,10.6),m='dark',seg=28); box((3,5,2.4),(0,-1,8.2),'dark'); 
    beam((4,9,2),(6.6,9,2),1.1,1.1,'steel'); cyl(.9,3,(6,9,2),'x','rubber',16)
def drum_shotgun():
    """drum-fed explosive shotgun. cm"""
    prism([(-20,-3.2),(18,-3.2),(20,-1),(20,5),(-16,5),(-20,2.6)],5.8,m='dark',bevel=.5)
    prism([(-14,3.8),(18,3.8),(18,7),(-10,7),(-14,5.6)],5,m='armor',bevel=.5); rail(-8,16,6.9,2.4)
    # quad vent shroud over a fat barrel
    cyl(2.2,40,(0,18,1.6),m='gun',seg=32); o=prism([(20,-2.4),(47,-1.8),(49,0),(49,4),(46,5.6),(20,6)],6.6,m='armor',bevel=.7); cut(o,[box((10,2.2,4),(0,25+i*4.6,1.8),'dark',rot=(-20,0,0),bevel=0) for i in range(5)])
    brake(56,1.6,2.6,8,'dark',3); lathe([(0,2.2),(0,3),(1.2,3),(1.2,2.2)],(0,54.4,1.6),m='yellow',seg=36,closed=True)
    prism([(46,5),(49,5),(48,8.4),(47,8.4)],1,m='dark',bevel=.15)
    # giant drum
    lathe([(0,9.4),(1.2,10.6),(9,10.6),(10.2,9.4)],(-5.1,5,-15),'x',m='gun',seg=52,bevel=.4)
    for s in(-1,1):
        lathe([(0,8.8),(.7,8.6),(.7,3.4),(1.5,3),(1.5,0)],(s*5.1,5,-15),'x' if s>0 else '-x','armor',48,bevel=.2)
        for k in range(8): a=k*pi/4; cyl(1.75,.35,(s*5.75,5+6.2*cos(a),-15+6.2*sin(a)),'x' if s>0 else '-x','dark',24,bevel=.08); cyl(1.3,.5,(s*5.75,5+6.2*cos(a),-15+6.2*sin(a)),'x' if s>0 else '-x','red' if k%2 else 'brass',20,bevel=.08)
        cyl(1.4,.6,(s*6.5,5,-15),'x' if s>0 else '-x','yellow',24)
    box((4.6,9,5),(0,5,-5),'dark')
    # foregrip, grip, stock
    handle(30,-2,9,w=3.2,d=4.2,lean=4); handle(-14,-3,10.4,w=3.3,d=4.4); guard(-9.6,-3,8,4.2)
    for s in(-1,1): beam((s*2,-20,2.6),(s*2,-44,2.6),1.4,1.6,'gun'); 
    prism([(-46,-9),(-42.6,-9),(-41.6,4.4),(-46,4.4)],5.4,m='rubber',bevel=.9,seg=3); prism([(-42,-7),(-39,-3),(-39,4),(-42,4)],4.2,m='armor',bevel=.5); prism([(-38,3.2),(-24,3.2),(-25,5.4),(-37,5.4)],4.2,m='cloth',bevel=.6); box((4.6,1.2,1.2),(0,-30,2.6),'yellow',bevel=.2)
    box((.5,7,2.6),(2.95,3,1.8),'rubber',bevel=.1); box((2.4,1.2,1.2),(3.9,-5,2.6),'steel'); cyl(.8,2.6,(4.4,-5,2.6),'x','rubber',14)
    for s in(-1,1): text('HE-24',2.4,(s*2.96,-10.6 if s>0 else 2,1.6),'x' if s>0 else '-x')
    tube(2.2,1.8,3,(0,0,10.6),m='dark',seg=28); box((2.8,5,2),(0,1.6,8.6),'dark')
    for i in range(4): cyl(1.05,5.6,(-3.4,-15+i*2.6,-1),'z','red',18,bevel=.08) if False else None
def hand_cannon():
    """five-shot hand cannon. cm"""
    # frame
    prism([(-9,-2),(9,-2.4),(10,-1),(10,.4),(-1,.4),(-1,5.4),(-7,5.4),(-10,3.4),(-10,0)],3.0,m='gun',bevel=.35); box((3,18.2,1.3),(0,1.6,5.3),'gun',bevel=.3)
    # cylinder, five chambers, fluted
    o=lathe([(0,3.1),(.5,3.4),(7.6,3.4),(8.1,3.1)],(0,-.6,1.55),m='steel',seg=60,bevel=.12); cut(o,[cyl(.95,6,(3.95*cos(a),2.6,1.55+3.95*sin(a)),m='steel',seg=20,bevel=0) for a in [pi/2+(k+.5)*2*pi/5 for k in range(5)]]+[cyl(.98,3,(2.05*cos(a),6,1.55+2.05*sin(a)),m='steel',seg=22,bevel=0) for a in [pi/2+k*2*pi/5 for k in range(5)]])
    for k in range(5): a=pi/2+k*2*pi/5; lathe([(0,.86),(.7,.55),(1.0,.2)],(2.05*cos(a),6.1,1.55+2.05*sin(a)),m='copper',seg=20,bevel=0); cyl(1.12,.4,(2.05*cos(a),-1,1.55+2.05*sin(a)),m='brass',seg=22,bevel=.05)
    # slab barrel with vents and weight
    o=prism([(9.6,-.2),(31,-.2),(32,.6),(32,5.2),(31,6),(9.6,6)],3.2,m='armor',bevel=.4); cut(o,[box((6,1.6,1),(0,12.6+i*2.7,4.9),'dark',rot=(-20,0,0),bevel=0) for i in range(5)]+[cyl(1.0,8,(0,27,3.6),m='dark',seg=28,bevel=0)])
    prism([(9.6,-2.2),(26,-2.2),(29,-.3),(9.6,-.3)],2.6,m='dark',bevel=.4); tube(1.45,1.0,.8,(0,31.6,3.6),m='steel',seg=32); box((3.35,1.2,6.3),(0,28.4,2.9),'yellow',bevel=.2)
    rail(-6,30,5.9,1.8); prism([(28.4,6.4),(30.6,6.4),(30,8),(29.4,8)],.7,m='redglow',bevel=.1); 
    text('.90 CAL',1.25,(1.64,18.4,2.6)); text('.90 CAL',1.25,(-1.64,18.4,2.6),'-x'); text('HC-90 PEACEMAKER' if False else 'HC-90',.8,(1.55,-5.2,2.3)); 
    # hammer, trigger, grip with recoil spur
    prism([(-9.4,3.6),(-7.4,4.6),(-8.4,6.6),(-11.2,8),(-11.8,7.2),(-9.8,5.8)],1,m='steel',bevel=.15); guard(-1.4,-2.1,6.4,3.4,1.1,.4)
    prism([(-9.6,1),(-3,-1.6),(-4.4,-6),(-6.4,-12.2),(-12.4,-12.2),(-11.4,-7),(-10.4,-3)],3.3,m='rubber',bevel=.9,seg=3); prism([(-6.2,-12),(-6.6,-13.4),(-12.8,-13.4),(-12.6,-12)],3.6,m='steel',bevel=.3)
    for i in range(6): beam((-1.72,-10.2-i*.25,-2.8-i*1.5),(-1.72,-5.3-i*.42,-3.8-i*1.35),.25,.45,'dark',bevel=.05); beam((1.72,-10.2-i*.25,-2.8-i*1.5),(1.72,-5.3-i*.42,-3.8-i*1.35),.25,.45,'dark',bevel=.05)
    # wrist brace: it kicks that hard
    pipe([(1.9,-9,2.4),(3.1,-15,2),(3.4,-21,-1),(3.4,-22,-6)],.42,'dark',12); pipe([(-1.9,-9,2.4),(-3.1,-15,2),(-3.4,-21,-1),(-3.4,-22,-6)],.42,'dark',12); prism([(-23.4,-7.4),(-21,-7.4),(-20.4,-2.6),(-22.8,-2.4)],7.6,m='armor',bevel=.6); box((7,.5,3.6),(0,-21,-5),'cloth',bevel=.2)
def sawnoff_gl():
    """sawn-off break-action grenade launcher, two barrels. cm"""
    for s in(-1,1):
        tube(3.5,2.9,21,(s*3.7,4,2),m='gun',seg=48,bevel=.2); lathe([(0,3.45),(0,4.05),(2,4.05),(2,3.45)],(s*3.7,22.4,2),m='yellow' if s else 'dark',seg=48,closed=True); lathe([(0,3.45),(0,3.95),(3,3.95),(3,3.45)],(s*3.7,8,2),m='dark',seg=48,closed=True)
        shell(12,2.8,(s*3.7,8.5,2),'y','armor','red',seg=36)
    prism([(-9,-3.6),(4.6,-3.6),(5,-1),(5,5.6),(2,6.6),(-5,6),(-9,3)],14.2,m='dark',bevel=.8); prism([(-7,-2),(3,-2),(3.4,.4),(3,4.6),(-4.6,4.4),(-7,2)],15.4,m='armor',bevel=.5)
    prism([(4,-5.2),(20,-4.4),(21,-2.4),(21,-1),(4,-1)],10,m='armor',bevel=.8,seg=3); [box((10.6,1,2.6),(0,7+i*2.6,-3.4),'rubber',bevel=.3) for i in range(5)]
    cyl(1.3,16,(-8,4.4,-3.4),'x','steel',28); 
    # hammers, latch, leaf sight
    for s in(-1,1): prism([(-7,5),(-4.6,5.6),(-6.4,8.4),(-8.6,9.4),(-9,8.6),(-7.4,7.2)],1.1,s*3.7,'steel',bevel=.18)
    box((2.2,5,1),(0,-2,6.8),'steel',bevel=.3); prism([(12,5.4),(13,5.4),(12.6,11),(12.2,11)],3.4,m='dark',bevel=.15); box((1.5,.6,3.4),(0,12.4,9),'orange',bevel=.05); box((4,16,.8),(0,14,4.8),'dark',bevel=.2)
    # grip, wrapped
    prism([(-9.4,3),(-3,-3),(-6,-7),(-9.4,-14.4),(-15.6,-14),(-13.4,-7),(-12,-2)],3.8,m='rubber',bevel=1.1,seg=3); [beam((-2.0,-13.2-i*.45,-4.6-i*1.7),(-2.0,-7.6-i*.75,-6-i*1.7),.3,.6,'dark',bevel=.06) for i in range(5)]; [beam((2.0,-13.2-i*.45,-4.6-i*1.7),(2.0,-7.6-i*.75,-6-i*1.7),.3,.6,'dark',bevel=.06) for i in range(5)]
    guard(-3.6,-3.4,7.4,4.2,1.4,.5); tube(1.5,1.0,.7,(0,-15.5,-14.8),m='steel',seg=24); 
    for s in(-1,1): text('60MM',2.1,(s*7.75,-1.8,1.6),'x' if s>0 else '-x'); bolts([(s*7.7,y,z) for y,z in((-5.6,-1),(1.8,3.4),(1.8,-1))],.42,'x' if s>0 else '-x')
def bunker_buster():
    """shaped-charge breaching bomb with drill tip and clamp legs. cm, stands on its nose plate"""
    lathe([(0,6),(1,8.4),(3,8.8),(3,6)],(0,0,0),'z','steel',48); lathe([(3,7.6),(9,7.6),(12,8.8),(26,8.8),(29,7),(31,7)],(0,0,0),'z','armor',48,bevel=.4)
    lathe([(0,8.7),(0,9.3),(2.2,9.3),(2.2,8.7)],(0,0,13),'z','yellow',48,closed=True,bevel=.15); lathe([(0,8.7),(0,9.3),(1.6,9.3),(1.6,8.7)],(0,0,23),'z','dark',48,closed=True,bevel=.15)
    for k in range(4):
        a=k*pi/2+pi/4; M=Matrix.Rotation(a,4,'Z')
        for o in(prism([(8,4),(11.6,2),(13.6,2.6),(12.2,9),(10.8,21),(8,24)],2.6,m='dark',bevel=.35),prism([(11,0),(17,0),(17,1),(13.4,3.6),(11.6,3.6)],3.6,m='gun',bevel=.3),cyl(.8,3.4,(0,15.4,-.3),'z','steel',seg=6,bevel=.1),beam((0,12.4,8),(0,15.6,1.4),1,1,'steel',.15)): o.matrix_world=M@o.matrix_world
        o=box((4.6,.6,6),(0,8.9,18.6),'gun',bevel=.2); o.matrix_world=Matrix.Rotation(k*pi/2,4,'Z')@o.matrix_world
    lathe([(0,5.6),(3,5.6),(4,4.6),(4,0)],(0,0,31),'z','dark',40); pipe([(-4.4,0,33.5),(-4.4,0,39),(4.4,0,39),(4.4,0,33.5)],.9,'gun',14); cyl(1.2,6.4,(-3.2,0,39),'x','rubber',20)
    box((5.4,1,3.4),(0,5.2,33),'dark',bevel=.2); box((4,.4,2.2),(0,5.8,33),'redglow',bevel=.1); text('BREACH',1.7,(0,9.5,18.8),'y',rot=(0,0,0)); 
    [ball(.55,(3.2*cos(a),3.2*sin(a),35.1),'orange') for a in(.6,1.6,2.6)]; text('KG 15',1.4,(9.25,0,18.6))
def cluster_grenade():
    """core with twelve bomblets in a cage. cm"""
    lathe([(0,1.6),(1,2),(13,2),(14,1.6)],(0,0,1),'z','gun',36)
    for j in range(2):
        for k in range(6):
            a=k*pi/3+j*pi/6; c,s=cos(a),sin(a); p=(3.5*c,3.5*s,2.2+j*5.7)
            lathe([(0,1.0),(.6,1.55),(3.6,1.55),(4.6,1.05),(5.0,.5),(5.0,0)],p,'z','armor' if (k+j)%2 else 'light',28,bevel=.12); lathe([(0,1.54),(0,1.68),(.7,1.68),(.7,1.54)],(p[0],p[1],p[2]+1.7),'z','yellow',28,closed=True,bevel=.03); cyl(.4,.4,(p[0],p[1],p[2]+4.95),'z','red',14,bevel=.05)
    for z in(0.6,7.3,13.4): lathe([(0,5.0),(0,5.6),(1.0,5.6),(1.0,5.0)],(0,0,z),'z','dark',48,closed=True,bevel=.12)
    lathe([(0,5.5),(.8,5.5),(1,3)],(0,0,0),'z','dark',48); lathe([(0,5.4),(.8,5.2),(1.8,3),(3,2.6),(4.4,2.4),(4.4,0)],(0,0,14.2),'z','gun',48)
    for k in range(6): a=k*pi/3+pi/6; strut((5.4*cos(a),5.4*sin(a),1),(5.4*cos(a),5.4*sin(a),14),.28,'steel',12)
    prism([(-.6,17.8),(3.4,17.8),(5.8,14.6),(6.7,8),(6.2,8),(5.2,14),(3,16.8),(-.6,16.8)],1.5,m='yellow',bevel=.15); tube(1.5,1.2,.3,(-3.4,0,17.6),'x','steel',24,bevel=.05); cyl(.25,4,(-3.6,0,17.6),'x','steel',10); cyl(1.1,1,(0,0,18.4),'z','dark',24); cyl(.5,.4,(0,0,19.4),'z','redglow',16)
def sticky_bomb():
    """big sticky bomb. cm"""
    ball(8.5,(0,0,17),'flesh' if False else 'dark',48)
    import random; random.seed(4)
    # tar coat dotted with grip studs, two armour bands
    for i in range(150):
        z=1-2*(i+.5)/150; r=(1-z*z)**.5; a=i*2.39996
        if abs(z)>.22 and z<.86: ball(.62+random.random()*.25,(8.6*r*cos(a),8.6*r*sin(a),17+8.6*z),'rubber',10)
    lathe([(0,8.2),(0,9.3),(3.0,9.3),(3.0,8.2)],(0,0,15.5),'z','armor',56,closed=True,bevel=.3); lathe([(0,9.2),(0,9.5),(.8,9.5),(.8,9.2)],(0,0,16.6),'z','yellow',56,closed=True,bevel=.05)
    for k in range(6): a=k*pi/3; bolt((9.3*cos(a),9.3*sin(a),17),.5,'z') if False else None
    lathe([(0,5),(2,4.6),(2.6,3.4),(4,3.2)],(0,0,24.4),'z','gun',40); lathe([(0,2.6),(1,2.6),(1,0)],(0,0,28.4),'z','redglow',28); 
    for k in range(3): a=k*2*pi/3; strut((4.2*cos(a),4.2*sin(a),25),(3*cos(a),3*sin(a),30.4),.35,'steel',10)
    lathe([(0,2.7),(0,3.4),(.7,3.4),(.7,2.7)],(0,0,30.2),'z','yellow',32,closed=True,bevel=.1)
    # throwing handle
    cyl(1.6,16,(0,0,-7),'z','gun',28); [cyl(2.0,1.5,(0,0,-5.6+i*2.3),'z','rubber',28) for i in range(5)]; lathe([(0,2.4),(1.4,2.6),(2.2,1.8)],(0,0,-9),'z','dark',28); lathe([(0,2.2),(2.6,4.6)],(0,0,7),'z','armor',40)
    box((3.4,1.6,2.4),(0,-9.6,17),'dark',bevel=.3); box((2.4,.4,1.4),(0,-10.4,17),'orange',bevel=.05); text('60S' if False else 'HOLD ME NOT' if False else '15 S',1.0,(0,-10.6,17),'-y','dark')
def ammo_trio():
    """high-explosive, armour-piercing and fire rounds. cm"""
    for i,(c,b,t) in enumerate((('armor','yellow','HE'),('gun','steel','AP'),('red','orange','FIRE'))):
        x=(i-1)*14
        lathe([(0,5),(.8,5),(1.1,4.4),(1.9,4.8),(20,4.7),(22,4.1),(24.5,4.1)],(x,0,0),'z','brass',48,bevel=.12)
        if t=='AP': lathe([(24.5,3.9),(27,3.9),(28,2.2),(42,1.2),(46,.25)],(x,0,0),'z',c,48,bevel=.08); lathe([(0,2.3),(0,3.95),(3,3.95),(4,2.3)],(x,0,27),'z','dark',48,closed=True); [prism([(1.6,30),(3.6,30),(3.4,31.5),(1.6,37)],.4,x,'steel',bevel=.05)]
        else: lathe([(24.5,3.95),(31,3.95),(37,3.0),(41,1.9)],(x,0,0),'z',c,48,bevel=.08); lathe([(41,1.9),(42.4,1.7),(44,.7)],(x,0,0),'z','steel',36,bevel=.08)
        lathe([(0,3.9),(0,4.12),(1.6,4.12),(1.6,3.9)],(x,0,25.4),'z',b,48,closed=True,bevel=.03)
        if t=='FIRE': [box((.5,.4,3),(x+3.95*cos(a),3.95*sin(a),29.4),'orange',(0,0,math.degrees(a)),bevel=.05) for a in [k*pi/4 for k in range(8)]]
        box((6.2,1.2,3.4),(x,4.55,11),'dark',bevel=.3); text(t,2.2 if t!='FIRE' else 1.7,(x,5.17,11),'y',depth=.05)
    prism([(-7,-2.4),(7,-2.4),(7,0),(-7,0)],46,m='dark',bevel=.6); box((44,.4,.8),(0,7.1,-1.2),'yellow',bevel=0)
def booster():
    """heavy crew booster: injector rack that braces a squad. cm"""
    prism([(-9,0),(9,0),(9,3),(7,5),(-9,5)],34,m='dark',bevel=.8); prism([(-9,5),(-5,5),(-5,26),(-7,29),(-9,29)],34,m='gun',bevel=.8); box((26,.6,.7),(0,-4.8,23.4),'yellow',bevel=.1); text('HEAVY CREW',2.0,(0,-4.4,26.2),'y')
    for i in range(4):
        x=-11.4+i*7.6; lathe([(0,2.4),(1,3),(13,3),(14.4,2.2),(16,2.2)],(x,0,5),'z','armor',40,bevel=.2); tube(3.02,2.7,6,(x,0,9),'z','orange',40,bevel=0) ; [box((.7,.7,6.4),(x+3.1*cos(a),3.1*sin(a),12),'dark',(0,0,math.degrees(a)),bevel=.1) for a in [k*pi/3 for k in range(6)]]
        lathe([(0,2.7),(1.4,2.7),(2,1.6),(2.6,1.6)],(x,0,21),'z','dark',32); cyl(.35,3.4,(x,0,23.4),'z','steel',12,bevel=0); lathe([(0,3.0),(0,3.3),(1,3.3),(1,3.0)],(x,0,17),'z','yellow',40,closed=True,bevel=.05)
        box((4,1,1.8),(x,9.1,2),'gun',bevel=.2); box((2.6,.4,.9),(x,9.6,2),'green' if i<3 else 'redglow',bevel=.05)
    for s in(-1,1): pipe([(s*15,-7,28),(s*15,-7,33),(s*8,-7,34.5)],1,'gun',12)
    cyl(1.5,16,(-8,-7,34.5),'x','rubber',22)
D=lambda f,b,az,el,**k:dict(fn=f,unit=.01,bevel=b,view=dict(az=az,el=el,**k),drafts=[(az,el)])
MODELS={'slug_cannon':D(slug_cannon,.25,26,14),'drum_shotgun':D(drum_shotgun,.25,28,12),'hand_cannon':D(hand_cannon,.18,26,14),'sawnoff_gl':D(sawnoff_gl,.25,36,20),
 'bunker_buster':D(bunker_buster,.25,62,18),'cluster_grenade':D(cluster_grenade,.15,50,20),'sticky_bomb':D(sticky_bomb,.2,-60,16),'ammo_trio':D(ammo_trio,.2,74,14),'booster':D(booster,.3,66,20)}
