"""Exchange 101. Correlation without entanglement in every pair; a distinction that exists
only for three together; many faint distinctions.  Signed form of the pair rules.
Run: python3 -I order_of_a_relationship.py"""
import numpy as np, itertools
np.set_printoptions(precision=3, suppress=True)
s = 1 / np.sqrt(2); H = s * np.array([[1, 1], [1, -1.]])
def state(strings, n):
    v = np.zeros(2 ** n)
    for b in strings: v[int(b, 2)] = 1
    return v / np.linalg.norm(v)
def reduced(v, keep, n):
    t = v.reshape([2] * n); rest = [q for q in range(n) if q not in keep]
    m = t.transpose(list(keep) + rest).reshape(2 ** len(keep), -1); return m @ m.T
def agree(rho, basis):
    U = np.kron(basis, basis); r = U @ rho @ U.T; return float(r[0, 0] + r[3, 3])
def mutual(rho):
    def S(r):
        e = np.linalg.eigvalsh(r); e = e[e > 1e-12]; return float(-(e * np.log2(e)).sum())
    ra = rho.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3); rb = rho.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2)
    return S(ra) + S(rb) - S(rho)
def negativity(rho):
    pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4); e = np.linalg.eigvalsh(pt); return float(-2 * e[e < 0].sum())

print("A. After C has responded to whether A and B agree; nothing committed  (members A, B, C)")
v = state(["000", "011", "101", "110"], 3)
print("   pair   route agreement   exit agreement   correlation (borrowed measure)   entanglement test")
for pair, nm in (((0, 1), "A B"), ((0, 2), "A C"), ((1, 2), "B C")):
    r = reduced(v, pair, 3)
    print(f"   {nm}    {agree(r, np.eye(2)):.2f}              {agree(r, H):.2f}             {mutual(r):.3f}                          {negativity(r):.3f}")
print("   before C responded, A and B: route agreement 0.50, exit agreement",
      round(agree(np.outer(np.kron(s*np.ones(2), s*np.ones(2)), np.kron(s*np.ones(2), s*np.ones(2))), H), 2),
      "(both exits certain singly), correlation 0")

print("\nB. Two patterns of three members")
p1 = state(["000", "011", "101", "110"], 3); p2 = state(["001", "010", "100", "111"], 3)
worst = 0
for k in (1, 2):
    for keep in itertools.combinations(range(3), k):
        worst = max(worst, np.abs(reduced(p1, keep, 3) - reduced(p2, keep, 3)).max())
print("   greatest difference between the two in any one-member or two-member description:", worst)
print("   odds of taking one complete pattern for the other:", round(float(p1 @ p2) ** 2, 6), " (0 = perfectly told apart)")
print("   one member alone:", np.diag(reduced(p1, (0,), 3)), "; a pair: route agreement",
      agree(reduced(p1, (0, 1), 3), np.eye(2)), ", exit agreement", round(agree(reduced(p1, (0, 1), 3), H), 2))
print("   the question that tells them apart: is the number of members on route 1 even or odd (all three needed)")
print("   starting from three independent members each open evenly, that question answers even/odd with odds",
      [round(float((state([''.join(b) for b in itertools.product('01', repeat=3)], 3) @ p) ** 2), 2) for p in (p1, p2)])

print("\nC. Larger arrangements: n members, 'even' against 'odd' number on route 1")
for n in (3, 4, 5, 6):
    ev = state([''.join(b) for b in itertools.product('01', repeat=n) if b.count('1') % 2 == 0], n)
    od = state([''.join(b) for b in itertools.product('01', repeat=n) if b.count('1') % 2 == 1], n)
    w = max(np.abs(reduced(ev, keep, n) - reduced(od, keep, n)).max() for keep in itertools.combinations(range(n), n - 1))
    print(f"   n = {n}: greatest difference in any description leaving one member out: {w:.1e} ; complete patterns overlap {float(ev @ od) ** 2:.1e}")

print("\nD. Many faint distinctions: N responders, each distinguishing two locations with strength d")
print("   relationship between the two locations left = cos(d*pi/2)^N")
for d in (0.01, 0.001):
    print(f"   d = {d}: " + ", ".join(f"N={N:>9,}: {np.cos(d * np.pi / 2) ** N:.3f}" for N in (1, 100, 10_000, 1_000_000)))
print("   exactly blind (d = 0): 1.000 for any N")
