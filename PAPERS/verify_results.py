#!/usr/bin/env python3
"""Companion checks for Allen Proxmire, When Inertia Requires Opposites.

Run from any directory with Python 3.10+:
    python -m pip install numpy sympy
    python verify_results.py
    python verify_results.py --seed 2027 --trials 2000

Only NumPy and SymPy are needed. No files or network access are used.
The exact checks use rational and symbolic arithmetic. Floating-point tests
sample examples and do not replace the manuscript's proofs. A failed check
raises an exception and gives a nonzero exit status, including under python -O.
"""

import argparse

import numpy as np
import sympy as sp

Q = sp.Rational
TOL = 2e-11


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(actual, expected):
    error = sp.simplify(actual - expected)
    require(error == 0, f"Expected {expected}, got {actual}, residual {error}")


def paired_examples():
    """Sections 3-4. Derive both curvatures from the two eigenvalues."""
    p, q = sp.symbols("p q", positive=True)
    k = sp.Symbol("k", real=True)
    radius = sp.sqrt((p + q)**2 + 4*k**2) / 2
    upper, lower = ((p - q)/2 + sign*radius for sign in (1, -1))
    d1 = sp.simplify(p * upper.diff(k, 2).subs(k, 0))
    d2 = sp.simplify(-q * lower.diff(k, 2).subs(k, 0))
    exact(d1 + d2, 2)
    # There is one positive shortfall unless p=q. It equals |1-d1|.
    exact(1 - d1, (q - p)/(q + p))
    for g in (0, Q(1, 1024), Q(1, 256)):
        for sign in (-1, 1):
            pair = {p: 1 + sign*g, q: 1 - sign*g}
            exact(sum(max(0, 1 - d.subs(pair)) for d in (d1, d2)), g)
    print("Exact: two-state equality, including g = 1/256 in both orders.")


def legendre_coefficients():
    """Section 5. Revert k=-L'(v) and recover E=L+kv through k^4."""
    v, k, a, b = sp.symbols("v k a b")
    r, kap = sp.symbols("r kap", nonzero=True)
    rate = r - r*v**2/(2*kap) + a*v**3 + b*v**4
    inverse = 0
    for order in range(1, 4):
        z = sp.Symbol("z")
        trial = inverse + z*k**order
        coeff = sp.expand((-rate.diff(v)).subs(v, trial)-k).coeff(k, order)
        inverse = trial.subs(z, sp.solve(coeff, z)[0])
    energy = sp.expand(rate.subs(v, inverse) + k*inverse)
    exact(energy.coeff(k, 2), kap/(2*r))
    exact(energy.coeff(k, 3), a*(kap/r)**3)
    quartic = energy.coeff(k, 4).subs(a, 0)
    exact(quartic, b*(kap/r)**4)
    # The common additive part h survives in the third trace with weight 1/r^2.
    B, h = sp.symbols("B h")
    e = r + kap*k**2/(2*r) + quartic.subs(b, B*r+h)*k**4
    exact(sp.expand(e**3).coeff(k, 4),
          3*(kap**4*B + kap**2/4)/r + 3*kap**4*h/r**2)
    exact(sp.expand(e**2).coeff(k, 4).subs({B: -1/(8*kap**2), h: 0}), 0)
    print("Exact: inverse series, third trace and square-root coefficient.")


def clock_examples():
    """Section 6. Recover the table from the matrix, without fitted roots."""
    v = Q(3, 5)
    rates = [10 + r*sp.sqrt(1-v**2) for r in (1, -1, 2, -2)]
    delta = rates[0]-rates[1]
    exact(delta/(rates[2]-rates[3]), Q(1, 2))
    exact(delta/rates[0], Q(4, 27))
    require(9+32 != 11+28, "Disconnected example unexpectedly paired")

    m = [sp.Integer(3), Q(3, 2), sp.Integer(-1)]
    x, y = sp.sqrt(Q(2, 3)), sp.sqrt(Q(5, 6))
    A = sp.Matrix([[0, 0, x], [0, 0, y], [x, y, 0]])
    k, E, z = sp.symbols("k E z")
    poly = (E*sp.eye(3) - sp.diag(*m) - k*A).det().expand()
    exact(poly, E**3-Q(7, 2)*E**2-Q(3, 2)*E*k**2+Q(7, 2)*k**2+Q(9, 2))
    exact(max((A*A).eigenvals()), Q(3, 2))
    results = []
    for level in m:
        branch = level
        for n in (2, 4):
            trial = branch + z*k**n
            term = sp.expand(poly.subs(E, trial)).coeff(k, n)
            branch = trial.subs(z, sp.solve(term, z)[0])
        c2, c4 = branch.coeff(k, 2), branch.coeff(k, 4)
        exact(2*level*c2, 1)
        # Substitute the inverse of v=E'(k) into L=E-kv.
        w = sp.Symbol("w")
        momentum = level*w - 4*c4*level**4*w**3
        rate = sp.expand((branch.subs(k, momentum) - w*momentum)/level)
        exact(rate.coeff(w, 2), -Q(1, 2))
        results.append((c2, c4, rate.coeff(w, 4)))
    require(results == [(Q(1, 6), Q(7, 432), Q(7, 16)),
                        (Q(1, 3), -Q(14, 135), -Q(7, 20)),
                        (-Q(1, 2), Q(7, 80), -Q(7, 80))], "Section 6 table")
    b = [row[2] for row in results]
    u = [Q(1, 4) + 2*value for value in b]
    exact(sum(ui/mi**2 for ui, mi in zip(u, m)), 0)
    exact(((A*A-sp.eye(3))**2).trace(), 2*sum(u))
    beats = [(m[i]*b[i]-m[2]*b[2])/(m[i]-m[2]) for i in (0, 1)]
    require(beats == [Q(49, 160), -Q(49, 200)], "Normalized beats")
    print("Exact: shifted clock, three-state (k^2, k^4, b) rows:", results)
    print("       normalized fourth-order beats:", beats)


def sharpness_families():
    """Section 7. Exact unmodified curvature and leading error terms."""
    h = sp.Symbol("h", positive=True)
    u = h**2
    mix = sp.Matrix([[sp.sqrt(1-2*u/3), h], [-h, sp.sqrt(1-4*u/3)]])
    signs = (1, -1)
    p = [1/(1+s*u) for s in signs]
    q = [1/(1+s*u/2) for s in signs]
    weights = sp.Matrix(2, 2, lambda i, j: (1+signs[i]*u+signs[j]*u/2)/2)
    mixed = sp.Matrix(2, 2, lambda i, j:
                      (-1)**(i*j)*sp.sqrt((p[i]+q[j])*weights[i, j]/2))
    for left, right, V in [([1, 2], [1, 2], mix), (p, q, mixed)]:
        for i in range(2):
            exact(sum(2*left[i]*V[i,j]**2/(left[i]+right[j]) for j in range(2)), 1)
            exact(sum(2*right[i]*V[j,i]**2/(left[j]+right[i]) for j in range(2)), 1)
    gap = mix*mix.T-sp.eye(2)
    exact(gap[0,0], u/3)
    exact(gap[1,1], -u/3)
    exact(sp.limit(gap[0,1]/u, h, 0), 0)
    exact(2*sum(((i-j)*mix[i,j])**2 for i in range(2) for j in range(2)), 4*u)
    for i in range(2):
        mismatch = signs[i]*(q[i]-p[i])/(p[i]+q[i])
        exact(sp.limit(mismatch/u, h, 0), Q(1, 4))
    print("Exact: family A errors ~h^2/3 and 2h, family B mismatch ~h^2/4.")


def off_diagonal(V):
    zero = np.zeros_like(V)
    return np.block([[zero, V], [V.conj().T, zero]])


def capped_examples():
    """Sample the finite-window construction at positive and negative momenta."""
    for h in (0.1, 0.03, 0.01, 0.003):
        u = h*h
        z = np.array([1., -1.])
        p, q = 1/(1+z*u), 1/(1+z*u/2)
        w = (1+u*z[:, None]+u*z[None, :]/2)/2
        V1 = np.array([[np.sqrt(1-2*u/3), h], [-h, np.sqrt(1-4*u/3)]])
        V2 = np.array([[1., 1.], [1., -1.]])*np.sqrt((p[:, None]+q)*w/2)
        for m, V in [(np.array([1., 2., -1., -2.]), V1), (np.r_[p, -q], V2)]:
            A = off_diagonal(V)
            lam = np.linalg.norm(A, 2)
            require(lam > 1, "Expected the uncapped norm to exceed one")
            t0 = 0.05/h
            points = np.unique(np.r_[0., t0, 2*t0, t0*np.geomspace(0.001, 100, 100)])
            for t in np.r_[-points[:0:-1], points]:
                # Integrate a cubic smoothstep for the derivative of f.
                x = np.clip(abs(t)/t0-1, 0, 1)
                drop = 1-1/lam
                deriv = 1-drop*x*x*(3-2*x)
                loss = drop*(t0*(x**3-0.5*x**4)+max(0., abs(t)-2*t0))
                f = t-np.sign(t)*loss
                _, vectors = np.linalg.eigh(np.diag(m)+f*A)
                slopes = deriv*np.diag(vectors.T@A@vectors)
                require(np.max(np.abs(slopes)) <= 1+TOL, "Sampled speed limit")
                require(abs(f-t)*lam <= (lam-1)*t*t/t0+TOL, "Quadratic remainder")
    print("Numerical: sampled capped speeds and remainders for both families.")


def check_sample(m, a):
    """Compute group curvatures, identity (2), and the two sides of Theorem 2."""
    n = len(m)
    require(np.all(m != 0), "Zero rest level")
    require(np.linalg.norm(a-a.conj().T) < TOL, "Non-Hermitian sample")
    require(np.linalg.norm(a, 2) <= 1+TOL, "Sample exceeds the speed bound")
    gap = m[:, None]-m[None, :]
    require(np.max(np.abs(a[gap == 0])) < TOL, "Nonzero rest slope")
    weights = np.divide(2*m[:, None], gap, out=np.zeros_like(gap), where=gap != 0)
    d = (weights*np.abs(a)**2).sum(axis=1)
    g = sum(max(0., np.sum(1-d[m == level])) for level in np.unique(m))

    # Eq. (2), using curvatures on the left and matrix products on the right.
    L = 2*np.max(np.abs(m))**2
    W = np.diag(L-m*m)
    C = (m[:, None]+m[None, :])*a
    rhs = np.trace(W@(np.eye(n)-a@a)).real + 0.5*np.linalg.norm(C, "fro")**2
    require(abs(np.diag(W)@(1-d)-rhs) <= TOL*n*L, "Spectral deficit")
    if g > 1/256:
        return None
    p, q = np.sort(m[m > 0]), np.sort(-m[m < 0])
    require(len(p) == len(q), "Unequal counts under the small-deficit hypothesis")
    rho = np.max(abs(p-q)/(p+q))
    require(rho <= g+TOL, f"Mismatch {rho} exceeds deficit {g}")
    return float(g), float(rho)


def random_sample(rng, case, n):
    """Create genuine Hermitian contractions with controlled departures from pairing."""
    eps = 10.0**rng.uniform(-6, -3)
    if case == 0:  # Up to twelve orders of magnitude in one spectrum.
        p = np.geomspace(1e-6, 1e6, n)
    elif case == 1:  # Tiny gaps, with strong mixing across the two signs.
        p = 1+np.arange(n)*1e-11
    elif case == 2:  # Exact degeneracies. Sum inside each eigenspace first.
        p = 1.0+np.arange(n)//2
    else:
        p = np.arange(1., n+1)
    q = p*(1+eps*rng.uniform(-1, 1, n))
    if case == 2:
        q[1::2] = q[::2][:n//2]
    m = np.r_[p, -q]
    if case == 3:  # Include same-sign entries, keeping each diagonal zero.
        noise = rng.normal(size=(2*n, 2*n))+1j*rng.normal(size=(2*n, 2*n))
        np.fill_diagonal(noise, 0)
        a = off_diagonal(np.eye(n))+eps*(noise+noise.conj().T)/(2*n)
        return m, a/np.linalg.norm(a, 2)
    noise = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
    U, _ = np.linalg.qr(noise if case == 1 else np.eye(n)+np.sqrt(eps/n)*noise)
    V = U*(1-rng.random(n)*eps/n)
    return m, off_diagonal(V)


def stress(seed, trials):
    rng = np.random.default_rng(seed)
    counts = np.zeros(4, dtype=int)
    ratios = []
    for i in range(trials):
        kind = i % 4
        m, a = random_sample(rng, kind, int(rng.integers(3, 11)))
        try:
            pair = check_sample(m, a)
        except AssertionError as exc:
            raise AssertionError(f"Seed {seed}, trial {i}, case {kind}: {exc}") from exc
        if pair is None:
            continue
        counts[kind] += 1
        g, rho = pair
        if g > TOL:
            ratios.append(rho/g)
    require(ratios and np.all(counts > 0), "Insufficient in-range samples, increase --trials")
    print(f"Numerical: seed {seed}, {trials} spectral deficit checks.")
    print(f"Matching hypothesis met in {counts.sum()} cases "
          f"(wide, close, repeated, same-sign mixing: {counts.tolist()}).")
    print(f"Skipped {trials-counts.sum()} outside the hypothesis. "
          f"Largest random mismatch/g = {max(ratios):.8f}.")


def main():
    parser = argparse.ArgumentParser(description="Reproduce the manuscript checks.")
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--trials", type=int, default=2000)
    args = parser.parse_args()
    if args.trials < 100 or args.seed < 0:
        parser.error("Use at least 100 trials and a nonnegative seed.")
    print(f"NumPy {np.__version__}, SymPy {sp.__version__}")
    paired_examples()
    legendre_coefficients()
    clock_examples()
    sharpness_families()
    capped_examples()
    stress(args.seed, args.trials)
    print("All checks passed.")


if __name__ == "__main__":
    main()
