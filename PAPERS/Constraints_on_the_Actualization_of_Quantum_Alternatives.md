# Constraints on the Actualization of Quantum Alternatives

**Allen Proxmire** · Independent researcher  
Quantum foundations · Research draft for review

## Abstract

Suppose one of several quantum alternatives becomes a physical fact. How much freedom is there in specifying the event, its probability and the state it leaves? We study a two-place system whose energy eigenstates extend over both places. With a reference of $d$ equally spaced energy levels and strict preservation of total-energy sectors, we optimize the probability of an error-free answer that also leaves the object at the reported place. The optimum is $2r/(2r+1)$, where $r=\lfloor(d-1)/2\rfloor$. Requiring only the correct label gives $(d-1)/d$. A second bound quantifies the false reports forced by assigning different total event rates to the two energy eigenstates. We then examine a record-dependent trigger, the state left by silence, and the loss of physical evidence of an event. The analysis assumes ordinary quantum probabilities and leaves the occurrence of an individual event open.

## 1. What does an answer settle?

A detector says that an object is on the left. There are at least three questions one could ask. Could this answer have occurred with the object wholly on the right? If the answer was correct, is the object on the left immediately afterwards? And what made an answer occur at all?

Call the occurrence of a definite physical alternative a *commitment*, or actualization. A commitment enters history and can have consequences. An interaction can already correlate an object with a marker while the joint state still permits interference. We therefore keep the production of a correlation separate from the assertion that one outcome actually occurred.

An answer that leaves the object there is a stronger physical demand than an accurate report about the input. Give the apparatus just two energy levels, spaced by the object's energy gap. It can identify the place without error in half the trials if it may decline to answer. Requiring the object to be left there reduces the best success probability to zero. A third level raises it to two thirds. A fourth level buys nothing for this second task.

We begin with the apparatus because the two requirements are easy to confuse. We then hold the apparatus fixed and ask whether the object's own rate of phase rotation can set the chance of a place event. The final example asks how long a fact must remain physically detectable.

These differences give a way to test proposed meanings of commitment. Throughout, the probabilities include unsuccessful trials. Conditioning only on an answer would hide the cost of producing it.

## 2. An exact answer with a finite apparatus

Write $\lvert g\rangle,\lvert e\rangle$ for the energy eigenstates of a two-state object with energies $0,\Delta$, where $\Delta>0$. Define the places by

$$
 \lvert s\rangle=(\lvert g\rangle+s\lvert e\rangle)/\sqrt{2},\qquad s=+1,-1 .
$$

These could be the left and right sites of a symmetric double well in a two-state approximation. Free evolution can move the object between sites. We ask about the instant of readout.

The apparatus has levels $\lvert j\rangle$ of energy $j\Delta$, $0\le j<d$, and a fixed initial state independent of the object. It may also use a pointer with degenerate energies. An instrument has labels $+,-,?$ and operators $K_{a\ell}$ with $\sum_{a,\ell}K_{a\ell}^\dagger K_{a\ell}=I$. We require each operator to preserve every eigenspace of the joint energy. This specifies the energy accounting through readout. There is no additional energy supply or external phase reference. The probability of $a$ on a joint vector $v$ is $\sum_\ell\lVert K_{a\ell}v\rVert^2$.

**Two tasks.**
An error-free label means that input $\lvert s\rangle$ can yield only $s$ or $?$.
The stronger task also requires the reduced object state after success to be $\lvert s\rangle\!\langle s\rvert$.
A second apparatus could then read the same place if it answers. It might still decline.

**Theorem 1.**
For equally likely inputs $\lvert +\rangle,\lvert -\rangle$, optimized over the reference state and allowed instruments, the maximum conclusive probabilities are

$$
 P_{\rm label}=\frac{d-1}{d},\qquad
 P_{\rm leave}=\frac{2r}{2r+1},\qquad r=\left\lfloor\frac{d-1}{2}\right\rfloor .
$$

Both optima are attained with the same success probability for either input.

**Proof of the bounds.**
It suffices to bound pure apparatus states $\sum_j c_j\lvert j\rangle$. In a mixture each component must separately give zero error and, when required, the same pure object output on success. Put $p_j=|c_j|^2$ and set missing entries to zero. In total-energy sector $n$ the two inputs have components

$$
 v_{n,s}=(c_n\lvert g,n\rangle+s c_{n-1}\lvert e,n-1\rangle)/\sqrt{2}.
$$

Write $q_n$ for the contribution of this sector to success, averaged over the two inputs. Different sectors stay orthogonal, so zero error forces zero error separately in each sector. Their overlap $(p_n-p_{n-1})/2$ must be carried entirely by failure, since their success labels differ. Indeed, insert $\sum K^\dagger K=I$ in the overlap. Only the $?$ terms survive. Cauchy–Schwarz bounds its magnitude by the geometric mean of the two failure weights, hence by their arithmetic mean. Subtracting from the mean input weight gives

$$
 q_n\le (p_n+p_{n-1}-|p_n-p_{n-1}|)/2=\min(p_n,p_{n-1}).
\tag{1}
$$

In particular the two end sectors $0,d$ cannot answer.

## 3. Why an extra level sometimes buys nothing

Let $M=\max_j p_j$ and $P=\sum_n q_n$. Sum (1) up to a maximizing index using the left neighbour, then beyond it using the right. This counts every $p_j$ except one maximum. Thus $P\le 1-M\le 1-1/d$.

If success leaves the object in $\lvert s\rangle$, each nonzero successful output vector factors as $\lvert s\rangle\otimes\lvert b\rangle$, since the object marginal is pure. For any apparatus vector $\lvert b\rangle$, half the squared norm lies in even total-energy sectors. Each occupied apparatus level supplies two equal weights at adjacent total energies. There are only $r$ even interior sectors. Consequently

$$
 P/2=\sum_{\substack{1\le n<d\\ n\ {\rm even}}} q_n\le rM,
 \qquad P\le\min(1-M,2rM)\le \frac{2r}{2r+1}.
$$

For example, with four reference levels the three interior sectors are $1,2,3$. Sector 2 alone must support half of all successful weight. This is where the stronger task costs an extra level.

**Attainment.**
For a uniform coherent reference on $d$ levels, the two vectors in every interior sector are orthogonal. Projecting onto

$$
 \lvert \phi_{n,s}\rangle=(\lvert g,n\rangle+s\lvert e,n-1\rangle)/\sqrt{2},
 \qquad 1\le n<d,
$$

and reporting $?$ at the ends gives the label optimum. For the stronger task use the first $m=2r+1$ levels with $\lvert R\rangle=m^{-1/2}\sum_{j=0}^{m-1}\lvert j\rangle$. For $r>0$ take

$$
 K_s=\sum_{j=1,3,\ldots,2r-1}
 \left(\lvert g,j\rangle\langle \phi_{j,s}\rvert+s\lvert e,j\rangle\langle \phi_{j+1,s}\rvert\right).
$$

Let $K_?$ project onto the complement of the used sectors $1,\ldots,2r$. The two signs span each used sector and the outputs for different sectors are orthogonal. Thus the three operators are complete and conserve energy sector by sector. For any input $\lvert \psi\rangle$,

$$
 K_s\lvert \psi,R\rangle=\sqrt{2r/m}\,\langle s\vert \psi\rangle\lvert s\rangle\otimes
 \frac{1}{\sqrt r}\sum_{j=1,3,\ldots,2r-1}\lvert j\rangle.
\tag{2}
$$

For $r=0$ always decline. Completeness also gives a physical realization under the stated restriction. Sending $v$ to $\sum_a K_a v\otimes\lvert a\rangle$ is an isometry into a system with a degenerate pointer. Extend it to a unitary independently in each sector. This completes the proof. ∎

| Reference levels $d$ | 2 | 3 | 4 | 5 | 6 | 7 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Correct label | $1/2$ | $2/3$ | $3/4$ | $4/5$ | $5/6$ | $6/7$ |
| Correct label and state | $0$ | $2/3$ | $2/3$ | $4/5$ | $4/5$ | $6/7$ |

The even-dimensional plateau is an optimized statement. For $d=4$, the construction deliberately leaves the fourth level unoccupied.

## 4. What the apparatus contributes

For the smallest successful example, $d=3$, an answer leaves the apparatus exactly at its middle level. For $\lvert \psi\rangle=a\lvert g\rangle+b\lvert e\rangle$ the unnormalized failure branch is

$$
 K_?\lvert \psi,R\rangle=(a\lvert g,0\rangle+b\lvert e,2\rangle)/\sqrt{3}.
$$

The three probabilities are $\frac23|\langle +\vert \psi\rangle|^2$, $\frac23|\langle -\vert \psi\rangle|^2$ and $\frac13$. An inconclusive readout is a possible definite fact about the apparatus. It gives no place answer. Even so, the two terms left on failure involve distinguishable apparatus states.

**Energy and phase play different roles.**
Take the object in $\lvert +\rangle$. Change only the preparation of the reference. All three preparations below give exactly the same distribution of energy, including its mean and variance.

| Reference preparation | $+$ | $-$ | $?$ |
| :--- | :---: | :---: | :---: |
| $(\lvert 0\rangle+\lvert 1\rangle+\lvert 2\rangle)/\sqrt3$ | $2/3$ | $0$ | $1/3$ |
| Equal incoherent mixture of those levels | $1/3$ | $1/3$ | $1/3$ |
| $(\lvert 0\rangle-\lvert 1\rangle+\lvert 2\rangle)/\sqrt3$ | $0$ | $2/3$ | $1/3$ |

The apparatus responds to the phase relation between its levels and those of the object. A common time translation multiplies each joint sector by a single phase and leaves all three probabilities invariant. Changing the relative phase alone can reverse every answer. A large uncertainty in energy would miss this distinction.

**What is conserved.**
With object input $\lvert g\rangle$, the initial mean joint energy is $\Delta$. After an answer the conditional mean is $3\Delta/2$, and after failure it is zero. Together they average to $\Delta$. Each branch takes its weight from the sectors already present. Conditioning on the outcome changes their relative weights.

Conversely, if the whole arrangement starts in its nondegenerate ground state, even conservation of mean energy prevents any positive probability of leaving it. No lower result could compensate for a rise. Degenerate ground spaces can allow changes within the ground space. This observation alone says little about a prepared detector with stored energy.

**Relation to earlier work.**
Wigner considered an undetermined outcome under an additive conservation law [1](#references). Ahmadi, Jennings and Rudolph analyze the corresponding discrimination problem and discuss an additional resource for restoring an eigenstate [2](#references). Equation (1) uses the familiar overlap bound for unambiguous discrimination [3](#references). The comparison here fixes one ladder budget for both tasks, including the output state. Neither task requires a second use of the apparatus to succeed with certainty. Additional energy-bearing systems or a readout that mixes sectors change the problem.

## 5. Can faster turning cause more place events?

The free energy components rotate at rates $E/\hbar$ in a chosen energy convention. Only a difference of rates matters for relative phase. A proposed commitment rate might nevertheless distinguish the two components. Can that preference coexist with a strict requirement that an empty place never be reported?

Hold the apparatus preparation fixed and leave its internal workings unrestricted. Let $F_s\ge 0$ give the probability $\operatorname{tr}(F_s\rho)$ of the first answer $s$ in a specified interval, with $G=F_++F_-\le I$. The unused probability is $\operatorname{tr}[(I-G)\rho]$. These are effects on the object at the start of the test. The same algebra applies to finite instantaneous rates when $F_s$ denotes the coefficient of an infinitesimal time interval.

**An empty place.**
If the test never reports $s$ on input $\lvert -s\rangle$, then $\lVert \sqrt{F_s}\lvert -s\rangle\rVert^2=0$. Thus $F_s=f_s\lvert s\rangle\!\langle s\rvert$. Both energy eigenstates have equal place probabilities, so both must have the same total chance $(f_++f_-)/2$. A rate that distinguishes their frequencies cannot be assigned to exact place answers this way. For a higher-rank place projector the same argument places the effect inside that subspace, where it can still distinguish internal states.

**Proposition 1.**
Suppose the total effect is $G=\alpha\lvert g\rangle\!\langle g\rvert+\beta\lvert e\rangle\!\langle e\rvert$. For equally frequent place inputs, the minimum unconditional probability of reporting the empty place is

$$
 w_{\min}=\frac{(\sqrt{\alpha}-\sqrt{\beta})^2}{4}.
$$

**Proof.**
In the place basis the diagonal entries of $G$ are $h=(\alpha+\beta)/2$ and its off-diagonal entry is $k=(\alpha-\beta)/2$. Let $u$ be the probability of a false report on input $+$, and $v$ that on input $-$. Positivity bounds the off-diagonal entry of each effect by the geometric mean of its diagonal entries. With $w=(u+v)/2$,

$$
 |k|\le \sqrt{(h-u)v}+\sqrt{u(h-v)}
 \le 2\sqrt{w(h-w)}.
$$

The last step is Cauchy–Schwarz. Solving gives $w\ge(h-\sqrt{h^2-k^2})/2$. Equality holds for $F_s=\sqrt G\,\lvert s\rangle\!\langle s\rvert\sqrt G$.
∎

One can also verify optimality by minimum-error discrimination. The two possible inputs after the filter are $\sqrt G\lvert +\rangle$ and $\sqrt G\lvert -\rangle$, each of squared norm $h$. Their overlap is $k$. Their distinguishability limits the accuracy of the label [3](#references).

For total probabilities $0.09$ and $0.11$, the minimum is about $0.000251$ per trial. Allowing a new inconclusive outcome inside the filter changes the stipulated total $G$.

The constraint concerns which place was occupied at input. A device can first move the object and then accurately report its new place. That is a different experimental question. The bound also leaves room for a common rate set by a mass or by a property of the apparatus.

## 6. A record as a proposed trigger

Why assume probabilities of the form $\operatorname{tr}(F\rho)$? Consider a proposed rule for which the outcome probabilities are given initially only on pure states. Suppose a distant partner can prepare different pure-state ensembles of the same local density operator by measuring a purification [4](#references). Assume each conditional state behaves as it would under direct preparation, and the remote choice cannot be read from unsorted local data. Then the average probability must be the same for every such ensemble. Mixing ensembles makes that probability affine in $\rho$, hence representable in finite dimensions by a positive effect bounded by $I$ [5](#references).

The argument applies also to the joint probability of a local answer and a subsequent test. It constrains the *unnormalized* branch. Dividing by the chance of the answer can make the conditional state depend nonlinearly on the input. We use ordinary completely positive instruments as a framework throughout. The argument alone does not select an update rule or even make a hidden event directly observable.

**A test with a reversible marker.**
Prepare two routes in $(\lvert 0\rangle+\lvert 1\rangle)/\sqrt2$. On route 1 flip a marker qubit by $X$, interchanging its basis states. For initial marker state $\lvert m\rangle$ the resulting state is

$$
 \frac{\lvert 0\rangle\lvert m\rangle+\lvert 1\rangle X\lvert m\rangle}{\sqrt2},\qquad
 D=\sqrt{1-|\langle m\rvert X\lvert m\rangle|^2}.
$$

Here $D$ quantifies how well the two marker states can be distinguished. Propose a chance $p(D)$ of an ideal route commitment at this stage. Otherwise leave the joint state untouched. Undo the controlled flip and test the antisymmetric exit, which would have been dark. Its probability is

$$
 {\Pr}(\text{dark})=\tfrac12 p(D).
$$

With no commitment the inverse restores the input. With a settled route either exit is equally probable.

A partner sharing a maximally entangled pair with the marker can prepare it in either of two equal mixtures. The computational basis gives $D=1$ for both members. The $X$ basis gives $D=0$ for both. Rotating the basis continuously reaches every intermediate $D$ with the same value for both members. All mixtures give the same marker state $I/2$. Hence $p(D)$ must be constant in this model. A rule assigning $0.3$ for a full record and zero for none would give dark counts of $15\%$ and zero at the partner's discretion.

**Scope.**
A probability need not be independent of the input. For example, a chance proportional to the population of one fixed subspace averages consistently for every ensemble. This test relies on the specified action when no event occurs. A theory with other changes on that branch has to be tested as a whole.

## 7. Silence and partial loss of interference

**An opportunity that passes unused.**
Suppose the alternative subspaces $P_i$ sum to $I$, and a system confined to one of them stays there while waiting. For each $i$ suppose the chance $S_i(t)$ of still waiting is continuous, starts at one and obeys $S_i(t+u)=S_i(t)S_i(u)$. This last assumption asserts stationary, memoryless waiting. It gives $S_i(t)=e^{-r_it}$ with $r_i\ge0$.

Here is one complete instrument for the question of whether an event has occurred by time $t$, and if so which one. We omit free evolution.

$$
 K_?(t)=\sum_i e^{-r_it/2}P_i,\qquad
 K_i(t)=\sqrt{1-e^{-r_it}}\,P_i .
$$

The sum of the operators $K_a^\dagger K_a$ is $I$. For initial weights $w_i=\operatorname{tr}(P_i\rho)$ the conditional weights given silence are

$$
 w_i(t\mid\,?)=\frac{w_i e^{-r_it}}{\sum_j w_j e^{-r_jt}}.
$$

An initially even mixture with rates 1 and 3 has weight $1/(1+e^{-2})\simeq0.881$ on the slower alternative after one unit of silence. Equal rates leave all weights unchanged. The square-root factors preserve the relative phases in this particular realization. Additional phases or disturbance can leave the waiting statistics unchanged. A fixed interaction can therefore give unequal event probabilities without letting a distant partner choose the statistics. The same operators determine what is left when nothing has been observed. Conditional evolution during silence is familiar from quantum trajectories [6](#references).

**A separate consistency test.**
Suppose instead that a sharp record count destroys selected coherences completely while keeping all others intact. For alternatives $a,b$ write this as $\rho_{ab}\mapsto C_{ab}\rho_{ab}$, with $C_{aa}=1$ and symmetric entries zero or one. A uniform superposition of $N$ alternatives gives the output $C/N$, so $C$ must be positive semidefinite. As a Gram matrix of unit vectors, a one means the vectors coincide. Keeping coherence must therefore be transitive. Conversely, a partition into coherent blocks is implemented by projecting onto each block and summing the outputs.

Take two registers of $n$ bits. Let $A$ have just the first register filled with ones, $B$ just the second, and $C$ neither. For any integer threshold $L\ge2$ choose $n<L\le2n$. Cutting coherence when at least $L$ bits differ cuts $AB$ while keeping $AC$ and $BC$. On the uniform input the smallest output eigenvalue is $(1-\sqrt2)/3<0$.

This excludes the proposed pairwise cut. It leaves open stochastic rules, progressive loss of coherence and thresholds that act on a partition of the full state.

## 8. What remains of a fact?

Suppose a meteor strikes the Moon. A wheel deflected years later by the rim of the crater is a consequence of the impact even if nobody can reconstruct the impact from the wheel. Descent from an event, the ability to infer that it occurred and the ability to recover its particular outcome are different demands on the present.

A finite example separates them. Let the third qubit be a marker that responded to the first two. Compare the three possible descriptions after the response,

$$
 \lvert U\rangle=(\lvert 000\rangle+\lvert 111\rangle)/\sqrt2,\qquad
 \lvert C_0\rangle=\lvert 000\rangle,\qquad \lvert C_1\rangle=\lvert 111\rangle.
$$

In $U$ the alternatives remain coherent. In $C_j$ one became actual. The same reversible operation applied to all three cannot merge distinct states, since its inverse would then have to recover different inputs from one output. They need not be perfectly distinguishable in a single trial. For example, $|\langle U\vert C_0\rangle|^2=1/2$.

**Two ways of questioning the present.**
Read all three qubits in the $X$ basis. The product of the three signs is always positive for $U$, and is positive half the time for either $C_j$. This tests the occurrence of a commitment statistically without identifying which answer occurred.

Now use a different fixed procedure. Measure $X,Y,X$ on the respective qubits, with ideal rank-one commitments and a register for every answer. For signs $x,y,z=\pm1$ the amplitude from $U$ is

$$
 \langle x_X,y_Y,z_X\vert U\rangle=(1-i xyz)/4.
$$

Its squared magnitude is $1/8$. Both $C_j$ also give $1/8$ for every triple. Given that triple the same three measured eigenstates and the same three register values remain in each history. Thus even the full distribution of the retained states and answers agrees, with no discarded trials. The final state varies from trial to trial.

This example assumes there is no other surviving record of the earlier event and that the later readouts really settle their alternatives. It can be considered with degenerate qubit energies, independently of the ladder restriction. A reversible premeasurement alone would retain the distinctions in a larger system. An extra copy of the first outcome outside the three qubits would also put the problem outside this example.

**The limit of the conclusion.**
If future probabilities depend only on this complete present state, no later test can recover the distinction after the second procedure. The assertion that a past event happened remains meaningful in an ontology of facts. Requiring each fact to make a permanently distinguishable physical difference would add a further condition. The example explains neither the direction of time nor why the later readouts became facts.

## 9. What a proposed mechanism still owes

A proposed law of actualization can be tested by specifying one experiment in full. Which alternatives can be settled? What supplies the reference that makes those alternatives distinguishable? What are the probabilities of an answer and of silence? What survives each, and what happens if the interaction is reversed before anything becomes actual?

For the two-place example, each question removes an ambiguity. An apparatus able to give the right label may be unable to leave the object there. If faster energy components produce answers more frequently with $G$ diagonal in energy, Proposition 1 bounds the resulting false reports. If the trigger instead responds to how well a marker tells the routes apart, the inverse-interaction test exposes the distant choice under the stated update. And if a law requires an everlasting physical trace, it must explain which step of the three-qubit example it forbids.

**What was supplied.**
The analysis uses Hilbert spaces, the Born rule, the quantum description of composite systems and conventional instruments. Sector preservation, preparation independence, memoryless waiting and ideal projective readouts enter separate arguments. None is inferred from the bare distinction between possibility and fact. The results are conditional constraints within that framework. No priority claim is made for their individual ingredients.

**The open question.**
The same apparatus can be described by a reversible interaction that correlates a pointer with the object. The instrument specifies the odds and conditional consequences if a pointer alternative becomes actual. The remaining physical task is to say what makes that happen, and when, without losing the consistency of the full experiment.

–-

## Origin and checks

This draft grew out of Allen Proxmire's Commitment Ontology investigation. Claude and ChatGPT assisted with model development, criticism and drafting. The accompanying [`verify.py`](https://github.com/allen-proxmire/commitment-ontology-2027/blob/main/GPT_WORKSPACE/constraints_on_actualization/verify.py) checks finite examples and the constructions. The proofs and comparison with prior work remain open to independent review.

## References

1. E. P. Wigner, Die Messung quantenmechanischer Operatoren, *Z. Phys.* **133**, 101–108 (1952). [English translation by P. Busch](https://arxiv.org/abs/1012.4372), especially Eqs. (10)–(16).

2. M. Ahmadi, D. Jennings and T. Rudolph, [The Wigner–Araki–Yanase theorem and the quantum resource theory of asymmetry](https://doi.org/10.1088/1367-2630/15/1/013057), *New J. Phys.* **15**, 013057 (2013).

3. S. M. Barnett and S. Croke, [Quantum state discrimination](https://arxiv.org/abs/0810.1970), *Adv. Opt. Photon.* **1**, 238–278 (2009).

4. L. P. Hughston, R. Jozsa and W. K. Wootters, [A complete classification of quantum ensembles having a given density matrix](https://doi.org/10.1016/0375-9601(93)90880-9), *Phys. Lett. A* **183**, 14–18 (1993).

5. C. Simon, V. Bužek and N. Gisin, [No-signaling condition and quantum dynamics](https://arxiv.org/abs/quant-ph/0102125), *Phys. Rev. Lett.* **87**, 170405 (2001).

6. M. B. Plenio and P. L. Knight, [The quantum-jump approach to dissipative dynamics in quantum optics](https://arxiv.org/abs/quant-ph/9702007), *Rev. Mod. Phys.* **70**, 101–144 (1998).
