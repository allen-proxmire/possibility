"""Exchange 67. Audit of the record-dependent signalling result (results 190-192, X16).
Question: does it exclude EVERY mechanism whose chance of commitment depends on the record held,
or only those with the unsuccessful branch that was tested (pattern left as it was)?
Arrangement of result 190: object on two routes, a marker that a distant partner can leave so that the
interaction makes a record of degree g = 1, 0.707 or 0. Routes recombined afterwards; with no
commitment the object leaves by exit 1 with certainty. Needs numpy."""
import numpy as np
p = 0.3
intact = np.array([[1, 0], [0, 0]], dtype=float)          # object's pattern at the exits, relationship between routes kept
dephased = np.array([[0.5, 0], [0, 0.5]])                 # relationship between routes gone
print("Chance that the route becomes a FACT: p x g, with p = 0.3 and g the degree of record the partner arranged.")
print()
print("Mechanism T (the one tested in result 191): if no fact occurs, the pattern is left as it was.")
print("Mechanism H: the interaction first leaves, with chance p, a complete record of the route in some further carrier")
print("             that is never recombined. A fact occurs only on top of such a record, with chance g.")
print()
print("   g      T: exit odds       H: exit odds       H: chance of a fact    H: unsuccessful branch = mix of (kept, gone) with weights")
for g in (1.0, 0.707, 0.0):
    T = p*g*dephased + (1 - p*g)*intact
    w_keep, w_gone = (1 - p)/(1 - p*g), p*(1 - g)/(1 - p*g)
    Hs = p*g*dephased + (1 - p*g)*(w_keep*intact + w_gone*dephased)
    print(f"   {g:5.3f}  {T[0,0]:.3f}, {T[1,1]:.3f}       {Hs[0,0]:.3f}, {Hs[1,1]:.3f}       {p*g:10.3f}             {w_keep:.3f}, {w_gone:.3f}   (both between 0 and 1: {0 <= w_keep <= 1 and 0 <= w_gone <= 1})")
print()
print("T: the partner's choice of g changes the object's exit odds -> signalling. H: it does not.")
print("In H the chance of a fact depends on the record exactly as in T. What differs is only what happens when no fact occurs.")
print()
print("The price of H. Suppose the further carrier's record can after all be undone (by a change run backward) before the routes recombine.")
print("A fact, once it has occurred, cannot be undone that way (R18, result 375). Then the exit odds after the undoing are:")
for g in (1.0, 0.707, 0.0):
    after = p*g*dephased + (1 - p*g)*intact               # only the runs with a fact stay dephased
    print(f"   g = {g:5.3f}:  {after[0,0]:.3f}, {after[1,1]:.3f}")
print("-> signalling again. So H escapes only while the further record is one that can never be undone.")
