"""Results 47-49: an unstable thing as a spread of turning rates, at rest and in motion.

Run from anywhere:  python3 -I WORKSPACE/checks/lifetime_and_speed.py
Needs numpy. Output of the last run is in lifetime_and_speed_output.txt.
Units: c = hbar = 1. The spread is greatly exaggerated (2% of the mass; the muon's is 3e-18).
"""
import math
import numpy as np
rng=np.random.default_rng(5)
# units: c = hbar = 1. An unstable thing at rest: components with a spread of turning rates (masses).
m0=1.0; width=0.02            # central mass and spread (greatly exaggerated; muon: 3e-18)
ms=np.linspace(m0-200*width,m0+200*width,400001)
rho=(width/(2*math.pi))/((ms-m0)**2+(width/2)**2); rho/=rho.sum()
def survive_route(t,x):       # every component follows the same route between the same two facts
    tau=math.sqrt(t*t-x*x)
    return abs(np.sum(rho*np.exp(-1j*ms*tau)))**2
def survive_momentum(t,p):    # every component given the same momentum instead
    return abs(np.sum(rho*np.exp(-1j*np.sqrt(p*p+ms*ms)*t)))**2
def lifetime(fn):             # lab time at which survival falls to 1/e
    lo,hi=0.0,1e6
    for _ in range(200):
        mid=(lo+hi)/2
        if fn(mid)>math.exp(-1): lo=mid
        else: hi=mid
    return lo
t0=lifetime(lambda t: survive_route(t,0.0))
print("at rest: survival falls to 1/e at t = %.3f  (1/spread = %.3f)"%(t0,1/width))
print("uniform turning only (zero spread): survival after any time = %.3f"%abs(np.exp(-1j*m0*123.4))**2)
print(" speed   lifetime/rest (same route)   1/sqrt(1-v^2)   lifetime/rest (same momentum)")
for b in (0.0,0.3,0.6,0.9,0.99,0.9994):
    g=1/math.sqrt(1-b*b)
    tr=lifetime(lambda t: survive_route(t,b*t))
    tp=lifetime(lambda t: survive_momentum(t,g*m0*b))
    print("  %.4f      %9.4f               %9.4f          %9.4f"%(b,tr/t0,g,tp/t0))
print("muon: spread/mass = %.1e ; stored at gamma 29.33: 2.197 us x 29.33 = %.2f us"%(6.582e-16/2.197e-6/105.66e6, 2.197*29.33))
print("mass zero: turning along own route = 0 for every component -> survival stays %.3f"%1.0)
