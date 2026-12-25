"""Version B handheld guns, cm: long flat receivers, slanted white slots, bright steel barrels, slim ribbed grips."""
from kit import *
import kit
from m_z_se import muzzle,plate,slots,dots,skull,label,loop,latch,pepper,AXS
from m_d_mechs import gatling
def moved(n,M):
    for o in PARTS[n:]:
        for k in o.modifiers:
            if k.type=='BOOLEAN': k.object.matrix_world=M@k.object.matrix_world
        o.matrix_world=M@o.matrix_world
def grip(y,z,h=11,lean=18,w=3.0,d=4.4,m='gun'):
    n=len(PARTS); prism([(-d*.5,0),(d*.5,0),(d*.44,-h*.45),(d*.54,-h),(-d*.42,-h),(-d*.55,-h*.6)],w,m=m,bevel=w*.17,seg=3); [box((w+.24,d*.8,.42),(0,0,-h*.2-h*.1*i),'dark',(10,0,0),bevel=.08) for i in range(8)]; box((w*1.08,d*1.02,.6),(0,d*.06,-h),'dark',bevel=.15)
    moved(n,Matrix.Translation((0,y,z))@Matrix.Rotation(-R(lean),4,'X'))
def trigger(y,z,l=7,h=4): guard(y,z,l,h,1.3,.42); strut((0,y-.4,z),(0,y-1.0,z-h*.7),.35,'steel',10)
def optic(y,z,l=13,r=1.7,x=0):
    box((2.4,l*.55,1.4),(x,y,z+.6),'dark',bevel=.2); lathe([(0,r*1.2),(l*.2,r*1.2),(l*.26,r),(l*.7,r),(l*.76,r*1.3),(l,r*1.3)],(x,y-l/2,z+1.2+r),m='dark',seg=36,bevel=0); lathe([(0,r*1.12),(.15,0)],(x,y+l/2,z+1.2+r),m='glass',seg=28,bevel=0); lathe([(0,r*1.0),(.12,0)],(x,y-l/2-.1,z+1.2+r),m='orange',seg=28,bevel=0)
    cyl(r*.5,1.2,(x+r*.8,y,z+1.2+r),'x','gun',20); tube(r*1.03,r*.9,.4,(x,y-l*.12,z+1.2+r),m='steel',seg=36,bevel=0)
def reddot(y,z):
    box((2.6,4.6,1.0),(0,y,z+.5),'dark',bevel=.15); o=box((3.0,1.5,3.2),(0,y+.8,z+2.4),'dark',bevel=.3); cut(o,box((2.1,4,2.1),(0,y+.8,z+2.5),'dark',bevel=0)); box((2.1,.15,2.1),(0,y+1,z+2.5),'glass',bevel=0)
def screws(ps,x,r=.38):
    for s in(-1,1): bolts([(s*x,y,z) for y,z in ps],r,AXS(s))
def name(t,y,z,x,size=1.2,bar=6):
    """white name with a bar and skull after it, as the game prints on its launchers"""
    for s in(-1,1): text(t,size,(s*x,y,z),AXS(s),depth=.02); box((.04,bar,size*.22),(s*x,y+s*0+size*len(t)*.42+bar*.5+size*1.2,z),'stencil',bevel=0)
def belt_rifle():
    # one-piece stock and receiver
    o=prism([(-46,-6.6),(-46,3.6),(-44.4,4.6),(-26,4.6),(-23,5.6),(14,5.6),(18,3.8),(18,-3.4),(-20,-3.4),(-31,-2.4),(-39,-7.4)],5.0,m='armor',bevel=.22)
    cut(o,[prism([(-42,-3.8),(-39.4,-4.2),(-33,-1.4),(-33,.2),(-42,.2)],9,bevel=0),prism([(-31,1.4),(-29.6,2.8),(-41,2.8),(-42,1.4)],9,bevel=0)])
    prism([(-48.2,-7.2),(-45.9,-7.2),(-45.9,4.8),(-47.4,4.8),(-48.2,3.8)],5.4,m='rubber',bevel=.4,seg=3); [box((5.5,.5,.45),(0,-48.05,-5.6+1.35*i),'dark',bevel=.05) for i in range(7)]
    prism([(-16,5.4),(8,5.4),(10,6.2),(8,7.6),(-14,7.6),(-16,6.6)],5.2,m='gun',bevel=.2); rail(-13,7,7.5,2.2); optic(-3,8.4,13,1.6)
    for s in(-1,1):
        plate([(-22,.8),(-22,4.4),(-6,4.4),(-4,2.8),(-4,.8)],2.5,s,.28,'gun',.18); slots(-20.6,1.6,4,1.7,.75,1.9,2.78,s,.12,'light'); skull(-10,2.6,1.9,2.82,s,1.6)
        plate([(-22,-2.6),(-22,-.2),(-11,-.2),(-10,-1.2),(-10,-2.6)],2.5,s,.24,'light',.18); label(-19,-1.4,2.2,2.74,s,.05); dots(-8.4,-2.3,3,2,1.1,.55,2.45,s,.15); latch(12.6,-1.8,1.7,2.5,s); seam([(s*2.53,10.8,-3.3),(s*2.53,10.8,5.4)],.05)
        # belt feeding in, laid along the side like the game's machine guns
        box((.3,9.6,5.4),(s*2.45,3.6,1.4),'dark',bevel=.05)
        for i in range(5): round_(8.4,.48,(s*2.75,-.6,-.7+1.02*i),tip='copper')
    screws([(-24.4,3.2),(-24.4,-1.6),(15,2.6),(15,-1.8)],2.5); name('BR-88',-38,3.7,2.53,.9,3)
    # tall box magazine
    prism([(-3.6,-20.6),(8.2,-20.6),(8.8,-20),(8.8,-3),(-4.2,-3),(-4.2,-20)],6.8,m='gun',bevel=.25); [box((7.2,12.2,.6),(0,2.3,z),'dark',bevel=.12) for z in(-6,-18.6)]
    for s in(-1,1): plate([(-2.6,-17.2),(-2.6,-7.4),(7.2,-7.4),(7.2,-17.2)],3.4,s,.2,'armor',.15); text('150',2.6,(s*3.66,2.3,-10.6),AXS(s),depth=.03); [box((.1,1.7,.5),(s*3.66,y,-16.2),'yellow',bevel=0) for y in(-1,5.6)]; label(2.3,-13.8,2.6,3.62,s,.05)
    # bright lattice rail, slim steel barrel
    o=prism([(18,.8),(44,1.4),(44,4.4),(42.6,5.2),(18,5.2)],3.2,m='steel',bevel=.18)
    cut(o,[prism([(y,1.9),(y+3.6,1.9),(y+1.8,4.3)] if i%2 else [(y,4.3),(y+3.6,4.3),(y+1.8,1.9)],8,bevel=0) for i,y in enumerate((19.6,22.3,25.0,27.7,30.4,33.1,35.8,38.5))]); box((1.2,24,2.0),(0,31,3.1),'dark',bevel=0)
    prism([(18,-3.2),(39,-2.8),(41,-1.8),(41,.6),(18,.6)],3.8,m='gun',bevel=.2); [box((3.96,1.0,1.4),(0,y,-2.6),'dark',bevel=.1) for y in range(21,39,2)]
    lathe([(0,1.0),(16,.92)],(0,40,-.4),m='steel',seg=28); lathe([(0,.62),(11,.62)],(0,42,3.4),m='steel',seg=20); box((2.4,2.2,5.6),(0,50,1.6),'dark',bevel=.2); prism([(49.2,4.3),(50.8,4.3),(50.3,7.0),(49.7,7.0)],.7,m='dark',bevel=.1); muzzle('cage',55,-.4,1.35,7.4); tube(1.62,1.3,.6,(0,54.4,-.4),m='yellow',seg=30,bevel=0)
    grip(-13.5,-3.2,11.5,20); trigger(-8.6,-3.3,8,4); 
    for s in(-1,1): strut((s*1.9,40,-2.6),(s*2.2,24,-3.9),.42,'steel',12); box((.9,3,1),(s*2.2,22.6,-3.9),'dark',bevel=.15)
def gatling_ac():
    o=prism([(-52,-7),(-52,4.5),(-49,7.4),(6,7.4),(12,4.4),(12,-6.8),(6,-8.6),(-24,-8.6),(-31,-3.6),(-41,-3.6),(-46,-8)],14,m='armor',bevel=.4)
    prism([(-55,-7.6),(-51.8,-7.6),(-51.8,5),(-54,5)],13,m='rubber',bevel=.6,seg=3)
    for s in(-1,1):
        plate([(-48,.6),(-48,3.8),(-45.6,5.8),(-26,5.8),(-24,4),(-24,.6)],7,s,.4,'gun',.3); slots(-46,1.6,5,2.6,1.1,3,7.4,s,.15,'light'); skull(-29.4,3.1,2.6,7.45,s,0)
        plate([(-20,-6.8),(-20,5.4),(-4,5.4),(1,1.6),(1,-6.8)],7,s,.4,'light',.3); text('30',4.2,(s*7.46,-13.6,1.6),AXS(s),'dark',depth=.03); label(-13.4,-4.2,4.6,7.4,s,.08); dots(4,-5.6,3,3,2.2,1.1,6.9,s,.25); latch(4.6,2.4,2.6,7,s); box((.1,5.2,.6),(s*7.44,-5,-5.6),'yellow',bevel=0)
    screws([(-49.6,-5),(9,3.6),(9,-5.2),(-22,-7)],7,.5); vents(8,(0,-43,7.5),(0,2.2,0),(8,.9,.5),'dark'); rail(-23,3,7.4,3.4); loop((0,-22,8.4),(0,2,8.4),(0,0,8.6),.95,'dark'); [box((3,3.4,2.4),(0,y,8.4),'gun',bevel=.3) for y in(-22,2)]
    # rotary barrels: slim, bright, two clamps
    lathe([(0,8.4),(1.6,8.4),(1.6,7.4),(8,7.4),(9.4,6.2)],(0,12,-1),m='gun',seg=52,bevel=.15); tube(8.5,8,1.0,(0,13,-1),m='yellow',seg=52,bevel=0); [bolt((7.8*cos(k*pi/5),13.7,-1+7.8*sin(k*pi/5)),.42,'y') for k in range(10)]
    for k in range(6):
        a=k*pi/3; p=(3.9*cos(a),0,-1+3.9*sin(a)); tube(1.18,.78,44,(p[0],20,p[2]),m='steel',seg=20,bevel=0); tube(1.55,.78,6,(p[0],61,p[2]),m='dark',seg=22,bevel=.1); tube(1.5,1.1,6,(p[0],21,p[2]),m='gun',seg=20,bevel=.1)
    for y in(36,55): o=lathe([(0,5.6),(.3,6.0),(2.0,6.0),(2.3,5.6),(2.3,0),(0,0)],(0,y,-1),m='gun',seg=48,bevel=0)
    tube(6.08,5.8,.7,(0,55.8,-1),m='yellow',seg=48,bevel=0); cyl(1.2,42,(0,20,-1),m='dark',seg=20,bevel=0)
    # drum: thick can with end plate, window and bands
    c=(-7.6,-12,-20.5); lathe([(0,10.6),(.8,11.6),(14.4,11.6),(15.2,10.6),(15.2,0),(0,0)],c,'x','gun',60,bevel=0)
    for x in(1.0,12.8): tube(11.85,11.3,1.4,(c[0]+x,c[1],c[2]),'x','steel',60,bevel=0)
    for s in(-1,1): 
        x=0 if s>0 else 0; X=7.6; lathe([(0,8.4),(.5,8.4),(.7,8.0),(.7,0)],(s*X,-12,-20.5),AXS(s),'armor',52,bevel=0); lathe([(0,2.6),(.9,2.6),(1.1,2.2),(1.1,0)],(s*X,-12,-20.5),AXS(s),'steel',30,bevel=0); text('180',2.6,(s*8.36,-12,-15.6),AXS(s),depth=.03); [prism([(-12+6.6*cos(a),-20.5+6.6*sin(a)),(-12+4.0*cos(a),-20.5+4.0*sin(a)),(-12+4.0*cos(a+.5),-20.5+4.0*sin(a+.5)),(-12+6.6*cos(a+.36),-20.5+6.6*sin(a+.36))],.1,s*8.34,'dark',bevel=0) for a in(pi*1.12,pi*1.32,pi*1.52,pi*1.72,pi*1.92,pi*.12)]
    box((9,12,5),(0,-12,-8.6),'dark',bevel=.4)
    o=box((8.4,.4,3.4),(0,0,0),'dark',bevel=0); o.matrix_world=Matrix.Translation((0,-.55,-17.8)); [cyl(.9,7.4,(-3.7,-.45,-19+1.9*i+.6),'x','brass',18,bevel=0) for i in range(3)]
    grip(-36,-3.6,12,14,3.8,5.2); trigger(-30.6,-3.8,8,4.6); box((5,8,2),(0,4,-9),'dark',bevel=.3); grip(4,-9.6,12,0,3.6,5)
def heavy_laser():
    o=prism([(-60,-8),(-60,4),(-57.6,5.8),(-20,5.8),(-14,8),(18,8),(24,5),(24,-5),(-24,-5),(-30,-4),(-37,-8.6)],7.0,m='armor',bevel=.3); cut(o,prism([(-54,-4.6),(-40,-5),(-35,-2.8),(-35,.6),(-54,.6)],12,bevel=0))
    prism([(-62.4,-8.8),(-59.8,-8.8),(-59.8,5),(-61.4,5),(-62.4,4)],7.2,m='rubber',bevel=.5,seg=3)
    # battery held in the stock window, blue charge strip
    cyl(2.3,16,(0,-53,-2.1),m='gun',seg=36); [tube(2.45,2,1.1,(0,y,-2.1),m='steel',seg=36,bevel=0) for y in(-51,-40.5)]; tube(2.36,2,5,(0,-48,-2.1),m='blue',seg=36,bevel=0)
    for s in(-1,1):
        plate([(-30,1.2),(-30,4.6),(-19,4.6),(-13,6.8),(-2,6.8),(-2,1.2)],3.5,s,.35,'gun',.25); name_=None; slots(-27.6,1.9,4,2.0,.85,2.1,3.85,s,.12,'light'); skull(-8,4,2.4,3.88,s,2.2)
        plate([(-22,-4.2),(-22,.1),(-6,.1),(-4,-1.8),(-4,-4.2)],3.5,s,.3,'light',.2); label(-17.6,-2,3.4,3.8,s,.06); text('LAS-X',1.5,(s*3.83,-10,-2),AXS(s),'dark',depth=.02)
        # louvred heat sink with glow behind it
        box((.2,17,8.4),(s*3.42,9,1.6),'blue',bevel=0)
        for i in range(9): prism([(1.4+1.9*i,-2.4),(2.7+1.9*i,-2.4),(3.8+1.9*i,5.8),(2.5+1.9*i,5.8)],.7,s*3.75,'steel',bevel=.08)
        latch(21,-2.6,1.9,3.5,s)
    screws([(-57.6,3.4),(-32.6,3),(21.6,4.4),(-1,-3.4)],3.5,.42); vents(8,(0,-52,5.9),(0,2.2,0),(4,.9,.5),'dark'); rail(-13,8,8,2.6); optic(-3,9,14,1.8)
    # emitter: perforated square shroud, slim glowing tube, bright rods and collar
    o=box((6.2,25,8.2),(0,36.4,1),'gun',bevel=.35); cut(o,[box((4.6,40,6.4),(0,36.4,1),bevel=0)]+[box((9,1.7,1.7),(0,27.4+3*i,z),bevel=0) for i in range(7) for z in(-.9,2.9)]+[box((2.2,3,20),(0,28.6+5*i,1),bevel=0) for i in range(4)])
    cyl(1.7,40,(0,24,1),m='blue',seg=28,bevel=0)
    for z in(-1,1):
        for s in(-1,1): cyl(.45,20,(s*2.2,48,1+z*3),m='steel',seg=14)
    box((6.0,2,8),(0,64,1),'gun',bevel=.3); lathe([(0,2.5),(3,2.5),(3.6,2.1),(20,2.1),(20.4,2.9),(26,2.9),(26,2.1),(21,1.9),(0,1.9)],(0,48,1),m='steel',seg=40,bevel=0); tube(2.98,2.7,.8,(0,69.6,1),m='yellow',seg=40,bevel=0); lathe([(0,2.0),(.6,1.6),(.9,0)],(0,72.6,1),m='blue',seg=30,bevel=0)
    grip(-19,-4.8,11.5,18,3.4,4.8); trigger(-13.6,-5,8,4.2); grip(33,-3.2,10.5,0,3.2,4.6); hose([(2.6,-36,-3.4),(3.6,-31,-6),(3.4,-26,-6),(2.4,-22,-4.6)],.42,'copper')
def pump(y0,y1,z,w,h):
    prism([(y0,z-h*.5),(y1-1,z-h*.5),(y1,z-h*.3),(y1,z+h*.5),(y0,z+h*.5)],w,m='gun',bevel=.3); [box((w+.3,.9,h*.55),(0,y0+1.6+1.8*i,z-h*.12),'dark',(-24,0,0),bevel=.1) for i in range(int((y1-y0-2)/1.8))]
def slug_cannon():
    o=prism([(-46,-7.4),(-46,2.6),(-44,4),(-26,4),(-20,6.2),(10,6.2),(14,4.4),(14,-3),(-18,-3),(-28,-2),(-35,-8)],5.4,m='armor',bevel=.25); cut(o,prism([(-41,-4.4),(-36.6,-4.8),(-31,-1.6),(-31,-.6),(-41,-.6)],10,bevel=0))
    prism([(-48.4,-8),(-45.9,-8),(-45.9,3),(-47.6,3),(-48.4,2)],5.6,m='rubber',bevel=.45,seg=3)
    for s in(-1,1):
        plate([(-25,.2),(-25,2.6),(-19.6,4.8),(-8,4.8),(-8,.2)],2.7,s,.3,'gun',.2); slots(-22.6,.9,4,1.9,.8,2.0,3.0,s,.12,'light'); skull(-11,2.6,1.9,3.04,s)
        box((.24,9.4,3.0),(s*2.66,-1,2.2),'dark',bevel=.05); box((.3,6.4,1.9),(s*2.70,-1.6,2.2),'steel',bevel=.2)
        plate([(-17,-2.4),(-17,-.6),(4,-.6),(5,-1.4),(5,-2.4)],2.7,s,.2,'light',.15); label(-14.6,-1.5,2,2.9,s,.05); latch(9.6,-1.6,1.6,2.7,s)
        # spare shells carried on the stock, brass out
        for i in range(4): cyl(.98,4.6,(s*3.2,-43.4+2.4*i,-3.2),'z','red',20,bevel=.08); cyl(1.06,1.2,(s*3.2,-43.4+2.4*i,-3.8),'z','brass',20,bevel=.05)
        box((1.6,10.2,1.0),(s*3.1,-39.8,-.9),'dark',bevel=.15)
    screws([(-26.6,-.8),(11.4,3.4),(8,4.8)],2.7); name('.60 BORE',4.6,4.8,2.73,.8,0); rail(-18,8,6.2,2.4); reddot(-8,7.2)
    # square barrel jacket over a bright heavy tube, ribbed sides
    o=prism([(14,-.6),(46,-.2),(46,5),(44.6,6),(14,6)],4.8,m='armor',bevel=.25); cut(o,[box((9,1.9,1.1),(0,17.6+3.1*i,4.2),bevel=0) for i in range(9)]); box((3.6,31,1.8),(0,30.5,4.2),'steel',bevel=0)
    for s in(-1,1): slots(17,.5,12,2.1,.9,1.7,2.4,s,.25,'gun',.4)
    lathe([(0,1.9),(12,1.9)],(0,45,2.6),m='steel',seg=36); muzzle('teeth',55,2.6,2.0,7.4); tube(2.6,2.2,.8,(0,54.2,2.6),m='yellow',seg=36,bevel=0); lathe([(0,1.35),(26,1.35),(26.6,1.0)],(0,14,-2.4),m='steel',seg=28); pump(19,35,-2.4,4.4,4.2); box((3.4,1.6,5.2),(0,42,-.6),'dark',bevel=.2)
    grip(-14.6,-2.8,11.5,20,3.1); trigger(-9.6,-2.9,8,4)
def drum_shotgun():
    o=prism([(-46,-6),(-46,3.4),(-44.4,4.6),(-24,4.6),(-18,6.8),(16,6.8),(19,5),(19,-3),(-20,-3),(-30,-1.6),(-41,-6.6)],5.4,m='armor',bevel=.25); cut(o,[prism([(-42.6,-3.4),(-38,-3.6),(-32,-.8),(-32,.6),(-42.6,.6)],10,bevel=0)])
    prism([(-48.2,-6.6),(-45.9,-6.6),(-45.9,4.4),(-47.4,4.4),(-48.2,3.4)],5.6,m='rubber',bevel=.45,seg=3)
    for s in(-1,1):
        plate([(-23,1),(-23,3.6),(-17.6,5.6),(-7,5.6),(-5,3.8),(-5,1)],2.7,s,.3,'gun',.2); slots(-21,1.7,4,1.8,.75,2.0,3.0,s,.12,'light'); skull(-9.4,3.4,2.0,3.04,s)
        box((.24,8.6,3),(s*2.66,2.4,3),'dark',bevel=.05); box((.3,5.8,1.9),(s*2.7,1.8,3),'steel',bevel=.2); plate([(-17,-2.4),(-17,-.2),(-8,-.2),(-7,-1.2),(-7,-2.4)],2.7,s,.2,'light',.15); label(-14.4,-1.3,2.2,2.9,s,.05); dots(9.6,-2,3,3,1.6,.8,2.65,s,.2); latch(16.4,1,1.7,2.7,s); box((.05,9,.4),(s*2.72,12.6,5.6),'stencil',bevel=0)
    screws([(-25.6,-.6),(16.6,4.6),(-19.4,-2)],2.7); rail(-16,14,6.8,2.4); reddot(-4,7.8)
    # drum: flat-faced, stamped, with window
    y,z=3.4,-13.4; lathe([(0,8.4),(.6,9.2),(7.6,9.2),(8.2,8.4),(8.2,0),(0,0)],(-4.1,y,z),'x','gun',56,bevel=0); [tube(9.4,9,.8,(x,y,z),'x','steel',56,bevel=0) for x in(-3.6,2.8)]; box((4.6,8.4,4),(0,y,-4.4),'dark',bevel=.25)
    for s in(-1,1):
        lathe([(0,7.0),(.35,7.0),(.5,6.6),(.5,0)],(s*4.1,y,z),AXS(s),'armor',48,bevel=0); lathe([(0,1.8),(.6,1.8),(.8,1.4),(.8,0)],(s*4.5,y,z),AXS(s),'steel',28,bevel=0)
        for k in range(8): a=k*pi/4+.39; lathe([(0,1.05),(.12,1.05),(.2,.4),(.2,0)],(s*4.6,y+4.5*cos(a),z+4.5*sin(a)),AXS(s),'brass' if k%2 else 'red',18,bevel=0)
    # perforated bright handguard over a slim barrel
    o=prism([(19,-1.6),(44,-1),(44,4.6),(42,6.2),(19,6.2)],4.8,m='gun',bevel=.25); cut(o,[box((9,1.5,1.5),(0,22+2.7*i,z),bevel=0) for i in range(8) for z in(1.2,3.9)]); box((3.4,24,5.4),(0,31.5,2.4),'steel',bevel=0)
    for s in(-1,1): box((.2,22,.5),(s*2.42,31.6,-.4),'light',bevel=0); cyl(.45,8,(s*1.5,44,4.6),m='steel',seg=14)
    lathe([(0,1.55),(14,1.5)],(0,43.6,2.4),m='steel',seg=32); box((4.0,1.6,4.2),(0,50.6,3.0),'dark',bevel=.2); muzzle('duck',54,2.4,1.75,8); tube(2.2,1.8,.7,(0,53.3,2.4),m='yellow',seg=32,bevel=0)
    grip(-14.6,-2.8,11.5,20,3.1); trigger(-9.6,-2.9,7.4,4); grip(30,-1.4,10,0,3.0,4.2)
def hand_cannon():
    prism([(-9,-1.6),(-9,3.2),(-7.4,4.8),(17,4.8),(17,3.4),(-2.6,3.4),(-2.6,-3.4),(17,-3.4),(17,-5),(-3.6,-5)],3.4,m='armor',bevel=.18)
    prism([(6.2,-3.6),(24.5,-3.6),(27,-1.6),(27,4.8),(6.2,4.8)],3.2,m='armor',bevel=.18)
    # cylinder: bright, fluted
    o=lathe([(0,3.0),(.3,3.3),(7.6,3.3),(8,3.0),(8,0),(0,0)],(0,-2.1,.1),m='steel',seg=48,bevel=0); cut(o,[cyl(.95,8,(3.7*cos(k*pi/3+.52),1.6,.1+3.7*sin(k*pi/3+.52)),'y','steel',18,bevel=0) for k in range(6)])
    [cyl(.95,.2,(1.95*cos(k*pi/3),-2.25,.1+1.95*sin(k*pi/3)),m='brass',seg=18,bevel=0) for k in range(6)]
    for s in(-1,1):
        plate([(8,1.6),(8,4),(22,4),(24,2.4),(24,1.6)],1.6,s,.2,'gun',.12); slots(10,2.1,6,1.25,.55,1.2,1.8,s,.1,'light'); skull(20,2.9,1.2,1.83,s)
        plate([(8,-3),(8,.6),(18,.6),(20,-1.2),(20,-3)],1.6,s,.18,'light',.12); text('.90',1.6,(s*1.81,11,-1.2),AXS(s),'dark',depth=.02); label(16,-1.3,1.7,1.78,s,.04)
        prism([(24.4,-1.4),(25.4,-1.4),(25.4,4.4),(24.4,4.4)],.05,s*1.62,'yellow',bevel=0); plate([(-8,-.8),(-8,2.8),(-3.6,2.8),(-3.6,-.8)],1.7,s,.18,'gun',.12)
    bolts([(s*1.9,y,z) for s in(1,) for y,z in((-7,2.2),(-4.6,-.2))],.25); rail(-6,23,4.8,1.5); prism([(23.4,5),(25.6,5),(25.4,6.8),(24.8,6.8)],.5,m='orange',bevel=.05)
    lathe([(0,1.35),(6,1.35),(6,1.0),(0,1.0)],(0,25.4,1.6),m='steel',seg=36,bevel=.05); cyl(.75,12,(0,17,-2.2),m='steel',seg=20); tube(1.5,1.2,1.0,(0,29.8,1.6),m='dark',seg=36,bevel=.08)
    prism([(-9.6,2.6),(-7.4,2.6),(-7.6,5.2),(-9.8,7.0),(-11.2,6.8),(-9.8,4.8)],1.1,m='steel',bevel=.15)
    grip(-7.4,-1.2,13.5,16,3.3,5.4); trigger(1.6,-4.9,6.4,3.8); loop((0,-10.8,-13.2),(0,-8.8,-14.0),(0,-.8,-1.2),.16,'steel')
def sawnoff_gl():
    for s in(-1,1):
        x=s*3.7; lathe([(0,3.55),(13.6,3.55)],(x,4,1),m='gun',seg=48,bevel=0); tube(3.95,3.0,3.2,(x,17.2,1),m='steel',seg=48,bevel=.12); tube(3.7,3.3,.8,(x,16.0,1),m='yellow',seg=48,bevel=0); tube(3.5,3.0,15,(x,5,1),m='dark',seg=40,bevel=0); lathe([(0,2.9),(1.2,2.3),(1.8,0)],(x,12,1),m='light',seg=30,bevel=0); tube(3.8,3.4,.8,(x,5.2,1),m='steel',seg=48,bevel=0)
    prism([(-12,-3.4),(-12,2.8),(-9.6,5.4),(4.6,5.4),(5.4,4.6),(5.4,-3.2),(2,-4.6),(-10,-4.6)],13.4,m='armor',bevel=.3); prism([(5.4,-3.6),(15.6,-3.0),(15.6,-1.4),(5.4,-1.2)],10,m='armor',bevel=.3); [box((10.3,.8,1.8),(0,6.8+1.6*i,-2.7),'dark',(-22,0,0),bevel=.1) for i in range(5)]
    for s in(-1,1):
        plate([(-10.8,-.4),(-10.8,2.4),(-9,4.2),(3.6,4.2),(3.6,-.4)],6.7,s,.32,'gun',.2); slots(-9.2,.4,4,1.45,.6,2.2,7.02,s,.12,'light'); skull(1.2,1.9,2.2,7.06,s); plate([(-10.8,-3.6),(-10.8,-1.2),(-3,-1.2),(-2,-2.2),(-2,-3.6)],6.7,s,.24,'light',.15); label(-8.6,-2.4,2.6,6.94,s,.05); box((.08,5.6,.4),(s*6.74,2,-2.4),'yellow',bevel=0); bolt((s*6.8,4.4,4.6),.3,AXS(s))
    box((2.4,14,1.2),(0,9.6,4.2),'gun',bevel=.2); prism([(8,4.6),(9.6,4.6),(9.4,9.2),(8.6,9.2)],2.6,m='dark',bevel=.12); box((1.6,.12,1.6),(0,8.5,7.9),'orange',bevel=0); box((5,3.4,.9),(0,-5.6,5.7),'steel',bevel=.18); [box((5.1,.3,.3),(0,-6.6+.7*i,6.15),'dark',bevel=0) for i in range(4)]
    for s in(-1,1): prism([(-12.4,3.0),(-10.6,3.8),(-11.4,6.4),(-13.2,7.8),(-14.2,7.4),(-13.0,5.4)],1.1,s*2.6,'steel',bevel=.15)
    cyl(.9,14.4,(-7.2,4.2,-3.4),'x','steel',24); grip(-9.4,-4.2,12.5,16,3.6,5.4); trigger(-2.6,-4.6,7,4.2)
G=lambda f,az=24,el=12,b=.18: dict(fn=f,unit=.01,bevel=b,view=dict(az=az,el=el,lens=80))
MODELS={'belt_rifle':G(belt_rifle),'gatling_ac':G(gatling_ac,26,13,.25),'heavy_laser':G(heavy_laser),'slug_cannon':G(slug_cannon),'drum_shotgun':G(drum_shotgun),'hand_cannon':G(hand_cannon,b=.12),'sawnoff_gl':G(sawnoff_gl,36,14,.15)}
