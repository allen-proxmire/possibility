"""Exchange 61.
A. GPT's point on result 338: what share of successions pass through the chosen B, and what happens
   to the mean if EVERY succession is kept and each is divided where it crosses the halfway time.
   (Rebuilds the web of exchange 60 by re-running that script's code with the same seed.)
B. What the borrowed rule for adding over successions supplies, tested against the earliest
   interference results.  Borrowed weights (Johnston, from memory, one space dimension):
   1/2 per step, -m^2/density per place passed, over every succession of places.
Even scatter into a flat space and time: a test arrangement, taken for granted. c = 1. Needs numpy."""
import numpy as np, io, contextlib, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "refinement_and_all_successions.py")).read().split('print()\nprint("C. Adding')[0]
g = {}
with contextlib.redirect_stdout(io.StringIO()): exec(src, g)
uu, vv, R, link, N, c0, lengths = g["uu"], g["vv"], g["R"], g["link"], g["N"], g["c0"], g["lengths"]
B = g["B"]                                              # last B found there: on a least succession
B_great = g["on_extreme"](2)[0]
print("A. The web of exchange 60 (duration 2, density 750).")
f = c0.sum(axis=1)                                       # successions from O to each place
back = np.zeros(N); back[-1] = 1
for i in range(N - 2, -1, -1):
    s_ = np.where(link[i])[0]
    if len(s_): back[i] = back[s_].sum()
total = f[-1]
print(f"   successions of direct steps from O to P: {total:.4g}")
print(f"   share passing through the B on a greatest succession: {100*f[B_great]*back[B_great]/total:.2f}%   (GPT: 8.58%)")
print(f"   share passing through the B on a least succession:    {100*f[B]*back[B]/total:.2f}%")
tt = (uu + vv)/2; I, J = np.where(link); w = f[I]*back[J]/total
first, second = w[tt[J] <= 1.0].sum(), w[tt[J] > 1.0].sum()
mean = (c0[-1]*np.arange(90)).sum()/total
print(f"   every succession kept, each divided where it crosses the halfway time:")
print(f"     mean steps before {first:.4f} + mean steps after {second:.4f} = {first + second:.4f};   mean of the whole {mean:.4f}")

print()
print("B. The borrowed rule.  m = 4, density 600.  A quarter turn at rest rate m is a delay of pi/(2m) = 0.3927.")
rng = np.random.default_rng(61); mm, rho, tmax = 4.0, 600.0, 2.9; q = np.pi/(2*mm)
taus = 1.0 + q*np.arange(0, 19)/4; acc = []
exact_add = []
for wv in range(24):
    k = rng.poisson(rho*tmax*tmax/2); u = np.concatenate([[0.0], taus, rng.uniform(0, tmax, k)]); v = np.concatenate([[0.0], taus, rng.uniform(0, tmax, k)])
    C = ((u[None, :] > u[:, None]) & (v[None, :] > v[:, None])).astype(float)
    M = np.eye(len(u)) + (mm*mm/rho)*0.5*C
    row = np.linalg.solve(M.T, 0.5*C[0]); acc.append(row[1:1+len(taus)])
    if wv < 3:                                          # B1: contributions add over classes of successions
        P = 1 + 8; t_ = (u + v)/2; x_ = (v - u)/2; half = taus[8]/2
        before = (t_ < half) & (C[0] > 0) | (np.arange(len(u)) == 0)
        # K(O,P) = sum over the LAST place y before the halfway time of  Kb(O,y) * [ (1/2)C(y,z) Ka(z,P) summed over places z after ]
        Kb = np.zeros(len(u)); idx = np.where(before)[0]
        Cb = C[np.ix_(idx, idx)]; rb = np.linalg.solve((np.eye(len(idx)) + (mm*mm/rho)*0.5*Cb).T, 0.5*Cb[0]); Kb[idx] = rb; Kb[0] = 1.0   # O itself counts as 'arrived'
        aft = np.where(~before)[0]; Ca = C[np.ix_(aft, aft)]
        Ga = np.linalg.solve(np.eye(len(aft)) + (mm*mm/rho)*0.5*Ca, np.eye(len(aft))[:, list(aft).index(P)])     # sum over successions after, ending at P
        hop = 0.5*C[np.ix_(idx, aft)] @ Ga
        contrib = Kb[idx]*hop*np.where(idx == 0, 1.0, -mm*mm/rho)
        left, right = contrib[x_[idx] < 0].sum(), contrib[x_[idx] >= 0].sum()
        exact_add.append((left, right, left + right, row[P]))
acc = np.array(acc); K = acc.mean(axis=0); err = acc.std(axis=0)/np.sqrt(len(acc))
J0 = lambda z: np.mean(np.cos(np.outer(np.atleast_1d(z), np.sin(np.linspace(0, np.pi, 2001)))), axis=1)
print(" B1. Contributions add. All successions from O to P sorted by where they were last before the halfway time:")
print("       left of centre      right of centre      left + right       all successions")
for e in exact_add: print(f"       {e[0]:12.6f} {e[1]:20.6f} {e[2]:18.6f} {e[3]:18.6f}")
print()
print(" B2. One route alone, delayed. The earliest results: a delay turns the contribution; alone, its odds do not change.")
print("     delay (quarter turns)   contribution K     its square     square + square a quarter turn later    2/(pi m tau)/4 smooth value")
for j in range(0, 15):
    z = taus[j]; s2 = K[j]**2 + K[j+4]**2
    print(f"     {j/4:8.2f} {K[j]:22.3f} {K[j]**2:14.4f} {s2:22.4f} {0.25*2/(np.pi*mm*(z + q/2)):30.4f}")
print(f"     (scatter on each K about {err.mean():.3f}.  Exact continuum values of K at delays 0, 1, 2, 3 quarter turns: "
      + ", ".join(f"{0.5*J0(mm*taus[4*i])[0]:.3f}" for i in range(4)) + ")")
print()
print(" B3. Two routes of equal duration, then one delayed by a quarter turn. Earliest result: the cross part vanishes,")
print("     and the odds become the sum of the two routes' own odds.")
j0 = int(np.argmax(np.abs(K[:8]))); a = K[j0]; b = K[j0 + 4]
print(f"     each route alone, undelayed: contribution {a:.3f}, odds {a*a:.4f}")
print(f"     both undelayed: ({a:.3f} + {a:.3f})^2 = {4*a*a:.4f}      arrows predict {4*a*a:.4f}")
print(f"     one delayed a quarter turn: its contribution becomes {b:.3f};  ({a:.3f} + {b:.3f})^2 = {(a+b)**2:.4f}      arrows predict {2*a*a:.4f}")
print()
print(" B4. What a steadily turning source adds (continuum form of the same sum, (1/2) J0; no web).")
print("     Source at rest turning at rate w = 1.5 m for a long time; receiver at distance 1. Two components: source's cos part and sin part.")
w_ = 1.5*mm; d = 1.0; ds = 0.002; lag = np.arange(d + ds/2, 80.0, ds); Kc = 0.5*J0(mm*np.sqrt(lag*lag - d*d)); ramp = np.clip((80.0 - lag)/30.0, 0, 1)
print("     receiver's time (quarter turns of the source)   cos part    sin part    sum of squares")
for i in range(5):
    t0 = i*np.pi/(2*w_); A = np.sum(Kc*ramp*np.exp(-1j*w_*(t0 - lag)))*ds
    print(f"     {i:12d} {A.real:34.4f} {A.imag:11.4f} {abs(A)**2:14.5f}")
