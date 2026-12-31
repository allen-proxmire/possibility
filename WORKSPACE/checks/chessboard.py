"""Exchange 46. (1) The 'limiting speed' of neighbour-only passage, corrected.
(2) The chessboard: passage between neighbouring squares, interaction either
only on the same square or anywhere along a shared row or column.
hbar = 1, passage rate 1. Needs numpy."""
import numpy as np
from math import factorial

print("1. A thing started at the end of a long row, passage to neighbours only. Odds of being k steps away at time t (exact):")
def J(k, x):                                          # Bessel function by its series
    return sum((-1)**m*(x/2)**(2*m + k)/(factorial(m)*factorial(m + k)) for m in range(60))
print("     t        k = 5        k = 10        k = 20        k = 40")
for t in [0.5, 1, 3, 6]:
    print(f"   {t:4.1f} " + " ".join(f"{(J(k, 2*t) + J(k + 2, 2*t))**2:13.3e}" for k in (5, 10, 20, 40)))
print("   Never exactly zero at any time after the start. Far ahead of the front the odds fall like (t/k)^(2k).")

print()
print("2. A chessboard, 7 x 7. Two things, A and B, each passing between neighbouring squares.")
N = 7; M = N*N
def sq(r, c): return r*N + c
h = np.zeros((M, M))
for r in range(N):
    for c in range(N):
        if r + 1 < N: h[sq(r, c), sq(r + 1, c)] = h[sq(r + 1, c), sq(r, c)] = -1.0
        if c + 1 < N: h[sq(r, c), sq(r, c + 1)] = h[sq(r, c + 1), sq(r, c)] = -1.0
I = np.eye(M); Hfree = np.kron(h, I) + np.kron(I, h)
rows = np.repeat(np.arange(N), N); cols = np.tile(np.arange(N), N)
same = (np.arange(M)[:, None] == np.arange(M)[None, :])
rook = (rows[:, None] == rows[None, :]) | (cols[:, None] == cols[None, :])
U = 2.0
models = {"act on each other only on the same square": U*np.diag(same.ravel()*1.0),
          "act on each other anywhere along a shared row or column": U*np.diag(rook.ravel()*1.0)}
steps = np.abs(rows[:, None] - rows[None, :]) + np.abs(cols[:, None] - cols[None, :])
def start(a, b):
    v = np.zeros(M*M, dtype=complex); v[sq(*a)*M + sq(*b)] = 1; return v
times = [0.1, 0.3, 0.6, 1.0, 1.5]
B0 = (3, 6)
for name, V in models.items():
    E, W = np.linalg.eigh(Hfree + V)
    def run(a, t):
        psi = W @ (np.exp(-1j*E*t)*(W.T @ start(a, B0))); P = (np.abs(psi)**2).reshape(M, M)
        HB = float(np.real(np.vdot(psi, np.kron(I, h) @ psi)))
        near = float(P[steps <= 1].sum())
        return P.sum(axis=0), HB, near
    print(f"   The two things {name}.")
    print("     B starts at row 3, column 6. A starts 6 steps away, either on B's row (3,0) or just off it (2,0).")
    print("     time    change in B's own odds caused by A's choice    B's own energy (A on the row)    odds that A and B are within 1 step")
    for t in times:
        pb1, hb1, near1 = run((3, 0), t); pb2, hb2, _ = run((2, 0), t)
        print(f"     {t:4.1f} {0.5*np.abs(pb1 - pb2).sum():28.2e} {hb1:30.4f} {near1:30.2e}")
    print()
