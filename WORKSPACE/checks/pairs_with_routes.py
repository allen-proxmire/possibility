"""Exchange 32. Two independent patterns, each with two routes.
Joint alternatives 00, 01, 10, 11. Contributions are arrows with one shared
quarter-turn (results 138-140), written here as numbers with an angle.
'Recombining' a member's routes: the usual half-and-half joining, outputs + and -.
Needs numpy."""
import numpy as np
rng = np.random.default_rng(11)
R = np.array([[1, 1], [1, -1]])/np.sqrt(2)        # recombine two routes
I = np.eye(2)
def odds(psi): return np.abs(psi)**2
def fringe_A(psi):                                # A recombined, B ignored: visibility of A's fringe
    M = psi.reshape(2, 2)
    return 2*abs(np.vdot(M[0], M[1]))/np.sum(np.abs(M)**2)
def tie(psi):                                     # 0 for a product; 1 at most
    M = psi.reshape(2, 2); return 2*abs(M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0])/np.sum(np.abs(M)**2)
def show(name, psi):
    M = psi.reshape(2, 2)
    pA = odds(M).sum(1); pB = odds(M).sum(0)
    mult = np.allclose(odds(M), np.outer(pA, pB))
    after = (np.kron(R, I) @ psi).reshape(2, 2)   # A's routes recombined; rows: A exit +,-; cols: B route 0,1
    print(f"{name}")
    print(f"   odds of 00 01 10 11: {np.round(odds(psi), 3)}   multiply: {mult}")
    print(f"   A recombined: odds of (A exit, B route)  +0 {odds(after)[0,0]:.3f}  +1 {odds(after)[0,1]:.3f}  -0 {odds(after)[1,0]:.3f}  -1 {odds(after)[1,1]:.3f}")
    print(f"   A's fringe {fringe_A(psi):.3f}    relationship measure {tie(psi):.3f}")

prod = np.array([1, 1, 1, 1])/2.0
rev = np.array([1, 1, 1, -1])/2.0
show("Product of two independent patterns", prod)
show("One joint alternative (11) reversed", rev)

print()
print("Can local devices make or unmake it? 2000 random pairs of local devices:")
def U2():
    Z = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)); Q, _ = np.linalg.qr(Z); return Q
w1 = max(abs(tie(np.kron(U2(), U2()) @ rev) - 1) for _ in range(2000))
w0 = max(tie(np.kron(U2(), U2()) @ prod) for _ in range(2000))
print(f"   reversed pattern: measure stays 1 (worst change {w1:.1e});  product: stays 0 (worst {w0:.1e})")
MA = lambda psi: odds((np.kron(R, I) @ psi).reshape(2, 2)).sum(1)
wB = max(np.max(np.abs(MA(np.kron(I, U2()) @ rev) - MA(rev))) for _ in range(2000))
print(f"   A's own odds unchanged by anything done to B: worst change {wB:.1e}")

print()
print("Weak interaction: energy e_ij on joint alternative ij; each alternative turns by e_ij * t.")
def evolve(e, t): return np.exp(-1j*np.array(e)*t)*prod
cases = [("same for all (1,1,1,1)", [1, 1, 1, 1]), ("depends on A's route only (0,0,1,1)", [0, 0, 1, 1]),
         ("depends on B's route only (0,1,0,1)", [0, 1, 0, 1]), ("sum of the two (0,1,2,3)", [0, 1, 2, 3]),
         ("cross part only (0,0,0,1)", [0, 0, 0, 1]), ("general (0.3,1.1,-0.4,2.0)", [0.3, 1.1, -0.4, 2.0])]
print("   interaction energy                      cross part k   A's fringe at t=1   predicted |cos(k t/2)|   measure")
for name, e in cases:
    k = e[0] + e[3] - e[1] - e[2]; psi = evolve(e, 1.0)
    print(f"   {name:38s} {k:8.2f} {fringe_A(psi):14.4f} {abs(np.cos(k/2)):18.4f} {tie(psi):14.4f}")

print()
print("Cross part k = 1, followed in time. Odds of the four joint alternatives never change:")
for t in [0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]:
    psi = evolve([0, 0, 0, 1], t)
    print(f"   t = {t:5.3f}   odds {np.round(odds(psi), 3)}   A's fringe {fringe_A(psi):.3f}   measure {tie(psi):.3f}")
psi = evolve([0, 0, 0, 1], np.pi)
print("   at t = pi the pattern is the 'one alternative reversed' pattern:", np.allclose(psi, rev))
