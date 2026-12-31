"""Results 63-67: which fallers see plain space; in whose terms the fall law is exact; whose clock.

Run from anywhere:  python3 -I WORKSPACE/checks/fallers_and_exactness.py
Needs numpy. Output of the last run is in fallers_and_exactness_output.txt.
"""
import math
import numpy as np
print("== Question A. Which round families of free fallers see plain space? ==")
# Units GM = c = 1. f = 1 - 2/r. A family of radial free fallers shares a fixed E (E = 1: at rest far away).
# Their common time T satisfies dT = E dt - sqrt(E^2 - f)/f dr. On a slice of constant T: dl^2 = -f dt^2 + dr^2/f.
def radial_factor(E,r):
    f=1-2/r
    dt_dr=math.sqrt(E*E-f)/(f*E)
    return math.sqrt(-f*dt_dr**2+1/f)          # radial distance per unit of (circumference / 2 pi)
print(" radial distance between two rings, per unit of (difference in circumference)/2pi:")
print(" family                                  at r=10     r=1000    r=1e6")
for name,E in (("at rest far away (E = 1)",1.0),("moving inward at 0.3c far away",1/math.sqrt(1-0.09)),("moving inward at 0.6c far away",1.25)):
    print("  %-38s %.5f   %.5f   %.5f"%(name,*[radial_factor(E,r) for r in (10,1000,1e6)]))
E=math.sqrt(1-2/50)
print("  %-38s %.5f   (never reaches far away)"%("dropped from rest at r = 50",radial_factor(E,10)))
print("  %-38s %.5f   %.5f   %.5f"%("held still (not falling)",*[1/math.sqrt(1-2/r) for r in (10,1000,1e6)]))

print("\n== Free against held is not the dividing line: a ball at the top of its flight ==")
r=10.0
print(" at r = 10 a held clock runs at %.5f of the far rate ; a ball momentarily at rest there (free) runs at %.5f"%(math.sqrt(1-2/r),math.sqrt(1-2/r)))
print(" the faller from rest far away passes at speed %.5f c ; relative to it both are 'moving' alike"%math.sqrt(2/r))

print("\n== Question B. In whose terms is the inverse-square law exact? ==")
def solve(kind,r_end=10.0,r0=1e7,n=2000000):
    # integrate inward from far away, F -> 1.  u = 1/r.
    rs=np.geomspace(r0,r_end,n); F=1.0-1.0/r0
    for i in range(n-1):
        r=rs[i]; dr=rs[i+1]-rs[i]
        if kind=="faller":            # d2r/dtau2 = -1/r^2 in the faller's own time; F^2 = 1 - v^2
            dF=(1/(r*r))/F
        elif kind=="held,stretched":  # weight felt by a held thing = 1/r^2, distance reckoned stretched by 1/F
            dF=1/(r*r)
        else:                         # held, distance not stretched
            dF=F/(r*r)
        F+=dF*dr
    return F
u=1/10.0
for kind,form,val in (("faller","sqrt(1-2u)",math.sqrt(1-2*u)),("held,stretched","1-u",1-u),("held,plain","exp(-u)",math.exp(-u))):
    print("  exact in the terms of: %-15s -> slowing at u=0.1: %.6f   closed form %-10s = %.6f"%(kind,solve(kind),form,val))
print("  Mercury (space gaining equally): sqrt(1-2u) -> 42.98 ; 1-u -> 35.82 ; exp(-u) -> 28.65 ; observed 42.98")

print("\n== Whose clock? Distance between two rings at the Sun's edge whose circumferences differ by 2 pi km ==")
GM=1.32712440018e20; c=299792458.0; R=6.957e8; us=GM/(R*c*c)
print("  by light time on a clock held still there : 1 km + %.2f mm"%(1e6*(1/math.sqrt(1-2*us)-1)))
print("  by light time on a clock falling past     : 1 km + %.2f mm"%0.0)
print("  by a far-off clock timing the same hop    : light seems to take longer by a fraction %.2e"%(2*us))
