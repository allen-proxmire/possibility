"""Exchange 83. Two checks on the ninth web (seed 80), 33 independent origins, cutoff 0.8.
A. GPT's counterexample to 'only a law without spreading passes': each origin sends its contribution equally
   down its first two ways on (by index); at each later place the incoming channels available under this
   family of preparations are ordered by their originating place's index, the first two are mixed by sum and
   difference over sqrt(2), the rest handed on unchanged, onto the first ways on in index order. Availability
   is fixed across preparations. (Rebuilt from Allen's description of GPT's rule. Not to be improved.)
B. The hand-on rule of law_of_passage.py with origins 919 and 928 together, agreeing and opposing.
Needs numpy."""
import numpy as np, os
N, X = 1300, 3.0
rng = np.random.default_rng(80)
for web in range(9): t = rng.uniform(0, 1, N); x = rng.uniform(0, X, N)
Rel = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = Rel.astype(np.float32); link = Rel & ~((Rf @ Rf) > 0)
band = np.where((t < 0.15) & (np.abs(x - X/2) < 0.9))[0]; orig = [int(o) for o in band if not Rel[band, o].any()]; k = len(orig)
rows = {}                                                # available channels -> contribution as a combination of the 33
for j, o in enumerate(orig):
    for b in sorted(int(b) for b in np.where(link[o])[0])[:2]:
        v = np.zeros(k); v[j] = 1/np.sqrt(2); rows[(o, b)] = v
visited = mixed = over = 0; first_fail = None
for p in np.argsort(t):
    p = int(p)
    if p in orig: continue
    ins = sorted(a for (a, b) in rows if b == p)          # available incoming channels, by originating place's index
    if not ins: continue
    outs = sorted(int(b) for b in np.where(link[p])[0])
    if t[p] >= 0.8:
        if first_fail is None and len(ins) > len(outs): first_fail = (p, t[p], np.linalg.matrix_rank(np.array([rows[(a, p)] for a in ins])), len(outs))
        continue
    visited += 1
    if len(ins) > len(outs): over += 1; continue
    vin = [rows[(a, p)] for a in ins]
    if len(ins) >= 2: mixed += 1; vout = [(vin[0] + vin[1])/np.sqrt(2), (vin[0] - vin[1])/np.sqrt(2)] + vin[2:]
    else: vout = vin
    for b, v in zip(outs, vout): rows[(p, b)] = v
M = np.array([v for (a, b), v in rows.items() if t[a] < 0.8 <= t[b]])
print("A. GPT's spreading law, rebuilt.")
print(f"   places visited {visited} (with the {k} origins: {visited + k});  mixing events {mixed};  over-filled places {over}")
print(f"   greatest departure of M'M from the identity: {np.abs(M.T @ M - np.eye(k)).max():.1e};  combinations of the 33 carried whole: {int(np.sum(np.abs(np.linalg.svd(M, compute_uv=False) - 1) < 1e-9))}")
print(f"   interference occurs: {mixed} places combine two incoming contributions by sum and difference.")
if first_fail: print(f"   first failure beyond the cutoff: place {first_fail[0]}, time {first_fail[1]:.16f}, independent incoming directions {first_fail[2]}, ways on {first_fail[3]}")

print()
print("B. The hand-on rule, origins 919 and 928 together.")
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "law_of_passage.py")).read()
g = {"np": np, "X": X, "N": N}; exec(src[src.index("def build"):src.index("Rel, link = build(t, x)")], g)
kept, sv, ov, reached, rws = g["propagate"](t, link, Rel, orig, "even", "assign")
I, J = np.where(link); Mx = np.array([rws[(int(a), int(b))] for a, b in zip(I, J) if t[a] < 0.8 <= t[b] and (int(a), int(b)) in rws])
i, j = orig.index(919), orig.index(928)
for name, sgn in (("agreeing", 1), ("opposing", -1)):
    s = np.zeros(k); s[i] = 1/np.sqrt(2); s[j] = sgn/np.sqrt(2); print(f"   919 and 928 equally weighted, {name}: total odds {np.sum((Mx @ s)**2):.8f}")
print(f"   each alone: {np.sum(Mx[:, i]**2):.8f}, {np.sum(Mx[:, j]**2):.8f}")
