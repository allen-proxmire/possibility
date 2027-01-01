"""Exchange 102. (1) A responder that meets three members in turn and ends holding an order-3 distinction.
(2) Presence in a region without location: a distinction made and undone; made and settled; never made.
(3) Audit: is 'zero on the linked measure' also independence, in the earlier cases?
Signed form of the pair rules.  Run: python3 -I successive_responder.py"""
import numpy as np, itertools, functools
np.set_printoptions(precision=3, suppress=True)
kron = lambda *v: functools.reduce(np.kron, v)
def state(strings, n):
    v = np.zeros(2 ** n)
    for b in strings: v[int(b, 2)] = 1
    return v / np.linalg.norm(v)
def S(r):
    e = np.linalg.eigvalsh(r); e = e[e > 1e-12]; return float(-(e * np.log2(e)).sum())

print("1. A responder starting at 0 that switches whenever it meets a member on route 1")
p1 = state(["000", "011", "101", "110"], 3); p2 = state(["001", "010", "100", "111"], 3)
def run(p, settle_after=None):
    # joint pattern indexed [a,b,c,r]; returns odds of r=1 after each stage, and recovery of the original pattern at the end
    t = np.zeros((2, 2, 2, 2)); t[..., 0] = p.reshape(2, 2, 2)
    odds = [float((t[..., 1] ** 2).sum())]; branches = [(1.0, t)]
    for k in range(3):
        new = []
        for w, tt in branches:
            u = np.zeros_like(tt)
            for a, b, c, r in itertools.product((0, 1), repeat=4):
                bit = (a, b, c)[k]; u[a, b, c, r ^ bit] += tt[a, b, c, r]
            if settle_after == k:                      # the responder's answer is settled here
                for r in (0, 1):
                    part = np.zeros_like(u); part[..., r] = u[..., r]; q = float((part ** 2).sum())
                    if q > 1e-12: new.append((w * q, part / np.sqrt(q)))
            else: new.append((w, u))
        branches = new
        odds.append(sum(w * float((tt[..., 1] ** 2).sum()) for w, tt in branches))
    rec = 0
    for w, tt in branches:
        for r in (0, 1):
            v = tt[..., r].reshape(8); rec += w * float(v @ p) ** 2
    ent = np.mean([S(np.einsum('abcr,abcs->rs', tt, tt)) for w, tt in branches])
    return odds, rec, ent
for nm, p in (("pattern 1", p1), ("pattern 2", p2)):
    o, rec, ent = run(p)
    print(f"   {nm}: odds responder at 1  before {o[0]:.1f}, after A {o[1]:.1f}, after B {o[2]:.1f}, after C {o[3]:.1f} ;"
          f" original pattern recovered {rec:.3f} ; responder's relationship with the members at the end {ent:.3f}")
o, rec, ent = run(p1, settle_after=0); print(f"   pattern 1, responder's answer settled after A: final odds at 1 {o[3]:.1f} ; original pattern recovered {rec:.3f}")
o, rec, ent = run(p1, settle_after=1); print(f"   pattern 1, settled after B:                    final odds at 1 {o[3]:.1f} ; original pattern recovered {rec:.3f}")
o, rec, ent = run(p1, settle_after=2); print(f"   pattern 1, settled after C (answer certain):   final odds at 1 {o[3]:.1f} ; original pattern recovered {rec:.3f}")
t = np.zeros((2, 2, 2, 2)); t[..., 0] = p1.reshape(2, 2, 2); u = np.zeros_like(t)
for a, b, c, r in itertools.product((0, 1), repeat=4): u[a, b, c, r ^ a] += t[a, b, c, r]
print("   between A and B the responder's relationship with the members is", round(S(np.einsum('abcr,abcs->rs', u, u)), 3), "(1 = it holds a full two-way distinction)")

print("\n2. One electron: L (odds 0.25), R (0.25), O outside (0.5). Presence in the region without location.")
e = np.array([0.5, 0.5, np.sqrt(0.5)]); target = np.array([1, 1, 0]) / np.sqrt(2)
def presence(mode):
    t = np.zeros((3, 2)); 
    if mode == "only O":
        t[:, 1] = e; u = np.zeros_like(t); u[2, 0] = t[2, 1]; u[:2, 1] = t[:2, 1]; stages = [("after its one interaction", u)]; branches = [(1.0, u)]
    else:
        t[:, 0] = e; u = np.zeros_like(t); u[0, 1] = t[0, 0]; u[1:, 0] = t[1:, 0]
        branches = [(1.0, u)]
        if mode == "settled between":
            branches = []
            for r in (0, 1):
                part = np.zeros_like(u); part[:, r] = u[:, r]; q = float((part ** 2).sum()); branches.append((q, part / np.sqrt(q)))
        if mode == "copied":                               # a second carrier keeps the first distinction
            branches = [(1.0, u)]
        out = []
        for w, tt in branches:
            v = np.zeros_like(tt); v[1, :] = tt[1, ::-1]; v[0, :] = tt[0, :]; v[2, :] = tt[2, :]; out.append((w, v))
        branches = out
    pin = sum(w * float((tt[:, 1] ** 2).sum()) for w, tt in branches)
    rec = sum(w * float(tt[:, 1] @ target) ** 2 for w, tt in branches) / pin
    if mode == "copied":                                   # simulate it: a second carrier q takes a copy of r after the first interaction
        w3 = np.zeros((3, 2, 2))                           # [place, r, q]
        for i in range(3): w3[i, 1 if i == 0 else 0, 1 if i == 0 else 0] = e[i]      # after first interaction and copy
        x = np.zeros_like(w3); x[0] = w3[0]; x[2] = w3[2]; x[1] = w3[1, ::-1, :]     # second interaction: r switches on R
        pin = float((x[:, 1, :] ** 2).sum())
        rec = sum(float(x[:, 1, q] @ target) ** 2 for q in (0, 1)) / pin             # electron examined, second carrier left out
    return pin, rec
for nm, mode in (("switches on L, then on R; nothing settled between", "undone"), ("the same, intermediate answer settled", "settled between"),
                 ("the same, a second carrier keeps the first distinction", "copied"), ("starts at 1, switches only on O", "only O")):
    pin, rec = presence(mode); print(f"   {nm:56s}: odds of 'present' {pin:.2f} ; given present, L-R interference recovered {rec:.2f}")
t = np.zeros((3, 2)); t[:, 0] = e; u = np.zeros_like(t); u[0, 1] = t[0, 0]; u[1:, 0] = t[1:, 0]
rho = u @ u.T
print("   after the first interaction only, nothing settled: L-R relationship left for the electron alone:", round(rho[0, 1] / (e[0] * e[1]), 2))

print("\n3. Audit: where the linked measure read 0, were the two also independent?")
def mutual(rho, da, db):
    r = rho.reshape(da, db, da, db); ra = np.einsum('abcb->ac', r); rb = np.einsum('abad->bd', r); return S(ra) + S(rb) - S(rho)
z0, z1 = np.array([1., 0]), np.array([0., 1]); link = (kron(z0, z0) + kron(z1, z1)) / np.sqrt(2)
psi = kron(link, link).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
print("   result 447 (A linked to C1, B to C2; C1 and C2 asked jointly; answer not used): correlation between A and B =", round(mutual(psi @ psi.T, 2, 2), 6))
v = state(["000", "011", "101", "110"], 3).reshape(4, 2)
print("   result 749 (C has responded to agreement, nothing committed): correlation between A and B =", round(mutual(v @ v.T, 2, 2), 6))
print("   for a definite joint pattern, zero on the linked measure means a product, so independence (results 179, 567, 690, 693, 714).")
