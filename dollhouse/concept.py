"""Victorian dollhouse concept drawings (1:12, mm). Writes SVG sheets; no cut files.
   python3 concept.py OUTDIR
Section A: 3-level front-gabled tower. Section B: 2-storey wing + porch, set back. Back is open."""
import math, sys, itertools
from pathlib import Path
T=2.63; LIM=290.0
AW,AD=250.,270.; BW,BD=285.,220.; FH=240.; KNEE=120.; PL=20.; PITCH_A=55.; RISE_B=110.; OH=15.
RISE_A=AW/2*math.tan(math.radians(PITCH_A)); SLOPE_A=AW/2/math.cos(math.radians(PITCH_A))+OH
SLOPE_B=math.hypot(BD/2,RISE_B)+OH; PORCH=80.; TW=170.; THAT=210.; TKNEE=70.
TOTAL_H=PL+2*FH+KNEE+RISE_A
def panels():
    p=[]
    add=lambda n,w,h,q=1:p.append((n,w,h,q))
    add("A floors",AW,AD,3); add("B floors",BW,BD,3)
    add("A front walls",AW,FH,2); add("A front attic wall",AW,KNEE); add("A front gable",AW,RISE_A)
    add("A left walls",AD,FH,2); add("A left attic wall",AD,KNEE)
    add("A/B shared walls",AD,FH,2); add("A right attic wall",AD,KNEE)
    add("B front walls",BW,FH,2); add("B right walls",BD,FH,2); add("B right gable",BD,RISE_B)
    add("A roof slopes",AD+OH,SLOPE_A,2); add("B roof slopes",BW,SLOPE_B,2)
    return p
BARE=dict(bg="#fbfaf7",A="#e6cfa3",B="#e6cfa3",trim="#f0dfba",roof="#dcc190",line="#7a4e26",glass="#fbfaf7",door="#d8b981",pl="#dcc190",ch="#dcc190",out="#5a3a1c",txt="#333")
PAINT=dict(bg="#fbfaf7",A="#d9a0a3",B="#d9a0a3",trim="#fbf4e6",roof="#5d6b78",line="#00000040",glass="#cfe3ea",door="#5b7f6d",pl="#b9b2a8",ch="#a9604f",out="#4a3b3b",txt="#333")
class S:
    n=itertools.count()
    def __init__(s,th): s.t=th; s.o=[]
    def poly(s,pts,fill,w=.9,st=None): s.o.append(f'<polygon points="{" ".join(f"{x:.2f},{-y:.2f}" for x,y in pts)}" fill="{fill}" stroke="{st or s.t["out"]}" stroke-width="{w}" stroke-linejoin="round"/>')
    def rect(s,x,y,w,h,fill,lw=.9,st=None): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fill,lw,st)
    def path(s,d,lw=.6,fill="none",st=None): s.o.append(f'<path d="{d}" fill="{fill}" stroke="{st or s.t["line"]}" stroke-width="{lw}"/>')
    def line(s,a,b,c,d,lw=.6,st=None): s.path(f"M{a:.2f},{-b:.2f}L{c:.2f},{-d:.2f}",lw,st=st)
    def circ(s,x,y,r,fill,lw=.9,st=None): s.o.append(f'<circle cx="{x:.2f}" cy="{-y:.2f}" r="{r}" fill="{fill}" stroke="{st or s.t["out"]}" stroke-width="{lw}"/>')
    def text(s,x,y,t,sz=11,a="middle",w=400,col=None): s.o.append(f'<text x="{x:.1f}" y="{-y:.1f}" font-size="{sz}" text-anchor="{a}" font-weight="{w}" fill="{col or s.t["txt"]}">{t}</text>')
    def clip(s,pts,f):
        i=f"c{next(S.n)}"; s.o.append(f'<clipPath id="{i}"><polygon points="{" ".join(f"{x:.2f},{-y:.2f}" for x,y in pts)}"/></clipPath><g clip-path="url(#{i})">'); f(); s.o.append("</g>")
def bb(p): xs,ys=zip(*p); return min(xs),min(ys),max(xs),max(ys)
def siding(s,p,col,pitch=8):
    s.poly(p,col); x0,y0,x1,y1=bb(p)
    s.clip(p,lambda:[s.line(x0,y0+k*pitch,x1,y0+k*pitch) for k in range(1,int((y1-y0)/pitch)+1)])
def scales(s,p,col,w=14,h=9):
    s.poly(p,col); x0,y0,x1,y1=bb(p)
    def f():
        for r in range(int((y1-y0)/h)+2):
            y=y1-r*h; d="";x=x0-w*(1+(r%2)/2)
            d=f"M{x:.2f},{-y:.2f}"
            while x<x1+w: x+=w; d+=f"a{w/2:.2f},{h:.2f} 0 0 0 {w:.2f},0"
            s.path(d)
    s.clip(p,f)
def bricks(s,x,y,w,h,col,bw=16,bh=6):
    s.rect(x,y,w,h,col)
    def f():
        for r in range(int(h/bh)+1):
            s.line(x,y+r*bh,x+w,y+r*bh,.5)
            k=x-(r%2)*bw/2
            while k<x+w: s.line(k,y+r*bh,k,y+(r+1)*bh,.5); k+=bw
    s.clip([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],f)
def window(s,x,y,w,h,c=7,hood=True):
    s.rect(x-c,y-c,w+2*c,h+2*c,s.t["trim"]); s.rect(x-c-3,y-c-4,w+2*c+6,5,s.t["trim"])
    if hood:
        s.poly([(x-c-4,y+h+c),(x+w+c+4,y+h+c),(x+w/2,y+h+c+15)],s.t["trim"])
        s.circ(x+w/2,y+h+c+5,2.6,"none",.6,s.t["line"])
    s.rect(x,y,w,h,s.t["glass"]); s.line(x,y+h/2,x+w,y+h/2,2.4,s.t["trim"]); s.line(x,y+h/2-1.2,x+w,y+h/2-1.2,.5,s.t["out"]);s.line(x,y+h/2+1.2,x+w,y+h/2+1.2,.5,s.t["out"])
    s.line(x+w/2,y+h/2,x+w/2,y+h,1.6,s.t["out"])
def door(s,x,y,w=76,h=169):
    s.rect(x-8,y,w+16,h+34,s.t["trim"]); s.rect(x,y+h+6,w,20,s.t["glass"]); s.rect(x,y,w,h,s.t["door"])
    s.rect(x+12,y+84,w-24,h-96,s.t["glass"])
    for a in (0,1): s.rect(x+10+a*(w/2-7),y+12,w/2-13,58,"none",.7,s.t["line"])
    s.circ(x+w-6,y+76,2.4,s.t["trim"],.6)
def band(s,x,y,w,h=12):
    s.rect(x,y-h/2,w,h,s.t["trim"]); k=x+7
    while k<x+w-4: s.circ(k,y,2,"none",.6,s.t["line"]); k+=11
def corner(s,x,y,h,w=9): s.rect(x,y,w,h,s.t["trim"]); s.line(x+w/2,y+3,x+w/2,y+h-3)
def barge(s,cx,y,hw,rise,t=15):
    L=math.hypot(hw,rise)
    for sg in (-1,1):
        s.poly([(cx,y+rise+10),(cx+sg*(hw+OH),y-OH*rise/hw+10),(cx+sg*(hw+OH),y-OH*rise/hw-t+4),(cx,y+rise-t+4)],s.t["trim"])
        for k in range(1,int(L/15)+1):
            f=k*15/L
            if f<.97: s.circ(cx+sg*hw*f,y+rise*(1-f)-t+5,4.6,s.t["trim"],.7); s.circ(cx+sg*hw*f,y+rise*(1-f)-t+5,1.5,s.t["bg"],.5)
    s.rect(cx-2.5,y+rise+4,5,24,s.t["trim"]); s.circ(cx,y+rise+31,4.5,s.t["trim"])
def cresting(s,x0,x1,y):
    x=x0
    while x<x1-6: s.path(f"M{x:.1f},{-y:.1f}q6,-16 12,0",1.6,st=s.t["out"]); s.circ(x+6,y+10,1.8,s.t["trim"],.6); x+=12
def secA(s,x,bay=False):
    y=PL; bricks(s,x-3,0,AW+6,PL,s.t["pl"],24,10)
    siding(s,[(x,y),(x+AW,y),(x+AW,y+2*FH+KNEE),(x,y+2*FH+KNEE)],s.t["A"])
    g=y+2*FH+KNEE; scales(s,[(x,g),(x+AW,g),(x+AW/2,g+RISE_A)],s.t["A"])
    for h in (0,1): corner(s,x+h*(AW-9),y,2*FH+KNEE)
    cx=x+AW/2
    if bay:
        for a,w in ((-80,38),(-42,84),(42,38)):
            siding(s,[(cx+a,y),(cx+a+w,y),(cx+a+w,y+205),(cx+a,y+205)],s.t["A"]); window(s,cx+a+9,y+62,w-18,112,5,False)
        s.poly([(cx-88,y+205),(cx+88,y+205),(cx+62,y+228),(cx-62,y+228)],s.t["roof"]); cresting(s,cx-60,cx+60,y+228)
    else:
        s.rect(cx-92,y+52,184,136,s.t["trim"])
        for a,w in ((-80,34),(-37,74),(46,34)): window(s,cx+a,y+62,w,112,5,False)
        s.rect(cx-98,y+184,196,9,s.t["trim"])
        for k in range(3): s.rect(cx-84+k*(168/3)+2,y+24,168/3-4,20,"none",.7,s.t["line"])
    band(s,x-4,y+FH,AW+8)
    for a in (-66,18): window(s,cx+a,y+FH+62,48,112)
    band(s,x-4,y+2*FH,AW+8)
    for a in (-53,-15,23): window(s,cx+a,y+2*FH+34,30,72,4,False)
    s.rect(x-4,g-6,AW+8,12,s.t["trim"])
    s.circ(cx,g+62,25,s.t["trim"]); s.circ(cx,g+62,18,s.t["glass"])
    for k in range(4): a=k*math.pi/4; s.line(cx-18*math.cos(a),g+62-18*math.sin(a),cx+18*math.cos(a),g+62+18*math.sin(a),1,s.t["out"])
    barge(s,cx,g,AW/2,RISE_A)
def secB(s,x,porch=True,right=True,dormer=False):
    y=PL; e=y+2*FH
    bricks(s,x,0,BW+(3 if right else 0),PL,s.t["pl"],24,10)
    cxh=x+BW*(.72 if right else .28); bricks(s,cxh-17,e+60,34,RISE_B-60+62,s.t["ch"],12,5); s.rect(cxh-21,e+RISE_B+62,42,8,s.t["ch"])
    siding(s,[(x,y),(x+BW,y),(x+BW,e),(x,e)],s.t["B"]); corner(s,x+(BW-9 if right else 0),y,2*FH)
    band(s,x,y+FH,BW)
    xr=(x,x+BW+OH) if right else (x-OH,x+BW)
    scales(s,[(xr[0],e-8),(xr[1],e-8),(xr[1],e+RISE_B),(xr[0],e+RISE_B)],s.t["roof"],16,11); cresting(s,xr[0]+4,xr[1],e+RISE_B)
    s.rect(xr[0],e-16,xr[1]-xr[0],10,s.t["trim"])
    if dormer:
        d=x+BW*.34; siding(s,[(d-34,e+10),(d+34,e+10),(d+34,e+68),(d-34,e+68)],s.t["B"]); window(s,d-16,e+20,32,42,5,False); scales(s,[(d-34,e+68),(d+34,e+68),(d,e+112)],s.t["B"])
        for sg in(-1,1): s.poly([(d,e+122),(d+sg*44,e+62),(d+sg*44,e+54),(d,e+112)],s.t["trim"])
    for k in range(3): window(s,x+BW/2-24+(k-1)*88,y+FH+62,48,112)
    if porch:
        window(s,x+26,y+48,48,120,6,False); door(s,x+BW/2-32,y); window(s,x+BW-62,y+48,42,120,6,False)
        p0,p1=x,x+BW+8; bricks(s,p0,0,p1-p0,PL-5,s.t["pl"],24,8); s.rect(p0,PL-5,p1-p0+4,5,s.t["trim"])
        X=[p0+6,x+BW/2-52,x+BW/2+58,p1-6]
        for a,b in((0,1),(2,3)):
            s.rect(X[a],y+44,X[b]-X[a],4,s.t["trim"]); s.rect(X[a],y+8,X[b]-X[a],3,s.t["trim"]); k=X[a]+9
            while k<X[b]-5: s.rect(k-1.6,y+11,3.2,33,s.t["trim"],.6); k+=9
        for v in X: s.rect(v-4.5,y,9,196,s.t["trim"]); s.rect(v-6.5,y,13,16,s.t["trim"]); s.rect(v-6.5,y+150,13,6,s.t["trim"])
        for a,b in zip(X,X[1:]):
            for q,sg in((a+4.5,1),(b-4.5,-1)): s.path(f"M{q},{-(y+160)}q{sg*3},-26 {sg*30},-30h{-sg*30}z",.8,s.t["trim"],s.t["out"]); s.circ(q+sg*9,y+181,3.2,s.t["bg"],.5)
            k=a+8
            while k<b-5: s.rect(k-1.2,y+190,2.4,10,s.t["trim"],.5); k+=7
        s.rect(p0,y+196,p1-p0,9,s.t["trim"]); scales(s,[(p0,y+205),(p1+6,y+205),(p1-4,y+232),(p0,y+232)],s.t["roof"],14,9)
        for k in range(2): s.rect(x+BW/2-46+k*4,-0+k*7,98-k*8,8,s.t["pl"])
    else:
        for k in range(3): window(s,x+BW/2-24+(k-1)*88,y+56,48,112)
def turret(s,x):
    y=PL; h=2*FH+TKNEE; bricks(s,x-2,0,TW+4,PL,s.t["pl"],24,10); q=TW*(1-1/math.sqrt(2)*2/(1+1/math.sqrt(2)*2))/2; f=[0,TW*.293,TW*.707,TW]
    for a,b in zip(f,f[1:]):
        siding(s,[(x+a,y),(x+b,y),(x+b,y+h),(x+a,y+h)],s.t["A"]); w=(b-a)-(22 if b-a<60 else 28)
        for lv in(0,1): window(s,x+(a+b)/2-w/2,y+lv*FH+60,w,112,5,False)
        s.circ(x+(a+b)/2,y+2*FH+36,11 if b-a>60 else 8,s.t["glass"],2.5)
    for v in(FH,2*FH): band(s,x-3,y+v,TW+6)
    t=y+h; p=(x+TW/2,t+THAT); F=[x-14,x+TW*.27,x+TW*.73,x+TW+14]
    for a,b in zip(F,F[1:]): scales(s,[(a,t-4),(b,t-4),p],s.t["roof"],13,9)
    s.rect(x-14,t-12,TW+28,9,s.t["trim"]); s.rect(p[0]-2.5,p[1]-6,5,30,s.t["trim"]); s.circ(p[0],p[1]+28,5,s.t["trim"])
def person(s,x,h=140):
    c="#8a8f98"; s.circ(x,h-10,9.5,c,0); s.poly([(x-11,h-22),(x+11,h-22),(x+20,40),(x-20,40)],c,0); s.rect(x-9,0,6,42,c,0); s.rect(x+3,0,6,42,c,0)
def dim(s,x0,y0,x1,y1,t):
    s.line(x0,y0,x1,y1,1,"#666")
    if y0==y1:
        for v in(x0,x1): s.line(v,y0-5,v,y0+5,1,"#666")
        s.text((x0+x1)/2,y0-17,t,14)
    else:
        for v in(y0,y1): s.line(x0-5,v,x0+5,v,1,"#666")
        s.o.append(f'<text transform="translate({x0-9},{-(y0+y1)/2}) rotate(-90)" font-size="14" text-anchor="middle" fill="#333">{t}</text>')
def stage1(th,dims=True):
    s=S(th); secB(s,AW); secA(s,0); person(s,AW+BW+62)
    if dims: dim(s,0,-28,AW+BW,-28,f"{AW+BW:.0f} mm"); dim(s,-42,0,-42,TOTAL_H,f"{TOTAL_H:.0f} mm")
    s.text(AW+BW+62,-18,"140 mm doll",12); return s
def grown(th):
    s=S(th); secB(s,-BW,False,False); secB(s,AW,dormer=True); secA(s,0,True); turret(s,AW+BW); W=BW+AW+BW+TW; dim(s,-BW,-28,AW+BW+TW,-28,f"{W:.0f} mm")
    for x,w,t in((-BW,BW,"stage 3: left wing"),(0,AW+BW,"stage 1 (+ bay, dormer)"),(AW+BW,TW,"stage 2: turret")): s.text(x+w/2,-72,t,16,w=700)
    return s
def plan(th):
    s=S(th); W="#5a3a1c"
    def room(x,y,w,d,t,sub,op=True,fill="#f3e6cb"):
        s.rect(x,y,w,d,fill,0,"none")
        for a in((x,y,x,y+d),(x,y,x+w,y),(x+w,y,x+w,y+d)): s.line(*a,4,W)
        s.path(f"M{x},{-(y+d)}h{w}",1.2,st="#b08850"); s.text(x+w/2,y+d/2+6,t,17,w=700); s.text(x+w/2,y+d/2-14,sub,13)
    for i,(ttl,ra,rb) in enumerate((("Ground floor","Parlour","Hall + kitchen"),("Second floor","Bedroom","Bedroom + bath"),("Attic","Nursery","Low attic"))):
        ox=0; oy=-i*440; s.o.append(f'<g transform="translate(0,{-oy})">'); s.text(ox+(AW+BW)/2,AD+42,ttl,20,w=700); s.text(ox+(AW+BW)/2,AD+18,"open back",13,col="#b08850")
        room(ox,0,AW,AD,ra,f"{AW-2*T:.0f} x {AD-T:.0f}"); room(ox+AW,AD-BD,BW,BD,rb,f"{BW-T:.0f} x {BD-T:.0f}" if i<2 else f"{RISE_B:.0f} mm at the peak")
        if i<2: s.line(ox+AW,150,ox+AW,220,6,"#f3e6cb")
        if i==0:
            s.rect(ox+AW,AD-BD-PORCH,BW,PORCH,"none",1.2); s.text(ox+AW+BW/2,AD-BD-PORCH/2-5,f"porch, {PORCH:.0f} deep",13); s.line(ox+AW+BW/2-32,AD-BD,ox+AW+BW/2+44,AD-BD,6,"#f3e6cb")
        s.o.append('</g>')
    return s
def back(th):
    s=S(th); fl="#f3e6cb"; A=BW; y=PL   # seen from behind: B is on the left
    s.rect(0,0,AW+BW,PL,s.t["pl"])
    for l in(0,1):
        s.rect(0,y+l*FH,BW,FH,fl,2.6); s.rect(A,y+l*FH,AW,FH,fl,2.6)
        for k in range(3):
            if l==0 and k==1: s.rect(BW/2-42,y,76,169,"#fff")
            else: s.rect(BW/2-24+(k-1)*88,y+l*FH+(48 if l==0 else 62),48,112,"#fff")
        if l==0:
            for a,w in((-80,34),(-37,74),(46,34)): s.rect(A+AW/2+a,y+62,w,112,"#fff")
        else:
            for a in(-66,18): s.rect(A+AW/2+a,y+FH+62,48,112,"#fff")
    e=y+2*FH; s.rect(0-OH,e,BW+OH,RISE_B,s.t["roof"],2); s.text(BW/2,e+48,"roof lifts off",13)
    s.poly([(A,e),(A+AW,e),(A+AW,e+KNEE),(A+AW/2,e+KNEE+RISE_A),(A,e+KNEE)],fl,2.6); s.circ(A+AW/2,e+KNEE+62,18,"#fff")
    for a in(-53,-15,23): s.rect(A+AW/2+a,e+34,30,72,"#fff")
    for x,yy in((62,y),(A+36,y+FH),(A+215,e)): 
        s.o.append(f'<g transform="translate({x},{-yy})">'); person(s,0); s.o.append("</g>")
    s.rect(200,y,38,38,"#8a8f98",0); s.rect(232,y+38,6,45,"#8a8f98",0)
    dim(s,-30,y,-30,y+FH,f"{FH:.0f}"); dim(s,A+AW+34,e,A+AW+34,e+KNEE+RISE_A,f"{KNEE+RISE_A:.0f}"); return s
def sheet(path,W,H,items):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Liberation Sans,Arial,sans-serif"><rect width="{W}" height="{H}" fill="#fbfaf7"/>']
    for s,x,y,sc,t in items: o.append(f'<text x="{x}" y="{y[1]}" font-size="25" font-weight="700" fill="#333">{t}</text><g transform="translate({x+(55*sc)},{y[0]}) scale({sc})">'+"".join(s.o)+"</g>")
    Path(path).write_text("".join(o)+"</svg>")
if __name__=="__main__":
    out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
    n=0
    for nme,w,h,q in panels():
        n+=q; print(f"{nme:22s} x{q}  {w:.0f} x {h:.0f}  {'ok' if max(w,h)<=LIM else 'TOO BIG'}")
    print("structural panels",n,"| big (one per sheet)",sum(q for _,w,h,q in panels() if min(w,h)>150 and 'B roof' not in _ and 'gable' not in _))
    print(f"stage 1 W {AW+BW:.0f} D {AD:.0f} (+porch to {AD-(AD-BD)+PORCH:.0f}) H {TOTAL_H:.0f} finial ~{TOTAL_H+36:.0f}; clear ceiling {FH-T:.1f}; attic peak {KNEE+RISE_A:.0f}; grown W {BW+AW+BW+TW:.0f}")
    sheet(out/"1_front.svg",1560,1010,[(stage1(BARE),40,(930,45),1,"Straight off the laser: etched ply"),(stage1(PAINT,False),830,(930,45),1,"Painted later (example colours)")])
    sheet(out/"2_inside.svg",1240,990,[(back(BARE),50,(900,45),.98,"Open back: five rooms + low attic"),(plan(BARE),760,(290,45),.72,"Floor plans (mm)")])
    g=grown(PAINT); sheet(out/"3_grown.svg",1240,1010,[(g,305,(900,45),1,"")])
