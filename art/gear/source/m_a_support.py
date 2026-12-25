from kit import *
import kit
# ---- shoulder-fired 120 mm tank cannon. units: cm. bore along Y at z=0 ----
def tank_cannon():
    # barrel: stepped, with thermal sleeve and slab brake
    lathe([(-14,7.4),(40,7.4),(43,6.6),(84,6.2)],m='gun',seg=48)
    tube(5.6,4.4,14,(0,83,0),m='steel')
    brake(94,0,7.6,22,'dark',3)
    for y in (46,54,62,70,78): lathe([(0,6.4),(0,7.3),(4.6,7.2),(4.6,6.3)],(0,y,0),m='armor',seg=48,closed=True,bevel=.25)
    # barrel shroud (octagon-ish armoured jacket)
    o=box((19,46,18.5),(0,17,0),'armor',bevel=1.6); cut(o,[box((3.2,7.5,9),(s*9.6,y,0),'armor',(0,0,0),bevel=0) for s in(-1,1) for y in(4,15,26)])
    for s in(-1,1):
        for y in(4,15,26): box((.6,6.4,7.8),(s*8.2,y,0),'burnt',bevel=.2)
        stripes(33,39.2,-6.5,6.5,s*9.5,3,s,.12)
    # breech block and recoil housing over the shoulder
    prism([(-46,-10),(-4,-10),(-4,11),(-12,13.5),(-40,13.5),(-46,8)],21,m='dark',bevel=1.2)
    prism([(-42,-7),(-8,-7),(-8,8),(-14,10),(-38,10),(-42,6)],23.6,m='armor',bevel=.8)
    lathe([(0,9.6),(5,9.6),(5,8.2),(9,8.2)],(0,-55,0),m='steel',seg=48)       # breech ring
    for k in range(8): cyl(1.0,1.2,(6.9*cos(k*pi/4),-56,6.9*sin(k*pi/4)),m='dark',seg=6,bevel=.1)
    lathe([(0,5.8),(2.4,5.8),(2.4,0)],(0,-57.4,0),m='brass',seg=36)            # chambered shell base
    lathe([(0,1.3),(.6,1.3),(.6,0)],(0,-58,0),m='copper',seg=20)
    box((4,3.4,16),(12.6,-51,-1),'steel',bevel=.5); beam((13.6,-51,5),(18.5,-53,13),2.2,2.2,'dark'); cyl(1.9,7,(15.4,-53.2,14),'x','rubber',bevel=.5)
    # recoil cylinders
    for s in(-1,1):
        cyl(2.6,44,(s*7.2,-34,14.2),m='dark',seg=28); cyl(1.5,30,(s*7.2,9,14.2),m='steel',seg=24); lathe([(0,2.8),(5,2.8)],(s*7.2,37,14.2),m='yellow',seg=28)
        box((4,5,7),(s*7.2,40,11.4),'gun')
    rail(-28,8,13.4,5,m='dark')
    # optic
    prism([(-20,16),(4,16),(6,18),(6,27),(2,29.5),(-16,29.5),(-20,26)],10,m='dark',bevel=1)
    tube(4.6,3.9,5,(0,5,23),m='gun'); lathe([(0,3.95),(.5,3.4),(.7,0)],(0,8,23),m='glass'); box((7,1.6,6),(0,-20.6,23),'rubber',bevel=.7); box((4.6,.4,3.6),(0,-21.6,23),'orange',bevel=.1)
    box((2.6,8,4),(5.6,-8,24),'armor'); cyl(1.5,1.6,(6.6,-8,24),'x','yellow',20)
    # shoulder pad and rear stock cup
    prism([(-38,-10),(-10,-10),(-12,-16),(-17,-19.5),(-30,-19.5),(-36,-16)],14,m='rubber',bevel=1.6,seg=3)
    prism([(-34,-19),(-12,-19),(-14,-20.8),(-31,-20.8)],15.5,m='cloth',bevel=.8)
    # grips
    box((8,20,4),(0,4,-11.5),'dark'); handle(2,-13,13,w=4.4,d=5.4); guard(7,-13,9,5.5,2,.7)
    box((8,12,5),(0,33,-11),'dark'); handle(31,-13,13,w=4.6,d=5.6,lean=6)
    # carry handle / roll cage
    for s in(-1,1): pipe([(s*8.6,-40,13),(s*8.6,-36,21),(s*8.6,-24,21)],1.0,'gun')
    pipe([(-8.6,-36,21),(8.6,-36,21)],1.0,'gun')
    # bipod folded under barrel
    for s in(-1,1): strut((s*4,64,-8),(s*7,22,-13.5),1.2,'gun'); cyl(1.8,3,(s*7,19,-13.6),m='rubber')
    box((13,6,5),(0,65,-8.5),'dark')
    for s in(-1,1):
        seam([(s*9.62,30.4,-8),(s*9.62,30.4,8)],.14); seam([(s*9.62,-1.8,-8),(s*9.62,-1.8,8)],.14)
    text('KEEP CLEAR OF BREECH',1.2,(9.7,16,-7.2)); text('KEEP CLEAR OF BREECH',1.2,(-9.7,16,-7.2),'-x')
    # hoses, bolts, marks
    hose([(10.5,-30,8),(14,-20,12),(13,0,12),(9.6,10,8)],.9); hose([(-10.5,-30,8),(-14,-18,11),(-12,2,11),(-9.4,12,8)],.9)
    for s in(-1,1): bolts([(s*11.8,y,z) for y in(-38,-12) for z in(-4.5,6)],1.0,'x' if s>0 else '-x')
    text('120',7.5,(11.95,-28,1.2)); text('SHC-120',2.4,(11.95,-28,-4.4)); text('120',7.5,(-11.95,-28,1.2),'-x'); text('SHC-120',2.4,(-11.95,-28,-4.4),'-x')
    box((.3,1.8,11),(11.9,-17.5,0),'yellow',bevel=0); box((.3,1.8,11),(-11.9,-17.5,0),'yellow',bevel=0)
    # spare shell clipped beneath
    shell(46,5.0,(13.6,-32,-13.2),'y','light','yellow'); 
    for y in(-20,-2): tube(5.7,5.1,2.2,(13.6,y,-13.2),m='dark'); box((6,2.2,2),(10,-19,-9),'dark'); box((6,2.2,2),(10,-1,-9),'dark')

def gatling_ac():
    """handheld gatling autocannon with backpack-size drum. cm"""
    from m_d_mechs import gatling, chute
    prism([(-34,-7),(2,-8),(8,-5),(8,6),(2,9),(-26,9),(-34,4)],17,m='dark',bevel=.9)
    for s in(-1,1):
        prism([(-28,-4.5),(-2,-5.5),(3,-3),(3,4),(-1,6.6),(-24,6.6),(-28,3)],1.4,s*8.8,'armor',bevel=.6); bolts([(s*9.6,y,z) for y in(-25,-1) for z in(-2.6,4)],.8,'x' if s>0 else '-x')
        text('30MM',4.2,(s*9.62,-14,1.8),'x' if s>0 else '-x'); text('GAC-30',1.9,(s*9.62,-14,-2.2),'x' if s>0 else '-x')
    gatling(0,12,0,5,5.2,62,2.1); lathe([(0,9),(4,10),(12,10),(15,8.6)],(0,6,0),m='gun',seg=48); lathe([(0,8.7),(0,9.6),(9,9.6),(9,8.7)],(0,24,0),m='armor',seg=48,closed=True)
    for k in range(5): a=2*pi*k/5; brk=tube(2.9,1.5,7,(5.2*cos(a),71,5.2*sin(a)),m='dark',seg=20)
    lathe([(0,7.6),(0,8.6),(2.6,8.6),(2.6,7.6)],(0,66,0),m='yellow',seg=48,closed=True)
    # motor and rear cap
    cyl(6.4,13,(0,-46,0),m='gun',seg=40); ribs(5,-45,2.4,6.9,1.1,'dark'); cyl(4,3,(0,-48.5,0),m='steel',seg=32); vents(5,(0,-30,9.2),(0,4,0),(9,1.6,.8),'dark')
    # over-the-top carry frame with front grip
    for s in(-1,1): pipe([(s*5,-26,8),(s*5,-21,19),(s*5,10,19),(s*5,17,8)],1.2,'gun',14)
    cyl(1.9,11,(-5.5,-4,19),'x','rubber',24); cyl(1.5,11,(-5.5,8,19),'x','dark',20); 
    # rear spade grips
    for s in(-1,1): pipe([(s*4.5,-40,6),(s*4.5,-54,10),(s*4.5,-58,5),(s*4.5,-58,-6),(s*4.5,-48,-6)],1.1,'dark',14); cyl(1.9,9,(s*4.5,-58,-5),'z','rubber',24)
    box((7,2,3),(0,-57,2),'yellow',bevel=.5)
    # side drum and feed chute
    lathe([(0,15),(2,17),(22,17),(24,15)],(0,-30,-24),m='armor',seg=56,bevel=.7); cyl(12.5,25.6,(0,-30.8,-24),m='gun',seg=48); cyl(3.4,27.4,(0,-31.7,-24),m='yellow',seg=28)
    for y in(-25,-13): lathe([(0,16.9),(0,17.7),(2,17.7),(2,16.9)],(0,y,-24),m='dark',seg=56,closed=True)
    box((9,16,6),(0,-18,-9),'dark'); chute([(-15,-18,-20),(-19,-17,-9),(-17,-15,1),(-9,-14,4)],10,4,13); text('180',5,(17.2,-18.4,-24)); 
    for s in(-1,1): strut((s*7,14,-9),(s*12,36,-36),1.1,'gun'); cyl(1.9,3,(s*12.2,35,-37),'z','rubber',20)
    box((16,5,4),(0,13,-10),'dark')
def heavy_laser():
    """heavy laser with cooling fins and capacitor bank. cm"""
    prism([(-40,-6),(20,-7),(26,-3),(26,5),(20,9),(-32,9),(-40,4)],13,m='dark',bevel=.8)
    for s in(-1,1):
        prism([(-36,-3.4),(-10,-4.4),(-6,-1),(-10,6.4),(-30,6.4),(-36,2.6)],1.2,s*6.8,'armor',bevel=.5)
        for i in range(9): prism([(-3+i*2.5,-5),(-1.7+i*2.5,-5),(-1.7+i*2.5,8),(-3+i*2.5,8)],3.6,s*7.2,'gun',bevel=.25)
        box((.8,21,3),(s*6.3,7,1.5),'blue',bevel=0)
        text('LAS-X',3.2,(s*7.5,-22,2.2),'x' if s>0 else '-x'); text('HEAVY LASER',1.3,(s*7.5,-22,-1.0),'x' if s>0 else '-x')
    # emitter: three rails around a lens, stacked rings
    lathe([(0,7.4),(4,7.4),(6,6.2),(40,5.2)],(0,26,1),m='gun',seg=48); 
    for i in range(6): lathe([(0,5),(0,8.0-.25*i),(1.6,8.0-.25*i),(1.6,5)],(0,33+4.4*i,1),m='steel' if i%2 else 'copper',seg=48,closed=True,bevel=.3)
    for k in range(3):
        a=pi/2+k*2*pi/3; o=prism([(28,5.5),(80,4.6),(88,6.2),(88,8.6),(80,9.6),(32,10.2),(28,8.6)],4.2,m='armor',bevel=.6); o.matrix_world=Matrix.Translation((0,0,1))@Matrix.Rotation(a-pi/2,4,'Y')@o.matrix_world
        o=prism([(84,5.9),(88.6,6.0),(88.6,8.8),(84,9.4)],4.5,m='yellow',bevel=.3); o.matrix_world=Matrix.Translation((0,0,1))@Matrix.Rotation(a-pi/2,4,'Y')@o.matrix_world
    tube(4.9,3.8,14,(0,64,1),m='dark',seg=48); lathe([(0,3.9),(1.2,3.0),(1.8,0)],(0,74,1),m='blue',seg=40)
    # capacitors on top, cables
    for s in(-1,1):
        for i in range(3): cyl(2.6,8.6,(s*3.1,-28+i*9.4,11.4),m='steel',seg=28); cyl(2.75,1.6,(s*3.1,-24.6+i*9.4,11.4),m='blue',seg=28,bevel=.1)
        hose([(s*5,-33,10),(s*8.8,-38,8),(s*8.6,-42,0),(s*4,-44,-3)],.9); hose([(s*4,2,11),(s*8,9,12),(s*7,22,11),(s*5,30,7)],.8,'copper')
    prism([(-31,8),(2,8),(2,10),(-31,10)],11,m='gun',bevel=.5); rail(4,20,9,4)
    prism([(6,11),(17,11),(17,17),(15,18.6),(8,18.6),(6,16.6)],5.6,m='dark',bevel=.6); box((3.8,.4,3.8),(0,17.1,14.8),'glass',bevel=.05)
    # battery box stock, grips
    prism([(-62,-13),(-40,-9),(-40,5),(-56,7),(-62,5)],9,m='armor',bevel=.8); prism([(-65,-14),(-61.8,-14),(-61.8,6),(-65,5)],9.6,m='rubber',bevel=1.2,seg=3); box((9.4,5,3),(0,-50,-2),'blue',bevel=.3); box((9.7,1.4,14),(0,-45,-1.5),'yellow',bevel=.2)
    handle(-22,-6,12,w=4,d=5.2); guard(-17,-6,9,5,1.8,.6); box((5,16,3),(0,16,-7.6),'dark'); handle(12,-9,11,w=4,d=5.4,lean=4)
    for i in range(3): box((1.4,2,.8),(0,-37+i*3,9.4),('redglow','orange','green')[i],bevel=.15)
MODELS={'gatling_ac':dict(fn=gatling_ac,unit=.01,bevel=.45,view=dict(az=32,el=13),drafts=[(32,13),(150,16)]),'heavy_laser':dict(fn=heavy_laser,unit=.01,bevel=.4,view=dict(az=30,el=14),drafts=[(30,14),(150,16)]),'tank_cannon':dict(fn=tank_cannon,unit=.01,bevel=.45,view=dict(az=28,el=15))}
