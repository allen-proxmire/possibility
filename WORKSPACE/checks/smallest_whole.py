"""Exchange 77 (second investigation only). Multiplicity against the smallest whole in which coherence is intact.
A thing S on two routes, and carriers whose conditions depend on the route. Nothing commits anywhere.
Three ways a distinction can be held:
  (1) every carrier holds a complete record;
  (2) every carrier holds a faint record (likeness 0.9 between its two conditions);
  (3) the carriers hold one complete record only JOINTLY (in whether an even or odd number of them are 'up').
Needs numpy."""
import numpy as np, itertools, functools
kron = lambda *v: functools.reduce(np.kron, v)
def analyse(cond0, cond1, n, name):
    # cond0, cond1: joint conditions of the n carriers (vectors of length 2^n) under route 0 and route 1
    def red(v, keep):                                     # reduced description of the kept carriers
        t = v.reshape([2]*n); rest = [i for i in range(n) if i not in keep]
        t = np.transpose(t, list(keep) + rest).reshape(2**len(keep), -1); return t @ t.conj().T
    def tell(keep):                                       # how well the kept carriers tell the routes apart: 0 not at all, 1 perfectly
        if not keep: return 0.0
        return 0.5*np.abs(np.linalg.eigvalsh(red(cond0, keep) - red(cond1, keep))).sum()
    def coh(keep):                                        # coherence between the routes for S together with the kept carriers: 1 intact, 0 gone
        t0 = cond0.reshape([2]*n); t1 = cond1.reshape([2]*n); rest = [i for i in range(n) if i not in keep]
        a = np.transpose(t0, list(keep) + rest).reshape(2**len(keep), -1); b = np.transpose(t1, list(keep) + rest).reshape(2**len(keep), -1)
        return np.abs(np.linalg.svd(a @ b.conj().T, compute_uv=False)).sum()
    print(f" ({name})  carriers: {n}")
    print("     carriers included with S:            " + "  ".join(f"{k:5d}" for k in range(n + 1)))
    print("     coherence between the routes:        " + "  ".join(f"{coh(list(range(k))):5.3f}" for k in range(n + 1)))
    print("     how well that many carriers tell the routes apart: " + "  ".join(f"{tell(list(range(k))):5.3f}" for k in range(n + 1)))
    single = [tell([i]) for i in range(n)]
    print(f"     carriers that each hold a complete record alone: {sum(x > 0.999 for x in single)};   smallest whole with coherence intact: S and {min(k for k in range(n + 1) if coh(list(range(k))) > 0.999)} carriers")
up, dn = np.array([1.0, 0]), np.array([0, 1.0])
n = 5
analyse(kron(*[up]*n), kron(*[dn]*n), n, "1: every carrier a complete record")
th = np.arccos(0.9); f0, f1 = up, np.array([np.cos(th), np.sin(th)])
analyse(kron(*[f0]*n), kron(*[f1]*n), n, "2: every carrier a faint record")
even = np.zeros(2**n); odd = np.zeros(2**n)
for bits in itertools.product((0, 1), repeat=n):
    v = kron(*[(up, dn)[b] for b in bits]); (even if sum(bits) % 2 == 0 else odd).__iadd__(v)
analyse(even/np.linalg.norm(even), odd/np.linalg.norm(odd), n, "3: one complete record held only jointly")
print()
print(" Faint records, many carriers (likeness 0.9 each), by the same rule as case 2:")
print("     carriers n:                                        " + "  ".join(f"{m:6d}" for m in (1, 5, 20, 100, 1000)))
print("     S alone: coherence between its routes:             " + "  ".join(f"{0.9**m:6.3f}" for m in (1, 5, 20, 100, 1000)))
print("     any one carrier: how well it tells the routes apart: " + "  ".join(f"{np.sqrt(1-0.81):6.3f}" for m in (1, 5, 20, 100, 1000)))
print("     all carriers together: how well they tell them apart: " + "  ".join(f"{np.sqrt(1-0.81**m):6.3f}" for m in (1, 5, 20, 100, 1000)))
print("     smallest whole with coherence intact: S and        " + "  ".join(f"{m:6d}" for m in (1, 5, 20, 100, 1000)))
