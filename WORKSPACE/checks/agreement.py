"""Results 80-84: a cloud sent sideways; agreement regardless of speed or direction; the distant boundary.

Run from anywhere:  python3 -I WORKSPACE/checks/agreement.py
Needs numpy. Output of the last run is in agreement_output.txt.
"""
import math, sys
import numpy as np
# Units G = c = 1.  turning^2 = A dt^2 - B dr^2 - r^2 (dtheta^2 + sin^2 dphi^2).
def ricci(A,B,r,h=2e-3):
    def g(x):
        rr,th=x[1],x[2]
        return np.diag([A(rr),-B(rr),-rr*rr,-(rr*math.sin(th))**2])
    def gam(x):
        gi=np.linalg.inv(g(x)); dg=np.zeros((4,4,4))
        for k in (1,2):
            e=np.zeros(4); e[k]=h
            dg[k]=(g(x+e)-g(x-e))/(2*h)
        G=np.zeros((4,4,4))
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    G[a,b,c]=0.5*sum(gi[a,d]*(dg[b][d,c]+dg[c][d,b]-dg[d][b,c]) for d in range(4))
        return G
    x=np.array([0.0,r,math.pi/2,0.0]); G0=gam(x); dG=np.zeros((4,4,4,4))
    for k in (1,2):
        e=np.zeros(4); e[k]=h
        dG[k]=(gam(x+e)-gam(x-e))/(2*h)
    R=np.zeros((4,4))
    for b in range(4):
        for d in range(4):
            s=0.0
            for a in range(4):
                s+=dG[a][a,b,d]-dG[d][a,b,a]
                for e_ in range(4):
                    s+=G0[a,a,e_]*G0[e_,b,d]-G0[a,d,e_]*G0[e_,b,a]
            R[b,d]=s
    return R
def cloud(A,B,r,v,direction):
    """Initial fractional volume acceleration of a tiny cloud of mutually resting free fallers.
    direction: 'in' (radially) or 'side' (around the ring). Negative = begins to shrink."""
    R=ricci(A,B,r); gm=1/math.sqrt(1-v*v)
    if direction=="in": u=np.array([gm/math.sqrt(A(r)),-gm*v/math.sqrt(B(r)),0,0])
    else:               u=np.array([gm/math.sqrt(A(r)),0,gm*v/r,0])
    return -u@R@u
M=1.0; Q=2.0; r=10.0
row=lambda A,B,rr: [1e6*cloud(A,B,rr,v,d) for d in ("in","side") for v in (0.0,0.6,0.9)]
print("== One cloud sent sideways (units of 1e-6; negative = begins to shrink) ==")
print(" case                                    inward: rest   0.6c    0.9c  | sideways: rest   0.6c     0.9c")
A=lambda x:1-2*M/x+Q*Q/x**2; B=lambda x:1/A(x)
print("  around a charge                      %9.1f %7.1f %7.1f |      %9.1f %8.1f %8.1f"%tuple(row(A,B,r)))
print("     expected sideways: -400 x (1+v^2)/(1-v^2) = %.1f, %.1f"%(-400*1.36/0.64,-400*1.81/0.19))
A=lambda x:1-2*M/x; B=lambda x:1/A(x)
print("  empty space, inverse square          %9.1f %7.1f %7.1f |      %9.1f %8.1f %8.1f"%tuple(row(A,B,r)))
A=lambda x:(1-M/x)**2; B=lambda x:1/A(x)
print("  equal, slowing 1-u                   %9.1f %7.1f %7.1f |      %9.1f %8.1f %8.1f"%tuple(row(A,B,r)))
A=lambda x:math.exp(-2*M/x); B=lambda x:1/A(x)
print("  equal, slowing exp(-u)               %9.1f %7.1f %7.1f |      %9.1f %8.1f %8.1f"%tuple(row(A,B,r)))

print("\n== Dropping 'zero': can a common answer vary from place to place? ==")
L=3e-4
A=lambda x:1-2*M/x-L*x*x/3; B=lambda x:1/A(x)
for rr in (6.0,10.0,20.0):
    print("  mass in a space with a universal constant, r = %4.1f: inward %7.1f %7.1f %7.1f | sideways %7.1f %7.1f %7.1f"%((rr,)+tuple(row(A,B,rr))))
print("  (the common answer is the same at every radius: %.1f)"%(1e6*L))
print(" a trial in which the inward-moving clouds agree but their common answer changes with radius:")
k=1e-5
A=lambda x:1-2*M/x-k*x**3; B=lambda x:1/A(x)
for rr in (6.0,10.0,20.0):
    print("  r = %4.1f: inward %7.1f %7.1f %7.1f | sideways %7.1f %7.1f %7.1f"%((rr,)+tuple(row(A,B,rr))))
print(" -> wherever the inward answer varies with place, the sideways clouds disagree with it.")

print("\n== With a universal constant present: the two gravitational assumptions ==")
A=lambda x:1-2*M/x-L*x*x/3; B=lambda x:1/A(x)
def pull(A,B,E,r,h=1e-5):
    W=lambda x:(E*E-A(x))/(A(x)*B(x))
    return 0.5*(W(r+h)-W(r-h))/(2*h)
Eo=lambda v:1/math.sqrt(1-v*v)
print("  pull at r = 10: from rest %.6f ; arriving 0.9c %.6f   (speed-independent)"%(pull(A,B,1.0,10.0),pull(A,B,Eo(0.9),10.0)))
print("  inverse-square value %.6f ; actual -(M/r^2 - L r/3) = %.6f   (inverse square slightly off)"%(-M/100,-(M/100-L*10/3)))

print("\n== Why clouds moving along the field agree around a charge, and sideways ones do not ==")
print("  a boost along an electric field leaves the field as it was; a boost across it changes it:")
E0=1.0
for v in (0.6,0.9):
    g=1/math.sqrt(1-v*v)
    print("   speed %.1fc: along the field, field seen = %.3f ; across it, electric %.3f plus magnetic %.3f"%(v,E0,g*E0,g*v*E0))
