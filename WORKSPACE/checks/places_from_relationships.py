"""Exchange 45. Can the relationships of direct passage distinguish a place from
an internal state? Alternatives are just labels; the energy says which ones
possibility can pass between directly, and how two things act on each other.
hbar = 1. Needs numpy."""
import numpy as np
def evolve(H, psi, t):
    E, W = np.linalg.eigh(H); return W @ (np.exp(-1j*E*t)*(W.conj().T @ psi))

print("1. Two alternatives, one thing. Energy matrix for 'two connected places' and for 'two internal states driven into each other':")
print("   both are [[0, -D/2], [-D/2, 0]]. Identical. With two alternatives and one thing there is nothing to tell them apart.")

print()
print("2. Many alternatives, one thing, started wholly on alternative 0. Odds of being on alternative k after time t.")
N = 41
chain = np.zeros((N, N)); idx = np.arange(N - 1); chain[idx, idx + 1] = chain[idx + 1, idx] = -1.0
allto = -(np.ones((N, N)) - np.eye(N))/np.sqrt(N)
psi0 = np.zeros(N, dtype=complex); psi0[0] = 1
print("   passage to neighbours only (a chain):")
print("     t      k=1      k=5      k=10     k=20")
for t in [1, 3, 6, 12]:
    p = np.abs(evolve(chain, psi0, t))**2; print(f"   {t:4d} " + " ".join(f"{p[k]:8.4f}" for k in (1, 5, 10, 20)))
print("   passage from every alternative to every other:")
for t in [1, 3, 6, 12]:
    p = np.abs(evolve(allto, psi0, t))**2; print(f"   {t:4d} " + " ".join(f"{p[k]:8.4f}" for k in (1, 5, 10, 20)))
arrive = []
for k in (5, 10, 20):
    ts = np.linspace(0.05, 20, 400); first = next(t for t in ts if abs(evolve(chain, psi0, t)[k])**2 > 0.01); arrive.append(first)
print("   chain: time for the odds at k = 5, 10, 20 first to pass 0.01:", np.round(arrive, 2), " -> about k/2: a distance and a limiting speed")

print()
print("3. Two things, each with two labels a and b (two values each). Passage in a and in b, same rates. Which label is 'where'?")
X = np.array([[0., 1], [1, 0]]); I2 = np.eye(2); I4 = np.eye(4)
h1 = -np.kron(X, I2) - 0.7*np.kron(I2, X)                         # one thing: (a, b); passage in each label
same_a = np.zeros((16, 16)); same_b = np.zeros((16, 16)); priv_b = np.zeros((16, 16))
for aA in range(2):
    for bA in range(2):
        for aB in range(2):
            for bB in range(2):
                i = ((aA*2 + bA)*2 + aB)*2 + bB
                same_a[i, i] = 1.0*(aA == aB); same_b[i, i] = 1.0*(bA == bB); priv_b[i, i] = 1.0*(bA == 0)
H0 = np.kron(h1, I4) + np.kron(I4, h1)
def dep(psi):
    """how far each pair of labels of the two things has become dependent (0 = independent)"""
    P = (np.abs(psi)**2).reshape(2, 2, 2, 2)                      # aA, bA, aB, bB
    Paa = P.sum(axis=(1, 3)); Pbb = P.sum(axis=(0, 2))
    d = lambda J: float(np.abs(J - np.outer(J.sum(1), J.sum(0))).sum())
    M = psi.reshape(4, 4); sv = np.linalg.svd(M, compute_uv=False); rel = 1 - float(np.sum(sv**4))
    return d(Paa), d(Pbb), rel
start = np.zeros(16, dtype=complex); start[((0*2 + 0)*2 + 1)*2 + 1] = 1        # A at (0,0), B at (1,1)
print("   interaction between the two things                      dependence of their a's   of their b's   relationship")
for name, V in [("none", 0*same_a), ("only when their a's are equal", 2.0*same_a), ("only when their b's are equal", 2.0*same_b),
                ("when a's equal, and also when b's equal", 2.0*same_a + 2.0*same_b), ("depends on A's b alone (not on B)", 2.0*priv_b)]:
    vals = np.mean([dep(evolve(H0 + V, start, t)) for t in np.linspace(0.5, 12, 47)], axis=0)
    print(f"   {name:52s} {vals[0]:14.4f} {vals[1]:14.4f} {vals[2]:12.4f}")

print()
print("4. Two things on one chain of 13 alternatives, acting on each other only when on the same alternative.")
n = 13; ch = np.zeros((n, n)); j = np.arange(n - 1); ch[j, j + 1] = ch[j + 1, j] = -1.0
In = np.eye(n); H2 = np.kron(ch, In) + np.kron(In, ch) + 3.0*np.diag((np.arange(n)[:, None] == np.arange(n)[None, :]).ravel()*1.0)
def packet(c): g = np.exp(-(np.arange(n) - c)**2/2.0); return g/np.linalg.norm(g)
print("   started apart by d; relationship after time 1.5 and after time 4:")
for d in [0, 2, 4, 6, 8]:
    psi = np.kron(packet(2), packet(2 + d)).astype(complex); out = []
    for t in (1.5, 4.0):
        M = evolve(H2, psi, t).reshape(n, n); sv = np.linalg.svd(M, compute_uv=False); out.append(1 - float(np.sum(sv**4)))
    print(f"   d = {d}:  {out[0]:.4f}   {out[1]:.4f}")
