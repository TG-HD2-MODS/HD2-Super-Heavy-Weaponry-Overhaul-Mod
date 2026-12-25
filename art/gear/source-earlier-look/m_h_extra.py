from kit import *
import random
def armor_set():
    """super heavy armour set on a trooper. metres, ~2.1 m tall. front +Y"""
    for s in(-1,1):
        x=s*.17
        prism([(-.15,0),(.19,0),(.21,.05),(.13,.12),(-.11,.13),(-.16,.06)],.17,x,'dark',bevel=.018); prism([(.06,.02),(.215,.02),(.20,.10),(.08,.15)],.18,x,'gun',bevel=.015)
        cyl(.075,.36,(x,-.02,.12),'z','rubber',28); prism([(.02,.12),(.11,.14),(.13,.42),(.09,.52),(.0,.50)],.17,x,'armor',bevel=.018); prism([(-.12,.16),(-.03,.14),(-.02,.46),(-.11,.44)],.15,x,'gun',bevel=.02); box((.10,.02,.18),(x,.128,.32),'gun',(-4,0,0),bevel=.006)
        prism([(.05,.48),(.15,.50),(.155,.58),(.12,.66),(.04,.64)],.15,x,'armor',bevel=.018); box((.09,.012,.022),(x,.158,.575),'yellow',bevel=.003)
        strut((x,-.02,.50),(s*.13,-.01,.98),.092,'rubber',28); prism([(.02,.64),(.125,.66),(.15,.90),(.08,.98),(.0,.96)],.17,s*.165,'gun',bevel=.02); prism([(-.10,.68),(.05,.66),(.05,.94),(-.09,.94)],.05,s*.265,'gun',bevel=.012); box((.06,.13,.17),(s*.292,-.01,.86),'dark',bevel=.014)
    # hips, belly, chest
    prism([(-.13,.94),(.13,.92),(.15,1.06),(-.14,1.08)],.36,m='dark',bevel=.02); prism([(.08,.80),(.16,.84),(.17,1.02),(.09,1.02)],.15,m='armor',bevel=.015)
    [box((.085,.07,.10),(x,.165,1.02),'cloth',bevel=.016) for x in(-.15,.15)]; [box((.34-.0*i,.27,.055),(0,0,1.11+i*.062),'gun' if i%2 else 'rubber',bevel=.018) for i in range(3)]
    prism([(-.16,1.24),(.10,1.22),(.20,1.30),(.235,1.42),(.20,1.55),(.08,1.63),(-.15,1.63),(-.18,1.5)],.46,m='armor',bevel=.03,seg=3); prism([(.06,1.22),(.19,1.26),(.215,1.34),(.08,1.34)],.36,m='dark',bevel=.015)
    for s in(-1,1): prism([(.12,1.33),(.245,1.36),(.225,1.52),(.10,1.58)],.195,s*.112,'gun',bevel=.02); bolts([(s*.19,.243,1.38),(s*.19,.232,1.50)],.009,'y')
    text('07',.06,(-.115,.247,1.44),'y',rot=(-7,0,0),depth=.003); hose([(.10,.17,1.62),(.21,.27,1.50),(.19,.25,1.30),(.12,.16,1.16)],.016); lathe([(0,.15),(.07,.17),(.12,.135),(.12,.12)],(0,-.01,1.58),'z','dark',40)
    # helmet: squat bucket sunk into a raised collar, slit visor, filter snout
    H=1.64; lathe([(0,.115),(.04,.150),(.15,.160),(.23,.140),(.275,.085),(.29,0)],(0,.0,H),'z','armor',48,bevel=.006)
    prism([(.04,H-.03),(.175,H-.02),(.215,H+.035),(.195,H+.085),(.04,H+.09)],.20,m='gun',bevel=.018); [cyl(.040,.055,(s*.062,.165,H+.03),m='dark',seg=26) for s in(-1,1)]; [cyl(.026,.06,(s*.062,.168,H+.03),m='steel',seg=20) for s in(-1,1)]
    prism([(.05,H+.092),(.178,H+.092),(.174,H+.145),(.05,H+.15)],.245,m='orange',bevel=.01); prism([(.02,H+.148),(.198,H+.140),(.175,H+.195),(.02,H+.235)],.275,m='dark',bevel=.014); prism([(-.15,H+.245),(.12,H+.262),(.08,H+.295),(-.10,H+.292)],.05,m='yellow',bevel=.006)
    [cyl(.055,.035,(s*.145 if s>0 else -.180,-.01,H+.115),'x','gun',30) for s in(-1,1)]; [prism([(-.17,1.55),(.15,1.55),(.19,1.66),(.10,1.70),(-.16,1.74)],.05,s*.185,'gun',bevel=.016) for s in(-1,1)]; box((.34,.05,.16),(0,-.165,1.68),'gun',(-8,0,0),bevel=.016)
    for s in(-1,1):
        # huge layered pauldrons, arms, gauntlets
        cyl(.085,.16,(s*.23 if s>0 else -.39,-.01,1.50),'x','dark',30)
        for i,(w,z,m) in enumerate(((.25,1.60,'armor'),(.23,1.53,'gun'),(.21,1.46,'armor'))):
            o=prism([(-.17+.012*i,-.05),(-.13,.045),(.13,.045),(.17-.012*i,-.05),(.15,-.075),(-.15,-.075)],w,0,m,bevel=.018); o.matrix_world=Matrix.Translation((s*(.375+.022*i),-.01,z))@Matrix.Rotation(s*R(24+8*i),4,'Y')@o.matrix_world
        o=box((.05,.30,.02),(0,0,0),'yellow',bevel=.006); o.matrix_world=Matrix.Translation((s*.455,-.01,1.615))@Matrix.Rotation(s*R(24),4,'Y')
        strut((s*.37,-.01,1.47),(s*.425,-.02,1.20),.062,'rubber',24); beam((s*.392,-.01,1.40),(s*.422,-.02,1.24),.13,.135,'gun',.016); ball(.062,(s*.43,-.02,1.185),'dark',20)
        E=Vector((s*.43,-.02,1.17)); H=Vector((s*.42,.13,.94)); strut(E,H,.052,'rubber',20); beam(E+(H-E)*.10,E+(H-E)*.92,.145,.15,'armor',.02); beam(E+(H-E)*.30+Vector((s*.075,0,0)),E+(H-E)*.8+Vector((s*.075,0,0)),.09,.03,'gun',.01)
        box((.085,.10,.095),(s*.42,.155,.885),'dark',(28,0,0),bevel=.022); [box((.018,.075,.03),(s*.42+(-.03+.02*i),.195,.855),'rubber',(28,0,0),bevel=.007) for i in range(4)]
    # power pack
    prism([(-.33,1.22),(-.17,1.18),(-.17,1.60),(-.27,1.60),(-.33,1.52)],.34,m='gun',bevel=.022); [lathe([(0,.045),(.14,.045),(.14,.034),(.03,.034)],(s*.10,-.26,1.56),'z','burnt',22,rot=(12,0,0)) for s in(-1,1)]; vents(4,(0,-.332,1.30),(0,0,.05),(.20,.02,.022),'dark')
    text('SH',.075,(.0,-.337,1.52),'-y',depth=.003)
    # cape
    bm=bmesh.new(); nx,nz=40,24; g=[[bm.verts.new(((i/nx-.5)*(.46+.30*(j/nz)),-.345-.07*(j/nz)-.022*sin(i*1.05+j*.05)*(.25+j/nz),1.50-1.22*(j/nz)-.02*sin(i*2.3)*(j==nz))) for i in range(nx+1)] for j in range(nz+1)]
    for j in range(nz):
        for i in range(nx): bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    o=_add_cape(bm)
    [cyl(.035,.03,(s*.19,-.345,1.505),'y','yellow',24) for s in(-1,1)]
def _add_cape(bm):
    import kit
    o=kit._add(bm,'cloth',0,angle=180); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.008; return o
def heavy_bug():
    """siege-plated bug. metres. original creature"""
    random.seed(3)
    ball(1.0,(0,-1.7,1.75),'flesh',40,(1.0,1.45,.85)); ball(.95,(0,.35,1.65),'chitin',40,(1.0,1.2,.80)); ball(.55,(0,1.55,1.45),'chitin',32,(1.05,1.1,.8))
    [ball(.10+.09*random.random(),(sx*(.55+.38*random.random()),-2.6+1.7*random.random(),1.35+.5*random.random()),'orange' if i%3==0 else 'flesh',14) for i in range(9) for sx in(-1,1)]
    # overlapping back plates
    for i in range(7):
        y=1.15-i*.62; w=(1.35,1.75,1.95,2.0,1.9,1.6,1.15)[i]; h=(2.10,2.42,2.62,2.72,2.66,2.42,2.05)[i]; n=14; bm=bmesh.new(); rows=[]
        for q,(yy,dz,sc) in enumerate(((y+.42,-.16,.92),(y+.05,.04,1.0),(y-.52,.16,1.04),(y-.55,.02,1.0),(y+.0,-.12,.94),(y+.40,-.28,.88))):
            rows.append([bm.verts.new((w/2*sc*sin(R(-100+200*k/n))*1.0,yy+.10*abs(k-n/2)/n*-1,1.72+(h-1.72+dz)*max(cos(R(-100+200*k/n)),-.25)+(.03 if k%2 else 0))) for k in range(n+1)])
        for q in range(6):
            for k in range(n): bm.faces.new((rows[q][k],rows[q][k+1],rows[(q+1)%6][k+1],rows[(q+1)%6][k]))
        bm.faces.new([r[0] for r in rows]); bm.faces.new([r[-1] for r in rows]); import kit; kit._add(bm,'shell',.02,angle=35)
        hose([tuple(rows[2][k].co) if False else (w/2*1.06*sin(R(-100+200*k/14)),y-.53-.10*abs(k-7)/14,1.72+(h-1.72+.17)*max(cos(R(-100+200*k/14)),-.25)) for k in range(0,15,1)],.045,'chitin',res=3)
        [strut((sx*w*.50,y-.35,1.95),(sx*w*.66,y-.78,2.02),.10,'bone',12,.008) for sx in(-1,1)]
        for sx in(-1,0,1): strut((sx*w*.30,y-.35,h-.02-abs(sx)*.22),(sx*w*.38,y-.72,h+.30-abs(sx)*.22),.09,'bone',12,.008)
    # head shield, horn, mandibles, eyes
    prism([(1.3,1.55),(1.9,1.20),(2.55,1.25),(2.45,1.62),(1.8,2.25),(1.2,2.45)],1.25,m='shell',bevel=.10,seg=3)
    for s in(-1,1):
        prism([(1.2,1.6),(2.1,1.35),(2.0,1.9),(1.2,2.7)],.22,s*.72,'chitin',bevel=.07); strut((s*.62,2.05,2.0),(s*1.05,2.95,2.75),.17,'bone',18,.015); strut((s*.35,2.3,1.22),(s*.55,2.95,1.0),.13,'chitin',14,.08); strut((s*.55,2.93,1.02),(s*.18,3.45,.92),.09,'bone',14,.01)
        [ball(.06,(s*(.40+.13*i),2.38-.12*i,1.64+.09*i),'orange',14) for i in range(3)]
    strut((0,2.05,2.05),(0,3.25,2.85),.24,'bone',20,.02); [strut((x,2.45,1.30),(x*1.1,2.72,1.05),.035,'bone',10,.004) for x in(-.3,-.18,-.06,.06,.18,.3)]
    # legs: two huge armoured front, four behind
    for s in(-1,1):
        for y,k,f in((1.0,1.35,.8),(-.35,1.0,.0),(-1.7,1.0,-.9)):
            A=Vector((s*.75,y,1.6)); K=Vector((s*(1.55+.15*k),y+f*.45,2.05+.25*(k>1))); T=Vector((s*(1.85+.2*k),y+f*.95,.85)); F=Vector((s*(1.75+.25*k),y+f*1.25,0))
            strut(A,K,.20*k,'chitin',18,.17*k); ball(.20*k,K,'flesh',18); strut(K,T,.20*k,'chitin',18,.13*k); ball(.14*k,T,'flesh',16); strut(T,F,.15*k,'chitin',16,.02)
            d=(T-K).normalized(); o=Vector((s*.11*k,0,.05)); beam(K+o-d*.12,K+o+d*.95,.34*k,.12,'shell',.05); strut(K+o,K+o+Vector((s*.35,-.1,.45*k)),.08*k,'bone',12,.008); [strut(F,F+Vector((s*.10+dx,.28*(1 if y>0 else -1)*.9,0)),.05*k,'bone',10,.008) for dx in(-.14,.12)]
def heavy_bot():
    """siege bot: walking gun platform, original machine. metres"""
    for s in(-1,1):
        x=s*.80; prism([(-.62,0),(.72,0),(.80,.14),(.50,.42),(-.40,.46),(-.66,.20)],.70,x,'dark',bevel=.05); [prism([(.55,.0),(1.0,.0),(.95,.12),(.6,.26)],.18,x+d,'steel',bevel=.02) for d in(-.22,0,.22)]
        beam((x,-.05,.40),(x,.08,1.35),.42,.46,'burnt',.05); prism([(.12,.42),(.48,.50),(.46,1.35),(.26,1.55),(.10,1.40)],.62,x,'gun',bevel=.05); cyl(.26,.70,(x-.35,.06,1.45),'x','steel',36); beam((x,.06,1.50),(s*.62,-.05,2.20),.44,.48,'dark',.05); prism([(.14,1.62),(.46,1.62),(.40,2.12),(.14,2.24)],.58,s*.74,'gun',bevel=.05); strut((x,-.36,.55),(x,-.30,1.30),.07,'steel'); bolts([(x+dx,.49,z) for dx in(-.22,.22) for z in(.62,1.24)],.035,'y')
    prism([(-.55,2.05),(.45,2.05),(.55,2.35),(-.55,2.45)],1.5,m='dark',bevel=.05); cyl(.45,.22,(0,-.05,2.38),'z','steel',44)
    # furnace torso
    prism([(-.80,2.52),(.62,2.50),(1.02,2.85),(1.00,3.55),(.55,4.05),(-.70,4.10),(-.95,3.6)],2.05,m='gun',bevel=.08); prism([(.55,2.50),(1.08,2.86),(1.10,3.22),(.8,3.22)],1.35,m='burnt',bevel=.05)
    o=[box((.10,.05,.46),(-.40+.16*i,1.045,2.98),'redglow',bevel=.01) for i in range(6)]; box((1.12,.10,.10),(0,1.08,3.26),'dark',bevel=.02); box((1.12,.10,.10),(0,1.03,2.70),'dark',bevel=.02); [box((.07,.16,.60),(-.56+.16*i,1.10,2.98),'dark',bevel=.015) for i in range(8)]
    # head sunk between the shoulders: slab brow, single eye bar, jaw grille
    prism([(.40,3.72),(1.20,3.66),(1.28,3.92),(1.10,4.32),(.40,4.38)],.72,m='steel',bevel=.06); prism([(.95,4.10),(1.36,4.02),(1.24,4.26),(.95,4.34)],.80,m='dark',bevel=.03); box((.56,.05,.09),(0,1.265,4.0),'redglow',bevel=.01); [box((.05,.06,.20),(-.24+.12*i,1.255,3.79),'dark',bevel=.01) for i in range(5)]
    for s in(-1,1):
        prism([(-.75,3.55),(.70,3.55),(.80,3.85),(.45,4.38),(-.55,4.42),(-.85,4.0)],.86,s*1.45,'gun',bevel=.07); prism([(-.55,3.72),(.52,3.72),(.58,3.88),(.36,4.18),(-.42,4.20),(-.62,3.95)],.08,s*1.91,'burnt',bevel=.03); bolts([(s*1.955,y,z) for y,z in((-.42,3.82),(.40,3.82),(.28,4.08),(-.36,4.10))],.04,'x' if s>0 else '-x'); prism([(.36,4.18),(.80,3.80),(.84,3.86),(.42,4.30)],.70,s*1.45,'red',bevel=.02)
        [strut((s*(1.2+.25*i),.0-.3*i,4.36),(s*(1.25+.3*i),-.05-.3*i,4.80),.06,'steel',10,.006) for i in range(3)]
        [lathe([(0,.15),(.95,.15),(.95,.115),(.1,.115)],(s*(.34+.40*i),-.86,3.95),'z','burnt',28,rot=(16,0,0)) for i in(0,1)]
    # right arm: siege cannon; left arm: crushing claw
    cyl(.24,.5,(1.2,.0,3.35),'x','dark',32); beam((1.55,-.05,3.45),(1.60,-.05,2.85),.44,.5,'dark',.05); prism([(-.70,2.35),(.70,2.35),(.85,2.52),(.85,2.98),(.65,3.10),(-.60,3.10),(-.75,2.9)],.66,1.62,'gun',bevel=.06); lathe([(0,.29),(.25,.29),(.35,.21),(1.55,.19)],(1.62,.80,2.73),m='burnt',seg=44); [lathe([(0,.20),(0,.27),(.10,.27),(.10,.20)],(1.62,1.35+i*.26,2.73),m='dark',seg=40,closed=True) for i in range(3)]; tube(.29,.16,.36,(1.62,2.28,2.73),m='steel',seg=44); cyl(.155,.04,(1.62,2.40,2.73),m='redglow',seg=32); chute_([(1.62,-.70,2.8),(1.5,-1.25,3.1),(1.0,-1.15,3.35),(.7,-.9,3.3)])
    cyl(.24,.5,(-1.7,.0,3.35),'x','dark',32); beam((-1.60,-.05,3.4),(-1.72,.10,2.45),.36,.40,'burnt',.05); cyl(.24,.5,(-1.97,.10,2.42),'x','steel',32); beam((-1.72,.10,2.42),(-1.66,1.05,2.10),.44,.46,'gun',.05); cyl(.30,.18,(-1.66,1.02,2.10),m='dark',seg=36)
    for k in range(3): a=pi/2+k*2*pi/3; c,s_=cos(a),sin(a); p=lambda r,y:(-1.66+r*c,y,2.10+r*s_); beam(p(.20,1.15),p(.42,1.60),.20,.17,'gun',.03); strut(p(.42,1.58),p(.07,2.20),.11,'steel',10,.015); cyl(.10,.1,(p(.42,1.6)[0]-.05,1.6,p(.42,1.6)[2]),'x','dark',20)
    text('XIII',.30,(1.96,.05,2.72),'x','red',depth=.01)
def chute_(p):
    from m_d_mechs import chute; chute(p,.26,.12,14)
def broadside():
    """380 mm twin turret on a slice of flagship hull. metres"""
    prism([(-9,-2.6),(9,-2.6),(9.6,-1.2),(8.6,0),(-8.6,0),(-9.6,-1.2)],15,m='gun',bevel=.12); [box((3.3,5.2,.22),(-5.4+i*3.6,-5.4+j*10.8,.08),'armor',bevel=.06) for i in range(4) for j in(0,1)]; [box((1.6,4.6,.22),(sx*6.4,0,.08),'armor',bevel=.06) for sx in(-1,1)]; [box((15.04,1.0,.5),(0,-7+i*2.0,-1.3),'dark',bevel=.05) for i in range(8)]
    for s in(-1,1): stripes(-2,6,-2.3,-1.75,s*7.55,14,s,.05)
    lathe([(0,4.6),(.5,4.6),(.8,4.2),(1.1,4.2)],(0,-.6,0),'z','dark',72,bevel=.05); [bolt((4.4*cos(k*pi/12),-.6+4.4*sin(k*pi/12),.5),.12,'z') for k in range(24)]
    T=[(-3.3,-4.6),(-2.4,-5.4),(2.4,-5.4),(3.3,-4.6),(3.9,.9),(2.9,3.4),(-2.9,3.4),(-3.9,.9)]; plan(T,1.5,'armor',(0,0,1.05),bevel=.12); plan(T,1.4,'armor',(0,0,2.62),bevel=.12,top=.80); plan([(x*.975,y*.975) for x,y in T],.14,'dark',(0,0,2.52),bevel=0)
    for s in(-1,1):
        x=s*1.45; prism([(2.4,1.3),(3.9,1.5),(4.4,1.9),(4.4,2.9),(3.8,3.3),(2.4,3.6)],1.9,x,'gun',bevel=.12); cyl(.80,.7,(x,4.1,2.35),m='dark',seg=52,bevel=.08); lathe([(0,.62),(1.4,.60),(2.0,.50),(8.6,.40)],(x,4.6,2.35),m='gun',seg=52,bevel=.02)
        [lathe([(0,.48-.012*i),(0,.60-.012*i),(.8,.60-.012*i),(.8,.48-.012*i)],(x,7.0+i*.98,2.35),m='armor',seg=52,closed=True,bevel=.03) for i in range(4)]; lathe([(0,.40),(0,.52),(.28,.52),(.28,.40)],(x,11.8,2.35),m='yellow',seg=48,closed=True,bevel=.02); brake(12.4,2.35,.52,1.7,'dark',3,x)
        prism([(-3.9,1.5),(.6,1.5),(.9,1.8),(.6,2.45),(-3.9,2.45)],.14,s*3.72,'gun',(0,0,0),bevel=.04) if False else None
        box((.5,1.6,.9),(s*2.9,-2.4,4.05),'gun',bevel=.08); box((.4,.05,.45),(s*2.9,-1.58,4.12),'glass',bevel=0); [box((.30,1.3,1.1),(s*(3.82-.0*i),-3.2+i*1.5,1.82),'gun',(0,0,-s*6),bevel=.05) for i in range(3)]; pipe([(s*2.4,-5.4,1.4),(s*2.4,-5.75,1.4),(s*2.4,-5.75,3.6),(s*2.0,-4.6,4.05)],.06,'steel',10)
        box((.7,.9,.5),(s*6.4,5.6,.4),'dark',bevel=.05); box((.5,.1,.25),(s*6.4,6.05,.45),'white',bevel=.02)
    hatch((0,-2.8,4.05),(1.8,1.4),'z','gun',.09); text('380',1.15,(0,-5.42,2.0),'-y',depth=.03); text('380',1.2,(0,.2,4.04),'z',rot=(0,0,180),depth=.03) ; seam([(-2.9,-1.4,4.03),(2.9,-1.4,4.03)],.035); box((.16,.5,1.7),(0,4.0,2.4),'yellow',bevel=.04)
def spinal():
    """spinal cannon muzzle section. metres, ~40 m"""
    for k in range(4):
        a=pi/4+k*pi/2; M=Matrix.Rotation(a,4,'Y')
        for o in(prism([(-18,2.6),(16,2.6),(21,3.3),(21,4.3),(17,5.2),(-14,5.6),(-18,5.0)],3.0,0,'armor',bevel=.18),prism([(-15,5.3),(13,4.95),(11,6.0),(-13,6.5)],1.5,0,'gun',bevel=.15),prism([(19.4,3.05),(21.25,3.2),(21.25,4.5),(19.4,4.75)],3.2,0,'yellow',bevel=.08),box((.5,30,.2),(0,0,2.5),'blue',bevel=0)): o.matrix_world=M@o.matrix_world
        for i in range(7): o=box((3.2,.5,2.6),(0,-14+i*4.6,4.1),'dark',bevel=.08); o.matrix_world=M@o.matrix_world
        for i in range(3): o=box((2.0,2.6,.3),(0,-10.5+i*9.2,5.65-.12*i),'armor',bevel=.08); o.matrix_world=M@o.matrix_world
    for i in range(9): lathe([(0,1.7),(0,2.75),(1.1,2.75),(1.1,1.7)],(0,-15+i*3.7,0),m='copper' if i%2 else 'steel',seg=56,closed=True,bevel=.12)
    cyl(1.25,32,(0,-16,0),m='blue',seg=44,bevel=0); lathe([(0,2.4),(1.5,3.0),(1.5,2.3),(0,1.5)],(0,15.4,0),m='dark',seg=56,closed=True)
    prism([(-24,-5),(-17.5,-5.6),(-17.5,5.6),(-24,5),(-25.5,3.2),(-25.5,-3.2)],11,m='gun',bevel=.35); prism([(-23,-3.4),(-18.4,-3.8),(-18.4,3.8),(-23,3.4)],12,m='armor',bevel=.25); [cyl(.9,3.6,(sx*3.6,-22.5,5.0),'z','steel',36) for sx in(-1,1)]; [cyl(1.1,.7,(sx*3.6,-22.5,7.2),'z','blue',36,bevel=.05) for sx in(-1,1)]
    [stripes(-22.2,-19.2,-2.9,-1.9,sx*6.05,5,sx,.08) for sx in(-1,1)]; [text('SPINAL 01',.95,(sx*6.03,-20.7,1.2),'x' if sx>0 else '-x',depth=.04) for sx in(-1,1)]; [hose([(sx*3,-18,5),(sx*4.6,-13,5.5),(sx*4.1,-8,4.2),(sx*3.4,-5,3.4)],.35) for sx in(-1,1)]
def final_protocol():
    """Final Protocol: orbital super-missile in its launch cradle. metres, ~18 m tall"""
    lathe([(0,1.25),(.4,1.5),(3.4,1.5),(3.8,1.3),(4.1,1.3),(4.5,1.5),(9.6,1.5),(10.0,1.32),(10.4,1.32),(10.8,1.5),(12.4,1.45),(14.4,1.05),(15.9,.42),(16.4,.12),(16.5,0)],(0,0,1.7),'z','light',64,bevel=.03)
    for z,h,m in((5.62,.55,'dark'),(6.5,.35,'yellow'),(11.85,.40,'dark'),(12.6,.30,'red')): lathe([(0,1.40),(0,1.54),(h,1.54),(h,1.40)],(0,0,z),'z',m,64,closed=True,bevel=.02)
    lathe([(0,.62),(.6,.24),(1.0,0)],(0,0,17.4),'z','red',40,bevel=.02) if False else None
    lathe([(0,1.05),(1.0,.70),(1.0,.55),(0,.9)],(0,0,.75),'z','burnt',48,closed=True); cyl(.6,.1,(0,0,1.2),'z','orange',40,bevel=0)
    for k in range(4):
        a=k*pi/2+pi/4; M=Matrix.Rotation(a,4,'Z')
        for o in(prism([(1.4,1.6),(2.9,1.2),(2.9,2.4),(1.45,4.9)],.20,0,'armor',bevel=.05),prism([(2.62,1.26),(2.94,1.17),(2.94,2.42),(2.62,2.84)],.24,0,'yellow',bevel=.03),prism([(1.4,10.6),(2.1,10.5),(2.1,11.0),(1.45,11.9)],.14,0,'armor',bevel=.04)): o.matrix_world=M@o.matrix_world
        for z in(3.2,8.4,9.4): o=box((.75,.10,.55),(0,1.49,z),'gun',bevel=.03); M2=Matrix.Rotation(k*pi/2,4,'Z'); o.matrix_world=M2@o.matrix_world
    # cradle ring and four gantry arms
    lathe([(0,3.9),(.35,4.2),(.7,3.9),(.7,2.2),(0,2.2)],(0,0,-.1),'z','gun',8,rot=(0,0,22.5),smooth=False,closed=True,bevel=.06); cyl(2.3,.12,(0,0,0),'z','dark',48)
    for k in range(4):
        M=Matrix.Rotation(k*pi/2,4,'Z'); n=len(PARTS); prism([(3.0,.5),(3.9,.5),(3.7,6.2),(2.9,11.0),(2.5,11.0),(2.9,6.0)],.8,0,'gun',bevel=.08); prism([(3.45,1.0),(3.98,1.0),(3.80,5.8),(3.35,5.8)],.5,0,'armor',bevel=.05); [beam((0,2.9-.12*i,3.6+3.2*i),(0,1.55,3.4+3.2*i),.45,.30,'dark',.04) for i in range(3)]; [box((.9,.35,.7),(0,1.72,3.4+3.2*i),'yellow',bevel=.05) for i in range(3)]; stripes(3.05,3.85,.62,.98,.41,4,1,.02); box((.35,.12,.25),(0,2.72,11.05),'redglow',bevel=.03); hose([(.3,3.5,.7),(.55,2.9,1.4),(.45,2.0,2.2),(.4,1.45,2.6)],.11)
        for o in PARTS[n:]: o.matrix_world=M@o.matrix_world
    text('FINAL',.82,(0,1.535,8.9-.0),'y','dark',depth=.05) if False else None
    for a in(35,215):
        for i,c in enumerate('FINAL'): text(c,1.0,(1.51*cos(R(a)),1.51*sin(R(a)),10.5-i*.95 if False else 11.0-i*.92),'y','dark',rot=(0,0,a-90),depth=.05)
D=lambda f,b,az,el,**k:dict(fn=f,unit=1,bevel=b,view=dict(az=az,el=el,**k),drafts=[(az,el)])
MODELS={'armor_set':D(armor_set,.012,62,6),'heavy_bug':D(heavy_bug,.03,48,14),'heavy_bot':D(heavy_bot,.03,62,8),'broadside':D(broadside,.06,48,18),'spinal':D(spinal,.12,42,14),'final_protocol':D(final_protocol,.05,62,12)}
