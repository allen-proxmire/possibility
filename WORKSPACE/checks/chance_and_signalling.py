"""Exchange 39. The carrier-by-carrier chance candidate, tested for signalling.
Object O on routes L, R. Internal marker M (two states), linked to a distant
partner P:  (|0>_M |0>_P + |1>_M |1>_P)/sqrt2.
P reads its member at an angle th: th = 0 leaves M in |0> or |1>;
th = 45 deg leaves M in |+> or |->. M's unsorted odds are the same for every th.
Interaction: if O is on route R, M is flipped (0 <-> 1). Then the interaction is
undone and O's routes are recombined. dm = description by odds. Needs numpy."""
import numpy as np
s = 1/np.sqrt(2)
X = np.array([[0., 1], [1, 0]]); I2 = np.eye(2)
PL, PR = np.diag([1., 0]), np.diag([0., 1])
CX = np.kron(PL, I2) + np.kron(PR, X)                 # on (O, M)
REC = np.kron(np.array([[s, s], [s, -s]]), I2)        # recombine O's routes
def dm(v): return np.outer(v, v.conj())
def settle_route(rho, q):                             # with chance q the route becomes a fact (kept-as-it-is rule)
    A, B = np.kron(PL, I2), np.kron(PR, I2)
    return (1 - q)*rho + q*(A @ rho @ A + B @ rho @ B)
def run(m, q):
    """O (L+R)/sqrt2 with marker pattern m; interaction; chance q of the route settling; undo; recombine.
       Returns O's exit odds (+, -) and the record the marker held while the interaction was on."""
    rho = dm(np.kron(np.array([s, s]), m))
    rho = CX @ rho @ CX.T
    record = np.sqrt(max(0.0, 1 - float(m @ X @ m)**2))        # 0: marker the same on both routes; 1: fully different
    rho = settle_route(rho, q)
    rho = CX @ rho @ CX.T
    rho = REC @ rho @ REC.T
    d = np.real(np.diag(rho)); return np.array([d[0] + d[1], d[2] + d[3]]), record
def unsorted(th, rule, p):
    """P reads at angle th; M is left in one of two patterns with odds 1/2 each. O's exit odds, not sorted by P's answer."""
    tot = np.zeros(2); recs = []
    for m in (np.array([np.cos(th), np.sin(th)]), np.array([-np.sin(th), np.cos(th)])):
        _, rec = run(m, 0.0); recs.append(rec)
        q = rule(rec, p); o, _ = run(m, q); tot += 0.5*o
    return tot, recs

p = 0.3
rules = {
 "no commitment (p = 0)":                              lambda rec, p: 0.0,
 "chance p if the marker holds a complete record":     lambda rec, p: p if rec > 1 - 1e-9 else 0.0,
 "chance p times the degree of record":                lambda rec, p: p*rec,
 "chance p times (degree of record)^2":                lambda rec, p: p*rec**2,
 "chance p whenever the interaction occurs":           lambda rec, p: p,
}
print(f"O's exit odds (+, -) after the interaction is undone; chance p = {p} for illustration. Not sorted by P's answer.")
print("   rule                                             P reads at 0 deg       at 22.5 deg         at 45 deg          P can signal")
for name, rule in rules.items():
    outs = [unsorted(np.radians(a), rule, p)[0] for a in (0, 22.5, 45)]
    sig = not all(np.allclose(outs[0], o) for o in outs)
    print(f"   {name:48s} " + "  ".join(str(np.round(o, 4)) for o in outs) + f"   {'YES' if sig else 'no'}")
print("   record held by the marker while the interaction is on, for those three readings:",
      [float(round(unsorted(np.radians(a), rules['no commitment (p = 0)'], p)[1][0], 3)) for a in (0, 22.5, 45)])

print()
print("Any dependence g on the degree of record: unsorted fringe = 1 - p*g(record). Largest signal over P's choices, p unspecified (per unit p):")
angles = np.radians(np.linspace(0, 45, 91)); recs = np.abs(np.cos(2*angles))
for name, g in [("g = 1 if complete else 0", lambda d: (d > 1 - 1e-9)*1.0), ("g = d", lambda d: d), ("g = d^2", lambda d: d*d),
                ("g = 1 if any record else 0", lambda d: (d > 1e-9)*1.0), ("g = constant", lambda d: np.ones_like(d))]:
    v = g(recs); print(f"   {name:28s} {v.max() - v.min():.3f}")

print()
print("Whole pattern before P reads (O, M, P). Where is the route recorded?")
bell = np.array([s, 0, 0, s]); full = np.kron(np.array([s, s]), bell).reshape(2, 2, 2)
full = np.einsum("ab,bmp->amp", I2, full); after = np.zeros_like(full); after[0] = full[0]; after[1] = X @ full[1]
ML, MR = after[0]*np.sqrt(2), after[1]*np.sqrt(2)
print("   M and P together, route L against route R: likeness", round(float(np.sum(ML*MR)), 3), "(0 = fully recorded)")
rhoM = lambda A: A @ A.T
print("   M alone, route L against route R: same description:", np.allclose(rhoM(ML), rhoM(MR)))
print("   P alone: same description:", np.allclose(ML.T @ ML, MR.T @ MR))

print()
print("The surviving chance rule: does it disturb the partner?  P's unsorted odds for M-P after commit and undo")
rho = dm(np.kron(np.array([s, s]), bell)); CX3 = np.kron(CX, I2)
rho1 = CX3 @ rho @ CX3.T
A, B = np.kron(np.kron(PL, I2), I2), np.kron(np.kron(PR, I2), I2)
rho2 = (1 - p)*rho1 + p*(A @ rho1 @ A + B @ rho1 @ B); rho3 = CX3 @ rho2 @ CX3.T
red = lambda r: r.reshape(2, 4, 2, 4).trace(axis1=0, axis2=2)
print("   M-P pair unchanged:", np.allclose(red(rho3), red(rho)))
