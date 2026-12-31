"""Results 86-89: two free-falling clouds meeting a gravitational wave and a light wave, with and against.

Run from anywhere:  python3 -I WORKSPACE/checks/two_waves.py
Needs numpy. Output of the last run is in two_waves_output.txt.
Negative volume = the cloud begins to shrink.
"""
import math, itertools
import numpy as np
# Units G = c = 1. Coordinates (t, x, y, z). turning^2 = dt^2 - dx^2 - dy^2 - dz^2 - H(t - z, x, y) (dt - dz)^2
# A wave travelling in the +z direction at the limit speed. H = 0 on the central line, so space there is plain to first order.
def metric(H):
    def g(X):
        t,x,y,z=X; h=H(t-z,x,y)
        m=np.diag([1.0,-1.0,-1.0,-1.0]); m[0,0]-=h; m[3,3]-=h; m[0,3]+=h; m[3,0]+=h
        return m
    return g
def curvature(g,X,h=1e-3):
    def gam(P):
        gi=np.linalg.inv(g(P)); dg=np.zeros((4,4,4))
        for k in range(4):
            e=np.zeros(4); e[k]=h; dg[k]=(g(P+e)-g(P-e))/(2*h)
        G=np.zeros((4,4,4))
        for a,b,c in itertools.product(range(4),repeat=3):
            G[a,b,c]=0.5*sum(gi[a,d]*(dg[b][d,c]+dg[c][d,b]-dg[d][b,c]) for d in range(4))
        return G
    G0=gam(X); dG=np.zeros((4,4,4,4))
    for k in range(4):
        e=np.zeros(4); e[k]=h; dG[k]=(gam(X+e)-gam(X-e))/(2*h)
    Riem=np.zeros((4,4,4,4))                      # R^a_{bcd}
    for a,b,c,d in itertools.product(range(4),repeat=4):
        s=dG[c][a,b,d]-dG[d][a,b,c]
        for e_ in range(4): s+=G0[a,c,e_]*G0[e_,b,d]-G0[a,d,e_]*G0[e_,b,c]
        Riem[a,b,c,d]=s
    Ric=np.einsum('abad->bd',Riem)
    return Riem,Ric
def cloud(H,v):
    """v > 0: cloud moving with the wave; v < 0: against it. Returns (fractional volume acceleration,
    stretch rate along x, along y) as the cloud itself reckons them."""
    g=metric(H); X=np.zeros(4); Riem,Ric=curvature(g,X)
    gm=1/math.sqrt(1-v*v); u=np.array([gm,0,0,gm*v])
    vol=-u@Ric@u
    # relative acceleration of neighbours displaced along x and along y (transverse directions are unchanged by the motion)
    ex=np.array([0,1.0,0,0]); ey=np.array([0,0,1.0,0])
    tide=lambda e: -sum(Riem[1 if e is ex else 2,b,c,d]*u[b]*e[c]*u[d] for b,c,d in itertools.product(range(4),repeat=3))
    return vol,tide(ex),tide(ey)
a=1e-3
GW=lambda w,x,y: a*(x*x-y*y)          # a wave of the relationships themselves
LT=lambda w,x,y: -a*(x*x+y*y)         # a light wave carrying ordinary (positive) energy; its energy sets a
print("== Two freely falling clouds meeting a wave head-on and tail-on (units of 1e-3) ==")
print(" wave                 cloud               volume     stretch x   stretch y")
for name,H in (("gravitational wave",GW),("light wave        ",LT)):
    for label,v in (("at rest      ",0.0),("with, 0.6c   ",0.6),("against, 0.6c",-0.6),("with, 0.9c   ",0.9),("against, 0.9c",-0.9)):
        vol,sx,sy=cloud(H,v)
        print("  %s  %s  %9.3f  %9.3f  %9.3f"%(name,label,1e3*vol,1e3*sx,1e3*sy))
print("\n== How strongly each cloud meets a wave travelling at the limit speed ==")
for v in (0.6,0.9):
    print("  speed %.1fc: with the wave x %.4f ; against it x %.4f   (ratio %.0f)"%(v,(1-v)/(1+v),(1+v)/(1-v),((1+v)/(1-v))**2))
print("\n== 'Initial' again: a cloud left in the gravitational wave's stretch-and-squeeze ==")
k=1e-3
for t in (1.0,5.0,10.0,20.0):
    V=math.cosh(math.sqrt(k)*t)*math.cos(math.sqrt(k)*t)
    print("  after time %4.1f: volume %.8f of the start   (1 - k^2 t^4/6 = %.8f)"%(t,V,1-k*k*t**4/6))
