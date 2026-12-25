from kit import *
def belt_rifle():
    """belt-fed battle rifle. cm"""
    # receiver
    prism([(-22,-3.2),(16,-3.2),(16,3.6),(12,5.2),(-18,5.2),(-22,3)],5.6,m='dark',bevel=.45)
    prism([(-16,-1.6),(10,-1.6),(12,.4),(12,3.4),(-14,3.4),(-16,1.6)],6.6,m='gun',bevel=.35)
    # feed cover, hinged, with latch
    prism([(-14,5),(9,5),(10,6),(9,8.2),(-11,8.2),(-14,6.6)],6.4,m='armor',bevel=.45); rail(-10,8.6,8.1,2.4)
    cyl(.8,7.4,(-3.7,9.2,5.6),'x','steel',16,bevel=.1); box((7,1.6,1),(0,-13.6,5.6),'steel',bevel=.2)
    # handguard with long slots
    o=prism([(16,-3.4),(43,-2.6),(43,3.4),(41,4.8),(16,5.2)],6.2,m='armor',bevel=.6)
    cut(o,[box((9,5.4,2),(0,y,0.9),'armor',bevel=0) for y in(21.5,29,36.5)]); 
    for y in(21.5,29,36.5): box((3.9,5.2,1.7),(0,y,.9),'burnt',bevel=0)
    rail(16.6,42,4.9,2.4)
    # barrel, heavy fluted, gas block, brake
    lathe([(40,1.75),(58,1.6)],m='gun',seg=32,loc=(0,0,1))
    for k in range(8): strut((1.55*cos(k*pi/4),44,1+1.55*sin(k*pi/4)),(1.5*cos(k*pi/4),57,1+1.5*sin(k*pi/4)),.28,'dark',8)
    box((3.4,4,5.4),(0,46.5,2.2),'dark'); cyl(.8,8,(0,42,4.1),m='steel',seg=16); prism([(45.4,4.8),(48,4.8),(47,8.4),(46.2,8.4)],1.1,m='dark',bevel=.15)
    brake(57.5,1,2.0,8,'dark',3); tube(2.25,1.6,1.3,(0,56.6,1),m='yellow')
    # stock: skeleton with cheek pad and recoil buffer
    cyl(1.7,16,(0,-37.5,1.8),m='steel',seg=28); ribs(4,-36,3,2.1,1.2,'dark',z=1.8)
    prism([(-46,-9.5),(-41.5,-9.5),(-40.5,-4),(-25,-1.2),(-22,-1.2),(-22,.6),(-38,.4),(-40,4.6),(-46,4.6)],3.6,m='armor',bevel=.6)
    prism([(-48,-10),(-45.8,-10),(-45.8,5),(-48,4.4)],4.4,m='rubber',bevel=.7,seg=3); prism([(-41,4.2),(-24,4.2),(-25,5.8),(-40,5.8)],3.8,m='cloth',bevel=.5)
    handle(-15,-3,10.5,w=3.3,d=4.4); guard(-10.6,-3,8.5,4)
    # charging handle, ejection port
    box((.5,7,2.4),(3.3,2,1.6),'rubber',bevel=.1); box((2.6,1.2,1.2),(4.4,-6,2.3),'steel'); cyl(.7,2.8,(5,-6,2.3),'x','rubber',14)
    # ammo box under the receiver, on its left, with visible belt
    box((13,15,14),(-3.6,3.5,-11.5),'armor',bevel=.8); box((13.6,15.6,1.8),(-3.6,3.5,-4.6),'dark',bevel=.4)
    for y in(-1.5,8.5): box((13.7,1.5,12),(-3.6,y,-11.8),'gun',bevel=.25)
    text('150',4.4,(2.95,3.5,-10.4)); text('8.8 MM',1.4,(2.95,3.5,-14)); text('150',4.4,(-10.2,3.5,-10.4),'-x'); stripes(-3,10,-17.6,-16.2,2.95,9,1,.06); box((3,1,1.2),(-3.6,-4.3,-7),'steel',bevel=.2)
    # belt curve: from box up over into the feed cover (left side)
    P=[Vector((-7.5,0,-5)),Vector((-11.5,0,1)),Vector((-9.5,0,6.2)),Vector((-3.2,0,4.6))]
    def bez(t): a,b,c,d=P; u=1-t; return a*u**3+3*b*u*u*t+3*c*u*t*t+d*t**3
    pts=[bez(i/60) for i in range(61)]; acc=0; last=pts[0]; out=[pts[0]]
    for p in pts[1:]:
        acc+=(p-last).length; last=p
        if acc>=1.32: out.append(p); acc=0
    for p in out:
        round_(9.4,.6,(p.x,-1.2,p.z),tip='copper'); tube(.74,.6,1.6,(p.x,1.6,p.z),m='dark',seg=14,bevel=0)
    # bipod folded
    for s in(-1,1): strut((s*1.6,41,-2.6),(s*2.6,19,-4.9),.6,'gun'); cyl(1,1.6,(s*2.6,18,-4.9),m='rubber',seg=16)
    box((5,3,2.4),(0,41,-2.8),'dark')
    # sight
    prism([(-9,9.2),(1,9.2),(1,13.6),(-1,14.4),(-7,14.4),(-9,13)],4.6,m='dark',bevel=.5); box((3.2,.3,2.8),(0,1.05,11.8),'glass',bevel=.05); box((3,.3,2.6),(0,-9.05,11.6),'orange',bevel=.05); cyl(1,1.2,(2.2,-4,12),'x','armor',18,bevel=.2)
    text('BR-88 HEAVY',1.35,(3.36,-6,.2)); hatch((3.2,-9.6,-.3),(.1,.1),r=.01,screws=False); bolts([(3.25,y,z) for y,z in((-14.4,2.2),(-14.4,-.4),(10,2.4),(10,-.4))],.38)
    box((.12,1.4,5.2),(3.08,17.6,1),'yellow',bevel=0); box((.12,1.4,5.2),(-3.08,17.6,1),'yellow',bevel=0)
MODELS={'belt_rifle':dict(fn=belt_rifle,unit=.01,bevel=.22,view=dict(az=152,el=14),drafts=[(152,14),(28,14)])}
