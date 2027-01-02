# When Inertia Requires Opposites

*Sharp spectral pairing and relative clock rates for Hermitian pencils*

**Allen Proxmire** · Independent researcher

Mathematical physics · Draft for review · 2 January 2027

## Abstract

We give two local criteria for a finite Hermitian pencil $H(k)=M+kA$ to split into paired two-dimensional blocks. All branches have zero slope at rest. The first criterion assumes invertible $M$, a bound on $\lVert A\rVert$ and a one-sided condition on the mean curvature at each rest level. If the total normalized shortfall is $g\le 1/256$, the ordered positive energies $p_j$ and negative magnitudes $q_j$ have equal counts and satisfy

$$
\frac{|p_j-q_j|}{p_j+q_j}\le g .
$$

The coefficient one is sharp. The estimate permits arbitrary multiplicities, level spacings and mass ratios. For branches of nonzero curvature the second criterion uses differences of the phase rates $E-kE'$ at a common group velocity. A single unknown scaling factor through fourth order in velocity forces exact pairing about $\operatorname{tr} M/N$ and fixes the square-root dispersion, without a prescribed speed bound. We also quantify the effect of a quadratic remainder over a finite momentum interval.

## 1. The question at rest

For the two-component Hamiltonian

$$
H(k)=\begin{pmatrix}m&k\\ k&-m\end{pmatrix},\qquad m>0,
$$

the energies are $\pm\sqrt{m^2+k^2}$. An observer near rest could infer the response $E(0)E''(0)=1$ from a short segment of either curve. How much of the full Hamiltonian could that observer reconstruct if the number of components and the list of rest energies were both left open?

The physical motivation is a pattern whose phase advances along its path. Its rest rate sets one scale, and its response to momentum sets another. The first criterion asks what follows if the two scales agree in units fixed by a limiting speed. The second asks what remains accessible if only differences of phase rates can be read.

Throughout, *opposites* refers to eigenvalues reflected about a specified or inferred centre. We do not assign a particle interpretation to the two signs. The distinction between the two criteria matters physically. The first uses an energy zero. The second is invariant under adding a scalar to $M$.

**Organization.** Section 3 gives two proofs of exact pairing. Section 4 establishes the sharp relative estimate. The independent argument in Section 5 starts from rates along moving paths. Section 7 treats perturbations of the affine law, and Section 8 separates the physical assumptions from the matrix arguments.

## 2. Setting and related work

Use $\hbar=1$ and signed momentum $k$ in a fixed direction. The matrices $M,A$ are Hermitian on $\mathbb C^N$. We write $\|\cdot\|$ for operator norm, $\|\cdot\|_F$ for Frobenius norm and $[k^j]$ for a Taylor coefficient. A branch means an eigenvalue counted with multiplicity, locally labelled analytically for a Hermitian pencil [5]. The ordered lists used for matching refer to the spectrum at $k=0$.

**Earlier approaches.** Dirac's factorization [3] starts with relativistic dispersion. Sartor [7] imposes a specified positive-energy law at all momenta on two independent plane waves. Our curvature criterion imposes data near rest on both signs and a global matrix bound. Müller [6] takes the time dilation of a clock as input for matter waves. In Section 5 the common function for beat frequencies is unknown, and only its expansion through order four enters.

Stessin and Tchernev [8] and Čučković, Stessin and Tchernev [2] obtain paired invariant blocks from geometric conditions on joint spectra. In particular, [2, Theorem 5.1] uses a circle component for two operator pairs involving $M$ and $M^{-1}$, with isolation conditions at axis points. Those conditions can fail for several masses. For $M=\operatorname{diag}(1,-1,2,-2)$ and $A$ exchanging each consecutive pair, the zero set of $\det(I-xM-yA)$ comprises $x^2+y^2=1$ and $4x^2+y^2=1$. Both pass through $(0,\pm1)$. Our estimates allow this intersection.

Castrigiano and Leiseifer [1] derive the affine form and a coefficient bound in a causal localization setting. Their remark following Corollary 1 addresses the case without rotational invariance. We take the pencil as our mathematical starting point and return to that physical motivation in Section 8.

### 2.1 Curvatures at repeated levels

Let $m_i$ be the distinct signed eigenvalues of $M$, with projections $P_i$ of rank $d_i$. Vanishing slopes at rest are equivalent to $P_iAP_i=0$, by first-order perturbation theory. In that case put

$$
T_{ij}=\|P_iAP_j\|_F^2,\qquad
D_i(A)=2m_i\sum_{j\ne i}\frac{T_{ij}}{m_i-m_j}.\tag{1}
$$

Then $D_i$ is the sum of $m_i E''(0)$ over the group. Indeed, writing an eigenvector as $v+w$ inside and outside $P_i$, the outside equation gives $w=k\sum_{j\ne i} P_jAv/(m_i-m_j)+O(k^2)$. Substitution into the inside equation gives the second-order operator

$$
K_i=\sum_{j\ne i}\frac{P_i A P_j A P_i}{m_i-m_j}.
$$

The projected eigenvectors tend along a subsequence to an orthonormal basis of the group. Thus its quadratic coefficients are the eigenvalues of $K_i$, and $2m_i\operatorname{tr} K_i=D_i$.

## 3. Exact pairing from inertia

Normalize the speed bound to one. For an affine pencil on the whole line, $\|A\|\le1$ is equivalent to all ordered energies being 1-Lipschitz. One direction follows from the min--max principle, the other by dividing by $k$ and taking $k\to+\infty$.

**Theorem 1 (Curvature criterion).**

Let $M$ be invertible, $\|A\|\le1$ and $P_iAP_i=0$ for every $i$. If $D_i(A)\ge d_i$ for every group, then

$$
A^2=I,\qquad MA+AM=0 .
$$

Conversely these identities imply the hypotheses on $A$ and $D_i(A)=d_i$.

**Proof by the smallest magnitude.** Choose $i$ minimizing $|m_i|$. For each $j\ne i$, $2m_i/(m_i-m_j)\le1$, with equality only for $m_j=-m_i$. Therefore

$$
d_i\le D_i(A)\le\sum_j T_{ij}=\operatorname{tr}(P_i A^2)\le d_i .
$$

Equality implies $(I-A^2)P_i=0$ by positivity and forces the entire image of $P_i$ under $A$ into the opposite eigenspace. The latter is also of least magnitude. Applying the same argument there gives inverse isometries. Remove this reducing pair and repeat. Conversely the identities give $H(k)^2=M^2+k^2I$ and $A$ exchanges opposite levels, which verifies the claims directly. □

### 3.1 A second proof and a spectral deficit

For $L>\|M\|^2$ write $W=LI-M^2$ and $F(k)=\operatorname{tr}(LH(k)^2-H(k)^4/2)$. Expansion under the trace gives

$$
\operatorname{tr} W-[k^2]F=\operatorname{tr}\big(W(I-A^2)\big)+\tfrac12\|MA+AM\|_F^2 .\tag{2}
$$

Indeed, $H^2=M^2+k(MA+AM)+k^2A^2$ and cyclicity combines the two mixed terms. Both terms on the right are nonnegative. The first is at least $(L-\|M\|^2)\operatorname{tr}(I-A^2)$. With zero slopes, $[k^2]F=\sum_i(L-m_i^2)D_i(A)$. The hypotheses force equality, proving the theorem again. Identity (2) itself holds with zero levels, and also with a remainder $o(k^2)$ in $H$.

### 3.2 The two halves

On a pair at $\pm m$, $m>0$, choose bases related by $A$. The block is a direct sum of copies of the opening example. An eigenvector at energy $E$ has probabilities

$$
w_\pm=\tfrac12(1\pm m/E)
$$

in the two rest subspaces, by taking the expectation of $\{M/m,H\}=2mI$. These approach equal weights as $|k|$ increases. This statement concerns one energy eigenstate.

## 4. Sharp stability of the ordered pairs

**Theorem 2 (Relative matching).**

Let $M$ be invertible, $a$ a Hermitian contraction, and $P_i aP_i=0$ for all $i$. Compute $D_i$ by (1) with $a$ in place of $A$. Suppose

$$
\sum_i (d_i-D_i(a))_+\le g\le 1/256,\qquad x_+=\max(x,0).
$$

Then the positive and negative eigenvalues of $M$ have equal counts. Sort the positive energies $p_j$ and absolute negative energies $q_j$ separately in increasing order with multiplicities. For every $j$,

$$
\boxed{\quad \frac{|p_j-q_j|}{p_j+q_j}\le g.\quad}
$$

**Normalization and sharpness.** If $\|A\|^2\le1+\eta$ and $D_i(A)\ge(1-\delta)d_i$ with $\eta,\delta\ge0$, take $a=A/\sqrt{1+\eta}$ and $g=N(\delta+\eta)/(1+\eta)$, or use the actual shortfall. For $M=\operatorname{diag}(p,-q)$ with positive $p,q$ and $a$ exchanging the two coordinates, $D_1=2p/(p+q)$ and $D_2=2q/(p+q)$. The shortfall is exactly $|p-q|/(p+q)$. The coefficient one cannot decrease. We make no optimality claim for the threshold $1/256$.

**Proof strategy.** A mismatch splits two ordered lists at a cutoff. The excess states on one side must couple across the cutoff or remain inside. We charge the outward coupling against the shortfall. A second weighting of the same identity controls what can remain inside with the unused portion. This step avoids a loss depending on the number or spacing of the levels.

### 4.1 Weighted sums and the count of signs

Take $g>0$ and compute $T_{ij}$ and $D_i$ for $a$. The case of zero deficit follows by letting the positive upper bound decrease to zero. Write $n_\pm$ for the counts of strictly positive and negative eigenvalues. Put $\delta_i=\operatorname{tr}P_i(I-a^2)P_i\ge0$. For any weights $f_i=f(|m_i|)$ nonincreasing in $|m_i|$ with $0\le f_i\le1$, pairing the terms for $i,j$ gives

$$
\sum_i f_i\delta_i+
\sum_{|m_i|<|m_j|}(f_i-f_j)\frac{m_j+m_i}{m_j-m_i}T_{ij}
=\sum_i f_i(d_i-D_i)\le g. \tag{S1}
$$

All terms on the left are nonnegative. Equal opposite magnitudes contribute zero. In particular $f=1$ gives $a^2\ge(1-g)I$. Taking $f_i=u^2/(m_i^2+u^2)$ for $u>0$, and $Q_u=M^2+u^2 I$, gives

$$
\|uQ_u^{-1/2}(Ma+aM)Q_u^{-1/2}\|_F^2\le2g.
$$

Indeed each unordered pair occurs twice in the squared norm. Hence for every real $t$,

$$
(M+ta)^2\ge (1-\sqrt{2g}-g)(M^2+t^2 I).
$$

The counts of positive and negative eigenvalues stay fixed. At large positive and negative $t$ these counts equal those of $a$ and $-a$ respectively, proving equality of the two counts for $M$.
We will also use $f_i=1-m_i^2/\|M\|^2$ in (S1), which yields

$$
\|Ma+aM\|_F\le \|M\|\sqrt{2g}.
\tag{S2}
$$

This last estimate holds for arbitrary $g$ and cannot by itself resolve the smallest levels.

### 4.2 A cutoff between mismatched partners

Suppose some mismatch exceeds $g$. Change $M$ to $-M$ if necessary so that $p=p_j<q_j=q$ and $\rho=(q-p)/(q+p)>g$.

Let $P$ project onto $|M|\le p$, and work on its range. Use the notation

$$
D=PMP/p,\ B=PaP,\ J=(I-P)aP,\ H=P(I-a^2)P,\ \Delta=\operatorname{tr} H,\ R=I-B^2=J^*J+H.
$$

Then $0\le R\le I$. Set $S=\operatorname{sign}(D)$ and $S_o=\operatorname{sign}(M)$ on the exterior. Use $r_i=|m_i|/p$ for levels inside, and $z_j=|m_j|/p$ outside.

Set $X_\pm=D\pm B$ and $C=DB+BD$. We need

$$
\|C\|_F^2\le2g,\qquad X_\pm^2\ge I/2,\qquad
n_+(X_\pm)=n_+(D). \tag{S3}
$$

The Frobenius norm bound follows from (S1) with $f_i=(1-m_i^2/p^2)_+$. For the other two, split the inside into $P_0$ with $|m_i|\le7p/8$ and its complement $P_1$ in $P$. Using $f_i=\mathbf 1_{|m_i|\le p}$ in (S1), crossings from $P_0$ cost at least $1/15$ per squared entry, so $\|JP_0\|^2\le15g$. For $0<|t|\le1$ and $Q=D^2+t^2 I$,

$$
\|tJQ^{-1/2}\|^2\le15g+\frac{t^2}{t^2+49/64}\le15g+64/113.
$$

This uses the sum of the squared block norms for a block row. Compress the full square at parameter $pt$ and divide by $p^2$. The lost term is exactly $t^2J^*J$, giving $(D+tB)^2\ge(1-\sqrt{2g}-16g-64/113)Q>0$. Thus the positive counts are preserved on the segment.

For a unit vector with norms $u,w$ in $P_0,P_1$, respectively, the expectation of $D^2+B^2$ is at least

$$
(49/64)w^2+1-g-(\sqrt{15g}\,u+w)^2.
$$

Before subtracting $g$, the matrix of this form has diagonal $1-15g,49/64$ and off-diagonal $-\sqrt{15g}$. Its minimum on nonnegative $u,w$ decreases with $g$ and is greater than $0.5959$ at $1/256$ by the quadratic formula. Subtract $g+\sqrt{2g}$ to get more than $1/2$ for $X_\pm^2$. This proves (S3).

The two positive subspaces intersect in dimension at least $b=n_+(D)-n_-(D)$. Inside $P$ there are at least $j$ positive states, while fewer than $j$ negative states have magnitude below $q$. Hence $b>0$ and the number of intervening exterior negative states with $p<|m|<q$ is strictly less than $b$.

### 4.3 The residual shortfall

Let $J_{-+}$ be the submatrix of $J$ with positive columns and exterior negative rows with magnitude at least $q$. Define $\alpha=\|J_{-+}\|_F$ and $s=g(1-\alpha^2)$. Write $\beta,\gamma$ for the Frobenius norms of the positive-to-positive and negative-to-negative crossing blocks, including all exterior rows of the appropriate sign. The crossing factor is $h_{ij}=(m_j+m_i)/(m_j-m_i)$, where $i$ is inside. The exact cut identity gives

$$
\Delta+\sum_{i\ \mathrm{inside},\ j\ \mathrm{outside}} h_{ij}T_{ij}
=\sum_{i\ \mathrm{inside}} (d_i-D_i)\le g .
$$

On $J_{-+}$ each factor is at least $\rho>g$. Subtract $g$ on this block alone. The modified factors $h'_{ij}$ remain nonnegative, and same-sign crossings cost at least one. Thus

$$
0<s\le g,\qquad \Delta+\beta^2+\gamma^2\le s,\qquad \alpha^2\le g/\rho<1 .
$$

### 4.4 Control of the internal coupling

Each $h'_{ij}\ge(1-g^2)(1-r_i)/2$. For opposite signs on the selected block, use $z\ge q/p>(1+g)/(1-g)=z_0$. At $z_0$ subtracting $g$ gives $(1-g^2)(1-r)/(1+g+(1-g)r)$. For other opposite signs set $z=1$ for a lower bound. Same signs have factor at least one. Thus

$$
\|R\sqrt{I-|D|}\|_F^2
\le\operatorname{tr}\big(R(I-|D|)\big)
\le 2.01s,
$$

using $R^2\le R$, the identity for $R$, and $2/(1-g^2)<2.01$. The contribution of $H$ costs at most $\Delta$. In particular $\|(S-D)R\|_F\le\sqrt{2.01s}$.

Let $F=JD+S_oJ$. Each squared entry multiplier is $(1-r)^2$ for opposite signs, $(1+r)^2$ for equal signs. Both are at most $4h'_{ij}$. Hence $\|F\|_F\le2\sqrt s$. Since $[D,J^*J]=F^*J-J^*F$, $\|J\|\le 1$ and $\|H\|_F\le\Delta$,

$$
\|[D,R]\|_F\le4\sqrt s+2\Delta\le4.125\sqrt s. \tag{SA}
$$

### 4.5 A second weighted cut

Set $T=I-D^2$ inside $P$ and $L=T+sI$. This matrix $T$ is distinct from the scalar block weights $T_{ij}$. Hence

$$
\|R L^{1/2}\|^2=\|RLR\|\le s+2\|R\sqrt{I-|D|}\|_F^2\le5.02s.
$$

Apply (S1) with $t_i=(1-m_i^2/p^2)_+$ and $f_i=t_i/(s+t_i)$. For two inside levels in increasing order of magnitude,

$$
(f_i-f_j)\frac{m_j+m_i}{m_j-m_i}
=\frac{s(m_i+m_j)^2}{p^2(s+t_i)(s+t_j)}.
$$

Discard the nonnegative exterior and deficit terms. The within-level blocks of $C$ vanish and so do those at equal opposite magnitudes. Consequently

$$
s\|L^{-1/2} C L^{-1/2}\|_F^2\le2g,\qquad
\|RCR\|_F\le 5.02\sqrt{2g}\sqrt s\le0.45\sqrt s. \tag{SB}
$$

One weight controls all levels simultaneously.

### 4.6 A Sylvester equation

Set $U=|X_+|,\ V=|X_-|,\ Z=(U-V)/2,\ K=(U+V)/2$. Then $U,V,K\ge I/\sqrt2$. The identity $UZ+ZV=C$ gives $\|Z\|_F\le\|C\|_F/\sqrt2\le\sqrt g$ by using the eigenbases of $U$ on the left and $V$ on the right. In an eigenbasis of any Hermitian $X$, the inequality $||\lambda_i|-|\lambda_j||\le|\lambda_i-\lambda_j|$ gives $\|[R,|X|]\|_F\le\|[R,X]\|_F$. Because $R$ commutes with $B$, (SA) bounds each of the commutators of $R$ with $U,V,K,Z$ by $4.125\sqrt s$ in Frobenius norm.

Multiplying the Sylvester equation on both sides by $R$ gives

$$
U(RZR)+(RZR)V=RCR+[U,R]ZR+RZ[R,V].
$$

Apply the same eigenbasis estimate, then (SB), to obtain

$$
\|RZR\|_F\le
\frac{0.45+2(4.125)\sqrt g}{\sqrt2}\sqrt s .
$$

Since $R^2 Z=RZR+R[R,Z]$, this yields $\|R^2Z\|_F\le 5\sqrt s$.

### 4.7 The vector that crosses the cutoff

Choose a unit vector $v$ in the intersection of the positive subspaces of $X_+$ and $X_-$ so the intervening negative rows of $JR^2v$ vanish. These are fewer than $b$ linear conditions. On this vector $Bv=Zv$ and $Dv=Kv$. Consequently $\|Bv\|^2\le g$ and

$$
n=\|R^2v\|\ge\langle v,R^2v\rangle\ge1-2g\ge127/128 .
$$

Define $w=R^2v/n$. Then, using commutation of $R$ with $B$,

$$
\|Bw\|=\|R^2Zv\|/n\le6\sqrt s,\qquad
\|Zw\|\le (5+8.25)\sqrt s/n\le14\sqrt s .
$$

For the first bound, use $[B,R]=0$ and $Bv=Zv$. The second bound moves $Z$ past the two factors of $R$ using (SA) and the commutator bound above.

### 4.8 The negative part of the vector

From $Dv=Kv$ and the bounds on commutators with $R$,

$$
\|(D-K)w\|\le 16.5\sqrt s/n\le17\sqrt s .
$$

Also $\|(S-D)w\|\le\sqrt{2.01s}/n\le1.5\sqrt s$. The exact identity $K^2+Z^2=D^2+B^2$ does not require $U$ and $V$ to commute. Therefore

$$
\|(I-K)w\|
\le\frac{\|(I-D^2)w\|+\|B^2w\|+\|Z^2w\|}{1+1/\sqrt2}
\le\frac{3+6+14/16}{1+1/\sqrt2}\sqrt s < 6\sqrt s
$$

since $\|(I-D^2)w\|\le2\|(S-D)w\|$ and $\|Z\|\le\sqrt g\le1/16$.

Write $x,y$ for the norms of the positive and negative parts of $w$ with respect to $D$. It follows that

$$
2y=\|(I-S)w\|\le(6+17+1.5)\sqrt s,\qquad y\le13\sqrt s .
$$

### 4.9 The contradiction

The intervening negative rows of $J$ vanish on $w$. The remaining negative exterior output has norm at most $\alpha x+\gamma y$, and the positive exterior output has norm at most $\beta x+y$. Since $x^2+y^2=1$, $\alpha\le1$ and $\beta^2+\gamma^2+\Delta\le s$,

$$
\begin{aligned}
1&=\|Bw\|^2+\|Jw\|^2+\langle w,Hw\rangle\\
 &\le36s+(\alpha x+\gamma y)^2+(\beta x+y)^2+\Delta\\
 &\le36s+\alpha^2x^2+y^2+s+26\sqrt2\,s .
\end{aligned}
$$

Here the two cross terms total at most $2y(\beta+\gamma)\le26\sqrt2\,s$. Subtract $y^2$ and recall $s=g(1-\alpha^2)>0$. Thus

$$
(1-\alpha^2)x^2\le(37+26\sqrt2)s<74s,\qquad x^2<74g\le74/256 .
$$

But $y^2\le169s\le169/256$ gives $x^2\ge87/256$. This contradiction proves the bound for both orders by the sign choice above. □

## 5. Pairing from relative phase rates

A plane wave of momentum $k$ and energy $E$ has phase $kx-Et$. Along $x=vt$ the negative time derivative of this phase is $E-kv$. We compare two such rates at the same group velocity, allowing the momenta to differ. We call their signed difference a beat. In this section $i$ indexes individual branches, including repetitions.

**Theorem 3 (Common scaling of beats).**

Let $H(k)=M+kA$ be a finite Hermitian pencil of size $N$ in one direction. Use smooth local eigenvalue labels $E_i(k)$ with multiplicity, including at repeated levels. Assume the branches are analytic near zero, $E_i'(0)=0$ and $E_i''(0)\ne0$ for every $i$. Let $m_i=E_i(0)$, with at least two distinct values. There is no requirement that these values be nonzero or have both signs. The inverse $k_i(v)$ of $E_i'(k)$ exists locally.
Put $L_i(v)=E_i(k_i(v))-vk_i(v)$.
Assume for every pair, at common signed velocity $v$ near rest,

$$
L_i(v)-L_j(v)=(m_i-m_j)F(v)+o(v^4),\qquad F(0)=1,
\tag{C1}
$$

where $F$ has a fourth-order expansion. No coefficients, evenness, speed bound or absolute phase reference are given. Equivalently one may define $F$ by a single nonzero reference beat.

Then, with $\mu=\operatorname{tr}M/N$ and $\kappa=\operatorname{tr}A^2/N>0$,

$$
A^2=\kappa I,\qquad (M-\mu I)A+A(M-\mu I)=0.
\tag{C2}
$$

Every rest energy above $\mu$ has a partner equally far below $\mu$ with the same multiplicity. None equals $\mu$. For each resulting block of radius $r>0$,

$$
E_\pm(k)=\mu\pm\sqrt{r^2+\kappa k^2},\qquad
L_\pm(v)=\mu\pm r\sqrt{1-v^2/\kappa}.
$$

It suffices to impose (C1) on the edges of a connected graph of branches. Summing along a path recovers every difference. For a vanishing rest difference, the required error is still $o(v^4)$. With two distinct levels a single beat can define the function, but cannot test its universality.

### 5.1 Proof of Theorem 3

By fixing one reference branch in (C1), there is a common function $G$ such that

$$
L_i(v)=m_i F(v)+G(v)+o(v^4).
$$

The identity $L_i'(v)=-k_i(v)$ gives $L_i'(0)=0$ and $L_i''(0)=-1/E_i''(0)$. One may choose analytic $F,G$ from the reference beat and branch, using only their coefficients through degree four. Thus $G(0)=0$, $F'(0)=G'(0)=0$ and

$$
-1/E_i''(0)=m_i F''(0)+G''(0).
$$

If $F''(0)=0$, all curvatures would be equal and nonzero. But their sum vanishes because $\operatorname{tr}H$ is affine. Define, provisionally,

$$
\kappa=-1/F''(0),\qquad \mu=-G''(0)/F''(0),\qquad r_i=m_i-\mu .
$$

Then every $r_i\ne0$ and $E_i''(0)=\kappa/r_i$. Put $S_j=\sum_i r_i^{-j}$, so $S_1=0$ by the trace just used, and $S_2>0$.

Set $D=M-\mu I$ and $e_i(k)=E_i(k)-\mu$. The quadratic coefficient of $\sum_i e_i^2=\operatorname{tr}(D+kA)^2$ gives $\operatorname{tr}A^2=N\kappa$, hence $\kappa>0$.

### 5.2 Eliminating the cubic terms

Allow both a multiplicative and an additive correction at each remaining order,

$$
L_i(v)-\mu=r_i-\frac{r_i}{2\kappa}v^2
 +(c r_i+d)v^3+(b r_i+h)v^4+o(v^4).
\tag{C3}
$$

Since $k=-L_i'(v)$ and $e_i=L_i-\mu+kv$, substitution to order three gives

$$
e_i=r_i+\frac{\kappa}{2r_i}k^2+
\kappa^3\left(\frac{c}{r_i^2}+\frac{d}{r_i^3}\right)k^3+O(k^4).
$$

The coefficients of $k^3$ vanish in both $\sum_i e_i$ and $\sum_i e_i^2$. Dividing out nonzero constants gives

$$
cS_2+dS_3=0,\qquad cS_1+dS_2=0.
$$

Thus $d=0$ and then $c=0$. This step does not assume reflection symmetry.

### 5.3 Eliminating the common fourth-order term

Now $k=r_i v/\kappa-4(b r_i+h)v^3+o(v^3)$. Inverting and substituting into $e_i=L_i-\mu+kv$ gives

$$
e_i=r_i+\frac{\kappa}{2r_i}k^2+
\kappa^4\left(\frac b{r_i^3}+\frac h{r_i^4}\right)k^4+o(k^4).
\tag{C4}
$$

The key constraint is that $\operatorname{tr}(D+kA)^3$ has no quartic term. From (C4) its quartic coefficient is

$$
0=3\left(\kappa^4 b+\frac{\kappa^2}{4}\right)S_1+3\kappa^4 h S_2 .
$$

Since $S_1=0$ and $S_2>0$, this forces $h=0$. Thus the offset remaining after centring vanishes through fourth order.

### 5.4 Complete the pairing

The quartic coefficient of $\operatorname{tr}(D+kA)^2$ now gives

$$
0=(\kappa^2/4+2\kappa^4 b)S_2,
$$

so $b=-1/(8\kappa^2)$ and $e_i^2=r_i^2+\kappa k^2+o(k^4)$. The quartic coefficient of the fourth trace is therefore $\operatorname{tr} A^4=N\kappa^2$. Together with $\operatorname{tr} A^2=N\kappa$, this gives $\operatorname{tr}(A^2-\kappa I)^2=0$, hence $A^2=\kappa I$.

Set $C=DA+AD$. The quadratic coefficient of the fourth trace gives

$$
2\kappa\operatorname{tr}D^2=\operatorname{tr}C^2+2\operatorname{tr}(D^2 A^2).
$$

Consequently $C=0$ by Hermiticity. The involution $A/\sqrt\kappa$ bijects opposite eigenspaces of $D$, forcing $\operatorname{tr}D=0$. Thus the provisional $\mu$ is precisely $\operatorname{tr} M/N$. In paired bases the blocks have diagonal $\mu+r,\mu-r$ and off-diagonal $\sqrt\kappa\,k$, proving the stated dispersions. The exact affine model yields the displayed route rates by differentiation. □

**Absolute rates as a special case.** If $L_i(v)=m_i F(v)+o(v^4)$ for all branches, the common additive term vanishes through fourth order and $\mu=0$. The theorem then gives the same algebra as Theorem 1 after dividing $A$ by $\sqrt\kappa$. In contrast, (C1) alone leaves the overall energy origin free.

## 6. Limits of the clock criterion

**The centre can move.** Take $M=\operatorname{diag}(11,9,12,8)$ and let $A$ swap the first two and the last two coordinates. For radius $r=1,2$, the route rates are $10\pm r\sqrt{1-v^2}$. Every difference scales by the same factor, yet all four rest energies are positive. As a check, at $v=3/5$ the first pair has rates $10.8,9.2$. Their difference divided by the second pair's difference remains $1/2$. Their difference divided by the upper rate changes from $2/11$ to $4/27$.

Adding $10I$ to the centred Hamiltonian multiplies the evolution by the phase $e^{-10it}$. Ratios of beats cannot detect this shift. Moreover, two uncoupled pairs with energies $10\pm\sqrt{1+k^2}$ and $30\pm\sqrt{4+k^2}$ have a constant ratio of internal beats. The four rest energies $9,11,28,32$ do not pair about one centre, since $9+32\ne11+28$. Comparing two clocks is weaker than connecting all their branches.

### 6.1 Where second-order agreement fails

For a signed law with $\kappa>0$ let

$$
L_i/m_i=1-v^2/(2\kappa)+b_i v^4+o(v^4),\qquad m_i\ne0.
$$

Taking $m_i$ as the energy relative to zero, the calculation leading to (C4) gives

$$
E_i^2=m_i^2+\kappa k^2+u_i k^4/m_i^2+o(k^4),\qquad
u_i=\kappa^2/4+2\kappa^4 b_i .
$$

Comparing the second and fourth traces as above yields two exact relations,

$$
\sum_i u_i/m_i^2=0,\qquad \|A^2-\kappa I\|_F^2=2\sum_i u_i .\tag{3}
$$

Take the three-state example

$$
M=\operatorname{diag}(3,3/2,-1),\qquad
 A=\begin{pmatrix}0&0&\sqrt{2/3}\\0&0&\sqrt{5/6}\\\sqrt{2/3}&\sqrt{5/6}&0\end{pmatrix}.
$$

Expanding the roots of $E^3-7E^2/2-3Ek^2/2+7k^2/2+9/2=0$ gives

$$
\begin{array}{c|ccc}
m_i&3&3/2&-1\\\hline
[k^2]E_i&1/6&1/3&-1/2\\
{[k^4]}E_i&7/432&-14/135&7/80\\
b_i&7/16&-7/20&-7/80
\end{array}
$$

All three satisfy $m_i E_i''(0)=1$. But $\lVert A\rVert^2=3/2$, and the two beats relative to the lowest level, each divided by its rest value, have fourth-order coefficients $49/160$ and $-49/200$. This also shows why the norm bound matters in Theorem 1.

**Small differences in the quartic coefficient.** For $d=\max b_i-\min b_i$, (3) implies $\|A^2-\kappa I\|_F^2\le4N\kappa^4d$ because the weighted mean of the $b_i$ is $-1/(8\kappa^2)$. Theorem 2 applies to $A/\sqrt\kappa$ with $\delta=0$, $\eta=2\kappa\sqrt{Nd}$ if $N\eta/(1+\eta)\le1/256$. This estimate concerns the signed law with a fixed centre.

## 7. A finite momentum window

An exactly affine law may be unavailable. A remainder small in norm can have a large derivative, as $Bt^2\sin(\omega t)I$ illustrates for large $\omega$. We therefore use a bound on energy differences across an interval. Here $t$ denotes signed momentum and $B$ is a scalar.

**Theorem 4 (Finite-scale estimate).**

Let $M$ be invertible, $m_*=\|M\|$, $\varepsilon=Bm_*$ and

$$
H(t)=M+tA+R(t),\qquad \|R(t)\|\le Bt^2\quad (|t|\le 2s),\qquad s>0.
$$

Assume Hermiticity, ordered energies that are 1-Lipschitz on this interval, and quadratic expansions at rest with zero slopes. At each $m_i$ let the group mean of $m_i E''(0)$ be at least $1-\delta_0$, with $\delta_0\ge0$. Put $r=m_*/s$ and $\delta=\delta_0+2\varepsilon$. Then

$$
(\|A\|-1)_+\le U=2r\sqrt{2N\delta}+(4N+1)r^2+10Bs .\tag{4}
$$

Theorem 2 applies with $\eta=2U+U^2$ whenever $g=N(\delta+\eta)/(1+\eta)\le1/256$.

**Proof.** The ordered eigenvalues of $H(t)$ and $M+tA$ differ by at most $Bt^2$ by the min--max principle. This gives the same slopes and bounds the discrepancy of each group's mean quadratic coefficient by $B$. Thus $P_i A P_i=0$ and $D_i(A)\ge(1-\delta)d_i$.
Let $\lambda=\lVert A\rVert$. If $\lambda\le1$, use $\eta=0$. Otherwise reverse the direction if needed, take a unit eigenvector $x$ with $Ax=\lambda x$, and put $C=MA+AM$. The bound (S2) for $a=A/\lambda$, with $\eta=\lambda^2-1$, gives

$$
\frac{\lVert C\rVert}{\lambda}\le m_* \sqrt{2N(\delta+2u)},\qquad u=\lambda-1,
$$

since $1-\lambda^{-2}\le2u$. This use of (S2) does not require small $g$. For $z(t)=\lambda_{\max}(H(t))$,

$$
\begin{aligned}
 z(2s)&\ge 2s\lambda-\lVert C\rVert/(2\lambda)-4Bs^2,\\
 z(s)&\le \sqrt{s^2\lambda^2+s\lVert C\rVert+m_*^2}+Bs^2\\
     &\le s\lambda+\lVert C\rVert/(2\lambda)+m_*^2/(2s\lambda)+Bs^2 .
\end{aligned}
$$

The lower bound uses $\langle x,Mx\rangle=\langle x,Cx\rangle/(2\lambda)$ in the Rayleigh bound. The upper estimate uses the square of $M+sA$. From $z(2s)-z(s)\le s$ and $r=m_*/s$ we get

$$
u\le r\sqrt{2N(\delta+2u)}+r^2/2+5Bs .
$$

Bounding $2r\sqrt{Nu}\le u/2+2Nr^2$ yields (4). □

**Convergence rates.** For $\delta_0=0$, $B>0$ and a window extending to $2s$ with $s=m_*\varepsilon^{-1/3}$, we obtain $U=O_N(\varepsilon^{2/3})$. Thus as $\varepsilon\to0$ at fixed $N$,

$$
\|A^2-I\|=O_N(\varepsilon^{2/3}),\quad
\max_j\frac{|p_j-q_j|}{p_j+q_j}=O_N(\varepsilon^{2/3}),\quad
\frac{\|MA+AM\|_F}{m_*}=O_N(\varepsilon^{1/3}).
$$

Indeed $a=A/\sqrt{1+\eta}$ satisfies $a^2\ge(1-g)I$ and (S2). If $\|A\|\le1$ is given directly, $\eta=0$ gives the stronger orders $\varepsilon,\varepsilon,\sqrt\varepsilon$, respectively.

### 7.1 Sharpness of the finite-scale exponents

Two explicit four-state families show that the exponents in Section 7 cannot generally be improved. Work in one spatial direction. Put $0<h\ll1$, with positive magnitudes $p_i,q_i$,

$$
M=\operatorname{diag}(p_1,p_2,-q_1,-q_2),\qquad A=\begin{pmatrix}0&V\\V^T&0\end{pmatrix}.
$$

**Family A.** Let $p=q=(1,2)$ and

$$
V=\begin{pmatrix}\sqrt{1-2h^2/3}&h\\-h&\sqrt{1-4h^2/3}\end{pmatrix}.
$$

The group equations in (1) hold exactly by substitution. $\lVert A^2-I\rVert=\Theta(h^2)$ and $\lVert MA+AM\rVert_F=2h$ although both lists match exactly. The off-diagonal entries of $VV^T$ are $O(h^3)$.

**Family B.** Set $u=h^2$, $\sigma=(1,-1)$, $p_i^{-1}=1+\sigma_i u$, $q_j^{-1}=1+\sigma_j u/2$. Take

$$
w_{ij}=(1+\sigma_i u+\sigma_j u/2)/2,\qquad
 V_{ij}=S_{ij}\sqrt{(p_i+q_j)w_{ij}/2},\quad S=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

Row and column sums of $w$ are $1/p_i$ and $1/q_j$. This verifies every affine curvature, since the signed levels are simple. $V$ differs from $S/\sqrt2$ by $O(h^2)$. The ordered relative mismatch is $\Theta(h^2)$, and the mixing with either negative level stays substantial. No individual energy is exactly paired.

### 7.2 Enforcing the speed limit without changing curvature

For both families $\lambda=\lVert A\rVert>1$ by Theorem 1 and $\lambda^2-1=O(h^2)$. For a unit eigenvector $x$ of $M+tA$, put $v=\langle A\rangle_x$. If $|v|>1$, then $\lVert (A-v)x\rVert=O(h)$. Since $\lVert MA+AM\rVert=O(h)$, taking its expectation gives $\langle M\rangle_x=O(h)$. Therefore

$$
\tfrac12\le \lVert (M-\langle M\rangle_x)x\rVert=|t|\,\lVert (A-v)x\rVert
$$

for small $h$. So no speed exceeds one up to $|t|=2c_0/h$ for a fixed sufficiently small $c_0>0$. Eigenvalue slopes are such expectations, including the extremal slopes at crossings by restriction to the degenerate space.

Replace $t$ by an odd $f(t)$, equal to $t$ up to $c_0/h$, with derivative decreasing smoothly to $1/\lambda$ by $2c_0/h$ and constant thereafter. All speeds are now capped. The change in the matrix obeys $\lVert (f(t)-t)A\rVert\le(\lambda-1)|t|= O(h^3)t^2$ where active. Thus $B=K h^3$ suffices with fixed $K$. These are counterexamples to exact finite pairing or algebra under the stated remainder bound, even with exact inertia.

Since $m_*$ stays bounded above and away from zero, $\varepsilon$ has order $h^3$ for this choice of $B$. Family A realizes the exponents for the two matrix errors and family B realizes the exponent for the matched lists. Both have exact rest curvatures and allow arbitrarily long windows.

**What matching controls.** The estimate on the lists is compatible with complete mixing of almost coincident levels. Indeed for a positive level $m_i$ the total squared coupling to levels with $|m_i+m_j|\ge d>0$ is at most $\|MA+AM\|_F^2/d^2$. When $d$ is small this bound can be uninformative. Without a gap, matching the eigenvalues does not identify an individual partner vector.

## 8. Physical interpretation and scope

### 8.1 Several directions

For $H(\mathbf k)=M+\sum_\ell k_\ell A_\ell$, apply Theorem 3 along every unit direction with one common quadratic coefficient. The centre $\mu=\operatorname{tr} M/N$ is direction independent. Put $\widetilde M=M-\mu I$ and $a_\ell=A_\ell/\sqrt\kappa$. Squaring the directional coefficients and polarizing gives

$$
\{a_i,a_j\}=2\delta_{ij}I,\qquad\{\widetilde M,a_j\}=0 .
$$

Theorem 1 gives the same conclusion at $\mu=0,\kappa=1$ if its assumptions hold in each direction. In three dimensions, on a block $\widetilde M^2=r^2 I$ with $r>0$, set $\beta=\widetilde M/r$. Identify the two eigenspaces of $\beta$ by $a_1$. In these bases,

$$
\beta=\begin{pmatrix}I&0\\0&-I\end{pmatrix},\quad
 a_1=\begin{pmatrix}0&I\\I&0\end{pmatrix},\quad
 a_j=\begin{pmatrix}0&iB_j\\-iB_j&0\end{pmatrix}\quad(j=2,3).
$$

The last form follows by anticommuting with $\beta$ and $a_1$. The $B_j$ are anticommuting Hermitian involutions. Diagonalizing $B_2$ and identifying its two halves with $B_3$ gives a sum of four-dimensional massive Dirac blocks. No argument selects a single copy.

### 8.2 When is the affine assumption justified?

A strict spatial propagation bound requires that the evolution of any input localized in $S$ vanish beyond distance $c|t|$ from $S$. In the homogeneous finite-component setting of [1], causal propagation with sharp position localization gives an affine generator with directional norm at most $c$. A bound on controllable signals alone is weaker. To pass from one to the other, one sufficient experiment allows a local choice to release or withhold an arbitrary state in $S$ and a detector of its full local squared norm in $B$. If withholding gives zero response, the signal bound implies

$$
\|P_B U_t P_S\psi\|^2=0\quad\text{for}\quad \operatorname{dist}(B,S)>c|t|.
$$

The operator statement needs a dense set of such inputs and arbitrarily fine scales. This is a strong physical assumption about the complete wave. It cannot automatically be transferred to a single spectral branch.

Position-sensitive probabilities and position-dependent unitary controls have different roles. A detector may respond only to position while leaving a record. A coherent momentum kick would require a phase operation that leaves the alternatives able to interfere. The availability of the former does not imply the latter.

For the affine pencil, nonzero $A$ implies energies unbounded in both directions along the entire momentum line by evaluating $M+kA$ on an eigenvector of $A$ with nonzero eigenvalue. This alone says nothing about the symmetry of the rest energies.

### 8.3 What a moving clock must measure

Reading a clock at rest establishes no formula for the signal of the moving device. To see when (C1) describes a measurement, consider a coherent local channel observed along $x=vt$ in one spatial dimension. Write its amplitude as

$$
a(t)=\sum_i\int b_i(k)\exp[-it(E_i(k)-vk)]\,dk.
$$

Suppose each smooth compactly supported profile has one nondegenerate stationary point of the phase in its support, with nonzero weight there. The stationary phase formula [4] gives

$$
a(t)=t^{-1/2}\sum_i C_i(v)e^{-itL_i(v)}+O(t^{-3/2}).
$$

Hence $t|a(t)|^2$ contains differences $L_i-L_j$ for surviving cross terms. A fixed choice of channel can remove a frequency. For example, summing the squared norms of orthogonal rest states removes their cross term. Additional phases growing with the delay would require separate treatment.

There is no need to read an absolute rate. For a fixed channel, changing the shape of a source or sampling on a different fixed local slice can change the coefficients $C_i$. The stationary frequencies are unchanged as long as these modifications enter only through the profiles and leave the relevant stationary points visible.

If ratios of a connected set of readable beats are unchanged by common motion, division by one nonzero reference beat gives a common factor. Lines must be trackable, and zero rest differences must remain zero to the required order. These hypotheses are where the experimental interpretation enters. Theorem 3 can instead be read as a statement about the eigenvalue curves alone.

### 8.4 What is fixed and what remains free

A flat extra level appended to a paired pencil has rate $L=m$ at rest but no inverse velocity map. It cannot be included in Theorem 3. Conversely a one-component non-affine energy $\sqrt{m^2+\kappa k^2}$ obeys the signed square-root law for $m>0$ without an opposite. Affinity and response both matter.

On a responding branch the effective signed inertia is $1/E_i''(0)=(m_i-\mu)/\kappa$. A common energy shift leaves this quantity unchanged. An independent physical convention or coupling would be needed to identify the centre with a specified zero. Similarly, a causal bound gives $\sqrt\kappa\le c$ when applicable. Identifying the two speeds requires another argument.

**Conclusion.** In a finite Hermitian pencil, matching the curvature of the rest levels to a speed bound forces opposite partners. When this matching is imperfect, the total one-sided deficit bounds the worst relative discrepancy with best possible coefficient one. When only relative phase rates are specified, fourth-order agreement already determines the centre, paired blocks and exact dispersion. These are two conditional routes to the same block structure, with different information about the energy origin.

## 9. Proof guide and references

**Dependencies.** Theorem 1 uses only the second-order data and a norm bound. Theorem 2 quantifies that result directly. Theorem 3 uses neither of those proofs and has no prescribed norm bound. The finite-window estimate in Theorem 4 uses Theorem 2. None of the matrix proofs requires a particular clock apparatus, an assumption about gravity or a transformation law between moving observers.

**Notation at a glance.**

| Symbol | Meaning |
| --- | --- |
| $M,A$ | Rest matrix and directional coefficient of momentum. |
| $m_i,d_i,P_i$ | Distinct rest values, multiplicities and projections in the curvature argument. In the clock argument $i$ labels individual branches. |
| $D_i(A),g$ | Group sum of signed curvatures and upper bound for the total positive shortfall after normalization. |
| $p_j,q_j$ | Ordered positive levels and ordered magnitudes of negative levels, counting multiplicities. |
| $L_i,\mu,\kappa$ | Phase rate on a co-moving path, centre of reflection and square of the common limiting speed in the clock theorem. |

**Preparation of this draft.** ChatGPT and Claude assisted with the development and checking of the mathematical arguments, numerical examples and exposition. The proofs are included so they can be assessed independently.

## References

1. D. P. L. Castrigiano and A. D. Leiseifer.
[Causal localizations in relativistic quantum mechanics](https://doi.org/10.1063/1.4923196).
*Journal of Mathematical Physics* **56**, 072301 (2015).

2. Ž. Čučković, M. I. Stessin and A. B. Tchernev.
Determinantal hypersurfaces and representations of Coxeter groups.
[arXiv:1810.12893](https://arxiv.org/abs/1810.12893) (2018), Theorems 3.8 and 5.1.

3. P. A. M. Dirac. [The quantum theory of the electron](https://doi.org/10.1098/rspa.1928.0023).
*Proceedings of the Royal Society A* **117**, 610–624 (1928).

4. L. Hörmander. *The Analysis of Linear Partial Differential Operators I*.
Springer, second edition (1990), Section 7.7.

5. T. Kato. *Perturbation Theory for Linear Operators*. Springer, second edition (1976), Chapter II.

6. H. Müller. Quantum mechanics, matter waves, and moving clocks.
[arXiv:1312.6449](https://arxiv.org/abs/1312.6449) (2013).

7. R. Sartor. On the derivation of the Dirac equation.
[arXiv:0903.3828](https://arxiv.org/abs/0903.3828) (2009).

8. M. I. Stessin and A. B. Tchernev. Spectral algebraic curves and decomposable operator tuples.
[arXiv:1509.06274](https://arxiv.org/abs/1509.06274) (2015), Theorem 6.5.
