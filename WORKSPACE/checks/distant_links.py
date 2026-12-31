"""Exchange 51. Distant direct links and a fact depending on its own future.
Then: neighbours in a web with no preferred state of rest.
Units: limit speed c = 1. Needs numpy."""
import numpy as np

print("1. Two links, each acting 'at once' for its own pair. Pair 1 (A, B) at rest, a distance L apart.")
print("   Pair 2 (C, D) moves at speed v along the line from A to B. C meets B as B receives; D is where A is when D receives.")
print("   A sends at time 0. Reckoned by A and B's clocks:")
print("      L        v      B receives   C hands on   D receives (at A's place)   A gets its own message back")
for L, v in [(1.0, 0.1), (1.0, 0.5), (1.0, 0.9), (10.0, 0.5), (1e6, 1e-3)]:
    tB = 0.0                                        # link 1: at once for A and B
    tD = tB + v*(0 - L)                             # link 2: at once for C and D means t - v x constant
    print(f"   {L:8.1f} {v:8.3f} {tB:10.3f} {tB:12.3f} {tD:20.4f} {'before sending, by ' + format(-tD, '.4g') if tD < 0 else 'after'}")
print("   With one link only, or with both pairs at rest together (v = 0): D receives at time 0. Nothing precedes its cause.")

print()
print("2. A link that is fast but not at once (speed w, the same for each pair in its own terms). Loop possible when v > 2w/(1 + w^2):")
for w in [2.0, 10.0, 1e3]:
    L = 1.0
    for v in [0.05, 0.2, 0.6]:
        t1 = L/w                                    # A -> B in pair 1's terms
        # pair 2: signal travels at speed w backwards in its own frame; transform to pair 1's terms
        u = (-w + v)/(1 - w*v)                      # velocity of link-2 signal as pair 1 reckons it
        t2 = t1 + (0 - L)/u if u != 0 else np.inf
        print(f"      w = {w:7.1f}  v = {v:4.2f}   needs v > {2*w/(1 + w*w):.4f}:  A hears back at {t2:+.4f}  {'(before sending)' if t2 < 0 else ''}")

print()
print("3. Neighbours in a web with no preferred rest: places scattered at random, one per unit of space-time on average (1 space dimension).")
print("   'Near' cannot mean near in some chosen frame. Take it as: later, and separated by less than a small interval (time^2 - distance^2 < 0.25).")
rng = np.random.default_rng(21)
print("   region examined out to distance X     number of such near places found     expected (area of the strip)")
for Xmax in [10, 100, 1000, 10000]:
    counts = []
    for _ in range(40):                              # scatter only in the band just above the light lines, which contains the strip
        npts = rng.poisson(2*Xmax*1.0)
        x = rng.uniform(-Xmax, Xmax, npts); t = np.abs(x) + rng.uniform(0, 1.0, npts)
        s2 = t*t - x*x; counts.append(np.sum((s2 > 0) & (s2 < 0.25)))
    eps = 0.25
    xs = np.linspace(-Xmax, Xmax, 400001); area = float(np.sum(np.sqrt(xs*xs + eps) - np.abs(xs))*(xs[1] - xs[0]))
    c = np.mean(counts)
    print(f"   {Xmax:10d} {c:30.2f} {area:30.2f}")
