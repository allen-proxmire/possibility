"""Exchange 88. Does opposition follow from spreading, kept distinctions and
reversible recombination?  Small checks of the rivals.  Nothing here uses
observed interference.  Run: python3 -I opposition_from_reversal.py"""
import itertools, numpy as np
np.set_printoptions(precision=3, suppress=True)

print("A. Ordinary positive contributions, two alternatives each side.")
print("   Forward rule F[exit, entrance] with non-negative shares, columns total 1.")
print("   Search for a reverse rule with non-negative shares that undoes it.")
found = []
g = np.linspace(0, 1, 21)
for p, q in itertools.product(g, g):
    F = np.array([[p, q], [1 - p, 1 - q]])
    if abs(np.linalg.det(F)) < 1e-12: continue
    R = np.linalg.inv(F)
    if (R > -1e-12).all(): found.append((round(p, 2), round(q, 2)))
print("   forward rules on a grid of 441 with a non-negative reverse:", found)
print("   (1,0) and (0,1) are the two rules that spread nothing.")
F = np.array([[.5, .5], [.5, .5]])
print("   the equal-odds device itself: determinant", np.linalg.det(F), "-> no reverse at all;")
print("   both entrances give the same exit weights", F[:, 0], F[:, 1])

print("\nB. A hidden internal alternative (coin i, open half and half).")
print("   Device: exit = entrance XOR i, coin kept.  A re-labelling of four conditions.")
for e in (0, 1):
    w = {}
    for i in (0, 1):
        w[(e ^ i, i)] = 0.5
    exit_odds = [sum(v for (x, i), v in w.items() if x == k) for k in (0, 1)]
    back = {}
    for (x, i), v in w.items():
        back[(x ^ i, i)] = back.get((x ^ i, i), 0) + v
    ent = [sum(v for (x, i), v in back.items() if x == k) for k in (0, 1)]
    print(f"   entrance {e+1}: exit odds {exit_odds}; after reversal, entrance odds {ent}")
print("   Each exit alone, with the coin as it then is, returns to ONE entrance:")
for x, i in itertools.product((0, 1), (0, 1)):
    print(f"     exit {'ab'[x]}, coin {i} -> entrance {(x ^ i)+1}")
print("   So in each single case nothing spread.  No cancellation, and no spreading")
print("   from a pattern with nothing open: the coin was open beforehand.")

print("\nC. A retained label of the entrance.")
print("   Entrance 1 -> (a,label1),(b,label1) half each.  Reverse sends both to entrance 1.")
print("   Conditions at the exits: 4.  At the entrances: 2.")
print("   Reverse applied to (a,label1) alone -> entrance 1.  Forward again -> a or b.")
print("   Started certain of a; ended 0.5/0.5.  The reverse device is not itself reversed")
print("   by the forward device.")

print("\nD. Four conditions re-labelled (the spread patterns as extra alternatives).")
print("   1->R1, 2->R2, 3->a, 4->b.  Reversible; a alone returns to 3, never to 1 or 2.")
print("   Perfectly distinguishable patterns at the exits: R1, R2, a, b = 4,")
print("   though the exit question only ever answers a or b.")

print("\nE. Contributions that can oppose (the smallest case; real numbers, two signs).")
s = 1 / np.sqrt(2)
D = np.array([[s, s], [s, -s]])           # columns: entrance 1, entrance 2 ; rows: exits a, b
for e in (0, 1):
    v = np.zeros(2); v[e] = 1
    out = D @ v
    print(f"   entrance {e+1}: contributions at exits {out}, odds {out**2}")
Rv = D.T
print("   reverse device undoes it:", np.allclose(Rv @ D, np.eye(2)), "; and is undone by it:", np.allclose(D @ Rv, np.eye(2)))
for name, v in (("a alone", np.array([1., 0])), ("b alone", np.array([0., 1]))):
    r = Rv @ v
    print(f"   {name}: after the reverse device, contributions {r}, odds at entrances {r**2}")
out = D @ np.array([1., 0])
parts = [Rv @ np.array([out[0], 0]), Rv @ np.array([0, out[1]])]
print("   pattern from entrance 1, taken apart: via a ->", parts[0], " via b ->", parts[1])
print("   at entrance 2 the two parts are", parts[0][1], "and", parts[1][1], ": total", parts[0][1] + parts[1][1])
print("   odds at entrance 2 if the pattern were 'a or b, unknown which':",
      0.5 * (Rv @ np.array([1., 0]))[1]**2 + 0.5 * (Rv @ np.array([0, 1.]))[1]**2)

print("\n\n==== Exchange 89 additions ====")
print("\nF. Under the ignorance reading, how much must the wrong entrance receive?")
print("   Isolated a returns to entrance 2 with odds q, isolated b with odds r (the same")
print("   whichever entrance was used: the weaker condition).  Exit odds p, 1-p.")
print("   Ignorance reading: wrong-entrance odds from entrance 1 = p*q+(1-p)*r ;")
print("                      right-entrance odds from entrance 2 = the same number.")
print("   Required: 0 for the first and 1 for the second.")
for p, q, r in ((.5, .5, .5), (.5, .2, .9), (.5, 0, 0), (.5, 1, 1), (.3, .7, .1)):
    m = p * q + (1 - p) * r
    print(f"   p={p} q={q} r={r}: mixture gives {m:.2f} at entrance 2 for BOTH entrances"
          f"  -> fails for entrance {'1' if m > 0 else ''}{' and ' if 0 < m < 1 else ''}{'2' if m < 1 else ''}")
print("   So the reading fails for at least one entrance whatever q and r are.")
print("   The value 0.5 needs more: in the signed form with equal exit odds,")
for th in (0.0, 0.7, 2.1):
    D2 = s * np.array([[1, np.exp(1j * th)], [1, -np.exp(1j * th)]])
    R2 = D2.conj().T
    print(f"     device with a turn of {th}: q = {abs((R2 @ np.array([1, 0]))[1])**2:.3f}, r = {abs((R2 @ np.array([0, 1]))[1])**2:.3f}")

print("\nG. Which rivals meet the weaker condition (an isolated route does not tell the entrance)?")
print("   hidden coin: exit a from entrance 1 has coin 0; from entrance 2 has coin 1 -> tells. Fails it.")
print("   retained label: tells. Fails it.")
print("   signed form: isolated a is the same pattern from either entrance -> meets it.")

print("\nH. Keeping every distinction without a reverse: the shift n -> n+1 on 0,1,2,...")
img = [n + 1 for n in range(8)]
print("   images of 0..7:", img, "; all different:", len(set(img)) == 8, "; 0 is the image of nothing.")
print("   On a finite set every rule that keeps all distinctions is a re-arrangement with a reverse:")
cnt = sum(1 for f in itertools.product(range(4), repeat=4) if len(set(f)) == 4)
print("   rules on 4 conditions keeping all distinct:", cnt, "= 4! =", 24, "; each has a reverse and returns after at most 4 steps.")
