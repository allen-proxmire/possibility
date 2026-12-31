"""Exchange 41. Two connected places. 'Agreeing' pattern S = (1 + 2)/sqrt2 and
'opposing' pattern A = (1 - 2)/sqrt2 have the same location odds and different
turning rates (S slower). An interaction settles location (place 1 or place 2).
Can the faster pattern commit more often? hbar = 1 unless stated. Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
wbar, D, g = 10.0, 2.0, 0.01                      # mean rate, difference of rates, chance per unit turning
X = np.array([[0., 1], [1, 0]]); I2 = np.eye(2)
H = wbar*I2 - (D/2)*X                             # turning rates: S -> wbar - D/2 = 9,  A -> wbar + D/2 = 11
S, A = np.array([s, s]), np.array([s, -s]); p1, p2 = np.array([1., 0]), np.array([0., 1])
pats = {"agreeing (rate 9)": S, "opposing (rate 11)": A, "wholly at place 1": p1, "wholly at place 2": p2}
def dm(v): return np.outer(v, v)

print("Version 1: chance has the form of odds (no signalling), total rate = g x the pattern's average turning rate.")
al = np.sqrt((g*wbar + np.sqrt((g*wbar)**2 - (g*D/2)**2))/2); be = -g*D/(4*al)
f1, f2 = np.array([al, be]), np.array([be, al])   # outcome 'place j' has rate |<f_j|pattern>|^2
print(f"   forced: outcome 'place 1' responds to {al:.5f} x (place 1) {be:+.5f} x (place 2)")
print("   pattern                  rate of 'found at 1'   'found at 2'    total     g x turning rate")
for name, v in pats.items():
    r1, r2 = (f1 @ v)**2, (f2 @ v)**2
    print(f"   {name:22s} {r1:14.6f} {r2:14.6f} {r1 + r2:10.6f} {g*(v @ H @ v):12.6f}")
print(f"   A thing wholly at place 2 is found at place 1 at rate {be*be:.2e} (g D^2 / (16 wbar) = {g*D*D/(16*wbar):.2e}).")

print()
print("Version 2: never find the thing at an empty place. Then each outcome's rate must be a fixed number x the odds of that place.")
lam = g*wbar
for name, v in pats.items():
    print(f"   {name:22s} {lam*v[0]**2:14.6f} {lam*v[1]**2:14.6f} {lam:10.6f}")
print("   Agreeing and opposing now commit equally often.")

print()
print("Version 3: rate = g x the pattern's own turning rate; which place by the pattern's location odds (not of the odds form).")
print("   individual outcomes: agreeing -> place 1 or 2 at", g*9/2, "each; opposing at", g*11/2, "each; never an empty place.")
dt = 1.0
def step(v):                                      # unsorted description after a short time dt
    r = g*(v @ H @ v)*dt
    return (1 - r)*dm(v) + r*np.diag(v**2)
ensA = 0.5*step(S) + 0.5*step(A); ensB = 0.5*step(p1) + 0.5*step(p2)
alike = lambda rho: float(S @ rho @ S)
print("   A distant partner leaves the thing as (agreeing or opposing), or as (at 1 or at 2); same unsorted odds either way.")
print(f"   Odds of then finding 'agreeing', not sorted: {alike(ensA):.4f} against {alike(ensB):.4f}   -> signal {alike(ensA) - alike(ensB):+.4f} (= g D dt / 4 = {g*D*dt/4:.4f})")

print()
print("Energy cost of settling location (units of the rate difference D between opposing and agreeing):")
for name, v in [("agreeing, the lowest", S), ("opposing", A)]:
    before = v @ H @ v
    for place, pv in [("1", p1), ("2", p2)]:
        print(f"   {name:22s} found at place {place}: energy changes by {(pv @ H @ pv - before)/D:+.2f} D")
print("   In open space: a thing placed to within a spread s gains at least hbar^2 / (8 m s^2):")
hbar, eV = 1.054571817e-34, 1.602176634e-19
for name, m in [("electron", 9.1093837e-31), ("proton", 1.67262192e-27)]:
    for sg in [1e-7, 1e-9]:
        print(f"   {name:9s} placed to {sg:.0e} m: {hbar**2/(8*m*sg*sg)/eV:.2e} eV")

print()
print("Whose turning? Rate operator proposed, and whether it is compatible with 'place j' outcomes that never pick an empty place:")
cands = {"the pattern's own turning (H)": g*H,
         "the thing's turning at rest only (its mass, same for every pattern)": g*1e6*I2,
         "the responder's turning (a fixed number as far as the thing is concerned)": 0.37*I2,
         "the interaction's own energy, different at the two places (k1, k2)": np.diag([0.2, 0.5])}
for name, E in cands.items():
    ok = abs(E[0, 1]) < 1e-12
    print(f"   {name:76s} {'compatible' if ok else 'NOT compatible'};  agreeing/opposing rates {S @ E @ S:.4g} / {A @ E @ A:.4g}")
