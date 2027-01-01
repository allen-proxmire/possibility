"""Exchange 94. One and two additional shared pairs, with no communication.
Which pattern was supplied; an answer open beforehand; what is left; what is spent.
Signed form of the pair rules.  Run: python3 -I shared_pairs_as_means.py"""
import numpy as np, itertools
np.set_printoptions(precision=3, suppress=True)
s = 1 / np.sqrt(2)
I2 = np.eye(2); X = np.array([[0, 1.], [1, 0]]); Z = np.diag([1., -1]); H = s * np.array([[1, 1], [1, -1.]])
phi = s * np.array([1., 0, 0, 1])
names = ["routes agree, exits agree", "routes agree, exits differ", "routes differ, exits agree", "routes differ, exits differ"]
B4 = np.array([phi, np.kron(Z, I2) @ phi, np.kron(X, I2) @ phi, np.kron(X @ Z, I2) @ phi])

def link(state, left, n):
    """relationship across the cut left | rest, in units of one fully linked pair (entropy in bits)"""
    t = state.reshape([2] * n); right = [q for q in range(n) if q not in left]
    m = t.transpose(left + right).reshape(2 ** len(left), -1)
    sv = np.linalg.svd(m, compute_uv=False) ** 2; sv = sv[sv > 1e-12]
    return float(-(sv * np.log2(sv)).sum())

def one_pair(inp):
    # qubits A,B,A',B'  -> first party (A,A'), second (B,B')
    psi = np.kron(inp, phi).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
    out = {}
    for i, j in itertools.product(range(4), repeat=2):
        amp = B4[i] @ psi @ B4[j]
        if amp ** 2 > 1e-12: out[(i, j)] = amp ** 2
    return out
def two_pair(inp):
    # qubits A,B,A1,B1,A2,B2
    n = 6; st = np.kron(np.kron(inp, phi), phi).reshape([2] * n)
    def cnot(t, c, x):
        t = t.copy(); idx = [slice(None)] * n; idx[c] = 1
        sub = t[tuple(idx)]; ax = x if x < c else x - 1
        t[tuple(idx)] = np.flip(sub, axis=ax); return t
    st = cnot(st, 0, 2); st = cnot(st, 1, 3)           # A->A1, B->B1
    st = cnot(st, 4, 0); st = cnot(st, 5, 1)           # A2->A, B2->B
    for q in (4, 5): st = np.moveaxis(np.tensordot(H, st, axes=([1], [q])), 0, q)   # ask A2,B2 crosswise
    res = {}
    for a1, b1, a2, b2 in itertools.product((0, 1), repeat=4):
        v = st[:, :, a1, b1, a2, b2].reshape(4); p = float(v @ v)
        if p > 1e-12: res[(a1, b1, a2, b2)] = (p, v / np.sqrt(p))
    return res, st

print("A. A pattern is supplied (its four-way answer is certain beforehand)")
for k, nm in enumerate(names):
    o1 = one_pair(B4[k]); r2, _ = two_pair(B4[k])
    k1 = {({(0,0):0,(1,1):0,(2,2):0,(3,3):0,(0,1):1,(1,0):1,(2,3):1,(3,2):1,(0,2):2,(2,0):2,(1,3):2,(3,1):2,(0,3):3,(3,0):3,(1,2):3,(2,1):3}[ij]) for ij in o1}
    ind = {(a1 ^ b1, a2 ^ b2) for (a1, b1, a2, b2) in r2}
    fid = min(max(abs(B4 @ v) ** 2) for p, v in r2.values())
    print(f"   {nm:29s} one pair: joint answers name pattern {sorted(k1)} ; two pairs: answer parities {sorted(ind)}, original left in a linked pattern with overlap {fid:.3f}")
print("   (two pairs: first parity = do the routes differ, second = do the exits differ)")
r2, _ = two_pair(B4[0]); marg = np.zeros((4, 2))
for (a1, b1, a2, b2), (p, v) in r2.items():
    for q, a in enumerate((a1, b1, a2, b2)): marg[q, a] += p
print("   two pairs: odds of each single local answer:", marg.tolist())

print("\nB. Answer open beforehand: both original members on route 0")
inp = np.array([1., 0, 0, 0])
print("   odds of the four-way answer if asked jointly at one place:", (B4 @ inp) ** 2)
o1 = one_pair(inp); tally = np.zeros(4)
lab = {(0,0):0,(1,1):0,(2,2):0,(3,3):0,(0,1):1,(1,0):1,(2,3):1,(3,2):1,(0,2):2,(2,0):2,(1,3):2,(3,1):2,(0,3):3,(3,0):3,(1,2):3,(2,1):3}
for ij, p in o1.items(): tally[lab[ij]] += p
print("   one pair : odds of the pattern named by the joint answers:", tally)
r2, _ = two_pair(inp); t2 = np.zeros(4); worst = 1
for (a1, b1, a2, b2), (p, v) in r2.items():
    k = 2 * (a1 ^ b1) + (a2 ^ b2); t2[k] += p; worst = min(worst, abs(B4[k] @ v) ** 2)
print("   two pairs: odds of the pattern named by the joint answers:", t2)
print("   two pairs: original members left in the named pattern, least overlap over all answers:", round(worst, 6))
# what is left of the originals in the one-pair procedure
psi = np.kron(inp, phi).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
post = np.outer(B4[0], B4[1])                           # answers (0,1): first pair in pattern 0, second in pattern 1
t = post.reshape(2, 2, 2, 2)                            # A,A',B,B'
print("   one pair : afterwards, relationship between the parties:", round(link(t.reshape(16), [0, 1], 4), 3),
      "; A with A':", round(link(t.reshape(16), [0], 4), 3), " (1 = a full pair)")

print("\nC. Relationship between the two parties, before and after (units of one full pair)")
def before_after(inp, label):
    b1 = link(np.kron(inp, phi).reshape(2,2,2,2).transpose(0,2,1,3).reshape(16), [0, 1], 4)
    b2 = link(np.kron(np.kron(inp, phi), phi), [0, 2, 4], 6)
    r2, _ = two_pair(inp); a2 = np.mean([link(v, [0], 2) for p, v in r2.values()])
    print(f"   {label:34s} one pair: {b1:.0f} -> 0     two pairs: {b2:.0f} -> {a2:.0f}")
before_after(B4[0], "a linked pattern supplied"); before_after(inp, "both on route 0 (nothing shared)")

print("\nD. Is the resource lost at the device's action or at the commitment?  (two-pair procedure, first step only)")
n = 4; st = np.kron(B4[0], phi).reshape([2] * n)       # A,B,A1,B1
def cn(t, c, x):
    t = t.copy(); idx = [slice(None)] * n; idx[c] = 1; sub = t[tuple(idx)]; ax = x if x < c else x - 1
    t[tuple(idx)] = np.flip(sub, axis=ax); return t
print("   before the devices: parties share", round(link(st.reshape(16), [0, 2], 4), 3))
st2 = cn(cn(st, 0, 2), 1, 3)
print("   after the devices, nothing committed: parties share", round(link(st2.reshape(16), [0, 2], 4), 3),
      "; undone exactly:", np.allclose(cn(cn(st2, 1, 3), 0, 2), st))
v = st2[:, :, 0, 0].reshape(4); v /= np.linalg.norm(v)
print("   after the two local commitments on the added members: parties share", round(link(v, [0], 2), 3))
