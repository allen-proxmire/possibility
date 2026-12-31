"""Exchange 62.
A. GPT's construction: one instantaneous emission, the smooth response (1/2) J0(m sqrt(t^2 - x^2)) inside
   the light lines; for each spatial frequency k keep the response AND its rate of change.
B. Two patterns with identical present values everywhere and no sources: do they behave alike afterwards?
C. Which combinations of value and rate of change are conserved?
The smooth response is the borrowed rule's limit (result 341). A space and a time are taken for granted,
and so is the splitting of a pattern into spatial frequencies. m = 4, c = 1. Needs numpy."""
import numpy as np
trapz = getattr(np, 'trapezoid', None) or np.trapz
m = 4.0
th = np.linspace(0, np.pi, 1201)
def J0(z): return trapz(np.cos(np.outer(z, np.sin(th))), th, axis=1)/np.pi
def Kk(k, t, n=4001):                                   # the response at frequency k, by direct summation over places
    x = np.linspace(-t, t, n); return trapz(0.5*J0(m*np.sqrt(np.maximum(t*t - x*x, 0)))*np.cos(k*x), x)
print("A. One sharp emission. For frequency k: value V = response summed over places with cos(kx); R = its rate of change (by differences).")
print("   Rate of turning expected: w = sqrt(k^2 + m^2).   Pair = (w V, R).")
for k in (0.0, 3.0, 7.0):
    w = np.sqrt(k*k + m*m); print(f"   k = {k}, w = {w:.4f}")
    print("      time      w V        R       (w V)^2 + R^2     angle of the pair / (w t)")
    for t in (0.4, 0.8, 1.2, 1.6, 2.0):
        h = 1e-3; V = Kk(k, t); Rr = (Kk(k, t + h) - Kk(k, t - h))/(2*h)
        ang = np.unwrap([0, np.arctan2(w*V, Rr)])[1] % (2*np.pi)
        print(f"      {t:4.1f} {w*V:9.4f} {Rr:9.4f} {(w*V)**2 + Rr**2:14.4f} {ang:12.4f} vs {(w*t) % (2*np.pi):7.4f}")

print()
print("B. Three patterns with the same values at every place now, and nothing feeding them. Each frequency then evolves freely:")
print("   value -> value cos(wt) + rate sin(wt)/w.   They differ only in their present rates of change.")
L, n = 80.0, 4096; x = (np.arange(n) - n//2)*L/n; kk = 2*np.pi*np.fft.fftfreq(n, d=L/n); w = np.sqrt(kk*kk + m*m)
k0, s = 6.0, 2.0; val = np.exp(-x*x/(2*s*s))*np.cos(k0*x); env = np.exp(-x*x/(2*s*s))
wp = np.sqrt(k0*k0 + m*m)
F = np.fft.fft(val)
rateR = np.fft.ifft(F*(-1j*w*np.sign(kk))).real        # every frequency moving to the right
rateL = -rateR; rate0 = np.zeros(n)
def run(rate, t):
    G = np.fft.fft(rate); v = np.fft.ifft(F*np.cos(w*t) + G*np.sin(w*t)/w).real; r = np.fft.ifft(-F*w*np.sin(w*t) + G*np.cos(w*t)).real
    return v, r
print(f"   greatest difference between their present values: {0.0:.1e} (identical by construction)")
print("   pattern                 mean place (weighted by value squared) at time 0, 2, 4          value at place +3 at time 4")
for name, rate in (("rates as for rightward", rateR), ("rates as for leftward ", rateL), ("rates all zero        ", rate0)):
    out = []
    for t in (0.0, 2.0, 4.0):
        v, r = run(rate, t); out.append(np.sum(x*v*v)/np.sum(v*v))
    v4 = run(rate, 4.0)[0]
    print(f"   {name}   {out[0]:8.3f} {out[1]:8.3f} {out[2]:8.3f} {v4[np.argmin(np.abs(x - 3.0))]:40.4f}")
print(f"   (expected drift for the first two: +-{k0/wp:.3f} per unit time.)")

print()
print("C. Totals over all places at times 0, 0.1, 0.2, 0.3, 0.4, for two of the patterns of B.")
for pname, rate in (("rates as for rightward", rateR), ("rates all zero", rate0)):
    tot = {"value squared alone": [], "rate squared alone": [], "(m value)^2 + rate^2": [], "energy: rate^2 + slope^2 + (m value)^2": [], "per frequency: (w value)^2 + rate^2, each divided by w": []}
    for t in (0, 0.1, 0.2, 0.3, 0.4):
        v, r = run(rate, float(t)); Fv, Fr = np.fft.fft(v), np.fft.fft(r); dx = L/n
        tot["value squared alone"].append(np.sum(v*v)*dx); tot["rate squared alone"].append(np.sum(r*r)*dx)
        tot["(m value)^2 + rate^2"].append(np.sum(m*m*v*v + r*r)*dx)
        tot["energy: rate^2 + slope^2 + (m value)^2"].append(np.sum(np.abs(Fr)**2 + w*w*np.abs(Fv)**2)*dx/n)
        tot["per frequency: (w value)^2 + rate^2, each divided by w"].append(np.sum((np.abs(Fr)**2 + w*w*np.abs(Fv)**2)/w)*dx/n)
    print("   pattern:", pname)
    for kname, vals in tot.items(): print(f"     {kname:58s}", "  ".join(f"{z:9.4f}" for z in vals))
print()
print("   One frequency (k = 3, w = 5), value V and rate R evolving freely from V = 1, R = 2. Quadratic combinations a V^2 + 2 b V R + c R^2 at times 0, 0.3, 0.6, 0.9:")
wq = 5.0; ts = np.array([0, 0.3, 0.6, 0.9]); V = np.cos(wq*ts) + 2*np.sin(wq*ts)/wq; Rq = -wq*np.sin(wq*ts) + 2*np.cos(wq*ts)
for a, b, c in ((wq*wq, 0, 1), (1, 0, 1), (wq*wq, 1, 1), (wq*wq, 0, 2), (0, 1, 0)):
    print(f"      a = {a:5.1f}, b = {b}, c = {c}:  ", "  ".join(f"{z:8.3f}" for z in a*V*V + 2*b*V*Rq + c*Rq*Rq))
