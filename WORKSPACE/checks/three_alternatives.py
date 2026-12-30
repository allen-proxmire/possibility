"""Results 33-35: the count rule with three or more alternatives, tested without a threshold value.

Run from anywhere:  python3 -I WORKSPACE/checks/three_alternatives.py
Needs numpy. Output of the last run is in three_alternatives_output.txt.
"""
import itertools, math, random
import numpy as np
random.seed(2); np.random.seed(2)
def counts(cond):
    """cond[alt] = tuple of carrier conditions (labels). count = carriers that alone tell the pair apart."""
    alts=list(cond); n=len(alts)
    M=np.zeros((n,n),dtype=int)
    for i,a in enumerate(alts):
        for j,b in enumerate(alts):
            M[i,j]=sum(1 for x,y in zip(cond[a],cond[b]) if x!=y)
    return alts,M
def sharp(M,thr): return (M<thr).astype(float)             # 1 = relationship kept, 0 = cut
def mineig(S): return float(np.linalg.eigvalsh(S).min())
def transitive(S):
    n=len(S)
    return all(not(S[i,j] and S[j,k]) or S[i,k] for i in range(n) for j in range(n) for k in range(n))
def treelike(M):
    n=len(M)
    for i,j,k in itertools.combinations(range(n),3):
        t=sorted([M[i,j],M[j,k],M[i,k]])
        if t[1]!=t[2]: return False
    return True
print("== Two weak detectors, n carriers each. A: left fired. B: right fired. C: neither. ==")
for n in (1,3,5,50):
    cond={"A":("on",)*n+("off",)*n,"B":("off",)*n+("on",)*n,"C":("off",)*(2*n)}
    alts,M=counts(cond)
    print(" n=%d counts: A-B %d, A-C %d, B-C %d ; tree-like: %s"%(n,M[0,1],M[0,2],M[1,2],treelike(M)))
    for thr in sorted({1,n,n+1,2*n,2*n+1}):
        S=sharp(M,thr)
        # equal weights, every relationship intact before the rule acts
        rho=np.ones((3,3))/3*S
        w,v=np.linalg.eigh(rho)
        print("   threshold %3d: kept pairs %s  transitive %-5s  lowest odds of any reading %+.3f"%(
            thr,[alts[i]+alts[j] for i,j in ((0,1),(0,2),(1,2)) if S[i,j]],transitive(S),w.min()))
S=np.array([[1,0,1],[0,1,1],[1,1,1.]]); w,v=np.linalg.eigh(S/3)
print(" the reading with negative odds combines A,B,C with weights",np.round(v[:,0]/abs(v[:,0]).max(),3)," odds %.3f"%w[0])
print("\n== For every threshold from 2 up, is there such an arrangement? ==")
bad=[thr for thr in range(2,200) if not (lambda n: (n<thr<=2*n))(math.ceil(thr/2))]
print(" thresholds 2..199 with no counterexample of this kind:",bad)
print("\n== General check: sharp rule consistent  <=>  'kept' is transitive  (random arrangements) ==")
agree=0; tot=0; tl_ok=0; tl=0
for _ in range(4000):
    na=random.randint(3,6); nc=random.randint(1,8)
    cond={a:tuple(random.randint(0,2) for _ in range(nc)) for a in range(na)}
    alts,M=counts(cond)
    for thr in range(1,nc+2):
        S=sharp(M,thr); tot+=1
        agree+= (mineig(S)>-1e-9)==transitive(S)
    if treelike(M):
        tl+=1; tl_ok+= all(mineig(sharp(M,t))>-1e-9 for t in range(1,nc+2))
print(" agreement in %d/%d cases; tree-like arrangements consistent at every threshold: %d/%d"%(agree,tot,tl_ok,tl))
print("\n== Gradual version: each telling carrier multiplies the pair's relationship by f ==")
worst=0
for _ in range(4000):
    na=random.randint(3,7); nc=random.randint(1,10); f=random.random()
    cond={a:tuple(random.randint(0,2) for _ in range(nc)) for a in range(na)}
    alts,M=counts(cond)
    worst=min(worst,mineig(f**M.astype(float)))
print(" lowest eigenvalue over 4000 random arrangements: %.2e (never negative => always consistent)"%worst)
print("\n== Repair tried: when a pair passes, eliminate one of the two and leave the rest ==")
print(" equal odds 1/3 each; A-B passes; after eliminating A or B, C's odds become 1/2, not 1/3 -> breaks conserved odds")
print("\n== Block rule: commit only between groups with no bridging alternative ==")
n=5; cond={"A":("on",)*n+("off",)*n,"B":("off",)*n+("on",)*n,"C":("off",)*(2*n)}
alts,M=counts(cond)
for thr in (4,7,11):
    S=sharp(M,thr); n3=len(S)
    # connected components of 'kept'
    comp=list(range(n3))
    for i in range(n3):
        for j in range(n3):
            if S[i,j]:
                a,b=comp[i],comp[j]
                comp=[a if c==b else c for c in comp]
    blocks={}
    for i,c in enumerate(comp): blocks.setdefault(c,[]).append(alts[i])
    Sb=np.array([[1. if comp[i]==comp[j] else 0. for j in range(n3)] for i in range(n3)])
    print(" threshold %2d: blocks %s  consistent %s"%(thr,list(blocks.values()),mineig(Sb)>-1e-9))
