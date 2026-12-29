"""Nano house 2: one ply3 sheet, no glue. One-storey house + attic + bolt-on 6-sided turret, open at the back.
    python3 nano2.py check OUT | plate OUT
One joint everywhere (Alex, 2026-12-29, after building nano 1): the TAB carries the screw. A tab goes through a closed slot in
the other panel and the M3 x 8 runs down the middle of it into a captive nut, so the tab takes every sideways load and the
screw only pulls. The head (5.5) spans the slot (2.6) and bears on the panel.
  * the screw slot ends at the nut pocket; pocket position comes from the screw length: head to pocket end = 8.33 (nano 1's depth, proven)
  * no bottom floor: the table is the floor. Walls hang on the floor above; the house's front corners get one low screw each,
    turret walls only meet floors (works for any corner angle)
  * a seam between levels steps up and down across the floor's edge, so each floor is screwed to the level below AND above
  * a turret bolts on from inside the house: screw through house wall + turret panel into the turret's floor, whose
    height is offset from the house floor so the screws can be reached"""
import math, sys
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
import house as H, nano as N
from house import Part, X, Y, Z, T, L, rect, siding, bricks, boards, panes, paneldoor
KERF=.15; FIT=0.                         # FIT: slot minus tab; 0 for the 3D check, SNUG for the cut files
SNUG=-.05; REACH,NUT_AF,NUT_T,SCREW=T+5.7,5.6,2.5,8.
W,D,A=78.,68.,54.                        # width, depth, attic floor underside; the table is z = 0
PIL,ZC=4.,14.                            # side walls run past the front as corner boards; height of the corner screws
EDGE=4.; EAVE=A+T+2*EDGE; SL=math.radians(48); YM=D/2
S6,PY=26.,8.; AP=S6*math.sqrt(3)/2; CX=W+T+AP; ZT=(43.5,100.4); TOP=ZT[1]+T+EDGE; B=math.radians(58); RU=AP+T+.3
def joint(rec,ins,p,a,w,tab=9.,stack=T,nut=True,thru=()):
    """tab of `ins` through `rec`. p = on the face under the screw head, centred on the tab; a = screw direction;
    w = along the joint; stack = everything between head and `ins`; thru = further panels that only get a 3.0 hole"""
    p,a,w=(np.array(v,float) for v in(p,a,w)); q=lambda d0,d1,h:Polygon([ins.uv(p+a*d+w*s) for d,s in((d0,-h),(d1,-h),(d1,h),(d0,h))])
    ins.g=ins.g.union(q(stack-T+.1,stack+.5,tab/2)); t=ins.n
    m=p+a*(stack-T); h,k=(tab+FIT)/2,(T+FIT)/2; rec.g=rec.g.difference(Polygon([rec.uv(m+w*i*h+t*j*k) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]))
    for r in thru: r.cut(Point(r.uv(p)).buffer(1.5,quad_segs=16))
    if nut:
        rec.cut(Point(rec.uv(m)).buffer(1.5,quad_segs=16)); ins.cut(q(stack-T-1,REACH,1.5)); ins.cut(q(REACH-NUT_T,REACH,NUT_AF/2))
        N.hw.append(("screw",p,a,SCREW)); N.hw.append(("nut",p+a*(REACH-NUT_T+.05),a,w))
def shingles(p,w=8.,h=6.,step=13.,band=False):
    """scalloped rows as few long strokes: every stroke's first 15 mm is etched three times, so short ones burn through"""
    x0,y0,x1,y1=p.g.bounds; o=[]
    hole=[q.bounds for q in p.g.interiors] if band else []      # band: no rows beside a slot, they would be short strokes
    for i in range(int((y1-y0)/h)+2):
        y=y1-1.5-i*h
        if any(a[1]-.3<y and y-.42*h<a[3]+.3 for a in hole): continue
        xs=np.arange(x0-w*(1+(i%2)/2),x1+w,w/8); o.append(LineString([(x,y-.42*h*abs(math.sin(math.pi*(x-x0+w*(i%2)/2)/w))) for x in xs]))
    p.etch(o,None,step)
def skin(p,z0,z1,keep,brick=True):
    x0,_,x1,_=p.g.bounds; lo=z0+(4 if brick else 0); r=box(x0+1,lo+.2,x1-1,z1).difference(unary_union(keep) if keep else box(0,0,0,0)); p.etch(siding(box(x0,lo,x1,z1),3.),r,3.4)
    if brick: p.etch(bricks(box(x0,z0,x1,lo),6,2),None)
def build():
    N.hw.clear(); mz=lambda z:z+T/2; ym,tn=YM,math.tan(SL)
    # ---- house
    slab=lambda n,z:Part(n,box(T,T,W-T,D),(0,0,z+T),X,Y,-Z)
    attic=slab("attic_floor",A); lo,hi=A-EDGE,A+T+EDGE; m0,m1=ym-8,ym+8
    F=Part("house_front",box(T,0,W-T,EAVE),(0,0,0),X,Z,Y)
    side=box(0,0,D,hi).difference(box(m0,lo,m1,hi+1)).union(Polygon([(-PIL,0),(1,0),(1,48),(0,48),(-PIL,44)])); tri=Polygon([(0,hi),(m0,hi),(m0,lo),(m1,lo),(m1,hi),(D,hi),(D,EAVE),(ym,EAVE+ym*tn),(0,EAVE)])
    fl=lambda g:affinity.scale(g,-1,1,origin=(D/2,0))
    Lw=Part("house_left",fl(side),(0,D,0),-Y,Z,X); Rw=Part("house_right",side,(W,0,0),Y,Z,-X); GL=Part("gable_left",fl(tri),(0,D,0),-Y,Z,X); GR=Part("gable_right",tri,(W,0,0),Y,Z,-X)
    for s,z in((attic,A),):
        for x in(20.,W-20): joint(F,s,(x,0,mz(z)),Y,X)
        for y in(12.,D-12): joint(Lw,s,(0,y,mz(z)),X,Y); joint(Rw,s,(W,y,mz(z)),-X,Y)
    joint(Lw,F,(0,T/2,ZC),X,Z); joint(Rw,F,(W,T/2,ZC),-X,Z)
    joint(GL,attic,(0,ym,mz(A)),X,Y); joint(GR,attic,(W,ym,mz(A)),-X,Y)
    c,s=math.cos(SL),math.sin(SL); d=np.array([0,c,s]); NN=np.array([0,-s,c]); P=lambda y:np.array([0,y,EAVE+y*tn]); y0,y1=-3.,ym+.5; sl=(y1-y0)/c; nt=(PY+S6/2+.5+T*s-y0)/c
    R=Part("roof_front",box(-4,0,W+4,sl).difference(box(W,-1,W+9,nt)),P(y0)+NN*T,X,d,-NN)
    for g,x in((GL,T/2),(GR,W-T/2)): joint(R,g,P(28.)+NN*T+X*x,-NN,d)
    # ---- turret: sides named by the compass angle they face; 60 and 120 (the back) stay open
    C=np.array([CX,PY,0]); e=lambda t:np.array([math.cos(math.radians(t)),math.sin(math.radians(t)),0.]); hexa=Polygon([(CX+S6*math.cos(math.radians(30+60*i)),PY+S6*math.sin(math.radians(30+60*i))) for i in range(6)])
    TP=[Part(("turret_floor_mid","turret_floor_top")[i],hexa,(0,0,z+T),X,Y,-Z) for i,z in enumerate(ZT)]; pan={}
    for t in(180,240,300,0):
        u=np.cross(Z,e(t)); q=pan[t]=Part(f"turret_{t}",box(0,0,S6,TOP),C+e(t)*(AP+T)-u*S6/2,u,Z,-e(t))
        for i,(pl,z) in enumerate(zip(TP,ZT)):
            port=t==180 and i==0; joint(q,pl,C+e(t)*(AP+T*(2 if port else 1))+Z*mz(z),-e(t),u,stack=T*(2 if port else 1),thru=(Rw,) if port else ())
    p180=pan[180]; at=lambda y,z:Point(p180.uv((W,y,z)))
    for y,z in((T/2,ZC),(12.,mz(A))): p180.cut(at(y,z).buffer(3.5))         # room for the right wall's screw heads
    b=np.array([W-T,9.,69.])                                              # second bolt: gable + turret panel, plain nut
    for q in(GR,p180): q.cut(Point(q.uv(b)).buffer(1.5,quad_segs=16))
    N.hw.append(("screw",b,X,SCREW)); N.hw.append(("nut",b+X*(2*T+.02),X,Y))
    # turret roof: three ribs cross at the centre (C from below, B, A drop on), one triangular face screwed to each rib arm
    tb=math.tan(B); zb=ZT[1]+T; rz=lambda z:RU-(z-EDGE)/tb; ap=EDGE+RU*tb; h1,h2=14.,28.; hw=(T/math.sin(math.pi/3)+T/math.tan(math.pi/3))/2+.05; ribs={}
    arm=[(0,0),(AP-.3,0),(AP-.3,EDGE+(RU-AP+.3)*tb),(0,ap)]; full=Polygon(arm[:3]+[(0,ap)]+[(-x,z) for x,z in arm[2:0:-1]])
    for n,t,cutz,top in(("C",300,(h1,99),32.),("B",240,(-1,h1+.2,h2,99),36.),("A",0,(-1,h2+.2),None)):
        g=full if top is None else full.intersection(box(-99,0,99,top))
        for a,b in zip(cutz[::2],cutz[1::2]): g=g.difference(box(-hw,a,hw,b))
        for x in(-20.,20.): g=g.difference(box(x-4.2,-1,x+4.2,2.2))      # the top floor's nuts stand proud here
        if n=="A": g=g.union(box(-2.6,ap-8,2.6,ap+7)).union(Point(0,ap+7).buffer(3.2)).union(Polygon([(-2.6,ap+9),(2.6,ap+9),(2.6,ap+13),(-2.6,ap+13)]))
        w=np.cross(Z,e(t)); ribs[t%180]=Part(f"cap_rib_{n}",g,C-w*T/2+Z*zb,e(t),Z,w)
    for r in(7.7,-7.7): joint(TP[1],ribs[120],C+e(300)*r+Z*(zb-T),Z,e(300))
    cb,sb=math.cos(B),math.sin(B); zlow=2.4; r0=rz(zlow); rt=3.6; faces=[]
    for t in range(0,360,60):
        No=e(t)*sb+Z*cb; v=-e(t)*cb+Z*sb; under=lambda r:C+e(t)*r+Z*(zb+EDGE+(RU-r)*tb); hh=(r0-rt)/cb; a,b=(r*math.tan(math.pi/6)-.1 for r in(r0,rt))
        f=Part(f"cap_{t}",Polygon([(-a,0),(a,0),(b,hh),(-b,hh)]),under(r0)+No*T,np.cross(v,No),v,-No); joint(f,ribs[t%180],under(16.)+No*T,-No,v); faces.append(f)
    # ---- openings + etching
    for q in(Rw,pan[180]):
        a,b=sorted((q.uv((W,8.3,0))[0],q.uv((W,16.,0))[0])); q.cut(box(a,-1,b,35)); q.etch([rect(a-1.3,-3,b-a+2.6,39.3)])
    k=[N.win(F,W-19,20)]; paneldoor(F,14,4.2,16,33,.3); F.etch([rect(12.2,4.2,19.6,34.8)]); k.append(box(12.2,4,31.8,39)); skin(F,0,EAVE-3,k); F.etch([L((1,EAVE-2),(W-1,EAVE-2))])
    k=[N.win(Lw,D-32,19)]; skin(Lw,0,hi,k); k=[N.win(Rw,42,19)]; skin(Rw,0,hi,k+[box(-9,-1,PY+S6/2+.4,99)])
    for g in(GL,GR): shingles(g,7.,5.)
    for t in(240,300,0): k=[N.win(pan[t],S6/2,z,w=9.,h=h) for z,h in((21,13),(60,22))]; skin(pan[t],0,TOP,k)
    for p in(attic,*TP): p.etch(boards(p.g,5),None,5.5)
    shingles(R)
    for p in faces: shingles(p,step=9.,band=True)
    return dict(house=[F,Lw,Rw,attic,GL,GR,R],turret=TP+list(pan.values()),cap=[ribs[120],ribs[60],ribs[0]]+faces)
def access(A_):
    """which screws a straight 50 mm driver (4 mm shaft) reaches in the finished house"""
    ms=[(p.name,H.mesh(p)) for p in A_]; bad=[]
    import manifold3d as mf
    s=lambda m:mf.Manifold(mf.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32))); q=[(n,s(m)) for n,m in ms]
    for k,o,a,l in N.hw:
        if k=="screw":
            c=s(N.cyl(o-a*53,a,2.,49.9)); hit=[n for n,m in q if (c^m).volume()>.1]
            if hit: bad.append((tuple(float(round(v,1)) for v in o),hit))
    print(f"  driver blocked in the finished house for {len(bad)}:",*bad,sep="\n    ")
if __name__=="__main__":
    mode,out=sys.argv[1],Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True); g=build(); P_=[p for v in g.values() for p in v]
    ok=H.check("nano2",P_); ok&=N.hwcheck(P_); access(P_); N.HWN=len(N.hw)//2
    if mode=="check":
        class M:
            def __init__(s,m): s.m=m; s.e=[]; s.n=np.array([0,0,1.])
        base=H.mesh; H.mesh=lambda p:p.m if isinstance(p,M) else base(p); h=[M(m) for _,m in N.hardware()]
        H.render(out/"nano2.png",[(P_+h,25,18),(P_+h,205,18)])
        import copy
        def ex(p):
            q=copy.copy(p); n=p.name; d=np.zeros(3)
            if n.startswith("house_") and "floor" not in n or n.startswith("gable"): d=-p.n*24
            if n in("attic_floor","gable_left","gable_right"): d=d+Z*34
            if n=="roof_front": d=-p.n*30+Z*42
            if n.startswith("turret"): d=X*80+(-p.n*20 if "floor" not in n else 0)
            if n.startswith("cap"): d=X*80+Z*(45 if "rib" in n else 70)+(-p.n*14 if "rib" not in n else Z*{"C":0,"B":28,"A":60}[n[-1]]-X*(0 if n[-1]=="C" else 0))
            if "rib" in n: d=d-X*150+Y*0+Z*30
            q.o=q.o+d; return q
        H.render(out/"nano2_exploded.png",[([ex(p) for p in P_],28,20)],(1600,1300))
    elif ok:
        import quickplate as qp
        FIT=SNUG; g=build(); P_=[p for v in g.values() for p in v]+N.coupon()[:0]; fs=[]
        for p in P_:
            x0,y0,*_=p.g.bounds; et=[affinity.translate(q,-x0,-y0) for q in H.trimmed(p,p.g)]
            fs.append(qp.save_part(out/"parts"/f"{p.name}.json",affinity.translate(p.g,-x0,-y0),name=p.name,etch=et,validate=False))
        qp.plate(fs,(300,250),"ply3",out/"gcode","dh_nano2",rot_step=90,tries=40,margin=1,kerf=KERF)
    else: sys.exit("checks failed: no cut files")
