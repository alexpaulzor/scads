"""Nano house: one ply3 sheet that tests the no-glue, flat-pack, modular construction (M3 screws + captive nuts).
    python3 nano.py check OUT | plate OUT
Rules under test (every level and wing uses the same ones):
  * floors sit INSIDE the walls; a screw goes through the wall into a nut slot in the floor's edge
  * a wall's top edge has one raised tongue. The floor above rests on it with a tab, screwed DOWN into a nut slot in the
    tongue; the wall above is notched to drop over tongue, tab and screw head. So: floor first, its screws, then its walls
  * front/side corners interlock with fingers, no screws; a wing's front wall and back pier screw to the tower wall
  * the roof is just another level: two gables on the attic floor, roof plates screwed to the gables"""
import math, sys, itertools
from pathlib import Path
import numpy as np
from shapely.geometry import Polygon, LineString, Point, box
from shapely import affinity
import house as H
from house import Part, X, Y, Z, T, L, rect, circ, siding, bricks, scales, boards, panes, paneldoor
H.C=0.0; KERF=0.15                       # slots drawn at the true thickness; kerf compensation does the rest
W,D,HT=60.,56.,48.; BW,YS=55.,8.; E=4.5  # tower, level height, wing width + set-back, floor's underside above the seam
NUT_AF,NUT_T,NUT_AT,SLOT=5.6,2.5,3.2,14. # nut slot: across flats, thickness, distance in from the edge; screw slot depth
TG=14.; HEAD=(6.8,3.5)                   # tongue width; head pocket width, height
R=W/2*math.tan(math.radians(55)); SB=15.; SA=.78*D; FA,FB=13.,47.
hw=[]                                    # screws + nuts as solids for the clash check: (kind, origin, axis, size)
def screw(head,axis,into,wide,through=(),ln=10.,edge=None):
    """M3 along `axis` from the head's underside `head`. through: parts it crosses (3.0 holes). into: part with the nut slot;
    edge = distance from the head's underside to that part's edge; wide = in-plane direction of the nut slot"""
    h,a,w=(np.array(v,float) for v in(head,axis,wide)); e=T if edge is None else edge
    for p in through: p.cut(Point(p.uv(h)).buffer(1.5,quad_segs=16))
    def quad(d0,d1,hw_): return Polygon([into.uv(h+a*(e+d)+w*s) for d,s in((d0,-hw_),(d1,-hw_),(d1,hw_),(d0,hw_))])
    into.cut(quad(-.5,SLOT,1.5)); into.cut(quad(NUT_AT,NUT_AT+NUT_T,NUT_AF/2)); hw.append(("screw",h,a,ln)); hw.append(("nut",h+a*(e+NUT_AT+.05),a,w))
def wall(name,o,u,n,ln,x0,b,top=True,hh=HT,z=0.,notch=True):
    """a level's wall seen from outside: length ln, tongue / notch centred at b (along u), bottom seam at height z"""
    g=box(0,0,ln,hh)
    if top: g=g.union(box(b-TG/2,hh-.01,b+TG/2,hh+E))
    p=Part(name,g,np.array(o,float)+Z*z,u,Z,n); p.b=b
    if notch: p.g=p.g.difference(box(b-TG/2,-1,b+TG/2,E+T)).difference(box(b-HEAD[0]/2,E,b+HEAD[0]/2,E+T+HEAD[1]))
    return p
def skin(p,x0,x1,z0,z1,keep,sp=3.):
    from shapely.ops import unary_union
    r=box(x0,z0,x1,z1).difference(unary_union(keep)); p.etch(siding(box(x0,z0,x1,z1),sp),r,sp*1.1)
def win(p,cx,z0,w=11.,h=17.):
    p.cut(panes(cx-w/2,z0,w,h,3.,False)); c=1.8; a=box(cx-w/2-c,z0-c,cx+w/2+c,z0+h+c); t=Polygon([(cx-w/2-c-1,z0+h+c),(cx+w/2+c+1,z0+h+c),(cx,z0+h+c+4)])
    p.etch([LineString(a.exterior.coords),LineString(t.exterior.coords)]); return a.union(t)
def build():
    hw.clear(); P=[]; zf=lambda i:i*HT+E+T                       # top of floor i
    def tower(i):
        z=i*HT; f=wall(f"T{i+1}_front",(0,0,0),X,Y,W,0,FB,z=z); l=wall(f"T{i+1}_left",(0,D,0),-Y,X,D,0,D-SB,z=z); r=wall(f"T{i+1}_right",(W,0,0),Y,-X,D,0,SB,z=z)
        for w,x in((l,0),(r,W-T)): H.fingers(f,w,(x,0,x+T,T),z,z+HT,5)
        return f,l,r
    def slab(name,i,x0,y0,x1,y1,tabs):
        p=Part(name,box(x0,y0,x1,y1),(0,0,zf(i)),X,Y,-Z)
        for t in tabs: p.tab((*t[:2],zf(i)-T,*t[2:],zf(i)))
        return p
    tt=[(FB-TG/2,0,FB+TG/2,T),(0,SB-TG/2,T,SB+TG/2),(W-T,SB-TG/2,W,SB+TG/2)]
    f1,l1,r1=tower(0); f2,l2,r2=tower(1); s1,s2=(slab(f"T{i+1}_floor",i,T,T,W-T,D,tt) for i in(0,1)); s3=slab("attic_floor",2,T,T,W-T,D-T,tt+[(W-FB-TG/2,D-T,W-FB+TG/2,D)])
    for i,(f,l,r,s) in enumerate(((f1,l1,r1,s1),(f2,l2,r2,s2))):
        zc=zf(i)-T/2; screw((FA,0,zc),Y,s,X,[f]); screw((0,SA,zc),X,s,Y,[l]); screw((W,SA,zc),-X,s,Y,[r])
    for (f,l,r),s,i in(((f1,l1,r1),s2,1),((f2,l2,r2),s3,2)):    # floor above, down into the tongues
        screw((FB,T/2,zf(i)),-Z,f,X,[s])
        if i==1: screw((T/2,SB,zf(i)),-Z,l,Y,[s]); screw((W-T/2,SB,zf(i)),-Z,r,Y,[s])
    # gables: a wall whose top is the roof slope
    h0=E+T; gp=Polygon([(0,0),(W,0),(W,h0),(W/2,h0+R),(0,h0)]); G=[]
    for nm,o,u,n in(("gable_front",(0,0,2*HT),X,Y),("gable_back",(W,D,2*HT),-X,-Y)):
        p=wall(nm,o,u,n,W,0,FB,top=False,hh=h0); p.g=p.g.union(gp.difference(box(0,0,W,h0))).difference(box(FB-HEAD[0]/2,E,FB+HEAD[0]/2,E+T+HEAD[1])); G.append(p)
    zc=zf(2)-T/2; screw((FA,0,zc),Y,s3,X,[G[0]]); screw((W-FA,D,zc),-Y,s3,X,[G[1]])
    zr=2*HT+h0; rf,a=H.roofA(("roof_left","roof_right"),W/2,zr,W,R,6.,-4.,D+4.,.25,6,4.4); c,s=math.cos(a),math.sin(a); m=.47*W/2/c
    for g,y,yc in((G[0],0,T/2),(G[1],D-T,D-T/2)):
        H.rooftabs(rf,g,W/2,zr,W,R,y,(.80,),7.)
        for r,sg in zip(rf,(-1,1)):
            d=np.array([sg*c,0,-s]); N=np.array([sg*s,0,c]); screw(np.array([W/2,yc,zr+R])+d*m+N*T,-N,g,d,[r])
    # wing
    x1=W+BW; b=W+BW-FA; fw=wall("wing_front",(W,YS,0),X,Y,BW,0,b-W); rw=wall("wing_right",(x1,YS,0),Y,-X,D-YS,0,SB); H.fingers(fw,rw,(x1-T,YS,x1,YS+T),0,HT,5)
    pw=23.; pb=8.5; pt=5.5; pier=Part("wing_pier",box(0,0,pw,HT).union(box(pb-pt,HT-.01,pb+pt,HT+E)).difference(box(pb-pt,-1,pb+pt,E+T)).difference(box(pb-HEAD[0]/2,E,pb+HEAD[0]/2,E+T+HEAD[1])),(W+pw,D,0),-X,Z,-Y)
    # pier is seen from behind: u runs from its free edge to the tower
    pier.g=affinity.scale(pier.g,-1,1,origin=(pw/2,0)); px=W+pb
    wt=[(b-TG/2,YS,b+TG/2,YS+T),(x1-T,YS+SB-TG/2,x1,YS+SB+TG/2),(px-pt,D-T,px+pt,D)]
    w1=slab("wing_floor",0,W,YS+T,x1-T,D-T,wt); w2=slab("wing_roof",1,W,YS+T,x1-T,D-T,wt); ya=YS+.75*(D-YS); zc=zf(0)-T/2
    for q in(w1,w2): q.cut(box(W-1,SA-3.5,W+3.6,SA+3.5))         # room for the tower wall's screw heads
    screw((W+13,YS,zc),Y,w1,X,[fw]); screw((x1,ya,zc),-X,w1,Y,[rw]); screw((W+18,D,zc),-Y,w1,X,[pier])
    for q,p,v in(((b,YS+T/2),fw,X),((x1-T/2,YS+SB),rw,Y),((px,D-T/2),pier,X)): screw((*q,zf(1)),-Z,p,v,[w2])
    for y,p in((YS+T/2,fw),(D-T/2,pier)): screw((W-T,y,26.),X,p,Z,[r1])
    # openings + etching (outside faces; floors from above)
    r1.cut(box(23,zf(0),35,zf(0)+27)); r1.etch([rect(21.2,zf(0),15.6,29)])
    for p,ln,cx,mode in((f1,W,W/2,0),(l1,D,D/2,0),(r1,D,29,1),(f2,W,W/2,0),(l2,D,D/2,0),(r2,D,D/2,0),(fw,BW,BW*.42,2),(rw,D-YS,(D-YS)*.55,0)):
        k=[]
        if mode==0: k.append(win(p,cx,17))
        if mode==1: k.append(box(21.2,0,36.8,zf(0)+29))
        if mode==2: paneldoor(p,cx-8,zf(0),16,33,.3); p.etch([rect(cx-9.8,zf(0)-.6,19.6,35.4)]); k.append(box(cx-9.8,0,cx+9.8,zf(0)+34.8))
        lo=0. if p in(f2,l2,r2) else 4.2
        skin(p,2.7,ln-2.7,lo,HT,k)
        if lo: p.etch(bricks(box(0,0,ln,4.2),6,2.1))
    for g in G: g.etch(scales(box(0,h0+1,W,h0+R),5,3.6)); g.etch([L((0,h0+1),(W,h0+1))])
    for p in(s1,s2,s3,w1): p.etch(boards(p.g,5),None,5.5)
    for p in rf+[w2]: p.etch(scales(p.g,6,4.4))
    return dict(tower1=[s1,l1,r1,f1],tower2=[s2,l2,r2,f2],roof=[s3]+G+rf,wing=[w1,fw,rw,pier,w2])
def coupon():
    """fit strip: tab slots 2.53..2.73 (1-4 marks; 2.63 is the drawing), nut slots 5.5..5.7 wide, and a tab to try"""
    p=Part("fit_strip",box(0,0,66,20),(0,0,0),X,Y,-Z)
    for i,w in enumerate((2.53,2.58,2.63,2.68)):
        x=5+i*7; p.cut(box(x-w/2,4,x+w/2,12)); p.etch([L((x-1.8+j*1.2,14),(x-1.8+j*1.2,17)) for j in range(i+1)])
    for i,w in enumerate((5.5,5.6,5.7)):
        x=36+i*11; p.cut(box(x-1.5,-1,x+1.5,12)); p.cut(box(x-w/2,NUT_AT,x+w/2,NUT_AT+NUT_T)); p.etch([L((x-1.8+j*1.2,14),(x-1.8+j*1.2,17)) for j in range(i+1)])
    t=Part("fit_tab",box(0,0,16,8).union(box(4,7,12,14)),(80,0,0),X,Y,-Z); return [p,t]
def cyl(o,a,r,l,n=24,w=None):
    import trimesh
    m=trimesh.creation.cylinder(radius=r,height=l,sections=n); a=np.array(a,float); u=np.array(w,float) if w is not None else np.cross(a,[.3,.5,.8]); u/=np.linalg.norm(u); v=np.cross(a,u); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2],M[:3,3]=u,v,a,np.array(o)+a*l/2; m.apply_transform(M); return m
def hardware():
    out=[]
    for k,o,a,x in hw:
        if k=="screw": out.append(("shank",cyl(o,a,1.45,x))); out.append(("head",cyl(o-a*3.,a,2.75,2.99)))
        else:                                                    # hex, flats across the slot's width
            v=np.cross(a,x); out.append(("nut",cyl(o,a,5.5/2/math.cos(math.pi/6),2.4,6,v)))
    return out
def hwcheck(parts):
    import manifold3d as mf
    s=lambda m:mf.Manifold(mf.Mesh(np.array(m.vertices,np.float32),np.array(m.faces,np.uint32))); ok=True; hs=hardware(); H_=[(k,s(m)) for k,m in hs]
    for p in parts:
        q=s(H.mesh(p))
        for i,(k,h) in enumerate(H_):
            v=(q^h).volume()
            if v>.8: ok=False; print(f"  HARDWARE {k} #{i//3} x {p.name}: {v:.1f} mm3")
    for (i,(k,a)),(j,(q,b)) in itertools.combinations(enumerate(H_),2):
        if i//3!=j//3 and (a^b).volume()>.05: ok=False; print(f"  HARDWARE {k} #{i//3} x {q} #{j//3}")
    print(f"  {len(hs)//3} screws + nuts, clear of everything: {ok}"); return ok
if __name__=="__main__":
    mode,out=sys.argv[1],Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True); g=build(); A=[p for v in g.values() for p in v]
    ok=H.check("nano",A); ok&=hwcheck(A); ok&=H.check("coupon",coupon())
    if mode=="check":
        class M:
            def __init__(s,m): s.m=m; s.e=[]; s.n=np.array([0,0,1.])
        base=H.mesh; H.mesh=lambda p:p.m if isinstance(p,M) else base(p); h=[M(m) for _,m in hardware()]
        H.render(out/"nano.png",[(A+h,25,18),(A+h,205,18)])
        import copy
        def mv(n,d): return [setattr(q,"o",q.o+np.array(d,float)) or q for q in(copy.copy(p) for p in A) if q.name in n]
        ex=[]
        for p in A:
            lv=0 if p.name.startswith(("T1","wing")) else 1 if p.name.startswith("T2") else 2
            d=-p.n*(26 if "floor" not in p.name and p.name!="wing_roof" else 0)+Z*lv*52+X*(70 if p.name.startswith("wing") else 0)+(Z*22 if p.name=="wing_roof" else 0)
            if p.name=="wing_pier": d=d+Y*0
            ex+=mv([p.name],d)
        H.render(out/"nano_exploded.png",[(ex,28,20)],(1500,1100))
    elif ok:
        import quickplate as qp
        fs=[]
        for p in A+coupon():
            x0,y0,*_=p.g.bounds; et=[affinity.translate(e,-x0,-y0) for e in H.trimmed(p,p.g)]
            fs.append(qp.save_part(out/"parts"/f"{p.name}.json",affinity.translate(p.g,-x0,-y0),name=p.name,etch=et,validate=False))
        qp.plate(fs,(300,240),"ply3",out/"gcode","dh_nano",rot_step=90,tries=40,margin=1,kerf=KERF)
    else: sys.exit("checks failed: no cut files")
