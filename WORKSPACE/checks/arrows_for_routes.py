"""Exchange 30. (1) 'Cancel only when opposite' from regrouping.
(2) Routes as arrows in as many dimensions as needed; one adjustable delay.
Delay acts as T(d) = exp(d*G): preserves adding (linear), preserves size
(G antisymmetric), composes (delays add), smooth.  Needs numpy."""
import numpy as np
rng = np.random.default_rng(3)

print("1. The triple-angle rule and regrouping")
def tri(a, b):       # two unit arrows at angles a, b: resultant 2*cos(3*half-angle) along the bisector
    half = (a - b)/2; mid = (a + b)/2
    return 2*np.cos(3*half)*np.array([np.cos(mid), np.sin(mid)])
A, B = np.radians(30), np.radians(-30)
print("   A at +30 deg, B at -30 deg:  A+B =", np.round(tri(A, B), 12), "(they cancel)")
print("   (-A)+(A+B) = -A =", np.round(-np.array([np.cos(A), np.sin(A)]), 4),
      "   ((-A)+A)+B = B =", np.round(np.array([np.cos(B), np.sin(B)]), 4), "  -> grouping fails")

def gen(rates):
    n = 2*len(rates); G = np.zeros((n, n))
    for k, w in enumerate(rates):
        G[2*k, 2*k+1] = -w; G[2*k+1, 2*k] = w
    return G
def T(G, d):
    w, V = np.linalg.eig(G)
    return (V @ np.diag(np.exp(w*d)) @ np.linalg.inv(V)).real

print()
print("2. Does one delay keep an arrow in a plane?")
for rates in [(1,), (1, 1), (1, 3), (1, 3, 5), (1, 2)]:
    G = gen(rates); n = G.shape[0]
    Q = np.linalg.qr(rng.normal(size=(n, n)))[0]; G = Q @ G @ Q.T      # hide the blocks
    a = rng.normal(size=n); a /= np.linalg.norm(a)
    ds = np.linspace(0, 2*np.pi, 400)
    orbit = np.array([T(G, d) @ a for d in ds])
    dims = int(np.sum(np.linalg.svd(orbit, compute_uv=False) > 1e-8))
    rev = np.linalg.norm(T(G, np.pi) + np.eye(n)); ret = np.linalg.norm(T(G, 2*np.pi) - np.eye(n))
    size = np.max(np.abs(np.linalg.norm(orbit, axis=1) - 1))
    fringe = np.array([np.sum((a + T(G, d) @ a)**2) for d in ds[:-1]])
    harm = np.abs(np.fft.rfft(fringe))/len(fringe)*2
    hs = ", ".join(f"{k}:{harm[k]:.2f}" for k in range(1, 6) if harm[k] > 1e-6)
    print(f"   rates {str(rates):10s} dims swept {dims}   reverses at half period: {'yes' if rev < 1e-9 else 'NO '}"
          f"  returns: {'yes' if ret < 1e-9 else 'NO '}  size kept: {'yes' if size < 1e-9 else 'no'}   fringe harmonics {hs}")

print()
print("3. Equal rates: each arrow in its own plane, different arrows in different planes")
G = gen((1, 1)); a = np.array([1., 0, 0, 0]); b = np.array([0, 0, 1., 0])
pa = np.array([T(G, d) @ a for d in np.linspace(0, 6, 50)]); pb = np.array([T(G, d) @ b for d in np.linspace(0, 6, 50)])
print("   arrow a sweeps", int(np.sum(np.linalg.svd(pa, compute_uv=False) > 1e-8)), "dims; arrow b sweeps",
      int(np.sum(np.linalg.svd(pb, compute_uv=False) > 1e-8)), "; together",
      int(np.sum(np.linalg.svd(np.vstack([pa, pb]), compute_uv=False) > 1e-8)))

print()
print("4. The quarter-turn J taken from the delay itself, rates all positive.  J = G / |G|")
for rates in [(1, 1), (1, 3), (2, 5, 9)]:
    G = gen(rates); n = G.shape[0]
    Q = np.linalg.qr(rng.normal(size=(n, n)))[0]; G = Q @ G @ Q.T
    w, V = np.linalg.eigh(-G @ G); H = V @ np.diag(np.sqrt(w)) @ V.T; J = G @ np.linalg.inv(H)
    D = rng.normal(size=(n, n))
    Dst = sum(T(G, d) @ D @ T(G, -d) for d in np.linspace(0, 2*np.pi, 720, endpoint=False))/720   # same whenever used
    print(f"   rates {str(rates):10s} J.J = -1: {np.linalg.norm(J @ J + np.eye(n)):.1e}"
          f"   a device the same whenever used respects J: {np.linalg.norm(Dst @ J - J @ Dst):.1e}"
          f"   an arbitrary device: {np.linalg.norm(D @ J - J @ D):.2f}")
