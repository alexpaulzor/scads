"""Victorian dollhouse parts (mm, ply3). Two builds from one kit of helpers:
  mini   the whole stage-1 house as a tiny glued model (default 1:48)
  room   1:12 parlour = ground floor of the big house's tower; cap = its gabled roof, lifts off
    python3 house.py check OUT      3D clash / contact / thin-spot checks + renders
    python3 house.py plate OUT      part files -> quickplate -> quickcut G-code
A part = 2D outline seen from its ETCHED side + where that face sits in 3D. Slots and tabs are given as 3D boxes, so
both halves of a joint come from the same numbers. x right, y back, z up; the front wall's face is y = 0."""
import math, sys, itertools
from pathlib import Path
import numpy as np, shapely
from shapely.geometry import Polygon, LineString, Point, box, MultiPolygon
from shapely.ops import unary_union, linemerge
from shapely import affinity
HERE=Path(__file__).resolve().parent; sys.path.insert(0,str(HERE.parents[1]/"cnc_vibes"/"quickcut"))
T=2.63; C=0.10          # ply3 measured; clearance added to every slot (thickness and length)
X,Y,Z=np.eye(3)
class Part:
    def __init__(s,name,geom,o,u,v,n):
        s.name=name; s.g=geom; s.o,s.u,s.v,s.n=(np.array(a,float) for a in (o,u,v,n)); s.e=[]; s.holes=[]
        assert np.allclose(np.cross(s.u,s.v),-s.n),name      # outline really is seen from the etched face
    def uv(s,p): d=np.array(p,float)-s.o; return d@s.u,d@s.v
    def _b(s,b):
        q=[s.uv(p) for p in itertools.product(*zip(b[:3],b[3:]))]; a,c=zip(*q); return min(a),min(c),max(a),max(c)
    def tab(s,b): s.g=s.g.union(box(*s._b(b)))
    def slot(s,b):
        x0,y0,x1,y1=s._b(b); s.g=s.g.difference(box(x0-C/2,y0-C/2,x1+C/2,y1+C/2))
    def cut(s,g): s.g=s.g.difference(g); return g
    def etch(s,lines,region=None,join=0):
        new=[]
        r=s.g.buffer(-.6) if region is None else region.intersection(s.g.buffer(-.6))
        for l in lines:
            q=l.intersection(r)
            for m in getattr(q,"geoms",[q]):
                if m.geom_type=="LineString" and m.length>1.2: new.append(m)
        s.e+=snake(new,join,r) if join else new
def snake(ls,step,region):
    """join parallel lines whose neighbouring ends are within `step` (short link along the region's edge): fewer, longer strokes"""
    todo=[list(l.coords) for l in ls]; out=[]; pr=region.buffer(.05); shapely.prepare(pr)
    while todo:
        c=todo.pop(0)
        while True:
            e=c[-1]; hit=None
            for i,t in enumerate(todo):
                for r in(t,t[::-1]):
                    d=math.dist(e,r[0])
                    if d<=step and (hit is None or d<hit[0]) and pr.covers(LineString([e,r[0]])): hit=(d,i,r)
            if hit is None: break
            todo.pop(hit[1]); c+=hit[2]
        out.append(LineString(c))
    return out
def L(*p): return LineString(p)
def rect(x,y,w,h): return LineString(box(x,y,x+w,y+h).exterior.coords)
def circ(x,y,r): return LineString(Point(x,y).buffer(r,quad_segs=8).exterior.coords)
def siding(r,p):
    x0,y0,x1,y1=r.bounds; return [L((x0,y0+k*p),(x1,y0+k*p)) for k in range(1,int((y1-y0)/p)+1)]
def boards(r,p):
    x0,y0,x1,y1=r.bounds; return [L((x0+k*p,y0),(x0+k*p,y1)) for k in range(1,int((x1-x0)/p)+1)]
def scales(r,w,h):
    x0,y0,x1,y1=r.bounds; o=[]
    for i in range(int((y1-y0)/h)+2):
        y=y1-i*h; x=x0-w*(1+(i%2)/2); p=[(x,y)]
        while x<x1+w:
            p+=[(x+w/2-w/2*math.cos(a),y-h*math.sin(a)) for a in np.linspace(0,math.pi,9)[1:]]; x+=w
        o.append(LineString(p))
    return o
def bricks(r,w,h):
    x0,y0,x1,y1=r.bounds; o=siding(r,h); i=0; y=y0
    while y<y1:
        x=x0+w/2*(i%2)
        while x<x1:
            if x>x0: o.append(L((x,y),(x,min(y+h,y1))))
            x+=w
        y+=h; i+=1
    return o
def panes(x,y,w,h,bar=4.,munt=True):
    """a sash window's glass openings: lower pane, upper pane (split by a bar when wide enough)"""
    m=y+h/2; o=[box(x,y,x+w,m-bar/2)]
    if munt and w>28: o+=[box(x,m+bar/2,x+w/2-bar/2,y+h),box(x+w/2+bar/2,m+bar/2,x+w,y+h)]
    else: o.append(box(x,m+bar/2,x+w,y+h))
    return unary_union(o)
def window(p,x,y,w,h,k,hood=True,bar=4.,mask=None):
    """cut the panes, etch casing + sill + pediment; returns the area the siding must leave alone"""
    p.cut(panes(x,y,w,h,bar)); c=max(7*k,2.); a=box(x-c,y-c,x+w+c,y+h+c); sill=box(x-c-3*k,y-c-5*k,x+w+c+3*k,y-c)
    p.etch([LineString(a.exterior.coords),LineString(sill.exterior.coords)]); z=[a,sill]
    if hood:
        t=Polygon([(x-c-4*k,y+h+c),(x+w+c+4*k,y+h+c),(x+w/2,y+h+c+15*k)]); p.etch([LineString(t.exterior.coords)]); z.append(t)
    return unary_union(z)
def paneldoor(p,x,y,w,h,k):
    p.etch([rect(x,y,w,h),rect(x+.16*w,y+.5*h,.68*w,.42*h),rect(x+.16*w,y+.08*h,.28*w,.34*h),rect(x+.56*w,y+.08*h,.28*w,.34*h),circ(x+.92*w,y+.45*h,max(2*k,.8))])
def stairs(p,x0,x1,z0,z1,n,k,ztop):
    """etched flight from (x0,z0) up to (x1,z1); treads, stringer, balusters, rail, newel"""
    dx=(x1-x0)/n; dz=(z1-z0)/n; q=[(x0,z0)]
    for i in range(n): q+=[(x0+i*dx,z0+(i+1)*dz),(x0+(i+1)*dx,z0+(i+1)*dz)]
    clip=box(-1e3,z0,1e3,ztop); rail=70*k; s=1 if x1>x0 else -1
    st=[LineString(q),L((x0+dx*1.2,z0),(x1,z1-dz*1.2)),L((x0+dx*.4,z0+dz+rail),(x1,z1+rail)),L((x0+dx*.4,z0+dz+rail-4*k),(x1,z1+rail-4*k))]
    st+=[L((x0+(i+.5)*dx,z0+(i+1)*dz),(x0+(i+.5)*dx,z0+(i+1)*dz+rail-4*k)) for i in range(1,n)]
    nw=box(min(x0-s*5*k,x0+s*3*k),z0,max(x0-s*5*k,x0+s*3*k),z0+dz+rail+6*k); st+=[LineString(nw.exterior.coords),circ(x0-s*k,z0+dz+rail+11*k,5*k)]
    p.etch(st,clip)
def fingers(a,b,col,z0,z1,n):
    """corner column (x0,y0,x1,y1) shared by walls a and b: a keeps the even segments, b the odd ones"""
    h=(z1-z0)/n
    for i in range(n):
        q=(b if i%2==0 else a); x0,y0,x1,y1=q._b((col[0],col[1],z0+i*h,col[2],col[3],z0+(i+1)*h))
        e=C/2; lo=y0-(e if i else 1); hi=y1+(e if i<n-1 else 1); q.g=q.g.difference(box(x0,lo,x1,hi))
def crest(name,ln,o,r=6.5,ri=3.4,base=9.):
    n=int(ln/(2*r-2)); s=ln/n; g=box(0,0,ln,base)
    for i in range(n):
        c=Point(s*(i+.5),base+r-2); g=g.union(c.buffer(r))
        if ri: g=g.difference(c.buffer(ri))
    return Part(name,g.intersection(box(0,0,ln,99)),o,Y,Z,-X)
def gablefan(p,cx,z,W,R,k,hole=True):
    r=18*k; c=(cx,z+62*k*R/178.5)
    if hole:
        b=max(3.2,3.4*k); disc=Point(c).buffer(r)
        if k>.6: disc=disc.difference(unary_union([box(c[0]-r,c[1]-b/2,c[0]+r,c[1]+b/2),box(c[0]-b/2,c[1]-r,c[0]+b/2,c[1]+r)]))
        p.cut(disc)
    ring=Point(c).buffer(r+7*k); p.etch([circ(*c,r+7*k)]); return ring
def barge(name,cx,z,W,R,oh,yf,wd,k,finial=True):
    """front gable trim, one flat inverted V: top edge = roof's outer face"""
    a=math.atan2(R,W/2); up=T/math.cos(a); e=W/2+oh*math.cos(a)+T*math.sin(a); f=lambda x,d:z+R+up-d-abs(x-cx)*math.tan(a)
    d=wd/math.cos(a); xs=(cx-e,cx,cx+e); g=Polygon([(x,f(x,0)) for x in xs]+[(x,f(x,d)) for x in xs[::-1]])
    r=wd*.42; n=max(4,int(W/2/math.cos(a)/(2.1*r))); dots=[]
    for s in(-1,1):
        for i in range(1,n+1):
            q=i/(n+.4)*(W/2); c=(cx+s*q,f(cx+s*q,d)+r*.35); g=g.union(Point(c).buffer(r))
            if k>.6: g=g.difference(Point(c).buffer(2.))
            else: dots.append(circ(*c,.9))
    if finial: h=26*k+3; w=max(3.2,6*k); g=g.union(box(cx-w/2,f(cx,d/2),cx+w/2,f(cx,0)+h)).union(Point(cx,f(cx,0)+h).buffer(max(2.6,6*k)))
    p=Part(name,g,(0,yf-T,0),X,Z,Y); p.etch([L((cx-e,f(cx-e,d*.3)),(cx,f(cx,d*.3)),(cx+e,f(cx+e,d*.3)))]+dots); return p
def roofA(names,cx,z,W,R,oh,y0,y1,k,sw,sh):
    a=math.atan2(R,W/2); c,s=math.cos(a),math.sin(a); s0=T/2/c; s1=W/2/c+oh; out=[]
    for nm,sg in zip(names,(-1,1)):
        N=np.array([sg*s,0,c]); d=np.array([sg*c,0,-s]); A=np.array([cx,0,z+R]); g=box(0,0,y1-y0,s1-s0)
        o=A+d*s1+T*N+Y*(y0 if sg>0 else y1); p=Part(nm,g,o,Y*sg,-d,-N); p.kind=(sw,sh); out.append(p)
    return out,a
def rooftabs(roofs,gable,cx,z,W,R,y,at,ln):
    """tabs on the sloping edges of `gable` (plane y..y+T) through slots in the roof plates"""
    a=math.atan2(R,W/2); c,s=math.cos(a),math.sin(a)
    for r,sg in zip(roofs,(-1,1)):
        d=np.array([sg*c,0,-s]); N=np.array([sg*s,0,c]); A=np.array([cx,y,z+R])
        for f in at:
            m=f*W/2/c; P=[A+d*(m-ln/2),A+d*(m+ln/2)]
            gable.g=gable.g.union(Polygon([gable.uv(q) for q in (P[0]-N*.5,P[1]-N*.5,P[1]+N*T,P[0]+N*T)]))
            q=[r.uv(w+Y*t) for w in P for t in(0,T)]; u,v=zip(*q); r.g=r.g.difference(box(min(u)-C/2,min(v)-C/2,max(u)+C/2,max(v)+C/2))
def ringgable(name,W,z,R,y,bd,lift=0.):
    tri=Polygon([(0,z),(W,z),(W/2,z+R)]); inn=tri.buffer(-bd,join_style=2); return Part(name,tri.difference(inn),(0,y,0),X,Z,Y)
# ------------------------------------------------------------------ 1:12 room + roof cap
def room():
    W,D,PL,FH=250.,270.,20.,240.; H=PL+FH; k=1.; R=W/2*math.tan(math.radians(55)); cx=W/2
    F=Part("front",box(0,0,W,H),(0,0,0),X,Z,Y); Lf=Part("left",box(0,0,D,H),(0,D,0),-Y,Z,X); Rt=Part("right_stairs",box(0,0,D,H),(W-T,D,0),-Y,Z,X)
    fl=Part("floor",box(T,T,W-T,D),(0,0,PL),X,Y,-Z); ce=Part("ceiling",box(T,T,W-T,D),(0,0,H),X,Y,-Z)
    for w,x in((Lf,0),(Rt,W-T)): fingers(F,w,(x,0,x+T,T),0,H,7)
    for slab,z in((fl,PL),(ce,H)):
        for x in(62.,164.): b=(x,0,z-T,x+24,T,z); slab.tab(b); F.slot(b)
        for w,x in((Lf,0),(Rt,W-T)):
            for y in(44.,138.): b=(x,y,z-T,x+T,y+24,z); slab.tab(b); w.slot(b)
    # front: triple window over three panels
    z=[]; 
    for a,w in((-83.,36.),(-38.,76.),(47.,36.)): F.cut(panes(cx+a,82,w,112))
    fr=box(cx-92,72,cx+92,203); hd=box(cx-98,203,cx+98,212); F.etch([LineString(fr.exterior.coords),LineString(hd.exterior.coords)]+[rect(cx-86+i*58,44,56,20) for i in range(3)]); z+=[fr,hd]+[box(cx-86+i*58,44,cx-30+i*58,64) for i in range(3)]
    def skin(p,w,z,cb=9.):
        r=box(cb,PL,w-cb,H).difference(unary_union(z)); p.etch(siding(box(0,PL,w,H),8),r,8.5); p.etch([L((cb,PL),(cb,H)),L((w-cb,PL),(w-cb,H)),L((0,PL),(w,PL))]); p.etch(bricks(box(0,0,w,PL),24,10))
    skin(F,W,z); z=[window(Lf,x,82,48,112,k) for x in(52.,170.)]; skin(Lf,D,z)
    # stairs wall, seen from inside: u = distance from the open back
    Rt.cut(box(18,PL,78,PL+158)); Rt.etch([rect(12,PL,72,164)]); stairs(Rt,255,12,PL,H,14,k,H-1)
    Rt.etch([rect(100+i*34,PL+10,26,h) for i,h in((0,92),(1,62),(2,32))])
    door=Part("door",box(0,0,58,156),(W-T,D-19,PL+1),-Y,Z,X); paneldoor(door,3,3,52,150,k)
    for p in(fl,ce): p.etch(boards(p.g,14),None,14.5)
    # the joint to whatever stands on top: open notches in the front wall's top edge, a lip on the band
    nt=[(28.,0,H-6,48.,T,H),(202.,0,H-6,222.,T,H)]
    for b in nt: F.slot((*b[:5],b[5]+1))
    bd=Part("band",box(0,H-12,W,H).union(box(9,H-1,W-9,H+5)),(0,-T,0),X,Z,Y); bd.etch([circ(12+i*11.3,H-4,2.2) for i in range(21)]+[L((0,H-9.5),(W,H-9.5))])
    # roof cap
    G=Part("gable",Polygon([(0,H),(W,H),(cx,H+R)]),(0,0,0),X,Z,Y)
    for b in nt: G.tab((b[0],0,H-5.5,b[3],T,H+.5))
    B=ringgable("back_frame",W,H,R,D-12,16)
    for x in(50.,180.): b=(x,D-12,H-T,x+20,D-12+T,H); B.tab((*b[:5],H+.5)); ce.slot(b)
    rf,a=roofA(("roof_left","roof_right"),cx,H,W,R,15,-15,D,k,16,11)
    for g,y in((G,0),(B,D-12)): rooftabs(rf,g,cx,H,W,R,y,(.3,.75),22)
    ring=gablefan(G,cx,H,W,R,k); G.etch(scales(G.g,14,9),G.g.difference(ring))
    for r in rf: r.etch(scales(r.g,16,11))
    cr=crest("cresting",D+15,(cx+T/2,-15,H+R)); bg=barge("barge",cx,H,W,R,15,-15,15,k)
    hl=bg.g.intersection(box(-99,0,cx,999)); hr=bg.g.intersection(box(cx,0,999,999))
    # barge is split at the peak (two easy strips); a drop piece covers the joint
    a0=Part("barge_left",hl.buffer(0),bg.o,X,Z,Y); a1=Part("barge_right",hr.buffer(0),bg.o,X,Z,Y)
    for q in(a0,a1): q.etch(bg.e)
    return dict(room=[F,Lf,Rt,fl,ce,bd,door],cap=[G,B]+rf+[cr,a0,a1])
# ------------------------------------------------------------------ whole house, tiny
def mini(S=48.):
    k=12/S; W,D,BW,BD,FH,KN=(v*k for v in(250,270,285,220,240,120)); PL=T+3.3; He=PL+2*FH; H=He+KN; R=W/2*math.tan(math.radians(55)); RB=80*k; yb=D-BD; cx=W/2; W2=W+BW; oh=4.; tl=7.
    F=Part("A_front",Polygon([(0,0),(W,0),(W,H),(cx,H+R),(0,H)]),(0,0,0),X,Z,Y)
    Lf=Part("A_left",box(0,0,D,H),(0,D,0),-Y,Z,X); M=Part("middle_stairs",box(0,0,D,H),(W,0,0),Y,Z,-X)
    BF=Part("B_front",box(W,0,W2,He),(0,yb,0),X,Z,Y); BR=Part("B_right",Polygon([(yb,0),(D,0),(D,He),(yb+BD/2,He+RB),(yb,He)]),(W2,0,0),Y,Z,-X)
    fingers(F,Lf,(0,0,T,T),0,H,7); fingers(F,M,(W-T,0,W,T),0,H,7); fingers(BF,BR,(W2-T,yb,W2,yb+T),0,He,5)
    fl=[]
    for i,z in enumerate((PL,PL+FH,He)):
        a=Part(f"A_floor{i+1}",box(T,T,W-T,D),(0,0,z),X,Y,-Z); b=Part(f"B_floor{i+1}",box(W,yb+T,W2-T,D),(0,0,z),X,Y,-Z); fl+=[a,b]
        q=(cx-tl/2,0,z-T,cx+tl/2,T,z); a.tab(q); F.slot(q)
        for y in(.3*D,.66*D): q=(0,y,z-T,T,y+tl,z); a.tab(q); Lf.slot(q)
        q=(W-T,.09*D,z-T,W,.09*D+tl,z); a.tab(q); M.slot(q)
        q=(W-T,yb+T+3.6,z-T,W,yb+T+3.6+tl,z); b.tab(q); M.slot(q)
        q=(W+BW*.5-tl/2,yb,z-T,W+BW*.5+tl/2,yb+T,z); b.tab(q); BF.slot(q)
        for y in(yb+.3*BD,yb+.7*BD): q=(W2-T,y,z-T,W2,y+tl,z); b.tab(q); BR.slot(q)
        for p in(a,b): p.etch(boards(p.g,5),None,5.5)
    bar=3.; ww,wh=max(48*k,9),112*k; sp=2.2
    def skin(p,x0,x1,z0,z1,z,cb=2.6,plinth=True):
        r=box(x0+cb,z0,x1-cb,z1).difference(unary_union(z)) if z else box(x0+cb,z0,x1-cb,z1); p.etch(siding(box(x0,z0,x1,z1),sp),r,sp*1.1); p.etch([L((x0+cb,z0),(x0+cb,z1)),L((x1-cb,z0),(x1-cb,z1))])
        if plinth: p.etch([L((x0,PL),(x1,PL))]); p.etch(bricks(box(x0,0,x1,PL),7,PL/2))
    bands=[box(-9,PL+i*FH-1.6,999,PL+i*FH+1.6) for i in(1,2)]
    def bnd(p,x0,x1,n=2): p.etch([L((x0,b.bounds[j]),(x1,b.bounds[j])) for b in bands[:n] for j in(1,3)])
    # A front
    z=list(bands); cw=74*k; sw=34*k; g=max(9*k,3.2); y=PL+62*k
    for a,w in((-cw/2-g-sw,sw),(-cw/2,cw),(cw/2+g,sw)): F.cut(panes(cx+a,y,w,wh,bar,False))
    hw=cw/2+g+sw+2; q=box(cx-hw,y-2.2,cx+hw,y+wh+2.2); F.etch([LineString(q.exterior.coords),L((cx-hw,y+wh+4),(cx+hw,y+wh+4),(cx+hw,y+wh+2.2)),L((cx-hw,y+wh+4),(cx-hw,y+wh+2.2))]); z.append(q.union(box(cx-hw,y,cx+hw,y+wh+4)))
    for s in(-1,1): z.append(window(F,cx+s*31*k*1.35-ww/2,PL+FH+62*k,ww,wh,k,True,bar))
    for s in(-1,1): z.append(window(F,cx+s*(ww/2+2.6)-ww/2+0*s,He+34*k,ww,72*k,k,False,bar))
    skin(F,0,W,PL,H-1,z); bnd(F,0,W); F.etch([L((0,H-1),(W,H-1)),L((0,H+1),(W,H+1))])
    ring=gablefan(F,cx,H,W,R,k); F.etch(scales(box(0,H+1,W,H+R),4.4,3),F.g.difference(ring))
    # A left
    z=list(bands)
    for i in(0,1):
        for u in(.17,.60): z.append(window(Lf,u*D,PL+i*FH+62*k,ww,wh,k,True,bar))
    skin(Lf,0,D,PL,H,z); bnd(Lf,0,D)
    # middle wall, seen from the hall: siding where it stays outdoors, stairs + doorways indoors
    out=unary_union([box(0,PL,yb-.4,H),box(0,He+.6,D,H)]); M.etch(siding(box(0,PL,D,H),sp),out,sp*1.1)
    M.etch(bricks(box(0,0,yb,PL),7,PL/2))
    for i in(0,1):
        z0=PL+i*FH; M.cut(box(D-20*k-60*k,z0,D-20*k,z0+158*k)); M.etch([rect(D-86*k,z0,72*k,164*k)],box(0,z0+.3,D,z0+FH))
        stairs(M,yb+T+3*k+9*k,D-10*k,z0,z0+FH,9,k,z0+FH-T-.6)
    # B front + right
    xc=W+BW/2; z=[bands[0]]
    for i in(-1,0,1): z.append(window(BF,xc+i*88*k-ww/2,PL+FH+62*k,ww,wh,k,True,bar))
    for i in(-1,1): z.append(window(BF,xc+i*96*k-ww/2,PL+48*k,ww,wh,k,False,bar))
    dw,dh=76*k,169*k; paneldoor(BF,xc-dw/2,PL,dw,dh,k); fr=box(xc-dw/2-1.8,PL,xc+dw/2+1.8,PL+dh+6); BF.etch([LineString(fr.exterior.coords),rect(xc-dw/2,PL+dh+1.4,dw,3)]); z.append(fr)
    skin(BF,W,W2,PL,He,z,plinth=False); bnd(BF,W,W2,1)
    z=[bands[0]]+[window(BR,yb+BD/2-ww/2,PL+i*FH+62*k,ww,wh,k,True,bar) for i in(0,1)]
    skin(BR,yb,D,PL,He,z); bnd(BR,yb,D,1); BR.etch([L((yb,He),(D,He))]); BR.etch(scales(box(yb,He+.3,D,He+RB),4.4,3),box(yb,He+.3,D,He+RB))
    # roofs
    rf,a=roofA(("A_roof_left","A_roof_right"),cx,H,W,R,oh,-oh,D,k,5,3.6)
    BK=ringgable("A_back_frame",W,H,R,D-T,4.5); BK.g=BK.g.union(box(0,H-5,W,H+.5))
    for w in(Lf,M): w.slot((-1,D-T,H-5,W+1,D+1,H+1))
    for gb,y in((F,0),(BK,D-T)): rooftabs(rf,gb,cx,H,W,R,y,(.52,),tl)
    ab=math.atan2(RB,BD/2); c,s=math.cos(ab),math.sin(ab); A=np.array([0,yb+BD/2,He+RB]); s0=T/2/c; s1=BD/2/c+oh; br=[]
    for nm,sg in(("B_roof_front",-1),("B_roof_back",1)):
        N=np.array([0,sg*s,c]); d=np.array([0,sg*c,-s]); ln=BW+oh; br.append(Part(nm,box(0,0,ln,s1-s0),A+d*s1+T*N+X*(W if sg<0 else W2+oh),-sg*X,-d,-N))
    rib=Part("B_roof_rib",Polygon([(yb+T,He),(D,He),(D,He+.01),(yb+BD/2,He+RB),(yb+T,He+RB*T/(BD/2))]),(W+T,0,0),Y,Z,-X)
    for r in rf+br: r.etch(scales(r.g,5,3.6))
    cr=crest("A_cresting",D+oh,(cx+T/2,-oh,H+R),3.6,0,4.4); x0=W+8; c2=crest("B_cresting",W2+oh-x0,(0,0,0),3.6,0,4.4); c2.o,c2.u,c2.v,c2.n=np.array([x0,yb+BD/2-T/2,He+RB]),X,Z,Y
    bg=barge("A_barge",cx,H,W,R,oh,-oh,5.2,k)
    # porch: two floor layers (lower one is the step), arched screen, flat roof tabbed into the wall
    pd=80*k; py=yb-pd; zt=PL+196*k; hw=48*k
    p1=Part("porch_base",box(W,yb-pd,W2,yb).union(box(xc-hw,py-5,xc+hw,py+1)),(0,0,T),X,Y,-Z); p2=Part("porch_floor",box(W,py,W2,yb),(0,0,2*T),X,Y,-Z); p2.etch(boards(p2.g,5))
    sc=Part("porch_screen",box(W,PL,W2,zt),(0,py+1,0),X,Z,Y); ps=3.4; xs=[W,xc-52*k-ps/2,xc+52*k-ps/2,W2-ps]
    for i in range(3):
        l,r=xs[i]+ps,xs[i+1]; lo=PL+(0 if i==1 else 46*k); rr=min((r-l)/2,9.); top=zt-4.2
        sc.cut(box(l,lo-(1 if i==1 else 0),r,top-rr).union(box(l,lo,r,top).intersection(box(l,lo-50,r,top).buffer(-rr).buffer(rr))))
        if i!=1: sc.etch(boards(box(l,PL+1.5,r,lo-1.8),2.4),box(l,PL+1.5,r,lo-1.8)); sc.etch([L((l,lo-1.6),(r,lo-1.6)),L((l,PL+1.4),(r,PL+1.4))])
    sc.etch([L((W,zt-1.6),(W2,zt-1.6))])
    pr=Part("porch_roof",box(W,py-2,W2+2,yb),(0,0,zt+T),X,Y,-Z)
    for f in(.2,.8): q=(W+f*BW-tl/2,yb,zt,W+f*BW+tl/2,yb+T,zt+T); pr.tab(q); BF.slot(q)
    pr.etch(scales(pr.g,5,3.6))
    ch=[]; cw=9.; xh=W+BW*.72; yo=yb+BD/2                            # chimney: 3 glued layers astride the ridge
    for i in range(3):
        up=T/c; zb=He+RB+up; dz=(cw/2)*RB/(BD/2); q=Part(f"chimney{i+1}",Polygon([(yo-cw/2,zb-dz),(yo,zb),(yo+cw/2,zb-dz),(yo+cw/2,zb+13),(yo-cw/2,zb+13)]),(xh+(i+1)*T,0,0),Y,Z,-X); q.etch(bricks(q.g,4,2)); ch.append(q)
    c2.g=c2.g.difference(box(xh-x0-.2,-9,xh-x0+3*T+.2,99))
    return dict(mini=[F,Lf,M,BF,BR]+fl+rf+[BK]+br+[rib,cr,c2,bg,p1,p2,sc,pr]+ch)
def trimmed(p,g):
    """etch strokes cut back to the finished outline (slots made after the etch interrupt a stroke, never drop it)"""
    r=g.buffer(-.4); o=[]
    for e in p.e:
        q=e.intersection(r); o+=[m for m in getattr(q,"geoms",[q]) if m.geom_type=="LineString" and m.length>1]
    return o
# ------------------------------------------------------------------ checks
def mesh(p):
    import trimesh
    ms=[]
    for g in getattr(p.g,"geoms",[p.g]):
        m=trimesh.creation.extrude_polygon(g.simplify(.01),T); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=p.u,p.v,-p.n,p.o+T*p.n; m.apply_transform(M); ms.append(m)
    return trimesh.util.concatenate(ms) if len(ms)>1 else ms[0]
def check(name,parts):
    import manifold3d as mf
    ok=True; sol=[]
    for p in parts:
        m=mesh(p); sol.append(mf.Manifold(mf.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32))))
        x0,y0,x1,y1=p.g.bounds; big=min(max(a,b) for a,b in[(x1-x0,y1-y0)])>298
        thin=p.g.difference(p.g.buffer(-1.4).buffer(1.45)); bad=[t for t in getattr(thin,"geoms",[thin]) if t.area>4.3]   # sharp tips pass
        np_=len(getattr(p.g,"geoms",[p.g]))
        if big or bad or (np_>1 and not p.name.startswith("B_cresting")): ok=False; print(f"  {p.name}: size {x1-x0:.0f}x{y1-y0:.0f}, thin {[(round(t.centroid.x),round(t.centroid.y),round(t.area,1)) for t in bad]}, pieces {np_}")
    touch={p.name:0 for p in parts}
    for (p,a),(q,b) in itertools.combinations(zip(parts,sol),2):
        v=(a^b).volume()
        if v>.6: ok=False; print(f"  CLASH {p.name} x {q.name}: {v:.1f} mm3")
        if a.min_gap(b,.3)<.2: touch[p.name]+=1; touch[q.name]+=1
    lone=[n for n,c in touch.items() if not c]; print(f"{name}: {len(parts)} parts, clashes/size/thin {'OK' if ok else 'SEE ABOVE'}, touching nothing: {lone}")
    allv=np.vstack([mesh(p).vertices for p in parts]); print("  overall W x D x H",np.round(np.ptp(allv,axis=0),1)); return ok
def render(path,views,size=(1500,900)):
    """small z-buffer renderer (plain ply + etch lines)"""
    from PIL import Image
    W_,H_=size[0]//len(views),size[1]; out=Image.new("RGB",(W_*len(views),H_),"#fbfaf7")
    for i,(parts,az,el) in enumerate(views):
        ss=2; w,h=W_*ss,H_*ss; img=np.tile(np.array([251,250,247],float),(h,w,1)); zb=np.full((h,w),-1e9)
        a,e=math.radians(az),math.radians(el); fwd=np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e)]); rt=np.cross(fwd,Z); rt/=np.linalg.norm(rt); up=np.cross(rt,fwd)
        V=np.vstack([mesh(p).vertices for p in parts]); P=np.c_[V@rt,V@up]; lo,hi=P.min(0),P.max(0); sc=min(w*.9/(hi-lo)[0],h*.9/(hi-lo)[1]); off=np.array([w,h])/2-sc*(lo+hi)/2
        pr=lambda v:(v@rt*sc+off[0],h-(v@up*sc+off[1]),-(v@fwd))
        for p in parts:
            m=mesh(p)
            for f,n in zip(m.faces,m.face_normals):
                t=m.vertices[f]; x,y,d=pr(t)
                x0,x1,y0,y1=int(max(0,x.min())),int(min(w-1,x.max()+1)),int(max(0,y.min())),int(min(h-1,y.max()+1))
                if x1<=x0 or y1<=y0: continue
                den=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
                if abs(den)<1e-9: continue
                gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); l0=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/den; l1=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/den; l2=1-l0-l1
                z=l0*d[0]+l1*d[1]+l2*d[2]; ok=(l0>=-1e-3)&(l1>=-1e-3)&(l2>=-1e-3)&(z>zb[y0:y1+1,x0:x1+1])
                sh=.62+.38*abs(n@np.array([.35,-.75,.56])); edge=abs(n@p.n)<.5; col=np.array([232,208,163])*sh*(.72 if edge else 1)
                zb[y0:y1+1,x0:x1+1][ok]=z[ok]; img[y0:y1+1,x0:x1+1][ok]=col
        for p in parts:
            if fwd@p.n<=0: continue
            for l in p.e:
                q=np.array(l.coords); 
                for s0,s1 in zip(q,q[1:]):
                    n=max(2,int(np.linalg.norm(s1-s0)*sc*1.3)); t=np.linspace(0,1,n)[:,None]; uv=s0+(s1-s0)*t; x,y,d=pr(p.o+uv[:,:1]*p.u+uv[:,1:]*p.v)
                    xi,yi=np.round(x).astype(int),np.round(y).astype(int); g=(xi>=0)&(xi<w-1)&(yi>=0)&(yi<h-1); xi,yi,d=xi[g],yi[g],d[g]; g=d>zb[yi,xi]-.6
                    img[yi[g],xi[g]]=[120,74,36]
        im=Image.fromarray(img.clip(0,255).astype(np.uint8)).resize((W_,H_),Image.LANCZOS); out.paste(im,(i*W_,0))
    out.save(path)
if __name__=="__main__":
    mode,out=sys.argv[1],Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True); S=float(sys.argv[3]) if len(sys.argv)>3 else 48.
    r=room(); m=mini(S)["mini"]; ok=[check(f"mini 1:{S:g}",m),check("room",r["room"]),check("room+cap",r["room"]+r["cap"])]
    if mode=="check":
        render(out/"mini.png",[(m,25,18),(m,205,18)]); render(out/"room.png",[(r["room"]+r["cap"],-28,18),(r["room"]+r["cap"],152+20,14)])
    else:
        if not all(ok): sys.exit("checks failed: no cut files")
        import quickplate as qp
        for stem,ps in(("dh_mini",m),("dh_room",r["room"]),("dh_roof",r["cap"])):
            fs=[]; kept=0
            for p in ps:
                for i,g in enumerate(getattr(p.g,"geoms",[p.g])):
                    x0,y0,*_=g.bounds; nm=p.name+(f"_{i+1}" if p.g.geom_type=="MultiPolygon" else ""); et=[affinity.translate(e,-x0,-y0) for e in trimmed(p,g)]; kept+=sum(e.length for e in et)
                    fs.append(qp.save_part(out/"parts"/stem/f"{nm}.json",affinity.translate(g,-x0,-y0),name=nm,etch=et,validate=False))
            print(f"{stem}: etched {kept/1000:.2f} m of {sum(e.length for p in ps for e in p.e)/1000:.2f} m drawn")
            qp.plate(fs,(300,300),"ply3",out/"gcode",stem,rot_step=90,tries=25,margin=1)
