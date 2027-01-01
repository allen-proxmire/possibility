"""Exchange 99. A commitment that settles a coarse distinction and leaves other interference intact.
GPT's three-route example, checked.  Run: python3 -I coarse_commitment.py"""
import numpy as np
np.set_printoptions(precision=4, suppress=True)
def recover(psi, classes):
    """odds of finding the original pattern again after an ideal commitment that
    distinguishes the given classes of routes, answer not sorted"""
    tot = 0
    for cl in classes:
        part = np.zeros_like(psi); part[cl] = psi[cl]; p = float(part @ part)
        if p > 1e-15: tot += p * float((part / np.sqrt(p)) @ psi) ** 2
    return tot
def interference(psi, classes, i, j):
    """what is left of the relationship between routes i and j (1 = intact), answer not sorted"""
    rho = np.zeros((len(psi), len(psi)))
    for cl in classes:
        part = np.zeros_like(psi); part[cl] = psi[cl]; rho += np.outer(part, part)
    return rho[i, j] / (psi[i] * psi[j])
psi = np.ones(3) / np.sqrt(3)
print("three routes A, B, C with equal contributions")
for name, cl in (("nothing settled", [[0, 1, 2]]), ("'among A and B' or 'on C' settled", [[0, 1], [2]]), ("every route distinguished", [[0], [1], [2]])):
    print(f"  {name:36s} recovery {recover(psi, cl):.4f}   A-B relationship left {interference(psi, cl, 0, 1):.0f}   A-C left {interference(psi, cl, 0, 2):.0f}")
print("  (5/9 =", round(5/9, 4), ", 1/3 =", round(1/3, 4), ")")
psi2 = np.array([1, 1, 0]) / np.sqrt(2)
print("C with no contribution: the coarse answer is certain beforehand")
print(f"  'among A and B' or 'on C' settled: recovery {recover(psi2, [[0, 1], [2]]):.4f}   A-B relationship left {interference(psi2, [[0, 1], [2]], 0, 1):.0f}")
print("the same coarse commitment repeated any number of times: recovery stays",
      round(recover(psi2, [[0, 1], [2]]), 4))
