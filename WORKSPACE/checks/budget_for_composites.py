"""Exchange 48. Can an interaction reveal absolute motion while every pattern,
composites included, obeys the same budget?  Units c = hbar = 1.
Budget for any pattern: turning along a route = M * sqrt(dt^2 - dx^2), with M
(its rate of turning at rest) the same whatever its motion; equivalently
energy^2 - momentum^2 = M^2. Needs numpy."""
import numpy as np
g = lambda u: 1/np.sqrt(1 - u*u)
m1, m2, mref = 1.0, 1.5, 1.0
B0 = -0.20                                         # interaction (binding) energy of the pair when it is at absolute rest

print("1. A counterexample of the kind reported: free patterns obey the budget; the strength of the interaction")
print("   depends on the pair's absolute speed u: binding = B0 * (1 + a u^2), a = 0.5.")
bind = lambda u, a: B0*(1 + a*u*u)
print("   absolute speed   pair's turning per turn of a free pattern travelling with it   energy^2 - momentum^2 of the pair   energy to reach u from rest / (gamma-1)M(0)")
for a, label in [(0.5, "interaction depends on absolute speed"), (0.0, "interaction the same at every speed")]:
    print(f"   {label}:")
    M0 = m1 + m2 + bind(0, a)
    for u in [0.0, 0.3, 0.6, 0.9]:
        M = m1 + m2 + bind(u, a)                   # rate of turning of the pair, by a clock travelling with it
        E, P = g(u)*M, g(u)*M*u
        ratio = (E - M0)/((g(u) - 1)*M0) if u > 0 else float('nan')
        print(f"      u = {u:.1f} {M/mref:22.5f} {E*E - P*P:40.5f} {ratio:32.5f}")

print()
print("2. 'At rest' for the pair is fixed without assuming anything about absolute motion: it is at rest relative to a free")
print("   pattern travelling beside it. Free patterns obey the budget by hypothesis, so the free pattern's own turning is the clock.")
print("   The budget for the pair then says the first column above must not change with u. With a = 0.5 it changes by",
      f"{(m1 + m2 + bind(0.9, 0.5))/(m1 + m2 + bind(0, 0.5)) - 1:+.4%} between rest and 0.9.")

print()
print("3. A dependence on motion that changes no energy: the interaction pairs A's alternatives with B's in a way that")
print("   turns with an angle th(u):  V = k (cos th  Z x Z + sin th  Z x X).")
Z = np.diag([1., -1]); X = np.array([[0., 1], [1, 0]]); I2 = np.eye(2); k = 0.4
def spec(th, epsB):
    H = k*(np.cos(th)*np.kron(Z, Z) + np.sin(th)*np.kron(Z, X)) + (epsB/2)*np.kron(I2, Z)
    return np.round(np.linalg.eigvalsh(H), 4)
print("   nothing else acting on B:           th = 0:", spec(0, 0), "  th = 0.6:", spec(0.6, 0), "  th = 1.2:", spec(1.2, 0))
print("   B has an energy of its own (0.7):   th = 0:", spec(0, 0.7), "  th = 0.6:", spec(0.6, 0.7), "  th = 1.2:", spec(1.2, 0.7))
