from kit import *
import kit
def gatling(x,y,z,n,R0,l,r,m='gun',body='dark',ang=0):
    """rotary barrels, muzzle toward +Y, from y"""
    for k in range(n):
        a=2*pi*k/n+ang; tube(r,r*.62,l,(x+R0*cos(a),y,z+R0*sin(a)),m=m,seg=18,bevel=0)
        tube(r*1.25,r*.62,l*.05,(x+R0*cos(a),y+l*.955,z+R0*sin(a)),m='dark',seg=18,bevel=0)
    for f,w in((.0,.10),(.42,.045),(.88,.05)): lathe([(0,R0+r*1.0),(l*w*.15,R0+r*1.55),(l*w*.85,R0+r*1.55),(l*w,R0+r*1.0)],(x,y+l*f,z),m=body if f!=.42 else 'yellow',seg=40)
    cyl(R0*.45,l*.93,(x,y,z),m='steel',seg=20,bevel=0)
def chute(pts,w,h,n,m='gun'):
    """flexible ammo chute through points"""
    P=[Vector(p) for p in pts]; c=[]
    for i in range(len(P)-1):
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,len(P)-1)]
        for j in range(12):
            t=j/12; c.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    c.append(P[-1]); L=[0]
    for a,b in zip(c,c[1:]): L.append(L[-1]+(b-a).length)
    for i in range(n):
        s=(i+.5)/n*L[-1]; j=next(k for k in range(1,len(L)) if L[k]>=s); d=(c[j]-c[j-1]).normalized(); q=c[j-1]+d*(s-L[j-1]); g=L[-1]/n*.40
        beam(q-d*g,q+d*g,w,h,m if i%2 else 'dark',bevel=min(w,h)*.10)
def leg(s,x=.72,planted=False):
    H=Vector((s*x,0,2.12)); K=Vector((s*(x+.10),.62,1.52)); A=Vector((s*(x+.08),-.36,.92)); F=Vector((s*(x+.08),.06,.20))
    cyl(.30,.34,(s*x-.17,0,2.12),'x','dark',36); cyl(.20,.42,(s*x-.21,0,2.12),'x','steel',30)
    # thigh, shin, metatarsal
    beam(H,K,.34,.30,'gun',.04); prism([(-.18,2.34),(.22,2.30),(.86,1.72),(.80,1.46),(.60,1.50),(.02,1.96)],.44,s*(x+.05),'armor',bevel=.045)
    beam(K,A,.24,.22,'dark',.03); prism([(.84,1.62),(.92,1.34),(.42,1.02),(-.22,.70),(-.38,.80),(-.10,1.06),(.40,1.42)],.36,s*(x+.10),'gun',bevel=.04)
    beam(A,F,.26,.24,'gun',.035); prism([(-.52,.98),(-.36,1.08),(-.18,.94),(.14,.44),(.02,.36),(-.12,.42)],.34,s*(x+.08),'armor',bevel=.035)
    for p,r in((K,.19),(A,.165),(F,.13)): 
        cyl(r,.46,(p.x-.23,p.y,p.z),'x','dark',32); cyl(r*.62,.52,(p.x-.26,p.y,p.z),'x','steel',24)
    # hydraulics
    strut((H.x-s*.10,-.24,1.96),(K.x-s*.10,.30,1.36),.055,'dark'); strut((H.x-s*.10,-.05,1.72),(K.x-s*.10,.42,1.30),.035,'steel')
    strut((A.x+s*.02,-.50,.90),(F.x+s*.02,-.24,.36),.05,'dark'); strut((A.x+s*.02,-.40,.66),(F.x+s*.02,-.16,.20),.03,'steel')
    # foot: split toes and heel
    box((.50,.54,.20),(F.x,.10,.19),'gun',bevel=.05,taper=(.7,.6))
    for t in(-1,1): prism([(.20,.0),(.78,.0),(.80,.07),(.52,.18),(.20,.24)],.23,F.x+t*.16,'dark',bevel=.03); prism([(.52,.02),(.90,.0),(.80,.12),(.58,.20)],.13,F.x+t*.16,'steel',bevel=.02)
    prism([(-.48,.0),(-.14,.0),(-.10,.22),(-.32,.18),(-.50,.07)],.28,F.x,'dark',bevel=.03)
    # shin guard loop, stripe, bolts
    pipe([(F.x-.17,.88,1.42),(F.x-.17,1.04,1.12),(F.x-.17,.72,.84),(F.x-.17,.30,.92)],.028,'dark',10); pipe([(F.x+.17,.88,1.42),(F.x+.17,1.04,1.12),(F.x+.17,.72,.84),(F.x+.17,.30,.92)],.028,'dark',10); pipe([(F.x-.17,1.04,1.12),(F.x+.17,1.04,1.12)],.028,'dark',10)
    o=box((.02,.10,.26),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((s*(x+.275),.48,1.92))@Matrix.Rotation(R(46),4,'X')
    bolts([(s*(x+.27),y,z) for y,z in((0,2.18),(.70,1.62))],.032,'x' if s>0 else '-x')
    if planted:
        for t in(-1,1):
            q=F.x+t*.40; box((.26,.34,.26),(F.x+t*.30,.02,.24),'gun',bevel=.03); cyl(.075,.62,(q,.02,-.05),'z','steel',24); lathe([(0,.0),(.16,.09),(.20,.09)],(q,.02,-.20),'z','dark',20); cyl(.11,.20,(q,.02,.30),'z','yellow',24)
def torso(num='01',cage=True):
    cyl(.46,.24,(0,0,2.12),'z','dark',48); box((1.10,.62,.30),(0,0,2.14),'gun',bevel=.06)
    # tub, armour shell and nose
    prism([(-1.00,2.34),(.70,2.28),(1.22,2.62),(1.12,3.02),(.52,3.36),(-.86,3.44),(-1.20,3.02)],1.36,m='dark',bevel=.05)
    for s in(-1,1):
        prism([(-1.06,2.44),(.60,2.36),(1.02,2.60),(.94,3.00),(.40,3.40),(-.90,3.50),(-1.24,3.06)],.16,s*.74,'armor',bevel=.05)
        prism([(-.66,2.60),(.30,2.54),(.42,2.72),(.20,3.10),(-.60,3.16)],.05,s*.845,'gun',bevel=.03); bolts([(s*.87,y,z) for y,z in((-.56,2.68),(.26,2.62),(.14,3.04),(-.52,3.08))],.028,'x' if s>0 else '-x')
        box((.20,.16,.14),(s*.56,1.10,2.62),'dark',bevel=.02); cyl(.055,.05,(s*.56,1.17,2.62),m='white',seg=20); cyl(.04,.05,(s*.56,1.13,2.76),m='orange',seg=16)
        for z in(3.40,): cyl(.06,.07,(s*.52,.60,3.42),m='white',seg=20); box((.18,.16,.17),(s*.52,.54,3.42),'dark',bevel=.02)
    prism([(-.90,3.38),(.46,3.36),(.62,3.26),(.62,3.36),(.44,3.54),(-.80,3.60)],1.20,m='armor',bevel=.04)
    prism([(.95,2.40),(1.26,2.60),(1.20,2.86),(.95,2.80)],.92,m='armor',bevel=.04); stripes(-.40,.40,2.0,2.1,0,1) if False else None
    # windscreen slit
    o=box((.96,.05,.30),(0,0,0),'glass',bevel=.02); o.matrix_world=Matrix.Translation((0,.92,3.10))@Matrix.Rotation(R(60),4,'X')
    if cage:
        for xx in(-.52,-.17,.17,.52): pipe([(xx,1.24,2.80),(xx,1.30,3.02),(xx,.96,3.34),(xx,.52,3.50)],.026,'dark',10)
        for q in((1.30,3.02),(.96,3.34)): pipe([(-.52,*q),(.52,*q)],.026,'dark',10)
    # back: power pack, exhausts, ladder rungs
    prism([(-1.62,2.56),(-1.10,2.40),(-1.10,3.44),(-1.44,3.40),(-1.62,3.16)],1.06,m='gun',bevel=.05); vents(6,(0,-1.625,2.68),(0,0,.075),(.70,.05,.035),'dark')
    for s in(-1,1): lathe([(0,.10),(.42,.10),(.42,.08),(.10,.08)],(s*.36,-1.36,3.34),'z','burnt',28,rot=(14,0,0)); box((.10,.06,.09),(s*.44,-1.63,3.08),'redglow',bevel=.01)
    text(num,.34,(.878,-.18,2.84),depth=.006); text(num,.34,(-.878,-.18,2.84),'-x',depth=.006); strut((-.50,-.80,3.55),(-.54,-.95,4.25),.010,'steel',8); cyl(.04,.08,(-.50,-.80,3.55),'z','dark',14)
def shoulder(s,m='armor'):
    """arm root at x=+-1.42"""
    cyl(.24,.44,(s*.84 if s>0 else -1.28,-.06,2.92),'x','dark',36); 
    prism([(-.62,3.06),(-.50,3.42),(.34,3.46),(.60,3.20),(.58,2.96),(.36,3.02),(-.40,3.04)],.62,s*1.34,m,bevel=.05); prism([(-.44,3.44),(.28,3.48),(.40,3.38),(.40,3.44),(.26,3.54),(-.42,3.51)],.40,s*1.34,'yellow',bevel=.02)
    box((.44,.70,.40),(s*1.34,-.02,2.86),'gun',bevel=.05)
def mech_minigun():
    for s in(-1,1): leg(s)
    torso('02')
    for s in(-1,1):
        shoulder(s); x=s*1.36
        prism([(-.62,2.40),(.62,2.40),(.74,2.52),(.74,2.86),(-.50,2.86),(-.62,2.74)],.52,x,'armor',bevel=.045); cyl(.27,.22,(x,.70,2.60),m='dark',seg=40)
        gatling(x,.88,2.60,6,.155,1.75,.055); lathe([(0,.24),(0,.30),(.34,.30),(.40,.25)],(x,.90,2.60),m='gun',seg=40)
        cyl(.13,.40,(x,-1.0,2.60),m='steel',seg=28); box((.08,.55,.22),(x+s*.28,.0,2.62),'gun',bevel=.02); bolts([(x+s*.32,y,2.62) for y in(-.18,.18)],.03,'x' if s>0 else '-x')
        for i in range(3): box((.03,.10,.22),(x+s*.265,.40+.12*i,2.62),'yellow' if i==1 else 'dark',bevel=.005)
        # drums on the back and feed chutes
        cyl(.44,.50,(s*.68-.25,-1.62,3.62),'x','armor',48); cyl(.36,.54,(s*.68-.27,-1.62,3.62),'x','gun',48); cyl(.10,.60,(s*.68-.30,-1.62,3.62),'x','yellow',24)
        chute([(s*.96,-1.30,3.70),(s*1.62,-.95,3.66),(s*1.78,-.40,3.10),(s*1.60,-.10,2.66)],.24,.11,20)
    box((.90,.50,.16),(0,-1.50,3.24),'dark')
def mech_howitzer():
    for s in(-1,1): leg(s,.78,planted=True)
    torso('155',cage=True)
    # howitzer on the right shoulder line, raised, on a trunnion yoke
    z=4.02; x=.0
    box((1.30,.90,.20),(0,-.30,3.66),'dark',bevel=.04)
    for s in(-1,1): prism([(-.62,3.66),(.12,3.66),(.0,4.14),(-.18,4.28),(-.40,4.28),(-.55,4.10)],.14,s*.46,'armor',bevel=.035); cyl(.16,.12,(s*.52-(0 if s>0 else .12),-.28,4.06),'x','steel',30)
    n=len(PARTS)
    prism([(-1.35,-.30),(.60,-.30),(.72,-.18),(.72,.22),(.55,.32),(-1.20,.32),(-1.35,.18)],.70,m='gun',bevel=.05); lathe([(0,.28),(1.0,.24),(2.05,.185),(2.6,.18)],(0,.60,0),m='gun',seg=48)
    for y in(1.35,1.70,2.05): lathe([(0,.19),(0,.26),(.26,.25),(.26,.18)],(0,y,0),m='armor',seg=48,closed=True)
    lathe([(0,.18),(0,.225),(.09,.225),(.09,.18)],(0,2.86,0),m='yellow',seg=48,closed=True); brake(3.0,0,.27,.72,'dark',3)
    for s in(-1,1): cyl(.085,1.5,(s*.21,.10,.38),m='dark',seg=24); cyl(.05,.55,(s*.21,1.6,.38),m='steel',seg=20); box((.12,.12,.22),(s*.21,2.12,.32),'gun',bevel=.02)
    lathe([(0,.27),(.16,.27),(.20,.22)],(0,-1.52,0),m='steel',seg=40); box((.50,.10,.56),(0,-1.55,0),'dark',bevel=.03)
    M=Matrix.Translation((0,-.28,4.06))@Matrix.Rotation(R(9),4,'X')
    for o in PARTS[n:]:
        for k in o.modifiers:
            if k.type=='BOOLEAN': k.object.matrix_world=M@k.object.matrix_world
        o.matrix_world=M@o.matrix_world
    # shell rack arm (left) and close-defence gun (right)
    for s in(-1,1): shoulder(s)
    box((.60,1.15,.66),(-1.38,-.05,2.46),'gun',bevel=.05)
    for i in(0,1):
        for j in(0,1): shell(.92,.115,(-1.52+.28*i,-.36,2.31+.29*j),'y','light','yellow',seg=28); tube(.135,.12,.10,(-1.52+.28*i,.16,2.31+.29*j),m='dark',seg=28)
    prism([(-.50,2.36),(.50,2.36),(.62,2.50),(.62,2.82),(-.50,2.82)],.44,1.36,'armor',bevel=.04); tube(.10,.06,1.0,(1.36,.60,2.60),m='dark',seg=28); tube(.06,.04,1.35,(1.36,.62,2.60),m='gun',seg=22); box((.30,.36,.42),(1.36,-.10,2.20),'gun',bevel=.03)
    # rear brace legs with spades
    for s in(-1,1):
        beam((s*.42,-1.40,2.66),(s*.95,-2.30,1.42),.22,.20,'gun',.03); beam((s*.95,-2.30,1.42),(s*1.10,-2.92,.24),.17,.15,'steel',.02); cyl(.15,.30,(s*.95-.15,-2.30,1.42),'x','dark',30)
        prism([(-3.16,-.18),(-2.94,-.18),(-2.72,.30),(-2.90,.42),(-3.10,.34)],.72,s*1.12,'dark',bevel=.03); prism([(-3.13,.20),(-3.09,.20),(-3.09,.28),(-3.13,.28)],.6,s*1.12,'yellow',bevel=0); strut((s*.46,-1.52,2.44),(s*1.02,-2.60,.86),.05,'steel')
def mech_flame():
    for s in(-1,1): leg(s)
    torso('451')
    for s in(-1,1):
        shoulder(s); x=s*1.36
        prism([(-.60,2.36),(.40,2.36),(.60,2.50),(.60,2.84),(-.50,2.84),(-.60,2.70)],.50,x,'gun',bevel=.045)
        # projector: ribbed heat jacket, flared nozzle, pilot flame
        o=tube(.21,.15,1.05,(x,.55,2.60),m='armor',seg=40); cut(o,[box((.6,.10,.10),(x,.72+.17*i,2.60+dz),'dark',bevel=0) for i in range(5) for dz in(0,)])
        cyl(.14,1.05,(x,.55,2.60),m='burnt',seg=36); lathe([(0,.14),(.10,.17),(.34,.25),(.34,.215),(.10,.12),(0,.10)],(x,1.58,2.60),m='burnt',seg=44,closed=True); ball(.10,(x,1.62,2.60),'orange')
        cyl(.045,.95,(x,.70,2.37),m='steel',seg=18); lathe([(0,.045),(.10,.07),(.10,.05)],(x,1.62,2.37),m='dark',seg=20); ball(.045,(x,1.73,2.38),'orange'); box((.10,.12,.30),(x,1.45,2.46),'dark',bevel=.02)
        hose([(x+s*.16,-.50,2.60),(x+s*.40,-.95,2.80),(s*1.10,-1.50,2.95),(s*.74,-1.72,3.05)],.055); hose([(x,-.55,2.50),(x+s*.12,-1.05,2.52),(s*1.05,-1.55,2.62),(s*.74,-1.74,2.76)],.045,'copper')
        # fuel tanks
        lathe([(0,.0),(.03,.18),(.12,.27),(.20,.30),(1.10,.30),(1.18,.27),(1.27,.18),(1.30,0)],(s*.40,-1.90,2.42),'z','armor' ,48,bevel=0)
        for z in(2.66,3.30): lathe([(0,.29),(0,.325),(.08,.325),(.08,.29)],(s*.40,-1.90,z),'z','dark',48,closed=True)
        lathe([(0,.295),(0,.306),(.22,.306),(.22,.295)],(s*.40,-1.90,2.90),'z','yellow',48,closed=True); cyl(.07,.14,(s*.40,-1.90,3.70),'z','steel',24); cyl(.11,.04,(s*.40,-1.90,3.82),'z','red',24)
        stripes(-.30,.30,2.46,2.62,x+s*.255,6,s,.012)
    for s in(-1,1): text('FUEL',.13,(s*.40,-2.205,3.01),'-y','dark',depth=.004)
    # thermite mortar box on the roof
    box((1.0,.72,.46),(0,-.36,3.82),'dark',(12,0,0),bevel=.05)
    for i in range(4):
        for j in range(2): tube(.095,.075,.10,(-.36+.24*i,-.01,3.80+.20*j),m='gun',seg=28,rot=(12,0,0)); cyl(.07,.05,(-.36+.24*i,.0,3.80+.20*j),m='red',seg=24,rot=(12,0,0))
V=dict(az=58,el=9,lens=65)
MODELS={'mech_minigun':dict(fn=mech_minigun,unit=1,bevel=.03,view=V,drafts=[(58,9),(-130,14)]),
 'mech_howitzer':dict(fn=mech_howitzer,unit=1,bevel=.03,view=dict(V,az=48),drafts=[(48,9),(-125,14)]),
 'mech_flame':dict(fn=mech_flame,unit=1,bevel=.03,view=V,drafts=[(58,9),(-130,14)])}
