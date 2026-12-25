from kit import *
def hull(y0,y1,w,wt,h,deck=1.55,nose=1.25,track_w=.72):
    """tank lower hull, tracks, skirts, deck. metres. returns deck height"""
    r=.44; zc=.50; xt=w/2-track_w/2
    for s in(-1,1): track(y0+.55,y1-.70,r,s*xt,track_w,zc,.17,wheels=7)
    prism([(y0+.15,.55),(y1-.9,.42),(y1-.05,.95),(y1-.75,1.32),(y0+.10,1.32)],w-2*track_w-.06,m='gun',bevel=.04)
    # fenders + sloped side armour
    for s in(-1,1):
        prism([(y0-.05,1.06),(y1-.35,1.06),(y1+.10,.92),(y1+.12,1.0),(y1-.45,1.26),(y0-.05,1.26)],track_w+.10,s*xt,'gun',bevel=.03)
        n=6; L=(y1-y0-.75)/n
        for i in range(n):
            a=y0+.12+i*L; prism([(a+.02,.52),(a+L-.02,.52),(a+L-.02,1.16),(a+.02,1.16)],.09,s*(w/2+.07),'armor',bevel=.025)
            prism([(a+.10,.44),(a+L-.10,.44),(a+L-.06,.55),(a+.06,.55)],.05,s*(w/2+.06),'rubber',bevel=.01)
            box((.02,L-.05,.034),(s*(w/2+.118),a+L/2,.63),'yellow',bevel=0)   # thin line, as on the game's tank
            for y in(a+.10,a+L-.10): bolt((s*(w/2+.115),y,1.06),.028,'x' if s>0 else '-x')
    # glacis and upper deck
    prism([(y0+.05,1.22),(y1-.55,1.22),(y1-1.35,deck),(y0+.30,deck),(y0+.02,1.42)],w-.12,m='armor',bevel=.05)
    # tow hooks, lights, front spare links
    for s in(-1,1):
        box((.34,.16,.20),(s*(w/2-.42),y1-.62,1.33),'dark',(18,0,0)); box((.26,.05,.11),(s*(w/2-.42),y1-.53,1.35),'white',(18,0,0),bevel=.01)
        tube(.10,.055,.07,(s*.62,y1-.20,.86),'x','steel',seg=20)
    for i in range(6): box((.17,.10,.42),(-.52+i*.208,y1-.93,1.42),'dark',(-67,0,0),bevel=.02)
    for s in(-1,1):   # yellow grab rails along the deck edge
        for a,b in ((y0+.45,y0+1.25),(y1-2.75,y1-1.75)):
            x=s*(w/2-.13); strut((x,a,deck+.10),(x,b,deck+.10),.020,'yellow',10); [strut((x,y,deck-.03),(x,y,deck+.10),.020,'yellow',10) for y in(a,b)]
    # engine deck
    for s in(-1,1):
        box((.78,.95,.06),(s*.55,y0+.86,deck+.02),'gun',bevel=.02); vents(7,(s*.55,y0+.50,deck+.055),(0,.12,0),(.68,.07,.05),'dark',(35,0,0))
        tube(.13,.095,.55,(s*(w/2-.40),y0-.12,1.52),'y','burnt',seg=24); box((.36,.42,.30),(s*(w/2-.40),y0+.42,1.50),'gun')
    prism([(y0-.02,.62),(y0+.12,.55),(y0+.12,1.30),(y0-.02,1.28)],w-2*track_w-.1,m='gun',bevel=.03)
    for s in(-1,1): box((.16,.05,.10),(s*1.45,y0-.03,1.16),'redglow',bevel=.01)
    return deck
def big_gun(x,z,y,l,r,ang=0,m='gun',br=True):
    """tank barrel with thermal sleeves and bore evacuator"""
    o0=len(PARTS)
    lathe([(0,r*1.55),(.42,r*1.55),(.55,r*1.2),(l*.50,r*1.08),(l,r*.95)],(x,y,z),m=m,seg=40,bevel=.01)
    for k in(.30,.40,.62,.72): lathe([(0,r*1.1),(0,r*1.27),(l*.075,r*1.25),(l*.075,r*1.05)],(x,y+l*k,z),m='armor',seg=40,closed=True,bevel=.006)
    lathe([(0,r*1.1),(.05,r*1.62),(l*.09,r*1.62),(l*.09+.05,r*1.0)],(x,y+l*.50,z),m='gun',seg=40,bevel=.01)
    lathe([(0,r*1.0),(0,r*1.16),(.07,r*1.16),(.07,r*1.0)],(x,y+l*.90,z),m='yellow',seg=40,closed=True,bevel=.004)
    if br: brake(y+l*.93,z,r*1.32,r*4.6,'dark',3,x)
    return PARTS[o0:]
def hatch_round(x,y,z,r,m='gun'):
    lathe([(0,r*1.15),(.05,r*1.15),(.07,r),(.11,r*.96),(.13,r*.6),(.13,0)],(x,y,z),'z',m,36,bevel=.008); box((.05,r*1.0,.05),(x,y,z+.15),'steel',bevel=.012)
    for k in range(6): a=k*pi/3; box((.13,.08,.09),(x+r*1.32*cos(a),y+r*1.32*sin(a),z+.03),'dark',(0,0,math.degrees(a)+90),bevel=.012)
def mg(x,y,z,l=1.0):
    box((.13,.50,.16),(x,y,z),'dark',bevel=.02); cyl(.028,l,(x,y+.2,z+.01),m='gun',seg=16,bevel=0); tube(.05,.034,l*.55,(x,y+.25,z+.01),m='dark',seg=18,bevel=.004); box((.16,.24,.20),(x-.14,y+.02,z-.02),'armor',bevel=.02); cyl(.05,.22,(x,y,z-.26),'z','steel',seg=16)
    for s in(-1,1): beam((x+s*.05,y-.25,z),(x+s*.07,y-.38,z+.03),.03,.03,'rubber')
def siege_tank():
    """twin-cannon siege tank"""
    d=hull(-3.55,3.65,4.1,0,0,deck=1.60)
    cyl(1.30,.12,(0,-.15,d-.02),'z','dark',seg=56)
    # turret: wide faceted wedge
    T=[(-1.62,-1.75),(-1.05,-2.15),(1.05,-2.15),(1.62,-1.75),(1.78,.35),(1.12,1.50),(-1.12,1.50),(-1.78,.35)]
    plan(T,.40,'armor',(0,-.05,d+.10),bevel=.05); plan(T,.44,'armor',(0,-.05,d+.52),bevel=.05,top=.84)
    plan([(x*.97,y*.97) for x,y in T],.06,'dark',(0,-.05,d+.48),bevel=0)
    # applique cheek slabs with gaps
    for s in(-1,1):
        o=box((1.18,.16,.62),(0,0,0),'gun',bevel=.03); o.matrix_world=Matrix.Translation((s*1.50,.99,d+.42))@Matrix.Rotation(-s*R(60),4,'Z')@Matrix.Rotation(R(8),4,'X')
        for i in range(3): box((.12,.60,.52),(s*(1.80-.02*i),-.12-.66*i,d+.42),'gun',(0,-s*5,s*(-5)),bevel=.03)
        text('07',.46,(s*1.862,-.78,d+.42),'x' if s>0 else '-x',rot=(0,-s*5,s*-5),depth=.012)
        for i in range(3): text(('0','7','1')[i] if s>0 else ('1','7','0')[::-1][i],.36,(s*1.885-s*.02*i,-.12-.66*i,d+.42),'x' if s>0 else '-x',rot=(0,0,s*-5),depth=.012) if False else None
        # smoke launchers
        for i in range(4): cyl(.055,.24,(s*(1.40+.10*(i%2)),.66-.16*i,d+.98),'y','dark',seg=18,rot=(30,0,-s*50))
        box((.30,.75,.08),(s*1.42,.42,d+.92),'gun',bevel=.02)
    # mantlet: one heavy block, two guns
    prism([(1.15,d+.12),(1.85,d+.16),(2.02,d+.32),(2.02,d+.70),(1.80,d+.90),(1.15,d+.90)],1.95,m='gun',bevel=.05)
    for s in(-1,1):
        cyl(.30,.34,(s*.50,1.90,d+.50),m='dark',seg=40,bevel=.03); big_gun(s*.50,d+.50,2.05,3.75,.125)
        for k in range(8): bolt((s*.50+.255*cos(k*pi/4+.4),2.24,d+.50+.255*sin(k*pi/4+.4)),.028,'y')
    box((.10,.30,.44),(0,2.02,d+.50),'yellow',bevel=.02)
    # recoil spades: rear braces, the drawback you can see
    for s in(-1,1):
        beam((s*1.0,-3.5,1.02),(s*1.0,-4.35,.42),.20,.24,'gun',bevel=.03); prism([(-4.62,.02),(-4.20,.02),(-4.22,.62),(-4.40,.66)],.95,s*1.0,'dark',bevel=.03); strut((s*1.0,-3.52,1.30),(s*1.0,-4.25,.60),.06,'steel')
        stripes(-.44,.44,.10,.24,0,1) if False else None
    # roof: hatches, sight, MG, antennas, bustle rack
    z=d+.96; hatch_round(-.62,-.75,z,.30); hatch_round(.66,-.95,z,.26)
    prism([(.1,z),(.75,z),(.75,z+.34),(.62,z+.42),(.1,z+.42)],.42,.70,'dark',bevel=.03); box((.30,.03,.20),(.70,.765,z+.22),'glass',bevel=.01); box((.09,.05,.09),(.70,.77,z+.22),'redglow',bevel=.01)
    mg(-.62,-.10,z+.42,1.0)
    for s in(-1,1): cyl(.05,.10,(s*1.15,-1.62,z-.04),'z','dark',seg=16); strut((s*1.15,-1.62,z),(s*1.18,-1.85,z+.75),.012,'steel',8)
    for zz in(d+.25,d+.55,d+.85): pipe([(-1.0,-2.20,zz),(-1.0,-2.72,zz),(1.0,-2.72,zz),(1.0,-2.20,zz)],.022,'gun',8)
    for x in(-1,-.33,.33,1): strut((x,-2.72,d+.25),(x,-2.72,d+.85),.022,'gun',8)
    box((.55,.42,.42),(-.62,-2.44,d+.48),'gun',bevel=.03); box((.60,.40,.34),(.05,-2.44,d+.44),'cloth',bevel=.08,seg=3); box((.42,.40,.50),(.66,-2.44,d+.52),'yellow',bevel=.03); text('AP',.20,(.66,-2.65,d+.54),'-y','dark',depth=.01)
    # panel breaks, access plates and lashings on the big flat areas
    zt=d+.965
    for a in ([(-1.2,.55,zt),(1.2,.55,zt)],[(-.05,-1.75,zt),(-.05,.55,zt)],[(.0,-1.35,zt),(1.35,-1.35,zt)]): seam([Vector(p) for p in a],.011)
    hatch((.55,.10,zt+.01),(.62,.44),'z','gun',.022); hatch((-.75,-1.45,zt+.01),(.70,.34),'z','gun',.022); hatch((.0,1.02,zt-.10),(.1,.1),'z') if False else None
    for s in(-1,1):
        zz=d+.012; seam([(s*1.35,-3.1,zz),(s*1.35,2.2,zz)],.010); hatch((s*1.62,-2.55,d+.015),(.40,.80),'z','gun',.024)
        for y in(-1.4,0,1.2): seam([(s*1.35,y,zz),(s*1.98,y,zz)],.010)
        tube(.09,.055,.05,(s*1.05,-1.3,zt),'x','steel',seg=18); tube(.09,.055,.05,(s*.9,.75,zt-.04),'x','steel',seg=18)
        cyl(.045,2.1,(s*1.72,-1.2,d+.07),'y','steel',seg=12); [box((.10,.08,.12),(s*1.72,y,d+.06),'dark',bevel=.012) for y in(-1.0,.7)]
        # glacis: bolt-on plates and unit stripe
        for i in(0,1): o=box((.72,.60,.07),(0,0,0),'gun',bevel=.02); o.matrix_world=Matrix.Translation((s*(.42+.78*i),2.62,1.485))@Matrix.Rotation(R(-25),4,'X')
    o=box((3.4,.12,.03),(0,0,0),'yellow',bevel=0); o.matrix_world=Matrix.Translation((0,2.93,1.375))@Matrix.Rotation(R(-25.4),4,'X')
    text('SUPER EARTH',.17,(0,-3.585,1.02),'-y',depth=.008)
    # hazard chevrons beside the muzzle blast side: front fenders
    for s in(-1,1): stripes(2.0,2.75,.60,.98,s*2.17,5,s,.02) if False else None
MODELS={'siege_tank':dict(fn=siege_tank,unit=1,bevel=.03,view=dict(az=52,el=17,lens=60),drafts=[(52,17),(-125,24)])}
