# 76 · A bottleneck found; what the count does and does not establish

Supports RESULTS 533–542. Corrects parts of notes 74 and 75. Confinement is not pursued here.

## 1. GPT's counterexample, reproduced

Ninth web of `midpassage_capacity.py` (seed 80). 33 independent origins, 244 ways on.

| moment | 0.20 | 0.39 | 0.40 | 0.80 | 0.95 |
|---|---|---|---|---|---|
| carried | 244 | 244 | 243 | 243 | 241 |

Origins 919 and 928 both lead straight to place 1109, which has nine ways in and one way on. Together they supply 20 and 19 get through.

## 2. Why I missed it

Averages of three other webs, rounded to whole numbers, at four moments. One of those three also loses one, at a moment not printed.

## 3. What kind of shortage it is

**Picture.** A town whose map ends at the county line. A road that runs out of the county looks like a dead end on the map.

- 1109 has a successor almost on top of it (0.005 later). Nearly everything 1109 can reach, that successor reaches too, so 1109's other direct ways on lie in a thin sliver along a light line, out beyond the web's future edge.
- Extended at random beyond the edge, twelve times: 1109 has two to five ways on, and 244 of 244 are carried every time.
- With one variation per origin: 33 of 33. The demand of 244 was the greatest imaginable and nothing justifies it.

## 4. A routing is not a rule

The count finds the best routing given the whole web. A rule that acts place by place, knowing nothing ahead:

| | |
|---|---|
| places asked to pass on more than they have ways on | 441 of 1015 |
| of 244: kept whole / weakened / lost | 20 / 223 / 1 |
| total odds kept | 0.53 |
| a single pattern from a single origin | 0.53 |

| statement | true? |
|---|---|
| a routing exists that carries everything | nearly always |
| a rule using only what is at each place achieves it | no |

## 5. Capacity and the future

- Capacity to pass onward refers to later places. Consistent with "a fact does not depend on the future" only if later places are already there as possibility.
- Capacity to accommodate what is present refers to nothing ahead.

## 6. What a commitment loses globally

In the counterexample of note 75: which alternative occurred is kept at B. The relationships between the alternatives over A and B are lost. "Nothing is lost" was wrong.

| | which occurred | relationships between alternatives |
|---|---|---|
| reversible change on A and B together | kept | kept |
| commitment at A | kept, at B | lost |
| commitment at A, no record anywhere | lost | lost |

## 7. Where it stands

Not established that room is ever short in the web as a whole; not established that it never is. Established: rules acting place by place with no knowledge ahead lose about half the odds wherever ways in and ways on are unequal.
