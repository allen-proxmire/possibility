"""Results 57-61: can space gain twice or half what turning loses? The one-cause idea; Mercury.

Run from anywhere:  python3 -I WORKSPACE/checks/one_cause.py
Needs numpy. Takes about a minute. Output of the last run is in one_cause_output.txt.
u stands for GM/(r c^2).
"""
import math
from decimal import Decimal as D, getcontext
import numpy as np
getcontext().prec=45
GMs=1.32712440018e20; c=299792458.0; Rsun=6.957e8
asec=lambda rad: math.degrees(rad)*3600

print("== (a) Is a held-still clock slowed exactly as a clock moving at the local fall speed? ==")
def fall(A,dA,r0=1000.0,r1=10.0,h=1e-3):
    # units GM = c = 1. Time quality only (B = 1). Route of stationary turning, released at rest far out.
    L=lambda r,v: math.sqrt(A(r)-v*v)
    def rhs(r,p):
        v=-math.sqrt(p*p*A(r)/(1+p*p))          # falling inward; p = -v/L
        return v, dA(r)/(2*L(r,v))
    r,p=r0,0.0
    # first step off rest
    p=-1e-12
    while r>r1:
        k1=rhs(r,p); k2=rhs(r+h/2*k1[0],p+h/2*k1[1]); k3=rhs(r+h/2*k2[0],p+h/2*k2[1]); k4=rhs(r+h*k3[0],p+h*k3[1])
        r+=h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); p+=h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    v=-math.sqrt(p*p*A(r)/(1+p*p))
    vloc=abs(v)/math.sqrt(A(r))                  # speed judged by a clock held still there
    return math.sqrt(1-vloc*vloc), math.sqrt(A(r)/A(r0))
for name,A,dA in (("1 - 2u      ",lambda r:1-2/r,lambda r:2/r**2),("(1 - u)^2   ",lambda r:(1-1/r)**2,lambda r:2*(1-1/r)/r**2),("exp(-2u)    ",lambda r:math.exp(-2/r),lambda r:math.exp(-2/r)*2/r**2)):
    m,s=fall(A,dA)
    print("  time quality %s: motion slowing at fall speed %.6f ; held-still slowing %.6f"%(name,m,s))

print("\n== (b) Could space gain twice, or half, what turning loses? Bending and delay ==")
def bend(k,b=Rsun,form="first"):
    # metric: turning^2 = A dt^2 - B dr^2 - r^2 dphi^2 ; A = 1-2u ; B = 1+2k u  (or exactly 1/A when form == 'one cause')
    rs=2*GMs/c**2
    A=lambda r:1-rs/r
    B=(lambda r:1/(1-rs/r)) if form=="one cause" else (lambda r:1+k*rs/r)
    # deflection = 2*int_{r0}^inf sqrt(B)/(r*sqrt((r/r0)^2*A(r0)/A(r)-1)) dr - pi ; substitute r = r0/cos(t)
    n=400000; t=(np.arange(n)+0.5)*(math.pi/2)/n
    r=b/np.cos(t)
    integrand=np.sqrt(B(r))/np.sqrt((r/b)**2*A(b)/A(r)-1)*np.tan(t)   # dr/r = tan(t) dt
    return 2*np.sum(integrand)*(math.pi/2)/n-math.pi
for k,label in ((0.0,"none of it (turning only)"),(0.5,"half of it"),(1.0,"all of it (equal)"),(2.0,"twice it")):
    print("  space gains %-26s bending %.3f arcsec ; Cassini delay there and back %.0f microseconds"%(label+":",asec(bend(k)),262*(1+k)/2))
print("  one cause, exact form:                    bending %.3f arcsec"%asec(bend(1,form="one cause")))
print("  observed: 1.75 arcsec ; delay agrees with 'equal' to 2 parts in 100,000")

print("\n== (c) A test not used: the slow turning of Mercury's orbit ==")
a=D("5.790905e10"); e=D("0.205630"); GM=D("1.32712440018e20"); cc=D(299792458)
rp=a*(1-e); ra=a*(1+e); orbits=D("36525")/D("87.9691")
def advance(Afun,Bfun,n=3000):
    Ap,Aa=Afun(rp),Afun(ra)
    # E2/A - 1 - L2/r^2 = 0 at both turning points
    # E2*(1/Ap) - L2/rp^2 = 1 ; E2*(1/Aa) - L2/ra^2 = 1
    a11,a12,a21,a22=1/Ap,-1/rp**2,1/Aa,-1/ra**2
    det=a11*a22-a12*a21
    E2=(a22-a12)/det; L2=(a11-a21)/det
    mid=(ra+rp)/2; half=(ra-rp)/2
    tot=D(0)
    for i in range(n):
        th=(i+0.5)*math.pi/n
        r=mid+half*D(math.cos(th))
        R=E2/Afun(r)-1-L2/r**2
        F=(L2.sqrt()/r**2)*Bfun(r).sqrt()/R.sqrt()
        tot+=F*half*D(math.sin(th))
    dphi=2*tot*D(math.pi)/n-2*D(math.pi)
    return float(dphi)*float(orbits)
u=lambda r: GM/(r*cc*cc)
stretch=lambda k:(lambda r:1+2*D(str(k))*u(r))
forms=(("motion budget at the fall speed: sqrt(1-2u)",lambda r:1-2*u(r)),
       ("slowed by the plain fraction:   1-u        ",lambda r:(1-u(r))**2),
       ("slowed exponentially:           exp(-u)    ",lambda r:(-2*u(r)).exp()))
print("  turning slowed by ...                         space gains: none    half    equal   twice")
for name,A in forms:
    vals=[asec(advance(A,stretch(k))) for k in (0,0.5,1,2)]
    print("  %s   %6.2f  %6.2f  %6.2f  %6.2f   arcsec per century"%(name,*vals))
print("  one cause, exact (A = 1-2u, B = 1/A): %.2f arcsec per century"%asec(advance(lambda r:1-2*u(r),lambda r:1/(1-2*u(r)))))
