"""Exchange 34. A commitment that leaves several alternatives open.
Pair pattern on joint alternatives 00, 11, 22. A's commitment settles only:
'on route 2' or 'among routes 0 and 1'. No update rule is assumed; rules are
tried. dm = description by odds for every device. Needs numpy."""
import numpy as np
def ket(w):                       # contributions for 00, 11, 22
    psi = np.zeros((3, 3)); psi[0, 0], psi[1, 1], psi[2, 2] = np.sqrt(w); return psi.reshape(9)
def dm(v): return np.outer(v, v.conj())
I3 = np.eye(3)
P01 = np.diag([1., 1, 0]); P2 = np.diag([0., 0, 1])
half = np.diag([1., -1, 1])                             # half-turn on A's route 1
R01 = np.array([[1, 1, 0], [1, -1, 0], [0, 0, np.sqrt(2)]])/np.sqrt(2)   # recombine routes 0 and 1; rows: exit +, exit -, route 2
def onA(M): return np.kron(M, I3)
def onB(M): return np.kron(I3, M)
def partB(rho): return rho.reshape(3, 3, 3, 3).trace(axis1=0, axis2=2)

def after(psi, rule):
    """description of the pair given the outcome 'among 0 and 1', and the odds of that outcome"""
    v = onA(P01) @ psi; p = float(v @ v); rho = dm(v)/p
    if rule == "untouched": return p, rho
    if rule == "half-turn in one": return p, onA(half) @ rho @ onA(half)
    if rule == "secret record of the route":
        return p, sum(onA(np.diag(e)) @ rho @ onA(np.diag(e)) for e in ([1., 0, 0], [0, 1., 0]))
    if rule == "sizes evened out":
        w = onA(np.diag([1/np.sqrt(psi[0]**2 + 1e-300), 1/np.sqrt(psi[4]**2 + 1e-300), 0])) @ psi; return p, dm(w)/float(w @ w)
def exits(rho):                   # odds that A's exit and B's exit agree, both recombined over routes 0, 1
    J = np.kron(R01, R01); d = np.real(np.diag(J @ rho @ J.T)).reshape(3, 3)
    return d[0, 0] + d[1, 1], d[0, 1] + d[1, 0]

rules = ["untouched", "half-turn in one", "secret record of the route", "sizes evened out"]
for w, title in [([1/3, 1/3, 1/3], "Equal contributions"), ([0.5, 0.3, 0.2], "Unequal contributions 0.5, 0.3, 0.2")]:
    psi = ket(w)
    print(title)
    print("   device or rule                B alone: odds of routes 0,1,2   B's own fringe    pair: exits agree / disagree")
    for r in rules:
        p, rho = after(psi, r); rb = partB(rho)
        fr = 2*abs(rb[0, 1])/(rb[0, 0] + rb[1, 1])
        ag, dis = exits(rho)
        print(f"   {r:28s} {np.round(np.real(np.diag(rb)), 3)}          {fr:.3f}           {ag:.3f} / {dis:.3f}")
    # tests
    print("   tests                        B unconditioned unchanged     same as settling A's exit directly (staged)")
    prior = partB(dm(psi))
    direct = np.real(np.diag(np.kron(R01, R01) @ dm(psi) @ np.kron(R01, R01).T)).reshape(3, 3)[:2, :2]
    for r in rules:
        p, rho = after(psi, r)
        v2 = onA(P2) @ psi; uncond = p*partB(rho) + partB(dm(v2))
        staged = p*np.real(np.diag(np.kron(R01, R01) @ rho @ np.kron(R01, R01).T)).reshape(3, 3)[:2, :2]
        print(f"   {r:28s} {str(np.allclose(uncond, prior)):28s} {np.allclose(staged, direct)}")
    print()

print("A alone, B unrelated (product pattern): A's routes 0,1,2 equal; B anything. Only A's later fringe can tell:")
a = np.ones(3)/np.sqrt(3)
for name, K in [("untouched", P01), ("half-turn in one", half @ P01)]:
    v = K @ a; v = v/np.linalg.norm(v); e = (R01 @ v)**2
    print(f"   {name:20s} A's exit odds (+, -): {np.round(e[:2], 3)}")
rho = sum(np.diag(e) @ dm(P01 @ a) @ np.diag(e) for e in ([1., 0, 0], [0, 1., 0])); rho /= np.trace(rho)
print(f"   {'secret record':20s} A's exit odds (+, -): {np.round(np.real(np.diag(R01 @ rho @ R01.T))[:2], 3)}")
