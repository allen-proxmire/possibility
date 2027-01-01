"""Exchange 82. Four different questions about carrying possibility through a web, on the ninth web of
midpassage_capacity.py (seed 80), with 33 independent origins and ONE independently variable pattern each.
 1. Could any conceivable routing carry them?            (counted before: 33 of 33)
 2. Could a rule using only what is at each place?       (depends on the rule; two rules compared here)
 3. Could a fixed law of passage, which itself fixes how each origin's pattern is distributed?
 4. Could that law carry every independently permitted preparation?
Also: the meeting at place 1109 looked at directly.
Needs numpy."""
import numpy as np
N, X = 1300, 3.0
rng = np.random.default_rng(80)
for web in range(9): t = rng.uniform(0, 1, N); x = rng.uniform(0, X, N)
def build(t, x):
    Rel = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = Rel.astype(np.float32)
    return Rel, Rel & ~((Rf @ Rf) > 0)
def origins(t, x, Rel):
    band = np.where((t < 0.15) & (np.abs(x - X/2) < 0.9))[0]; return [int(o) for o in band if not Rel[band, o].any()]
def propagate(t, link, Rel, orig, prep, rule, seed=5, tmax=0.8):
    """prep: 'even' (each origin's one pattern spread evenly over its ways on) or 'one' (all on one way on).
       rule at each later place: 'mix' = a fixed mixing of its own, odds-keeping when it has enough ways on;
                                 'assign' = each way in handed to a way on, in a fixed order of the place's own."""
    r = np.random.default_rng(seed); k = len(orig); rows = {}; fut = Rel[orig].any(axis=0); over = 0; reached = 0; worst = []
    for j, o in enumerate(orig):
        outs = [int(b) for b in np.where(link[o])[0]]
        for i, b in enumerate(outs):
            v = np.zeros(k); v[j] = (1/np.sqrt(len(outs))) if prep == "even" else float(i == 0); rows[(o, b)] = v
    for p in np.argsort(t):
        p = int(p)
        if not fut[p] or p in orig or t[p] >= tmax: continue
        ins = [int(a) for a in np.where(link[:, p])[0]]; outs = [int(b) for b in np.where(link[p])[0]]
        Ain = np.array([rows.get((a, p), np.zeros(k)) for a in ins])
        if not outs or not Ain.any(): continue
        reached += 1; m, n_ = len(outs), len(ins); rank = np.linalg.matrix_rank(Ain)
        if rank > m: over += 1; worst.append((p, rank, m))
        if rule == "mix":
            Q = np.linalg.qr(r.normal(size=(max(m, n_), max(m, n_))))[0]; W = Q[:m, :n_]
        else:
            W = np.zeros((m, n_)); occupied = [i for i in range(n_) if Ain[i].any()]
            for c_, i in enumerate(occupied): W[c_ % m, i] = 1.0          # occupied ways in handed to ways on in turn
        for b, vec in zip(outs, W @ Ain): rows[(p, b)] = vec
    I, J = np.where(link); Mx = np.array([rows[(int(a), int(b))] for a, b in zip(I, J) if t[a] < tmax <= t[b] and (int(a), int(b)) in rows])
    kept = (Mx**2).sum(axis=0)                                            # odds kept for each origin's pattern taken alone
    sv = np.linalg.svd(Mx, compute_uv=False)
    return kept, sv, over, reached, rows
Rel, link = build(t, x); orig = origins(t, x, Rel)
print(f"Ninth web: {len(orig)} independent origins, one independently variable pattern each.")
print()
print("A. Two rules that use only what is at each place, and two ways an origin's one pattern may leave it.")
print("   rule at each place        origin's pattern       odds kept per origin (mean, least)    combinations of the 33 kept whole    places receiving more independent patterns than they have ways on")
for rule, rname in (("mix", "own fixed mixing   "), ("assign", "hand in to on, in turn")):
    for prep, pname in (("even", "spread evenly     "), ("one", "all on one way on ")):
        kept, sv, over, reached, _ = propagate(t, link, Rel, orig, prep, rule)
        print(f"   {rname:24s} {pname:22s} {kept.mean():8.3f} {kept.min():8.3f} {int(np.sum(np.abs(sv - 1) < 1e-6)):30d} of 33 {over:28d} of {reached}")

print()
print("B. The meeting at place 1109, with each origin's pattern spread evenly (the law fixes the spread; the origins do not choose).")
a = 1/np.sqrt(link[919].sum()); b = 1/np.sqrt(link[928].sum())
print(f"   919 sends {a*a:.4f} of its pattern's odds directly to 1109; 928 sends {b*b:.4f}.  1109 has {int(link[1109].sum())} way on.")
print("   The two contributions arrive on different ways in and can vary independently: two independent directions, one way on.")
print("   Any rule at 1109 is one fixed combination of what arrives. Best it can do (keep the larger contribution whole):")
print(f"     919's pattern alone: nothing lost;   928's pattern alone: {b*b:.4f} of its odds lost;   worst combination of the two: {min(a*a, b*b):.4f} lost")
print(f"   origins from which 1109 can be reached at all: {int(sum(Rel[o, 1109] for o in orig))}")

print()
print("C. Is this the future edge again? The web extended at random (times 1 to 2, positions -1 to 4, sides filled), same origins and law.")
dens = N/(1.0*X)
for s in range(4):
    r = np.random.default_rng(1000 + s); n_top = r.poisson(dens*5.0); n_side = r.poisson(dens*2.0)
    te = np.concatenate([t, r.uniform(1, 2, n_top), r.uniform(0, 1, n_side)]); xs = r.uniform(-1, 1, n_side); xs = np.where(xs < 0, xs, xs + 3.0)
    xe = np.concatenate([x, r.uniform(-1, 4, n_top), xs]); Re, le = build(te, xe)
    mid = [p for p in range(len(te)) if 0.25 < te[p] < 0.75 and abs(xe[p] - X/2) < 0.6]
    fewer = np.mean([le[p].sum() < le[:, p].sum() for p in mid])
    out = []
    for rule in ("mix", "assign"):
        kept, sv, over, reached, _ = propagate(te, le, Re, orig, "even", rule)
        out.append(f"{rule}: odds kept {kept.mean():.3f}, over-filled places {over} of {reached}")
    print(f"   extension {s+1}: ways on from 1109: {int(le[1109].sum())};  places in the middle with fewer ways on than in: {100*fewer:.0f}%;  " + ";  ".join(out))
