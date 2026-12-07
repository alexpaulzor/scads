#!/usr/bin/env python3
"""Four-bar lift-rig model: period, real tilt and effective downhill (gravity minus the rig's acceleration, in the
rig frame) at the ends of a +-300 swing of the rig bottom, at the rig bottom / middle / top. One DOF, energy method.
Rig 3.44 kg (3 x 1 m 2020, 40 balls x 28.4 g, 50 M5 + T-nut, wood, yoke), 2020 bars 0.572 kg each, rig CoM 500 up.
B = half spacing of the top pivots, b = of the rig pivots (B = b: parallel links).
    python3 marbles/clock/tilt_link_sweep.py"""
import math
g=9.81
RIG_M,BAR_M,RIG_H,COM_H=3.44,0.572,1.0,0.5
I_RIG=RIG_M*RIG_H**2/12
def bis(f,lo,hi):
    flo=f(lo)
    for _ in range(70):
        m=(lo+hi)/2;fm=f(m)
        if (fm>0)==(flo>0): lo,flo=m,fm
        else: hi=m
    return (lo+hi)/2
class FB:
    def __init__(s,B,b,L,Zp,hatt,cross=False):
        s.B,s.b,s.L,s.Zp,s.h,s.cross=B,b,L,Zp,hatt,cross
        # left link from (-B,Zp) to rig point (-b or +b if crossed)
        e=(b if cross else -b)
        s.t0=math.asin((e+B)/L)            # link1 angle from vertical at rest (positive = toward +y)
    def pose(s,t1):
        B,b,L,Zp=s.B,s.b,s.L,s.Zp
        P1=(-B+L*math.sin(t1),Zp-L*math.cos(t1))
        def f(t2):
            P2=(B+L*math.sin(t2),Zp-L*math.cos(t2)); return math.dist(P1,P2)-2*b
        guess=(-s.t0 if s.cross else t1-2*s.t0)
        N=400; best=None
        xs=[-1.5+3.0*i/N for i in range(N+1)]
        for a_,c_ in zip(xs,xs[1:]):
            if (f(a_)>0)!=(f(c_)>0):
                r=bis(f,a_,c_)
                if best is None or abs(r-guess)<abs(best-guess): best=r
        t2=best
        P2=(B+L*math.sin(t2),Zp-L*math.cos(t2))
        if s.cross: A_,C_=P2,P1     # rig's left point is P2 when crossed
        else: A_,C_=P1,P2
        phi=math.atan2(C_[1]-A_[1],C_[0]-A_[0])
        mid=((A_[0]+C_[0])/2,(A_[1]+C_[1])/2)
        return mid,phi,t1,t2
    def point(s,t1,h):   # rig point at height h above rig bottom, on the centreline
        mid,phi,_,t2=s.pose(t1)
        up=(-math.sin(phi),math.cos(phi)); d=h-s.h
        return (mid[0]+d*up[0],mid[1]+d*up[1]),phi,t2
    def U(s,t1):
        p,phi,t2=s.point(t1,COM_H*1000/1000*1.0 if False else COM_H)
        return RIG_M*g*p[1]+2*BAR_M*g*(s.Zp-s.L/2*math.cos(t1))+2*BAR_M*g*(s.Zp-s.L/2*math.cos(t2))
    def M(s,t1,e=1e-5):
        a=s.point(t1-e,COM_H); c=s.point(t1+e,COM_H)
        vx=(c[0][0]-a[0][0])/(2*e); vz=(c[0][1]-a[0][1])/(2*e); w=(c[1]-a[1])/(2*e); w2=(c[2]-a[2])/(2*e)
        return RIG_M*(vx*vx+vz*vz)+I_RIG*w*w+2*BAR_M*s.L**2/3*(1+w2*w2)
def analyse(fb,X=0.3):
    # find t1 amplitude so the rig bottom moves +X
    y0=fb.point(fb.t0,0)[0][0]
    try: q0=bis(lambda t:fb.point(t,0)[0][0]-y0-X, fb.t0, fb.t0+1.2)
    except Exception: return None
    U0=fb.U(q0); N=200; T=0
    for i in range(N):
        sm=(i+0.5)/N*math.pi/2
        q=fb.t0+(q0-fb.t0)*math.sin(sm)
        dU=U0-fb.U(q)
        if dU<=0: return None
        T+=(q0-fb.t0)*math.cos(sm)*(math.pi/2/N)/math.sqrt(2*dU/fb.M(q))
    T*=4
    e=1e-5; qdd=-(fb.U(q0+e)-fb.U(q0-e))/(2*e)/fb.M(q0)
    out=[]
    for h in (0,0.5,1.0):
        a=fb.point(q0-e,h); c=fb.point(q0+e,h)
        ax=(c[0][0]-a[0][0])/(2*e)*qdd; az=(c[0][1]-a[0][1])/(2*e)*qdd
        phi=fb.point(q0,h)[1]
        gx,gz=-ax,-g-az
        s_=(math.cos(phi),math.sin(phi)); u=(-math.sin(phi),math.cos(phi))
        out.append(math.degrees(math.atan2(gx*s_[0]+gz*s_[1],-(gx*u[0]+gz*u[1]))))
    phi=fb.point(q0,0)[1]
    lo=min(fb.point(fb.t0+(q0-fb.t0)*k/10,0)[0][1] for k in range(-10,11))
    hi=max(fb.point(fb.t0+(q0-fb.t0)*k/10,1.0)[0][1] for k in range(-10,11))
    return T,-math.degrees(phi),out,lo,hi


if __name__ == "__main__":
    def show(tag,fb):
        r=analyse(fb)
        if r is None: print(f"{tag:40s} unstable"); return
        T,ph,o,lo,hi=r
        print(f"{tag:40s} T {T:4.2f} | real tilt {ph:+5.1f} | effective downhill bottom/mid/top {o[0]:+5.1f} {o[1]:+5.1f} {o[2]:+5.1f} | rig z {lo*1000:4.0f}..{hi*1000:4.0f}")
    Zp=1.189
    for B in (0.06,0.07,0.08,0.09,0.10,0.11):
        L=1.084; Lv=math.sqrt(L*L-(B-0.06)**2); show(f"full-length B{B:.2f} b0.06",FB(B,0.06,L,Zp,Zp-Lv-0.03))
    for L in (0.7,0.8,0.9):
      for B in (0.06,0.065,0.07,0.075,0.08,0.085):
        Lv=math.sqrt(L*L-(B-0.06)**2); show(f"L{L} B{B:.3f} b0.06",FB(B,0.06,L,Zp,Zp-Lv-0.03))
    for B in (0.03,0.06):
        L=1.084; Lv=math.sqrt(L*L-(B+0.06)**2); show(f"crossed B{B} b0.06",FB(B,0.06,L,Zp,Zp-Lv-0.03,cross=True))
