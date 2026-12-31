"""Results 74-78: a tiny freely falling arrangement that begins with no net expansion or compression.

Run from anywhere:  python3 -I WORKSPACE/checks/volume_rule.py
Needs numpy. Output of the last run is in volume_rule_output.txt.
"""
import math
import numpy as np
# Units G = c = 1.  turning^2 = A dt^2 - B dr^2 - r^2 (dtheta^2 + sin^2 dphi^2).  r = circumference radius.
def ricci(A,B,r,h=2e-3):
    """Ricci tensor at (r, theta = pi/2) by finite differences. Returns the full 4x4 array."""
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
def ball(A,B,r,v):
    """Initial volume acceleration (per unit volume) of a tiny ball of free fallers at mutual rest,
    moving radially inward at local speed v. Negative = compression."""
    R=ricci(A,B,r); gm=1/math.sqrt(1-v*v)
    u=np.array([gm/math.sqrt(A(r)),-gm*v/math.sqrt(B(r)),0,0])
    return -u@R@u
def pull(A,B,E,r,h=1e-5):
    W=lambda x:(E*E-A(x))/(A(x)*B(x))
    return 0.5*(W(r+h)-W(r-h))/(2*h)
E_of=lambda v:1/math.sqrt(1-v*v)
M=1.0; r=10.0
cases=[
 ("no stretching, slowing 1-u      (passes the at-rest test only)",lambda x:(1-M/x)**2,lambda x:1.0),
 ("space gains half                                          ",lambda x:1-2*M/x,lambda x:(1-2*M/x)**-0.5),
 ("space gains twice                                         ",lambda x:1-2*M/x,lambda x:(1-2*M/x)**-2.0),
 ("equal, slowing 1-u                                        ",lambda x:(1-M/x)**2,lambda x:(1-M/x)**-2),
 ("equal, slowing exp(-u)                                    ",lambda x:math.exp(-2*M/x),lambda x:math.exp(2*M/x)),
 ("equal, slowing sqrt(1-2u)   (inverse square)              ",lambda x:1-2*M/x,lambda x:1/(1-2*M/x)),
]
print("== Initial volume change of a tiny freely falling ball at r = 10 (units of 1e-6; negative = compression) ==")
print(" case                                                          at rest    0.6 c     0.9 c")
for name,A,B in cases:
    print("  %s %9.3f %9.3f %9.3f"%(name,*[1e6*ball(A,B,r,v) for v in (0.0,0.6,0.9)]))
Q=2.0
A=lambda x:1-2*M/x+Q*Q/x**2; B=lambda x:1/A(x)
print("  %s %9.3f %9.3f %9.3f"%("around a charge (radial electric field, energy present)   ",*[1e6*ball(A,B,r,v) for v in (0.0,0.6,0.9)]))
print("     expected compression from the field's energy: %.3f"%(-1e6*Q*Q/r**4))
print("\n== Around the charge: the pull on a neutral faller, own clock and circumference radius ==")
print("  from rest %.6f ; at 0.6c %.6f ; at 0.9c %.6f   (speed-independent)"%tuple(pull(A,B,E_of(v),r) for v in (0,0.6,0.9)))
print("  inverse-square value would be %.6f ; actual -(M/r^2 - Q^2/r^3) = %.6f   (not inverse-square)"%(-M/r**2,-(M/r**2-Q*Q/r**3)))
print("\n== What the two halves of the test fix ==")
A=lambda x:1-2*M/x; B=lambda x:1/A(x); R=ricci(A,B,r)
print(" inverse-square case: every component of the measure of volume change vanishes: max |R| = %.1e"%np.abs(R).max())
print(" shape still changes: stretch along the radius %.6f, squeeze across %.6f each (sum %.6f)"%(2*M/r**3,-M/r**3,0.0))
print("\n== 'Initial' matters: a ball started at rest in that stretch/squeeze pattern ==")
k=M/r**3
for t in (1.0,5.0,10.0,20.0):
    V=math.cosh(math.sqrt(2*k)*t)*math.cos(math.sqrt(k)*t)**2
    print("  after time %4.1f: volume = %.8f of the start   (1 - k^2 t^4/2 = %.8f)"%(t,V,1-k*k*t**4/2))
print("\n== The rocket (uniform pull, no mass): can the test be applied without rings? ==")
gacc=0.1
import itertools
def ricci_flat_check():
    A=lambda x:(1+gacc*x)**2
    # plane symmetry: turning^2 = A dt^2 - dx^2 - dy^2 - dz^2
    h=2e-3
    def g(x): return np.diag([A(x[1]),-1.0,-1.0,-1.0])
    def gam(x):
        gi=np.linalg.inv(g(x)); e=np.zeros(4); e[1]=h; d1=(g(x+e)-g(x-e))/(2*h)
        dg=np.zeros((4,4,4)); dg[1]=d1; G=np.zeros((4,4,4))
        for a,b,c in itertools.product(range(4),repeat=3):
            G[a,b,c]=0.5*sum(gi[a,d]*(dg[b][d,c]+dg[c][d,b]-dg[d][b,c]) for d in range(4))
        return G
    x=np.array([0.0,2.0,0.0,0.0]); G0=gam(x); e=np.zeros(4); e[1]=h
    dG=np.zeros((4,4,4,4)); dG[1]=(gam(x+e)-gam(x-e))/(2*h)
    R=np.zeros((4,4))
    for b,d in itertools.product(range(4),repeat=2):
        s=0.0
        for a in range(4):
            s+=dG[a][a,b,d]-dG[d][a,b,a]
            for e_ in range(4): s+=G0[a,a,e_]*G0[e_,b,d]-G0[a,d,e_]*G0[e_,b,a]
        R[b,d]=s
    return np.abs(R).max()
print("  largest volume-change measure in the rocket, any speed, any direction: %.1e  (zero: the test is passed, and space there is plain)"%ricci_flat_check())
