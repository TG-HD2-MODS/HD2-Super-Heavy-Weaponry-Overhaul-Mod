"""Version B: rebuilt on Super Earth's own shapes (Patriot frame, Autocannon, Bastion, Anti-Tank Emplacement)."""
from kit import *
import kit
from kit import _mark
from m_d_mechs import gatling, chute
AXS=lambda s:'x' if s>0 else '-x'
# ---------- Super Earth detail set. x = distance of the panel from the centre line, s = side ----------
def grow(p,g):
    cy=sum(a for a,_ in p)/len(p); cz=sum(b for _,b in p)/len(p); L=max(max(a for a,_ in p)-min(a for a,_ in p),max(b for _,b in p)-min(b for _,b in p))/2
    return [(cy+(a-cy)*(1+g/abs(max(a for a,_ in p)-cy)),cz+(b-cz)*(1+g/abs(max(b for _,b in p)-cz))) for a,b in p]
def plate(p,x,s,t,m='light',gap=0,bevel=None):
    """bolted-on panel with a dark shadow gap round it"""
    if gap: prism(grow(p,gap),t*.5,s*(x+t*.25),'dark',bevel=0)
    return prism(p,t,s*(x+t/2),m,bevel=t*.35 if bevel is None else bevel)
def slots(y,z,n,step,w,h,x,s,t,m='light',lean=.6):
    for i in range(n):
        a=y+i*step; prism([(a,z),(a+w,z),(a+w+h*lean,z+h),(a+h*lean,z+h)],t,s*(x+t/2),m,bevel=0)
def dots(y,z,ny,nz,step,d,x,s,t,m='steel'):
    for i in range(ny):
        for j in range(nz): box((t,d,d),(s*(x+t/2),y+i*step,z+j*step),m,bevel=d*.12,seg=1)
def skull(y,z,size,x,s,bars=0,m='stencil'):
    _mark(None,size,(s*x,y,z),AXS(s),m,size*.02,(0,0,0))
    if bars:
        for k in(-1,1): prism([(y+k*size*.8,z-size*.09),(y+k*(size*.8+bars),z-size*.09),(y+k*(size*.8+bars*.93),z+size*.12),(y+k*size*.8,z+size*.12)],size*.04,s*x,m,bevel=0)
def label(y,z,w,x,s,t):
    """small caution plate"""
    h=w*.55; box((t,w,h),(s*(x+t/2),y,z),'light',bevel=0); box((t,w*.9,h*.28),(s*(x+t),y,z+h*.29),'yellow',bevel=0)
    for k in range(3): box((t,w*(.8-.15*k),h*.07),(s*(x+t),y,z+h*.02-h*.16*k),'dark',bevel=0)
def loop(a,b,out,r,m='dark'):
    a,b,o=Vector(a),Vector(b),Vector(out); pipe([a,a+o,b+o,b],r,m,10)
def latch(y,z,a,x,s,m='steel'):
    box((a*.5,a,a*.45),(s*(x+a*.25),y,z),m,bevel=a*.08); cyl(a*.13,a*.9,(s*(x+a*.55),y-a*.45,z),'y','dark',12,bevel=0)
def front(p,y0,y1,m='armor',bevel=None):
    """outline in (x,z) pushed from y0 to y1"""
    return prism([(-a,b) for a,b in p],y1-y0,0,m,((0),(y0+y1)/2,0),bevel=bevel) if False else _front(p,y0,y1,m,bevel)
def _front(p,y0,y1,m,bevel):
    o=prism([(a,b) for a,b in p],y1-y0,0,m,bevel=bevel); o.matrix_world=Matrix.Translation((0,(y0+y1)/2,0))@Matrix(((0,1,0,0),(-1,0,0,0),(0,0,1,0),(0,0,0,1)))@o.matrix_world; return o
def slope(c,size,ang,m,bevel=None):
    o=box(size,(0,0,0),m,bevel=bevel); o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(R(ang),4,'X'); return o
def pepper(y,z,r,l,x=0,n=8,m='dark'):
    """round muzzle brake with long ports"""
    o=tube(r,r*.62,l,(x,y,z),m=m,seg=40,bevel=r*.06); cut(o,[box((r*.34,l*.52,r*1.2),(x+r*.95*sin(2*pi*k/n),y+l*.5,z+r*.95*cos(2*pi*k/n)),m,(0,360*k/n,0),bevel=0) for k in range(n)]); return o
def muzzle(kind,y,z,r,l,x=0,m='dark'):
    """muzzle devices, so that no two guns share a mouth. r = bore-barrel radius, l = length"""
    n=len(PARTS)
    if kind=='pepper': pepper(0,0,r*1.42,l,0,8,m)
    elif kind=='cage':        # slim flash hider: open prongs
        tube(r*1.15,r*.6,l*.3,m=m,seg=32,bevel=r*.05); [box((r*.34,l*.74,r*.42),(r*.86*sin(2*pi*k/5),l*.63,r*.86*cos(2*pi*k/5)),m,(0,360*k/5,0),bevel=r*.06) for k in range(5)]
    elif kind=='cone':        # long tapered flash cone with bright lip
        lathe([(0,r*1.05),(l*.12,r*1.15),(l*.9,r*1.95),(l,r*1.95),(l,r*1.62),(l*.15,r*.62),(0,r*.62)],m=m,seg=44,closed=True,bevel=0); tube(r*2.0,r*1.7,l*.07,(0,l*.93,0),m='steel',seg=44,bevel=0)
    elif kind=='baffle':      # wide two-chamber tank brake
        o=prism([(0,-r*1.15),(l*.10,-r*1.45),(l*.92,-r*1.45),(l,-r*1.15),(l,r*1.15),(l*.92,r*1.45),(l*.10,r*1.45),(0,r*1.15)],r*3.9,0,m,bevel=r*.12)
        cut(o,[cyl(r*.8,l*1.4,(0,-l*.2,0),m=m,seg=32,bevel=0)]+[box((r*1.35,l*.30,r*2.1),(s*r*1.55,l*f,0),m,(0,0,s*14),bevel=0) for s in(-1,1) for f in(.30,.70)]); [box((r*3.95,l*.05,r*.5),(0,l*.5,0),'yellow',bevel=0)]
    elif kind=='discs':       # stacked rings on four rods
        [tube(r*(1.75-.10*i),r*.85,l*.12,(0,l*(.05+.27*i),0),m=m,seg=44,bevel=r*.06) for i in range(4)]; [strut((r*1.3*cos(k*pi/2+pi/4),0,r*1.3*sin(k*pi/2+pi/4)),(r*1.3*cos(k*pi/2+pi/4),l*.95,r*1.3*sin(k*pi/2+pi/4)),r*.16,'steel',10) for k in range(4)]; tube(r*.98,r*.7,l*.3,m='steel',seg=36,bevel=0)
    elif kind=='crown':       # no brake at all: thick worn steel ring
        tube(r*1.35,r*.74,l,m='steel',seg=52,bevel=r*.10); tube(r*1.42,r*1.2,l*.22,(0,l*.12,0),m=m,seg=52,bevel=r*.04); [bolt((r*1.36*cos(k*pi/4),l*.62,r*1.36*sin(k*pi/4)),r*.10,'y') for k in range(0)]
    elif kind=='octo':        # flared octagon mouth of a siege mortar
        for a in((l*.0,r*1.1,l*.35,r*1.55),(l*.38,r*1.62,l*.60,r*1.62)):
            q=len(PARTS); lathe([(0,a[1]),(a[2],a[3]),(a[2],r*.86),(0,r*.86)],m=m,seg=8,closed=True,bevel=r*.05); moved_(q,Matrix.Translation((0,a[0],0))@Matrix.Rotation(pi/8,4,'Y'))
        tube(r*1.0,r*.84,l*1.0,m='steel',seg=48,bevel=r*.03)
    elif kind=='duck':        # flat, wide shot spreader
        o=prism([(0,-r*1.1),(l*.3,-r*1.2),(l,-r*.95),(l,r*.95),(l*.3,r*1.2),(0,r*1.1)],r*2.5,0,m,bevel=r*.12); cut(o,[box((r*1.9,l*1.4,r*1.1),(0,l*.62,0),m,bevel=0)]+[box((r*4,l*.12,r*.7),(0,l*(.35+.22*i),0),m,(-20,0,0),bevel=0) for i in range(3)])
    elif kind=='teeth':       # breacher crown
        o=tube(r*1.5,r*.85,l,m=m,seg=44,bevel=r*.05); cut(o,[box((r*.5,l*.36,r*4),(0,l*.95,0),m,(0,60*k,0),bevel=0) for k in range(3)]+[box((r*4,l*.12,r*.4),(0,l*.35,0),m,(0,60*k,0),bevel=0) for k in range(3)])
    moved_(n,Matrix.Translation((x,y,z)))
def moved_(n,M):
    for o in PARTS[n:]:
        for k in o.modifiers:
            if k.type=='BOOLEAN': k.object.matrix_world=M@k.object.matrix_world
        o.matrix_world=M@o.matrix_world
# ---------- mech frame ----------
def se_leg(s,spike=False):
    x=s*.84; f=AXS(s)
    cyl(.27,.62,(s*.40 if s>0 else -1.02,-.48,2.10),'x','dark',40)
    prism([(-.50,2.38),(-.82,2.04),(-.24,1.52),(.14,.98),(.44,.97),(.86,1.48),(.80,1.60)],.46,x,'armor',bevel=.022)
    for k in(-1,1):
        X=.84+.23 if k==s else .84-.23
        if k==s:
            plate([(-.50,2.25),(-.68,2.05),(-.08,1.62),(.34,1.68)],X,s,.03,'light',.018); slots(-.42,1.93,5,.085,.035,.12,X+.03,s,.008,'dark',-.8); label(.30,1.55,.09,X,s,.004)
            prism([(-.44,2.375),(.62,1.765),(.62,1.70),(-.46,2.32)],.03,s*(X+.012),'gun',bevel=.006)
            for y,z in((-.2,2.19),(.12,2.00),(.44,1.82)): box((.05,.10,.05),(s*(X+.02),y,z),'dark',(-30,0,0),bevel=.008)
    # knee: ringed joint, pale front plate, hazard band
    lathe([(-.31,.17),(-.29,.20),(.29,.20),(.31,.17)],(x,.20,1.30),'x','gun',44,bevel=.006); lathe([(-.33,.10),(-.32,.13),(.32,.13),(.33,.10)],(x,.20,1.30),'x','steel',36,bevel=0); cyl(.045,.70,(x-.35,.20,1.30),'x','dark',20)
    slope((x,.675,1.215),(.38,.05,.56),-39,'dark',.01); slope((x,.700,1.195),(.32,.06,.42),-39,'light',.014); slope((x,.86,1.43),(.38,.05,.13),-39,'dark',.008)
    for i in range(3): slope((x-.12+.12*i,.887,1.43),(.055,.02,.13),-39,'yellow',0)
    slope((x,.742,1.20),(.14,.012,.20),-39,'dark',.004)
    # shin: pale casting, dark slot down the front, ram behind
    prism([(-.20,1.38),(-.58,1.20),(-.62,.94),(-.28,.78),(.28,.18),(.52,.28),(.14,1.02),(.08,1.26)],.36,x,'light',bevel=.024)
    plate([(-.46,1.12),(-.50,.97),(-.24,.86),(.02,.98),(-.06,1.18)],.84+.18,s,.025,'armor',.014); bolts([(s*1.05,y,z) for y,z in((-.42,1.04),(-.10,1.06))],.022,f)
    slope((x,.365,.66),(.20,.05,.52),-27,'dark',.012); slope((x,.385,.665),(.075,.05,.36),-27,'light',.012)
    for t in(-1,1): strut((x+t*.11,-.50,.98),(x+t*.11,-.22,.60),.062,'gun',20); strut((x+t*.11,-.24,.63),(x+t*.11,.02,.27),.036,'steel',18)
    cyl(.085,.44,(x-.22,.34,.27),'x','dark',28); cyl(.05,.50,(x-.25,.34,.27),'x','steel',20)
    # foot: flat sled with bumper bars
    plan([(-.30,-.52),(.30,-.52),(.37,-.42),(.37,.62),(.28,.74),(-.28,.74),(-.37,.62),(-.37,-.42)],.10,'gun',(x,0,.03),bevel=.02); plan([(-.28,-.36),(.28,-.36),(.28,.54),(.20,.62),(-.20,.62),(-.28,.54)],.12,'armor',(x,0,.12),bevel=.02,top=.86)
    for y in(-.30,.0,.30,.58): box((.78,.09,.05),(x,y,.025),'dark',bevel=.01)
    loop((x-.27,.70,.10),(x+.27,.70,.10),(0,.17,.03),.034,'gun'); loop((x-.24,-.48,.10),(x+.24,-.48,.10),(0,-.15,.05),.030,'gun'); box((.30,.34,.10),(x,.12,.27),'gun',bevel=.02)
    if spike:
        for t in(-1,1): q=x+t*.47; box((.20,.30,.18),(x+t*.38,.10,.18),'gun',bevel=.015); cyl(.062,.70,(q,.10,.0),'z','steel',22); cyl(.092,.22,(q,.10,.22),'z','armor',24); tube(.096,.09,.05,(q,.10,.36),'z','yellow',24)
def se_torso(num):
    cyl(.40,.16,(0,-.10,1.62),'z','dark',44)
    prism([(-1.0,2.45),(-.93,1.92),(-.60,1.66),(.50,1.70),(.98,1.93),(1.02,3.06),(.44,3.48),(-.13,3.60),(-1.2,3.55),(-1.2,2.72)],1.06,m='gun',bevel=.022)
    # broad shoulders over a narrow tub, chopped at the corners
    for s in(-1,1):
        P=[(.44,2.50),(.70,2.62),(.99,2.96),(.99,3.40),(.88,3.545),(.44,3.565)]; _front([(s*a,b) for a,b in P],-1.24,.52,'armor',.022)
        o=box((.56,.62,.62),(0,0,0),'armor',bevel=.022,taper=(.92,.55),shift=(0,-.10)); o.matrix_world=Matrix.Translation((s*.70,.66,2.98))@Matrix.Rotation(-s*R(24),4,'Z')@o.matrix_world
        # lamp
        box((.22,.06,.13),(s*.70,.985,3.03),'dark',(0,0,-s*24),bevel=.012); box((.145,.03,.075),(s*.712,1.018,3.03),'white',(0,0,-s*24),bevel=.012)
        # flank panels, seams, vent, tie-down
        plate([(-.98,3.06),(-.98,3.40),(-.56,3.40),(-.46,3.28),(-.46,3.06)],.99,s,.022,'armor',.014); vents(5,(s*.545,.30,2.0),(0,.075,0),(.03,.03,.34),'dark')
        plate([(-.52,1.98),(-.52,2.50),(.16,2.50),(.16,1.92),(-.30,1.88)],.53,s,.025,'armor',.016); bolts([(s*.56,y,z) for y,z in((-.44,2.42),(.08,2.42),(.08,2.0))],.02,AXS(s))
        for y in(-.95,.30): loop((s*.58,y,3.55),(s*.58,y+.22,3.55),(0,0,.09),.018,'gun')
        text('CAUTION',.055,(s*.557,-.18,2.10),AXS(s),depth=.002); label(.62,2.42,.11,.53,s,.004)
        seam([(s*.62,-1.18,3.565),(s*.62,.44,3.545)],.007); box((.05,.10,.30),(s*.50,.98,2.30),'dark',bevel=.01)
    # roof: slope framed in a thin yellow line
    slope((0,.73,3.292),(1.0,.70,.02),-35.6,'yellow',0); slope((0,.735,3.300),(.95,.64,.03),-35.6,'armor',.006); slope((0,.55,3.425),(.34,.16,.03),-35.6,'dark',.006); prism([(-1.0,3.56),(.36,3.50),(.30,3.565),(-.13,3.64),(-.96,3.62)],.80,m='gun',bevel=.012); hatch_=box((.56,.62,.04),(0,-.42,3.64),'armor',(1.5,0,0),bevel=.012)
    text(num,.17,(0,-.42,3.665),'z',rot=(0,0,180),depth=.003)
    # pale boarding door, the face of the mech
    prism([(.98,1.98),(1.06,2.0),(1.07,3.06),(.98,3.12)],.72,m='dark',bevel=.01); prism([(1.02,2.06),(1.12,2.08),(1.14,2.92),(1.05,3.02),(1.02,3.02)],.60,m='light',bevel=.018)
    for z in(2.90,2.945,2.99): box((.34,.03,.022),(0,1.115-(z-2.9)*.6,z),'dark',bevel=0)
    for x in(-.07,.0,.07): box((.028,.02,.42),(x,1.133,2.52),'dark',bevel=0)
    for s in(-1,1):
        box((.05,.05,.13),(s*.23,1.13,2.76),'dark',bevel=.008); box((.05,.05,.13),(s*.23,1.12,2.26),'dark',bevel=.008); box((.03,.02,.70),(s*.275,1.128,2.50),'armor',bevel=.004)
    _mark(None,.10,(0,1.150,2.82),'y','dark',.003,(0,0,0))
    # chin roller, tow loop, belly
    box((.70,.16,.24),(0,.97,1.85),'gun',bevel=.016); lathe([(0,.075),(.03,.09),(.33,.09),(.36,.075)],(-.18,1.07,1.86),'x','steel',30); loop((-.24,1.02,1.74),(.24,1.02,1.74),(0,.12,-.05),.024,'gun')
    # back: engine deck, exhausts, red bottle, louvres
    prism([(-1.50,2.62),(-1.18,2.44),(-1.18,3.40),(-1.42,3.38),(-1.50,3.26)],1.30,m='gun',bevel=.02); vents(7,(0,-1.505,2.74),(0,0,.062),(.76,.03,.028),'dark')
    for s in(-1,1): box((.14,.18,.44),(s*.76,-1.32,2.92),'armor',bevel=.015); lathe([(0,.075),(.30,.075),(.30,.055),(.05,.055)],(s*.42,-1.34,3.34),'z','burnt',26,rot=(18,0,0)); box((.10,.02,.05),(s*.56,-1.51,3.24),'redglow',bevel=.005)
    cyl(.075,.34,(-.60,-1.56,2.50),'z','red',26); cyl(.03,.07,(-.60,-1.56,2.84),'z','steel',14); strut((.52,-1.0,3.56),(.54,-1.06,4.15),.008,'steel',8); cyl(.03,.07,(.52,-1.0,3.56),'z','dark',14)
def se_arm(s,low=2.62):
    x=1.27; f=AXS(s); cyl(.30,.16,(s*.97 if s>0 else -1.13,-.18,3.08),'x','dark',44)
    prism([(-.68,2.80),(-.68,3.34),(-.58,3.42),(.20,3.42),(.34,3.28),(.34,2.88),(.22,2.76),(-.62,2.76)],.40,s*x,'armor',bevel=.022)
    plate([(-.60,2.86),(-.60,3.30),(-.52,3.35),(.16,3.35),(.26,3.25),(.26,2.92),(.18,2.84)],x+.20,s,.022,'armor',.014)
    lathe([(0,.235),(.02,.235),(.03,.215),(.05,.215),(.055,.19),(.04,.18),(.04,0)],(s*(x+.222),-.17,3.095),f,'gun',48,bevel=0); skull(-.17,3.095,.17,x+.268,s)
    bolts([(s*(x+.225),y,z) for y,z in((-.52,2.92),(-.52,3.28),(.19,2.92),(.19,3.24))],.020,f); loop((s*x,-.45,3.42),(s*x,-.15,3.42),(0,0,.07),.016,'gun')
    box((.30,.50,.20),(s*x,-.16,2.70),'dark',bevel=.02); slope((s*x,.335,3.09),(.26,.03,.30),0,'gun',.008)
def pod(s,w=.36,l=.55,z0=2.18,z1=2.62):
    x=1.27; prism([(-.62,z0+.08),(-.62,z1),(l-.12,z1),(l,z1-.12),(l,z0+.12),(l-.12,z0),(-.54,z0)],w,s*x,'armor',bevel=.018); m=(z0+z1)/2
    plate([(-.52,m-.12),(-.52,m+.13),(l-.18,m+.13),(l-.10,m+.05),(l-.10,m-.12)],x+w/2,s,.02,'light',.012); slots(-.42,m-.06,5,.09,.04,.13,x+w/2+.02,s,.006,'dark'); label(l-.24,m+.02,.10,x+w/2+.02,s,.004); return x
def hleg(s,x=1.02,kx=1.5,kz=.92,y=0,back=False,plates='slab'):
    """the Patriot leg made broad and squat, with bolt-on armour. back: turned round, for rear legs"""
    n=len(PARTS); se_leg(s)
    moved_(n,Matrix.Translation((s*x,0,0))@Matrix.Diagonal((kx,1,1,1))@Matrix.Translation((-s*.84,0,0)))
    X=x+.23*kx
    if plates=='slab':      # hanging thigh shield and greave
        plate([(-.72,2.30),(-.40,2.52),(.62,1.98),(.86,1.50),(.62,1.34),(-.30,1.78)],X+.03,s,.10,'armor',0,.02); slots(-.25,1.98,4,.12,.05,.16,X+.13,s,.01,'light',-.6); skull(.42,1.72,.20,X+.132,s); prism([(.60,1.36),(.84,1.50),(.80,1.58),(.56,1.42)],.012,s*(X+.13),'yellow',bevel=0)
        slope((s*x,.62,.72),(.36*kx+.10,.10,.80),-26,'armor',.02); slope((s*x,.685,.76),(.22*kx,.03,.44),-26,'light',.012); slope((s*x,.80,1.03),(.36*kx,.02,.05),-26,'yellow',0)
    elif plates=='pillar':  # siege leg: boxed-in column
        prism([(-.62,1.30),(-.62,.55),(-.34,.34),(.42,.34),(.56,.60),(.40,1.24)],.44*kx,s*x,'armor',bevel=.024); plate([(-.48,.62),(-.48,1.14),(.30,1.14),(.40,.66),(.30,.50),(-.30,.50)],x+.22*kx,s,.04,'light',0,.012); slots(-.36,.72,4,.13,.055,.26,x+.22*kx+.04,s,.01,'dark')
        slope((s*x,.51,.82),(.30*kx,.05,.50),-12,'gun',.01); [slope((s*x,.545,.70+.11*i),(.22*kx,.03,.04),-12,'dark',0) for i in range(4)]
    elif plates=='skirt':   # heat shield: overlapping plates down the front
        for i,(yy,zz,a) in enumerate(((.86,1.36,-32),(.76,1.00,-24),(.60,.64,-20))): slope((s*x,yy,zz),(.44*kx-.04*i,.07,.44),a,'armor' if i%2==0 else 'gun',.018); slope((s*x,yy+.035,zz-.16),(.44*kx-.04*i,.02,.035),a,'yellow' if i==0 else 'dark',0)
        plate([(-.66,2.26),(-.36,2.44),(.40,2.02),(.62,1.62),(.36,1.48),(-.34,1.80)],X+.03,s,.08,'light',0,.018); label(.06,1.96,.20,X+.11,s,.006)
    # broader sled foot
    plan([(-.40*kx,-.62),(.40*kx,-.62),(.46*kx,-.46),(.46*kx,.74),(.34*kx,.92),(-.34*kx,.92),(-.46*kx,.74),(-.46*kx,-.46)],.09,'gun',(s*x,0,.0),bevel=.018); [box((.94*kx,.10,.06),(s*x,yy,.0),'dark',bevel=.01) for yy in(-.4,-.05,.3,.65)]
    M=Matrix.Translation((0,y,0))@Matrix.Diagonal((1,1,kz,1))
    if back: M=M@Matrix.Rotation(pi,4,'Z')
    moved_(n,M)
def harm(s,dx=.45,k=1.25,y=0,dz=0):
    n=len(PARTS); se_arm(s); moved_(n,Matrix.Translation((s*(1.27+dx),y,3.09+dz))@Matrix.Scale(k,4)@Matrix.Translation((-s*1.27,0,-3.09))); return s*(1.27+dx)
def lamp(x,y,z,w=.20,a=0): box((w*1.5,.07,.15),(x,y,z),'dark',(0,0,a),bevel=.012); box((w,.03,.08),(x+.0,y+.035,z),'white',(0,0,a),bevel=.01)
def door(y,z0,z1,w=.72,m='light'):
    """the Patriot's boarding door"""
    h=z1-z0; prism([(y-.10,z0-.06),(y-.01,z0-.05),(y,z1+.04),(y-.10,z1+.10)],w+.12,m='dark',bevel=.01); prism([(y-.06,z0),(y+.05,z0+.02),(y+.07,z1-.12),(y-.02,z1),(y-.06,z1)],w,m=m,bevel=.018); Y=y+.06
    [box((w*.05,.02,h*.40),(x*w,Y,z0+h*.45),'dark',bevel=0) for x in(-.11,0,.11)]; _mark(None,h*.12,(0,Y+.015,z0+h*.76),'y','dark',.003,(0,0,0)); [box((.05,.05,.12),(s*w*.40,Y-.01,z0+h*f),'dark',bevel=.008) for s in(-1,1) for f in(.22,.72)]
def backpack(w=1.5,z0=2.4,z1=3.45,y=-1.2,d=.42):
    prism([(y-d,z0+.18),(y,z0),(y,z1),(y-d*.8,z1-.02),(y-d,z1-.16)],w,m='gun',bevel=.02); vents(7,(0,y-d-.005,z0+.3),(0,0,.07),(w*.6,.03,.03),'dark'); [box((.12,.02,.05),(s*w*.40,y-d-.01,z1-.3),'redglow',bevel=.005) for s in(-1,1)]
def mech_minigun():
    """Bulwark: the widest one. Layered chest armour, tower drums on the back, shielded eight-barrel guns"""
    n=len(PARTS)
    prism([(-1.15,2.45),(-1.05,1.90),(-.70,1.62),(.60,1.66),(1.05,1.95),(1.10,3.00),(.52,3.42),(-.2,3.52),(-1.25,3.48),(-1.25,2.7)],1.5,m='gun',bevel=.024); cyl(.62,.18,(0,-.10,1.56),'z','dark',48)
    door(1.22,1.98,2.86,.70)
    # heavy brow over the door and stepped chest slabs
    prism([(.30,3.40),(1.22,3.02),(1.44,3.02),(1.44,3.18),(1.16,3.42),(.40,3.66),(.10,3.66)],1.30,m='armor',bevel=.024); slope((0,1.02,3.475),(1.05,.05,.03),-26,'yellow',0); box((.62,.03,.05),(0,1.45,3.10),'dark',bevel=0)
    for s in(-1,1):
        _front([(s*.52,1.86),(s*1.02,2.08),(s*1.26,2.62),(s*1.26,3.22),(s*.98,3.44),(s*.52,3.44)],-1.2,1.02,'armor',.024)
        o=box((.74,.16,.98),(0,0,0),'light',bevel=.022); o.matrix_world=Matrix.Translation((s*.86,1.20,2.60))@Matrix.Rotation(-s*R(22),4,'Z')@Matrix.Rotation(R(7),4,'X')
        o=box((.58,.12,.50),(0,0,0),'armor',bevel=.018); o.matrix_world=Matrix.Translation((s*.90,1.32,2.42))@Matrix.Rotation(-s*R(22),4,'Z')@Matrix.Rotation(R(7),4,'X')
        o=box((.50,.03,.04),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((s*.915,1.375,2.62))@Matrix.Rotation(-s*R(22),4,'Z')
        lamp(s*.90,1.27,2.93,.22,-s*22); beam((s*.40,.9,1.80),(s*.75,1.0,2.05),.22,.10,'dark',.015)
        # pauldron: two overlapping slabs above the shoulder box
        x=harm(s,.52,1.32); prism([(-1.05,3.50),(-.90,3.72),(.52,3.72),(.74,3.50),(.74,3.40),(-1.05,3.40)],.86,s*1.80,'armor',bevel=.024); prism([(-.80,3.70),(.36,3.70),(.24,3.82),(-.70,3.82)],.62,s*1.80,'light',bevel=.018); box((.88,.05,.04),(s*1.80,.745,3.45),'yellow',bevel=0); text('02',.26,(s*1.80,-.24,3.822),'z',rot=(0,0,180),m='dark',depth=.004)
        # gun box, eight barrels, slab shield round the barrels
        prism([(-.78,2.18),(-.78,2.72),(.42,2.72),(.56,2.58),(.56,2.22),(.42,2.08),(-.68,2.08)],.56,x,'armor',bevel=.022); plate([(-.66,2.24),(-.66,2.58),(.22,2.58),(.34,2.46),(.34,2.24)],2.07,s,.03,'light',.016); slots(-.54,2.30,5,.12,.05,.18,2.10,s,.008,'dark')
        cyl(.27,.14,(x,.52,2.40),m='dark',seg=44,bevel=.01); gatling(x,.62,2.40,8,.155,1.62,.042)
        o=box((.66,.10,.80),(x,1.02,2.42),'armor',bevel=.022); cut(o,cyl(.27,.6,(x,.7,2.40),m='dark',seg=40,bevel=0)); tube(.30,.265,.05,(x,1.06,2.40),m='yellow',seg=44,bevel=0); [box((.05,.03,.18),(x+s*(.20+.07*k)*1,1.075,2.72),'light',(0,18,0),bevel=0) for k in(-1,0,1)]
        chute([(s*.98,-1.40,2.90),(s*1.55,-1.32,2.62),(x,-1.02,2.45),(x,-.74,2.42)],.30,.13,12)
        # tower drum
        lathe([(0,.36),(.03,.42),(1.55,.42),(1.62,.36),(1.62,0)],(s*.74,-1.62,2.35),'z','gun',52,bevel=0); [tube(.435,.41,.06,(s*.74,-1.62,zz),'z','steel',52,bevel=0) for zz in(2.52,3.74)]; tube(.43,.41,.10,(s*.74,-1.62,3.40),'z','yellow',52,bevel=0); cyl(.16,.08,(s*.74,-1.62,3.97),'z','steel',28); box((.30,.03,.72),(s*.74,-2.035,2.98),'armor',bevel=.01)
    backpack(1.0,2.2,3.5,-1.2,.35); [loop((x,-.6,3.50),(x,-.2,3.50),(0,0,.12),.022,'gun') for x in(-.5,.5)]; box((.8,.9,.10),(0,-.45,3.52),'armor',bevel=.016)
    moved_(n,Matrix.Translation((0,0,-.10)))
    for s in(-1,1): hleg(s,1.06,1.55,.95)
def mech_howitzer():
    """Siege walker: low four-legged slab with a huge gun behind a shield"""
    for s in(-1,1): hleg(s,1.42,1.25,.80,.95,False,'pillar'); hleg(s,1.42,1.25,.80,-1.55,True,'pillar')
    n=len(PARTS)
    prism([(-2.55,2.02),(-2.3,1.66),(1.75,1.62),(2.12,1.90),(2.16,2.40),(1.66,2.86),(-2.35,2.90),(-2.55,2.72)],1.66,m='gun',bevel=.026)
    for s in(-1,1):
        prism([(-2.60,2.12),(-2.36,1.96),(1.62,1.96),(1.95,2.16),(1.95,2.46),(1.50,2.96),(-2.40,3.0),(-2.60,2.84)],.34,s*.98,'armor',bevel=.026); X=1.15
        for a,b in((-2.4,-1.45),(-1.40,-.45),(-.40,.55),(.60,1.45)): plate([(a,2.20),(b,2.20),(b,2.78),(a,2.78)],X,s,.05,'armor' if a in(-1.40,.60) else 'light',0,.014)
        text('155',.30,(s*1.21,-.92,2.49),AXS(s),depth=.006); skull(1.02,2.49,.34,1.21,s); slots(-2.28,2.32,5,.15,.06,.30,1.205,s,.01,'dark'); label(-.18,2.40,.20,1.205,s,.006); [prism([(.10+.08*i,2.30),(.14+.08*i,2.30),(.22+.08*i,2.46),(.18+.08*i,2.46)],.01,s*1.205,'yellow',bevel=0) for i in range(4)]
        box((.03,3.9,.045),(s*1.155,-.45,2.09),'yellow',bevel=0); loop((s*.98,-2.2,2.99),(s*.98,-1.6,2.99),(0,0,.11),.02,'gun')
        for y in(.62,-1.22): lathe([(0,.36),(.05,.36),(.07,.32),(.10,.32),(.11,.26),(.08,.24),(.08,0)],(s*1.60,y,1.86),AXS(s),'gun',48,bevel=0); cyl(.30,.5,(s*1.1 if s>0 else -1.6,y,1.86),'x','dark',40); skull(y,1.86,.22,1.685,s)
        o=box((.62,.10,.62),(0,0,0),'light',bevel=.022); o.matrix_world=Matrix.Translation((s*.72,2.10,2.22))@Matrix.Rotation(-s*R(16),4,'Z')@Matrix.Rotation(R(4),4,'X'); lamp(s*.72,2.175,2.40,.22,-s*16)
    door(2.20,1.80,2.44,.62); prism([(1.40,2.92),(2.10,2.52),(2.30,2.52),(2.30,2.62),(1.95,2.92),(1.50,3.10)],1.10,m='armor',bevel=.02); box((.72,.03,.10),(0,2.305,2.57),'glass',bevel=.006); slope((0,1.86,2.985),(.9,.05,.03),-36,'yellow',0)
    # chin machine gun
    octo(.0,2.02,1.60,.17,.16,'gun',.012); tube(.05,.032,.5,(0,2.16,1.60),m='dark',seg=22); muzzle('cage',2.6,1.60,.034,.16)
    # turntable, yoke and gun
    cyl(.98,.14,(0,-.45,2.92),'z','gun',60); cyl(.86,.10,(0,-.45,3.05),'z','dark',60)
    for s in(-1,1): prism([(-1.30,3.10),(.34,3.10),(.10,3.66),(-.16,3.92),(-.66,3.92),(-.98,3.70)],.16,s*.58,'armor',bevel=.024); plate([(-1.06,3.20),(.08,3.20),(-.12,3.60),(-.80,3.60)],.66,s,.03,'light',.014); cyl(.19,.14,(s*.66 if s>0 else -.80,-.42,3.72),'x','steel',36)
    q=len(PARTS)
    prism([(-1.55,-.34),(.80,-.34),(.95,-.20),(.95,.24),(.76,.38),(-1.40,.38),(-1.55,.24)],.84,m='gun',bevel=.026)
    for s in(-1,1): plate([(-1.36,-.16),(-1.36,.26),(.56,.26),(.72,.10),(.72,-.16)],.42,s,.03,'armor',.016); slots(-1.22,-.04,5,.13,.055,.18,.45,s,.008,'light'); skull(.18,.05,.22,.455,s,.26); latch(.62,-.25,.10,.42,s)
    # slab shield the barrel passes through
    o=prism([(1.00,-.52),(1.14,-.62),(1.24,-.62),(1.18,.70),(1.06,.70)],1.86,m='armor',bevel=.022); cut(o,cyl(.33,1,(0,.7,0),m='dark',seg=40,bevel=0)); [box((.44,.04,.7),(s*.66,1.235,.02),'light',(4,0,0),bevel=.014) for s in(-1,1)]; [_mark(None,.26,(s*.66,1.262,.08),'y','dark',.005,(0,0,0)) for s in(-1,1)]; box((1.7,.03,.05),(0,1.195,.60),'yellow',bevel=0)
    lathe([(0,.32),(.5,.32),(.62,.255),(2.45,.215)],(0,1.0,0),m='gun',seg=56,bevel=0); lathe([(0,.2),(0,.31),(.62,.29),(.68,.22)],(0,2.15,0),m='armor',seg=12,bevel=.014); tube(.245,.2,.06,(0,3.2,0),m='yellow',seg=52,bevel=0); muzzle('baffle',3.40,0,.215,.86)
    for s in(-1,1): cyl(.085,1.7,(s*.24,.1,.47),m='dark',seg=26); cyl(.05,.72,(s*.24,1.75,.47),m='steel',seg=22); box((.12,.12,.30),(s*.24,2.42,.36),'gun',bevel=.014)
    lathe([(0,.28),(.18,.28),(.23,.22)],(0,-1.75,0),m='steel',seg=48); box((.56,.12,.60),(0,-1.74,0),'dark',bevel=.02); strut((.28,-1.8,.14),(.56,-1.88,.32),.03,'steel',14)
    moved_(q,Matrix.Translation((0,-.42,3.74))@Matrix.Rotation(R(9),4,'X'))
    # shell rack over the tail
    box((1.3,.12,.62),(0,-2.62,3.0),'armor',bevel=.016); box((1.3,.10,.62),(0,-1.98,3.0),'armor',bevel=.016)
    for i in range(4):
        for j in range(2): shell(.95,.105,(-.42+.28*i,-2.72,2.90+.26*j),'y','light' if i%2 else 'red','yellow',seg=26)
    moved_(n,Matrix.Translation((0,0,-.18)))
def mech_flame():
    """Furnace: hunched boiler with a grated maw, tall armoured tanks, one wide flame spreader and one twin lance"""
    n=len(PARTS); cyl(.6,.18,(0,-.10,1.56),'z','dark',48)
    prism([(-1.0,2.45),(-.95,1.92),(-.60,1.62),(.70,1.62),(1.14,1.86),(1.30,2.30),(1.16,2.86),(.62,3.40),(-.15,3.84),(-1.10,3.90),(-1.30,3.60),(-1.30,2.60)],1.46,m='gun',bevel=.026)
    for s in(-1,1):
        # rounded slab flanks, stepped to the hump
        prism([(-1.12,2.30),(-.80,2.02),(.66,2.02),(1.10,2.34),(1.02,2.92),(.52,3.42),(-.20,3.92),(-1.05,3.98),(-1.36,3.66),(-1.36,2.70)],.30,s*.86,'armor',bevel=.03); X=1.01
        plate([(-1.14,2.96),(-1.14,3.56),(-.98,3.74),(-.32,3.70),(.24,3.30),(.24,2.96)],X,s,.04,'gun',0,.014); slots(-1.0,3.08,5,.14,.06,.32,X+.04,s,.01,'light'); skull(-.10,3.20,.24,X+.045,s); label(-1.0,2.60,.20,X,s,.006)
        o=box((.54,.14,.60),(0,0,0),'light',bevel=.024); o.matrix_world=Matrix.Translation((s*.70,1.16,2.62))@Matrix.Rotation(-s*R(26),4,'Z')@Matrix.Rotation(R(20),4,'X'); lamp(s*.76,1.19,2.80,.20,-s*26)
        # tanks: tall, armoured collar, rise above the shoulders
        lathe([(0,.0),(.04,.26),(.14,.38),(.26,.42),(1.80,.42),(1.94,.38),(2.06,.24),(2.10,0)],(s*.52,-1.80,2.20),'z','armor',56,bevel=0); [tube(.44,.40,.09,(s*.52,-1.80,z),'z','dark',56,bevel=0) for z in(2.50,3.82)]; tube(.428,.40,.16,(s*.52,-1.80,3.10),'z','yellow',56,bevel=0); cyl(.08,.18,(s*.52,-1.80,4.28),'z','steel',24); cyl(.14,.05,(s*.52,-1.80,4.44),'z','red',24); text('FUEL',.20,(s*.52,-2.225,3.45),'-y',depth=.005)
        lathe([(0,.12),(.70,.12),(.70,.09),(.08,.09)],(s*.98,-1.18,3.60),'z','burnt',30,rot=(12,0,0))
        # heat shoulder: single slab with the roundel
        x=harm(s,.38,1.22,0,.02); prism([(-.98,3.52),(-.80,3.70),(.40,3.66),(.62,3.46),(.62,3.38),(-.98,3.38)],.74,s*1.66,'armor',bevel=.022)
        prism([(-.74,2.16),(-.74,2.70),(.42,2.70),(.54,2.58),(.54,2.20),(.42,2.08),(-.64,2.08)],.52,x,'armor',bevel=.022); plate([(-.62,2.22),(-.62,2.56),(.18,2.56),(.30,2.44),(.30,2.22)],abs(x)+.26,s,.03,'light',.016); slots(-.50,2.28,4,.13,.055,.18,abs(x)+.29,s,.008,'dark'); hose([(x,-.70,2.44),(x,-1.2,2.52),(s*1.25,-1.6,2.62),(s*.92,-1.74,2.74)],.06,'rubber'); hose([(x,-.70,2.26),(x-s*.05,-1.15,2.24),(s*1.2,-1.6,2.36),(s*.90,-1.78,2.48)],.045,'copper')
    # maw: grille with fire behind, pale jaw
    slope((0,1.20,2.50),(.86,.06,.56),14,'orange',0); [slope((x,1.245,2.50),(.06,.10,.62),14,'dark',.01) for x in(-.40,-.27,-.135,0,.135,.27,.40)]; slope((0,1.255,2.50),(.96,.05,.05),14,'gun',.008); prism([(.95,1.76),(1.30,1.86),(1.42,2.12),(1.36,2.24),(1.10,2.24)],1.06,m='light',bevel=.022); _mark(None,.18,(0,1.40,2.03),'y','dark',.02,(-20,0,0)); prism([(.90,3.00),(1.28,2.78),(1.42,2.80),(1.36,2.94),(.80,3.36)],1.10,m='armor',bevel=.022); slope((0,1.10,3.135),(1.0,.05,.03),-34,'yellow',0); box((.62,.03,.07),(0,1.415,2.86),'glass',bevel=.005)
    box((.86,.74,.12),(0,-.62,3.94),'armor',bevel=.018); vents(6,(0,-.9,4.0),(0,.11,0),(.6,.05,.04),'dark')
    # right: broad flat flame spreader
    x=1.65; o=box((.56,.62,.40),(x,.82,2.40),'gun',bevel=.022); cut(o,[box((1,.08,.20),(x,.64+.15*i,2.40),'dark',(-26,0,0),bevel=0) for i in range(3)]); cyl(.13,.62,(x,.52,2.40),m='orange',seg=28,bevel=0)
    q=len(PARTS); o=plan([(-.24,0),(.24,0),(.46,.52),(.46,.70),(-.46,.70),(-.46,.52)],.40,'burnt',(0,0,-.20),bevel=.02); cut(o,plan([(-.12,.12),(.12,.12),(.39,.56),(.39,.90),(-.39,.90),(-.39,.56)],.24,'burnt',(0,0,-.12),bevel=0)); box((.60,.03,.16),(0,.50,0),'orange',bevel=0); box((.98,.05,.44),(0,.60,0),'yellow',bevel=.006) if False else None; [box((.05,.16,.46),(k*.23,.62,0),'dark',bevel=.01) for k in(-1,0,1)]; moved_(q,Matrix.Translation((x,1.10,2.40)))
    # left: over-and-under lance with long barrels
    x=-1.65
    for z,l in((2.52,1.35),(2.28,1.15)): cyl(.10,l,(x,.5,z),m='burnt',seg=32); muzzle('cone',.5+l,z,.10,.30,x,'burnt'); ball(.07,(x,.5+l+.12,z),'orange'); [tube(.125,.10,.05,(x,.70+.16*i,z),m='dark',seg=32,bevel=0) for i in range(4)]
    box((.34,.12,.56),(x,1.45,2.40),'gun',bevel=.016); cyl(.024,1.0,(x-.17,.55,2.40),m='steel',seg=14); ball(.03,(x-.17,1.58,2.40),'orange')
    moved_(n,Matrix.Translation((0,0,-.14)))
    for s in(-1,1): hleg(s,1.00,1.45,.93,0,False,'skirt')
# ---------- shoulder tank cannon, cm ----------
def tank_cannon():
    # smooth launch tube, venturi breech, bright stepped barrel with guide rods
    lathe([(-46,8.2),(46,8.2)],m='gun',seg=56,bevel=.3); lathe([(-74,10.8),(-72,11.2),(-62,9.6),(-54,8.6),(-46,8.4),(-46,7),(-60,7.4),(-73,9.8)],m='dark',seg=56,closed=True,bevel=0)
    for y in(-56,-50): tube(9.2,8,2.2,(0,y,0),m='steel',seg=56,bevel=.15)
    for k in range(12): box((1.0,3.2,1.6),(8.7*cos(k*pi/6),-52.6,8.7*sin(k*pi/6)),'dark',(0,-30*k,0),bevel=.15)
    tube(8.45,8,1.6,(0,-43,0),m='yellow',seg=56,bevel=0); tube(8.45,8,1.6,(0,41,0),m='yellow',seg=56,bevel=0)
    lathe([(0,8.6),(3,8.6),(5,7.2),(26,6.8),(28,5.6),(44,5.3)],(0,46,0),m='steel',seg=52,bevel=.15); [box((20,2.4,1.5),(0,54+4.2*i,0),'dark',bevel=.2) for i in range(4)]
    for s in(-1,1): cyl(.95,38,(s*7.6,44,4.6),m='steel',seg=18); cyl(.95,38,(s*7.6,44,-4.6),m='steel',seg=18)
    box((18.4,3,12.4),(0,74,0),'gun',bevel=.6); muzzle('baffle',89,0,5.4,19)
    # flat-sided receiver clamped round the tube
    P=[(-30,-8.5),(-34,-4.5),(-34,7.5),(-30,11.2),(26,11.2),(34,6.5),(34,-4.5),(29,-8.5)]
    prism(P,20.4,m='armor',bevel=.45)
    for s in(-1,1):
        plate([(-29,3.4),(-29,8.8),(4,8.8),(8,5.2),(8,3.4)],10.2,s,.5,'gun',.35); text('DELIVERER',2.5,(s*10.75,-19.5,6.1),AXS(s),depth=.03); box((.12,11,.5),(s*10.76,-4.5,6.1),'stencil',bevel=0)
        slots(12,2.6,5,3.3,1.5,5,10.2,s,.3,'light',.7); plate([(-29,-6.2),(-29,1.6),(-12,1.6),(-10,-.4),(-10,-6.2)],10.2,s,.5,'light',.35); skull(-19.5,-2.2,4.4,10.76,s,3.0,'dark'); label(-3.6,-2,6.2,10.2,s,.12)
        dots(5,-5.4,4,2,3.0,1.5,10.1,s,.25); latch(23,-5.8,3.4,10.2,s); latch(-32,-2,2.4,10.2,s) if False else None
        bolts([(s*10.4,y,z) for y,z in((-31.6,6.6),(28.4,-6),(31,4.6))],.62,AXS(s)); seam([(s*10.25,10,-8),(s*10.25,10,11)],.10)
    # loading port with a chambered shell showing
    box((.5,15,5),(10.25,-1,0),'dark',bevel=0) if False else None
    box((9,24,1.0),(0,-12,11.4),'gun',bevel=.3); rail(-26,-2,11.6,4.4,m='dark')
    # low sight on the left
    prism([(4,12),(22,12),(24,13.6),(24,17),(21,18.6),(6,18.6),(4,17)],6.4,-3.2,'dark',bevel=.5); tube(2.5,2.0,3,(-3.2,23,15.4),m='gun',seg=32); lathe([(0,2.0),(.3,0)],(-3.2,25,15.4),m='glass',seg=24,bevel=0); box((3.6,1.4,3.4),(-3.2,3.6,15.4),'rubber',bevel=.5); box((.3,5,1.2),(.2,13,16),'stencil',bevel=0)
    loop((4,-4,11),(4,20,11),(0,0,6.5),.9,'dark')
    # underside: rail, trapezoid shoulder hoop, raked ribbed grip, fore grip
    box((6,56,2.2),(0,0,-9.6),'dark',bevel=.35); vents(11,(0,-20,-10.9),(0,4.6,0),(6.4,1.8,.8),'gun')
    o=prism([(-40,-8),(-10,-8),(-13,-20),(-18,-23.6),(-31,-23.6),(-37,-19)],5.2,m='armor',bevel=.5); cut(o,prism([(-34.5,-11),(-14,-11),(-16.6,-18.4),(-19.4,-20.4),(-29.6,-20.4),(-32.8,-17.6)],9,m='armor',bevel=0)); prism([(-37,-20.6),(-31.4,-24.8),(-17.6,-24.8),(-13.4,-21.6),(-13.8,-20.6),(-18,-23.6),(-31,-23.6),(-36.6,-19.6)],6.6,m='rubber',bevel=.4)
    def grip(y,h,lean,m='gun'):
        n=len(PARTS); prism([(-2.7,0),(2.7,0),(2.5,-h*.5),(2.9,-h),(-2.4,-h),(-2.9,-h*.6)],4.0,m=m,bevel=.7,seg=3); [box((4.3,4.4,.5),(0,0,-2.4-1.35*i),'dark',(12,0,0),bevel=.1) for i in range(int((h-4)/1.35))]
        M=Matrix.Translation((0,y,-10.5))@Matrix.Rotation(-R(lean),4,'X')
        for q in PARTS[n:]: q.matrix_world=M@q.matrix_world
    grip(3,13.5,20); guard(8.6,-10.4,8,5,1.6,.5); strut((0,8,-10.5),(0,7.2,-14),.45,'steel',10); grip(31,12.5,0); box((6.6,9,2),(0,31,-10.6),'gun',bevel=.4)
    # one shell clipped below the breech
    for y in(-30,): pass
    n=len(PARTS); shell(40,3.9,(0,0,0),'y','light','yellow',seg=40); M=Matrix.Translation((13.6,-34,-9.5))
    for q in PARTS[n:]: q.matrix_world=M@q.matrix_world
    for y in(-28,-14): tube(4.5,3.9,2.4,(13.6,y,-9.5),m='dark',seg=40,bevel=.15); box((4,2.4,3.2),(10.2,y,-7.4),'dark',bevel=.3)
# ---------- twin-gun tank on the Bastion's lines, m ----------
def se_barrel(x,z,y,l,r,kind='crown',ml=4.4,sleeve='octo'):
    lathe([(0,r*1.7),(.5,r*1.7),(.62,r*1.28),(l,r*1.02)],(x,y,z),m='gun',seg=44,bevel=0)
    if sleeve=='octo': lathe([(0,r*1.2),(0,r*1.75),(l*.13,r*1.75),(l*.13+.05,r*1.1)],(x,y+l*.46,z),m='armor',seg=8,bevel=.012)
    elif sleeve=='round': lathe([(0,r*1.15),(.05,r*1.55),(l*.17,r*1.55),(l*.17+.06,r*1.1)],(x,y+l*.40,z),m='gun',seg=40,bevel=0); tube(r*1.6,r*1.3,.05,(x,y+l*.44,z),m='steel',seg=40,bevel=0)
    elif sleeve=='clad':
        for a in(.20,.42,.64): lathe([(0,r*1.2),(0,r*1.62),(l*.19,r*1.5),(l*.19,r*1.1)],(x,y+l*a,z),m='armor',seg=12,bevel=.01)
    tube(r*1.24,r,.045,(x,y+l*.90,z),m='yellow',seg=44,bevel=0); muzzle(kind,y+l*.95,z,r,r*ml,x)
def octo(x,y,z,r,l,m='gun',bevel=.018,r2=None):
    n=len(PARTS); lathe([(0,r),(l,r2 or r)],(0,0,0),m=m,seg=8,bevel=bevel); o=PARTS[-1]; o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(pi/8,4,'Y')@o.matrix_world; return o
def se_hull(y0=-4.0,y1=3.9,w=4.1,deck=1.58):
    r=.42; tw=.70; xt=w/2-tw/2-.06
    for s in(-1,1): track(y0+.62,y1-.72,r,s*xt,tw,.48,.19,wheels=8)
    prism([(y0+.18,.52),(y1-1.0,.42),(y1-.12,.98),(y1-.30,1.10),(y0+.12,1.32)],w-2*tw-.20,m='dark',bevel=.02)
    prism([(y0,1.10),(y0,deck-.04),(y0+.10,deck),(y1-1.62,deck),(y1-.10,1.20),(y1-.10,1.06),(y1-.5,1.02)],w-.26,m='gun',bevel=.02)
    slope((0,y1-.85,1.405),(w-1.62,1.30,.05),-14.4,'armor',.014); slope((0,y1-.32,1.292),(w-1.70,.05,.03),-14.4,'yellow',0)
    box((w-1.8,.10,.34),(0,y1-.20,.86),'gun',(-32,0,0),bevel=.014); [box((.10,.08,.16),(x,y1-.12,.90),'steel',bevel=.015) for x in(-.95,-.60,.60,.95)]
    for s in(-1,1):
        X=w/2
        # upper sponson wall and lower skirt: long flat panels, hairline gaps, yellow line between
        ys=[y0+.02,-2.55,-1.15,.25,1.65,y1-.95]
        for a,b in zip(ys,ys[1:]):
            prism([(a+.012,1.00),(b-.012,1.00),(b-.012,deck+.03),(a+.012,deck+.03)],.09,s*(X-.045),'armor',bevel=.012); prism([(a+.012,.50),(b-.012,.50),(b-.012,.93),(a+.012,.93)],.06,s*(X-.03),'armor',bevel=.010)
            bolts([(s*(X+.004),y,z) for y in(a+.09,b-.09) for z in(1.07,deck-.05)],.018,AXS(s)); box((.05,.04,.12),(s*X,(a+b)/2+.3,1.30),'dark',bevel=.008)
        prism([(ys[-1]+.012,1.00),(y1-.55,1.00),(y1-.55,1.20),(ys[-1]+.40,deck+.03),(ys[-1]+.012,deck+.03)],.09,s*(X-.045),'armor',bevel=.012); prism([(ys[-1]+.012,.93),(ys[-1]+.012,.50),(ys[-1]+.12,.50),(ys[-1]+.46,.93)],.06,s*(X-.03),'armor',bevel=.010)
        box((.03,ys[-1]-y0+.3,.030),(s*(X-.005),(ys[-1]+y0)/2+.15,.965),'yellow',bevel=0)
        # pale fender blocks with lamps and mud flaps
        prism([(y1-.95,1.02),(y1-.02,.96),(y1+.06,1.04),(y1+.06,1.26),(y1-.06,1.36),(y1-.95,1.50)],.74,s*(X-.39),'light',bevel=.018); box((.62,.03,.30),(s*(X-.39),y1-.02,.84),'rubber',bevel=.01); box((.30,.03,.075),(s*(X-.52),y1+.065,1.15),'white',bevel=.01); [box((.03,.03,.10),(s*(X-.39)+k*.29,y1+.065,1.15),'dark',bevel=.005) for k in(-1,1)]
        prism([(y0-.02,1.02),(y0+.5,1.02),(y0+.5,deck),(y0-.02,1.40)],.74,s*(X-.39),'light',bevel=.018); box((.20,.03,.08),(s*(X-.30),y0-.03,1.20),'redglow',bevel=.01)
        for a in(y0+.75,y1-2.75): loop((s*(X-.13),a,deck+.02),(s*(X-.13),a+.85,deck+.02),(0,0,.10),.018,'yellow')
        for a in(-2.2,.9): box((.10,.10,.07),(s*(X-.10),a,deck+.05),'steel',bevel=.012)
    for s in(-1,1): box((.82,.92,.04),(s*.52,y0+.80,deck+.015),'armor',bevel=.012); vents(8,(s*.52,y0+.46,deck+.045),(0,.095,0),(.70,.05,.03),'dark',(30,0,0))
    vents(9,(0,y0+.02,.74),(0,0,.065),(1.9,.04,.03),'dark'); return deck
def siege_tank():
    d=se_hull(); cyl(1.30,.10,(0,-.55,d-.02),'z','dark',60)
    B=[(-1.42,-2.75),(1.42,-2.75),(1.72,-2.35),(1.72,.25),(1.24,1.30),(-1.24,1.30),(-1.72,.25),(-1.72,-2.35)]
    plan(B,.40,'armor',(0,0,d+.08),bevel=.018,top=1.0); plan([(x*.985,y*.985) for x,y in B],.035,'dark',(0,0,d+.47),bevel=0)
    # upper half: two pale slabs falling to the front, dark centre well with the gun shields
    for s in(-1,1):
        o=prism([(-2.70,d+.50),(1.24,d+.50),(1.18,d+.56),(-.35,d+.98),(-2.55,d+1.00),(-2.70,d+.88)],.78,s*1.16,'light',bevel=.018)
        seam([(s*.80,.30,d+.81),(s*1.53,.30,d+.81)],.008); seam([(s*1.16,-.35,d+.985),(s*1.16,1.10,d+.585)],.008); box((.05,.10,.03),(s*1.0,.0,d+.895),'dark',(-15,0,0),bevel=0); box((.05,.10,.03),(s*1.36,.0,d+.895),'dark',(-15,0,0),bevel=0)
        # corner chamfer slab, side panels, bins
        o=box((.80,.10,.50),(0,0,0),'armor',bevel=.016); o.matrix_world=Matrix.Translation((s*1.52,.80,d+.30))@Matrix.Rotation(-s*R(65),4,'Z')
        for a,b in((-2.3,-1.3),(-1.26,-.50),(-.46,.20)): plate([(a,d+.13),(b,d+.13),(b,d+.44),(a,d+.44)],1.72,s,.05,'armor',.0,.012)
        text('07',.30,(s*1.775,-.88,d+.285),AXS(s),depth=.005); label(-.12,d+.30,.16,1.77,s,.006); skull(-1.55,d+.29,.24,1.775,s,.26)
        for a in(-2.05,-1.45): prism([(a,d+.54),(a+.52,d+.54),(a+.52,d+.86),(a+.44,d+.94),(a+.08,d+.94),(a,d+.86)],.30,s*1.62,'dark',bevel=.03,seg=3); box((.02,.30,.03),(s*1.775,a+.26,d+.74),'gun',bevel=.005)
        loop((s*1.40,-2.45,d+1.0),(s*1.40,-1.55,d+1.0),(0,0,.10),.018,'yellow'); loop((s*1.40,-1.2,d+1.0),(s*1.40,-.6,d+1.0),(0,0,.10),.018,'yellow')
        for i in range(4): cyl(.05,.22,(s*(1.62+.07*(i%2)),.02-.13*i,d+.62),'y','dark',18,rot=(28,0,-s*42)) 
    prism([(-2.72,d+.48),(1.10,d+.48),(1.06,d+.62),(-.35,d+.92),(-2.60,d+.94)],1.56,m='gun',bevel=.016)
    prism([(.60,d+.02),(1.50,d+.06),(1.62,d+.16),(1.62,d+.62),(1.44,d+.76),(.60,d+.80)],1.96,m='gun',bevel=.02)
    for s in(-1,1):
        x=s*.50; octo(x,1.58,d+.40,.42,.10,'light',.014); octo(x,1.66,d+.40,.355,.09,'gun',.012); octo(x,1.73,d+.40,.27,.16,'dark',.012,.21); [bolt((x+.375*cos(k*pi/4),1.685,d+.40+.375*sin(k*pi/4)),.020,'y') for k in range(8)]
        se_barrel(x,d+.40,1.86,3.9,.105,'crown',2.2,'round')
    # roof
    z=d+.95
    for x,y,r in((-.42,-1.05,.31),(.42,-1.35,.27)): lathe([(0,r*1.12),(.04,r*1.12),(.05,r),(.09,r*.97),(.10,0)],(x,y,z-.02),'z','armor',44,bevel=0); loop((x-r*.4,y,z+.07),(x+r*.4,y,z+.07),(0,0,.05),.013,'steel')
    prism([(-.35,z),(.12,z-.06),(.16,z+.10),(.10,z+.28),(-.35,z+.28)],.44,.40,'gun',bevel=.016); box((.30,.03,.13),(.40,.135,z+.14),'glass',bevel=.005); box((.06,.02,.06),(.52,.155,z+.14),'redglow',bevel=.004)
    x,y=-.42,-.55; cyl(.045,.24,(x,y,z-.02),'z','steel',18); box((.12,.55,.15),(x,y,z+.30),'dark',bevel=.012); tube(.040,.026,.52,(x,y+.27,z+.31),m='dark',seg=20,bevel=0); cyl(.022,.98,(x,y+.27,z+.31),m='steel',seg=16); box((.16,.26,.20),(x-.15,y+.02,z+.27),'armor',bevel=.012); prism([(-.34,z+.12),(-.30,z+.12),(-.36,z+.52),(-.40,z+.52)],.56,x,'armor',bevel=.01)
    for s in(-1,1): strut((s*1.10,-2.5,z),(s*1.12,-2.64,z+.85),.010,'steel',8); cyl(.04,.09,(s*1.10,-2.5,z),'z','dark',16)
    prism([(-3.20,d+.16),(-2.72,d+.12),(-2.72,d+.78),(-3.12,d+.78),(-3.20,d+.70)],2.3,m='dark',bevel=.02); vents(3,(0,-3.205,d+.32),(0,0,.14),(2.0,.03,.05),'gun'); text('SUPER EARTH',.17,(0,-3.225,d+.53),'-y',depth=.005) if False else None
    # rear recoil braces
    for s in(-1,1):
        prism([(-3.96,1.20),(-3.86,.94),(-4.62,.16),(-4.76,.26)],.18,s*1.0,'armor',bevel=.014); strut((s*1.0,-3.96,.70),(s*1.0,-4.52,.36),.045,'steel',18); plan([(-.38,-.18),(.38,-.18),(.44,.0),(.38,.22),(-.38,.22),(-.44,.0)],.09,'gun',(s*1.0,-4.74,.0),bevel=.014); prism([(-4.90,-.02),(-4.85,-.02),(-4.82,.32),(-4.87,.32)],.70,s*1.0,'dark',bevel=.008); box((.5,.02,.05),(s*1.0,-4.875,.24),'yellow',bevel=0)
# ---------- siege gun on the Anti-Tank Emplacement's lines, m ----------
def siege_gun():
    # sled feet, base disc, turntable
    for k in range(4):
        a=pi/4+k*pi/2; n=len(PARTS); plan([(-.17,.55),(.17,.55),(.17,1.72),(.10,1.84),(-.10,1.84),(-.17,1.72)],.09,'light',(0,0,.05),bevel=.012); box((.24,.60,.03),(0,1.26,.15),'gun',bevel=.006); [box((.36,.05,.05),(0,y,.03),'dark',bevel=.006) for y in(.8,1.2,1.6)]; box((.30,.12,.13),(0,.66,.11),'dark',bevel=.012); cyl(.045,.16,(0,1.68,.10),'z','steel',18); box((.20,.05,.012),(0,1.48,.17),'yellow',bevel=0)
        M=Matrix.Rotation(a,4,'Z')
        for o in PARTS[n:]: o.matrix_world=M@o.matrix_world
    lathe([(0,.80),(.10,.84),(.16,.80),(.20,.70)],(0,0,.02),'z','gun',60,bevel=.008); lathe([(0,.70),(.05,.72),(.10,.70),(.10,0)],(0,0,.21),'z','armor',60,bevel=.006); [bolt((.63*cos(k*pi/8),.63*sin(k*pi/8),.31),.016,'z') for k in range(16)]
    # cradle column, open in the middle where the shell lift runs
    for s in(-1,1):
        prism([(-.40,.30),(.52,.30),(.54,.44),(.34,.62),(.30,1.16),(.18,1.46),(-.10,1.50),(-.22,1.36),(-.24,.72),(-.40,.50)],.10,s*.30,'gun',bevel=.014); plate([(-.12,.60),(-.14,1.10),(.18,1.10),(.22,.60)],.35,s,.02,'light',.012); text('CAUTION',.055,(s*.373,.03,1.02),AXS(s),'dark',depth=.002); skull(.03,.80,.13,.373,s,0,'dark')
        for i in range(5): prism([(.225+.004*i,.68+i*.09),(.33-.004*i,.72+i*.09),(.33-.004*i,.765+i*.09),(.225+.004*i,.725+i*.09)],.008,s*.352,'yellow',bevel=0)
        cyl(.13,.09,(s*.35 if s>0 else -.44,.04,1.36),'x','steel',36); cyl(.07,.13,(s*.35 if s>0 else -.48,.04,1.36),'x','dark',28)
    box((.52,.62,.12),(0,.06,.36),'dark',bevel=.014); shell(.62,.055,(-.0,-.42,.62),'y','red','yellow',seg=28); box((.16,.50,.03),(0,-.10,.55),'steel',bevel=.005)
    n=len(PARTS)
    prism([(-.92,-.15),(.34,-.15),(.42,-.08),(.42,.13),(.30,.22),(-.80,.22),(-.92,.12)],.40,m='armor',bevel=.018)
    for s in(-1,1): plate([(-.80,-.07),(-.80,.14),(.16,.14),(.28,.05),(.28,-.07)],.20,s,.018,'gun',.012); slots(-.72,-.02,4,.075,.032,.10,.218,s,.005,'light'); skull(.05,.035,.12,.22,s); label(-.28,.03,.10,.218,s,.004); latch(-.86,.0,.05,.20,s)
    lathe([(0,.165),(.26,.165),(.30,.135),(2.70,.105)],(0,.42,0),m='gun',seg=52,bevel=0); tube(.172,.15,.04,(0,.60,0),m='yellow',seg=52,bevel=0); tube(.124,.10,.04,(0,2.92,0),m='yellow',seg=52,bevel=0); muzzle('discs',3.06,0,.105,.46)
    box((.09,1.9,.06),(0,1.45,-.165),'dark',bevel=.01); vents(11,(0,.70,-.20),(0,.15,0),(.12,.05,.03),'gun'); cyl(.05,1.0,(0,-.30,.265),m='dark',seg=24); cyl(.03,.60,(0,.68,.265),m='steel',seg=20); box((.10,.08,.16),(0,1.25,.20),'gun',bevel=.01); lathe([(0,.075),(.10,.075),(.12,.05)],(0,-.42,.265),m='steel',seg=28)
    lathe([(0,.14),(.10,.14),(.13,.11)],(0,-1.04,.02),m='steel',seg=40); box((.30,.07,.32),(0,-1.02,.02),'dark',bevel=.012)
    M=Matrix.Translation((0,.04,1.38))@Matrix.Rotation(R(10),4,'X')
    for o in PARTS[n:]:
        for k in o.modifiers:
            if k.type=='BOOLEAN': k.object.matrix_world=M@k.object.matrix_world
        o.matrix_world=M@o.matrix_world
    # split shield, pale inner plates
    for s in(-1,1):
        o=prism([(-.44,-.50),(.34,-.50),(.46,-.36),(.46,.40),(.30,.56),(-.36,.56),(-.44,.46)],.04,0,'armor',bevel=.012); Q=Matrix.Translation((s*.74,.50,1.42))@Matrix.Rotation(-s*R(18),4,'Z')@Matrix.Rotation(R(12),4,'X')@Matrix.Rotation(-pi/2*s,4,'Z'); o.matrix_world=Q
        o=prism([(-.32,-.36),(.24,-.36),(.32,-.26),(.32,.16),(.22,.26),(-.32,.26)],.03,0,'gun',bevel=.008); o.matrix_world=Q@Matrix.Translation((-.034*s*s if s>0 else .034,0,0)); 
        for g in(lambda:skull(0,0,.24,.0,-s),lambda:label(.18,-.27,.13,.0,-s,.004),lambda:text('KEEP CLEAR',.05,(0,-.05,-.27),AXS(-s),depth=.003),lambda:[box((.012,.20,.018),(0,y,-.42),'dark',bevel=0) for y in(-.25,.05)],lambda:slots(-.30,.34,5,.075,.032,.09,.0,-s,.004,'light')):
            n=len(PARTS); g()
            F=Matrix.Translation((-.052*s,0,0))
            for q in PARTS[n:]: q.matrix_world=Q@F@Matrix.Identity(4)@q.matrix_world
        o=box((.05,.72,.03),(0,0,0),'yellow',bevel=0); o.matrix_world=Q@Matrix.Translation((0,-.02,.50)); strut((s*.42,.30,1.18),(s*.72,.48,1.36),.028,'steel',14)
    # gunner's seat on an arm, side sight, controls, ammo bin
    x=-.86; prism([(-1.02,.44),(-.40,.36),(-.40,.48),(-1.02,.56)],.16,-.50,'gun',bevel=.012); box((.52,.14,.10),(-.66,-.86,.52),'gun',bevel=.012); cyl(.06,.26,(x,-.86,.50),'z','steel',22); box((.42,.44,.06),(x,-.84,.79),'dark',bevel=.02); box((.38,.38,.05),(x,-.83,.835),'cloth',bevel=.02,seg=3); prism([(-1.08,.80),(-1.00,.80),(-1.10,1.38),(-1.18,1.38)],.40,x,'armor',bevel=.016); prism([(-1.03,.88),(-.98,.88),(-1.07,1.32),(-1.11,1.32)],.32,x,'cloth',bevel=.015)
    for t in(-1,1): beam((x+t*.23,-1.10,1.06),(x+t*.23,-.66,1.04),.05,.05,'dark',.01)
    beam((x,-.58,.78),(x,-.26,.36),.26,.03,'gun',.008); box((.30,.22,.03),(x,-.18,.34),'dark',bevel=.006); beam((-.24,-.20,1.52),(x+.10,-.32,1.50),.06,.05,'dark',.01); prism([(-.42,1.40),(-.12,1.40),(-.08,1.46),(-.08,1.62),(-.16,1.68),(-.42,1.66)],.20,x+.06,'gun',bevel=.014); box((.12,.02,.10),(x+.06,-.075,1.54),'glass',bevel=.004); box((.13,.03,.09),(x+.06,-.435,1.54),'orange',bevel=.004)
    for t in(-1,1): strut((x+.06+t*.09,-.36,1.38),(x+.06+t*.13,-.48,1.24),.018,'rubber',12)
    x=.70; box((.40,.70,.40),(x,-.52,.54),'armor',bevel=.016); plate([(-.80,.42),(-.80,.66),(-.28,.66),(-.24,.60),(-.24,.42)],x+.20,1,.015,'light',.01); text('120',.13,(x+.219,-.60,.54),'x','dark',depth=.002); label(-.33,.54,.10,x+.215,1,.003)
    for i in range(3): lathe([(0,.055),(.04,.055),(.05,.045),(.22,.012),(.24,0)],(x-.12+.12*i,-.42,.74),'z','light',24,bevel=0); tube(.057,.05,.02,(x-.12+.12*i,-.42,.76),'z','yellow',24,bevel=0); lathe([(0,.055),(.04,.055),(.05,.045),(.22,.012),(.24,0)],(x-.12+.12*i,-.64,.74),'z','light',24,bevel=0)
V=dict(az=58,el=8,lens=65)
MODELS={'mech_minigun':dict(fn=mech_minigun,unit=1.12,bevel=.012,view=V),'mech_howitzer':dict(fn=mech_howitzer,unit=1.12,bevel=.012,view=dict(V,az=46)),'mech_flame':dict(fn=mech_flame,unit=1.12,bevel=.012,view=V),
 'tank_cannon':dict(fn=tank_cannon,unit=.01,bevel=.3,view=dict(az=22,el=12,lens=80)),'siege_tank':dict(fn=siege_tank,unit=1,bevel=.012,view=dict(az=52,el=15,lens=60)),'siege_gun':dict(fn=siege_gun,unit=1,bevel=.01,view=dict(az=28,el=14,lens=65))}
