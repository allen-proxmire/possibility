"""Exchange 80.
A. GPT's counterexample: A has three incoming alternatives and two conditions to carry on; a distant B already
   holds a complete record of which of the three. Can a commitment at A put 1 -> left, 2 -> right, 3 -> left
   with nothing done at B?  Checked against no signalling, the joint rule and conservation of odds, and
   compared with what a reversible change confined to A can do.
B. Relationships in mid-passage, in a web of scattered places: counting INDEPENDENT DISTINCTIONS, not routes.
   For a set of origins, how many independent distinctions can be carried, by ANY rule acting place by place,
   as far as a given moment?  (The greatest number of routes sharing no relationship: a counting fact about
   the web, independent of any rule of passage.)
Places scattered evenly into a flat space and time: a test arrangement, taken for granted. One space dimension.
Needs numpy."""
import numpy as np
from collections import deque
rng = np.random.default_rng(80)

print("A. GPT's counterexample.")
c = np.array([0.6, 0.5, np.sqrt(1 - 0.36 - 0.25)])               # sizes of the three alternatives
L, Rr = np.eye(2)
K = [np.outer(L, np.eye(3)[0]), np.outer(Rr, np.eye(3)[1]), np.outer(L, np.eye(3)[2])]     # commitment to i, then 1->L, 2->R, 3->L
psi = np.zeros((3, 3)); psi[np.arange(3), np.arange(3)] = c      # joint pattern: A's alternative i with B's record i
print("   the three answers exhaust the odds at A (sum of K'K = identity):", np.allclose(sum(k.T @ k for k in K), np.eye(3)))
after = [k @ psi for k in K]                                      # joint (A-out, B) pattern given each answer
print("   odds of the answers:", np.round([np.sum(a*a) for a in after], 3), " total", round(float(sum(np.sum(a*a) for a in after)), 6))
print("   joint conditions left: answer 1 -> (left, B holds 1); answer 2 -> (right, B holds 2); answer 3 -> (left, B holds 3):",
      all(np.allclose(a/np.linalg.norm(a), np.outer((L, Rr, L)[i], np.eye(3)[i])) for i, a in enumerate(after)))
Bbefore = psi.T @ psi; Bafter = sum(a.T @ a for a in after)
print("   B's own odds before:", np.round(np.diag(Bbefore), 3), " after (answer not used):", np.round(np.diag(Bafter), 3), "  -> nothing at B changes: no signalling")
print("   the three resulting joint conditions are mutually distinguishable:", np.allclose([[np.sum(after[i]*after[j]) for j in range(3)] for i in range(3)], np.diag(c*c)))
M = sum(K)
print("   The same carrying-on at A with nothing settled (1->L, 2->R, 3->L as one rule):")
print(f"     on this joint pattern, total odds afterwards = {np.sum((M @ psi)**2):.6f}  (kept, because B's records keep 1 and 3 apart)")
v = np.array([1, 0, 1])/np.sqrt(2); print(f"     on a pattern at A with 1 and 3 in step and no record anywhere, total odds = {np.sum((M @ v)**2):.3f}  (not kept)")
print("     so it is not a rule that keeps odds for every pattern that could be at A. A reversible change confined to A needs three conditions.")
print("   room used: at A, 2 conditions for 3 alternatives; over A and B together, 3 distinguishable conditions out of 2 x 3 = 6.")

print()
print("B. Independent distinctions in mid-passage.")
def maxflow(nodes_cap, edges, sources, sinks):
    # unit-capacity relationships; optional capacity 1 per place (nodes_cap) by splitting each place in two
    cap = {}; adj = {}
    def add(a, b, w):
        cap[(a, b)] = cap.get((a, b), 0) + w; cap.setdefault((b, a), 0); adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    inn = (lambda p: ("i", p)) if nodes_cap else (lambda p: p); out = (lambda p: ("o", p)) if nodes_cap else (lambda p: p)
    if nodes_cap:
        for p in {x for e in edges for x in e}: add(inn(p), out(p), 1)
    for a, b in edges: add(out(a), inn(b), 1)
    for s, w in sources: add("S", inn(s) if nodes_cap else s, w)
    for k, (a, b) in enumerate(sinks): add(out(a), ("x", k), 1); add(("x", k), "T", 1)
    flow = 0
    while True:
        prev = {"S": None}; q = deque(["S"])
        while q and "T" not in prev:
            a = q.popleft()
            for b in adj.get(a, ()):
                if b not in prev and cap[(a, b)] > 0: prev[b] = a; q.append(b)
        if "T" not in prev: return flow
        b = "T"
        while prev[b] is not None: a = prev[b]; cap[(a, b)] -= 1; cap[(b, a)] += 1; b = a
        flow += 1
N, X, k = 1300, 3.0, 6
cuts = (0.2, 0.35, 0.5, 0.65, 0.8, 0.95); rows = {t: [] for t in cuts}; imbalance = []
for web in range(6):
    t = rng.uniform(0, 1, N); x = rng.uniform(0, X, N)
    Rel = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = Rel.astype(np.float32); link = Rel & ~((Rf @ Rf) > 0)
    cand = np.where((t < 0.12) & (np.abs(x - X/2) < 0.3))[0]; orig = cand[np.argsort(t[cand])][:k]
    fut = Rel[orig].any(axis=0); fut[orig] = True
    I, J = np.where(link & fut[:, None]); ways_on = {o: int(link[o].sum()) for o in orig}
    inner = fut & (np.abs(x - X/2) < 0.6) & (t > 0.2) & (t < 0.8)
    win, won = link[:, inner].sum(axis=0), link[inner].sum(axis=1); imbalance.append(np.mean(won < win))
    for tc in cuts:
        internal = [(a, b) for a, b in zip(I, J) if t[b] < tc]; crossing = [(a, b) for a, b in zip(I, J) if t[a] < tc <= t[b]]
        rows[tc].append((len(crossing),
                         maxflow(False, internal, [(o, ways_on[o]) for o in orig], crossing),
                         maxflow(False, internal, [(o, 1) for o in orig], crossing),
                         maxflow(True, internal, [(o, 1) for o in orig], crossing),
                         sum(ways_on.values())))
print(f"   {k} origins close together; six webs of {N} places. Averages.")
print("   moment    relationships in mid-passage    independent distinctions that can be carried that far, if each origin can vary")
print("             (routes available)              in as many ways as it has ways on  |  in one way  |  in one way, and a place holds one condition")
for tc in cuts:
    r = np.mean(rows[tc], axis=0); print(f"   {tc:5.2f} {r[0]:22.1f} {r[1]:36.1f} {r[2]:21.1f} {r[3]:18.1f}")
print(f"   ways on from the {k} origins together: {np.mean([r[4] for r in rows[cuts[0]]]):.1f}")
print(f"   places in the middle of the web with fewer ways on than ways in: {100*np.mean(imbalance):.0f}%")

print()
print("C. A single place, if its ways of arriving are separate alternatives (the 'where relationships meet' picture).")
print("   Origins: every place in an early band, each able to vary in as many ways as it has ways on.")
print("   For each of a sample of places: how many independent distinctions can be brought to it at once (on separate ways in),")
print("   against how many ways lead on from it.")
tot = []; glob = []
for web in range(3):
    t = rng.uniform(0, 1, N); x = rng.uniform(0, X, N)
    Rel = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = Rel.astype(np.float32); link = Rel & ~((Rf @ Rf) > 0)
    orig = np.where((t < 0.15) & (np.abs(x - X/2) < 0.9))[0]; I, J = np.where(link)
    src = [(o, int(link[o].sum())) for o in orig]
    sample = np.where((t > 0.45) & (t < 0.65) & (np.abs(x - X/2) < 0.25))[0][:25]
    for p in sample:
        internal = [(a, b) for a, b in zip(I, J) if t[b] < t[p] and b != p]
        arriving = [(a, b) for a, b in zip(I, J) if b == p]
        tot.append((len(arriving), maxflow(False, internal, src, arriving), int(link[p].sum())))
    internal = [(a, b) for a, b in zip(I, J) if t[b] < 0.8]; crossing = [(a, b) for a, b in zip(I, J) if t[a] < 0.8 <= t[b]]
    glob.append((sum(w for _, w in src), maxflow(False, internal, src, crossing)))
tot = np.array(tot)
print(f"   places sampled: {len(tot)}.  mean ways in {tot[:,0].mean():.1f};  mean independent distinctions that can be brought at once {tot[:,1].mean():.1f};  mean ways on {tot[:,2].mean():.1f}")
print(f"   places to which MORE independent distinctions can be brought than there are ways on: {100*np.mean(tot[:,1] > tot[:,2]):.0f}%")
print(f"   yet over the whole web, from those same origins: ways on from the origins {np.mean([g[0] for g in glob]):.0f}; independent distinctions that can be carried to the moment 0.8: {np.mean([g[1] for g in glob]):.0f}")

print()
print("D. Many origins over a wide band: does a shortage develop as time goes on?")
print("   (i) every place in the early band an origin;  (ii) only those early places none of which can reach another.")
res = {}
for web in range(3):
    t = rng.uniform(0, 1, N); x = rng.uniform(0, X, N)
    Rel = (t[None, :] - t[:, None]) > np.abs(x[None, :] - x[:, None]); Rf = Rel.astype(np.float32); link = Rel & ~((Rf @ Rf) > 0)
    band = np.where((t < 0.15) & (np.abs(x - X/2) < 0.9))[0]; I, J = np.where(link)
    apart = [o for o in band if not Rel[band, o].any()]
    for name, orig in (("i", band), ("ii", apart)):
        src = [(o, int(link[o].sum())) for o in orig]
        for tc in (0.2, 0.4, 0.6, 0.8):
            internal = [(a, b) for a, b in zip(I, J) if t[b] < tc]; crossing = [(a, b) for a, b in zip(I, J) if t[a] < tc <= t[b]]
            res.setdefault((name, tc), []).append((sum(w for _, w in src), maxflow(False, internal, src, crossing), len(orig)))
for name in ("i", "ii"):
    print(f"   ({name}) origins {np.mean([r[2] for r in res[(name, 0.2)]]):.0f}, ways on from them {np.mean([r[0] for r in res[(name, 0.2)]]):.0f};  independent distinctions that can be carried to the moments 0.2, 0.4, 0.6, 0.8: "
          + ", ".join(f"{np.mean([r[1] for r in res[(name, tc)]]):.0f}" for tc in (0.2, 0.4, 0.6, 0.8)))
