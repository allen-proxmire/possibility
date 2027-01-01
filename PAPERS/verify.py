"""Checks for Constraints on the Actualization of Quantum Alternatives.

Run with Python 3, NumPy and SciPy: python verify.py
The linear programs relax the instrument problem to sector probabilities.
Matching the explicit instruments checks sharpness in each tested dimension.
"""
from itertools import product

import numpy as np
from numpy.testing import assert_allclose
from scipy.optimize import linprog


def check(x, y):
    assert_allclose(x, y, rtol=1e-10, atol=1e-11)


def outer(x):
    return np.outer(x, x.conj())


def weight(v):
    return np.vdot(v, v).real


def sector_bound(d, leave):
    # Variables p[0:d], then q[1:d]. End sectors have zero success.
    unit = np.eye(2*d - 1)
    total = unit[:d].sum(axis=0)
    obj = unit[d:].sum(axis=0)
    rows = [unit[d+n-1] - unit[j] for n in range(1, d) for j in (n-1, n)]
    eq, rhs = [total], [1.]
    if leave:
        # Total conclusive weight splits evenly between odd and even sectors.
        eq.append(sum(((-1)**n * unit[d+n-1] for n in range(1, d)), 0*obj))
        rhs.append(0.)
    result = linprog(-obj, A_ub=rows or None, b_ub=np.zeros(len(rows)) if rows else None,
                     A_eq=eq, b_eq=rhs, bounds=(0, None), method='highs')
    if not result.success:
        raise RuntimeError(result.message)
    return -result.fun


def instrument(d, leave):
    # Joint basis g0, ..., g(d-1), e0, ..., e(d-1).
    r = (d-1)//2
    m = 2*r+1 if leave else d
    basis = np.eye(2*d)
    energies = np.r_[np.arange(d), 1+np.arange(d)]
    ref = (np.arange(d) < m) / np.sqrt(m)
    ops = []
    for sign in (1, -1):
        k = np.zeros_like(basis)
        for n in range(1, m):
            phi = (basis[n] + sign*basis[d+n-1])/np.sqrt(2)
            out = phi if not leave else (basis[n] if n % 2 else sign*basis[d+n-1])
            k += np.outer(out, phi)
        ops.append(k)
    ops.append(np.diag(((energies == 0) | (energies >= m)).astype(float)))
    check(sum(k.T @ k for k in ops), basis)
    for k in ops:
        check(energies[:, None]*k, k*energies)
    return ref, ops


def ladder_checks():
    inputs = [np.array([1., s])/np.sqrt(2) for s in (1, -1)]
    for d in range(1, 26):
        for leave in (False, True):
            r = (d-1)//2
            p = 2*r/(2*r+1) if leave else (d-1)/d
            check(sector_bound(d, leave), p)
            ref, ops = instrument(d, leave)
            for i, state in enumerate(inputs):
                v = np.kron(state, ref)
                check([weight(k @ v) for k in (ops[i], ops[1-i], ops[2])], [p, 0, 1-p])
            # Test the whole map on a basis including the off-diagonal amplitudes.
            if leave and r:
                rem = np.zeros(d)
                rem[1:2*r:2] = 1/np.sqrt(r)
                for state in [*np.eye(2), np.array([1., 2j])/np.sqrt(5)]:
                    for s, k in zip(inputs, ops):
                        check(k @ np.kron(state, ref),
                              np.sqrt(p)*np.vdot(s, state)*np.kron(s, rem))
    ref, ops = instrument(3, True)

    def read(r):
        return np.array([weight(k @ np.kron(inputs[0], r)) for k in ops])

    check(read(ref), [2/3, 0, 1/3])
    check(np.mean([read(v) for v in np.eye(3)], axis=0), [1/3]*3)
    check(read(ref*[1, -1, 1]), [0, 2/3, 1/3])
    v = np.kron([1, 0], ref)
    h = np.array([0, 1, 2, 1, 2, 3])
    check([np.dot(h, abs(k @ v)**2)/weight(k @ v) for k in ops], [1.5, 1.5, 0])
    print("Ladder bounds and instruments agree for d = 1 through 25. Phase checks pass.")


def effect_checks():
    # In the g,e basis, test the saturating effects against direct diagonalization.
    left, right = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    for a, b in product(np.linspace(0, 1, 11), repeat=2):
        root = np.diag(np.sqrt([a, b]))
        u, v = root @ left, root @ right
        bias = np.linalg.eigvalsh(outer(u)-outer(v))
        helstrom = (a+b-np.abs(bias).sum())/4
        formula = (np.sqrt(a)-np.sqrt(b))**2/4
        check(helstrom, formula)
        check((abs(left @ v)**2 + abs(right @ u)**2)/2, formula)
    print("Minimum false report for 0.09 and 0.11:", (np.sqrt(.09)-np.sqrt(.11))**2/4)


def marker_checks():
    plus, minus = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
    flip = np.eye(4)[[0, 1, 3, 2]]
    dark = np.kron(outer(minus), np.eye(2))
    paths = [np.kron(outer(v), np.eye(2)) for v in np.eye(2)]
    for theta in np.linspace(0, np.pi/4, 21):
        c, s = np.cos(theta), np.sin(theta)
        pair = np.array([[c, s], [-s, c]])
        check(sum(outer(m) for m in pair)/2, np.eye(2)/2)
        for m in pair:
            v = flip @ np.kron(plus, m)
            dist = abs(m[0]**2-m[1]**2)
            p = .3*dist
            rho = (1-p)*outer(v) + p*sum(outer(P @ v) for P in paths)
            check(np.trace(dark @ flip @ rho @ flip.T), .15*np.cos(2*theta))
    survival = np.exp(-np.array([1., 3.]))
    check(survival[0]/survival.sum(), 1/(1+np.exp(-2)))
    mask = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 1]])/3
    check(np.linalg.eigvalsh(mask)[0], (1-np.sqrt(2))/3)
    print("Marker, conditional silence and record threshold checks pass.")


def trace_checks():
    c0, c1 = np.eye(8)[[0, 7]]
    uncommitted = (c0+c1)/np.sqrt(2)
    for y_phase in (1, 1j):
        for x, y, z in product((1, -1), repeat=3):
            v = np.kron(np.kron([1, x], [1, y_phase*y]), [1, z])/np.sqrt(8)
            for state in (c0, c1, uncommitted):
                p = 1/8
                if y_phase == 1 and state is uncommitted:
                    p = (1+x*y*z)/8
                check(abs(np.vdot(v, state))**2, p)
                check(outer(outer(v) @ state), p*outer(v))
    print("All X,X,X and X,Y,X outcome weights and branch states pass.")


if __name__ == "__main__":
    ladder_checks()
    effect_checks()
    marker_checks()
    trace_checks()
