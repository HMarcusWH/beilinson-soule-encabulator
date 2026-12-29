# A uniform bound from partial group multiplication

28 December 2026 · BS112–114 · Research proof with a finite check · [Search](support_search.py) · [The universal question](LINEAR-LAYERS.md#5-a-support-bound-equivalent-to-the-full-target)

**Result.** In any discrete group a normalized rational four-cycle on $m\le5$ distinct words has a rational filling on at most $23m$ five-words. The bound is independent of the group, the coefficients and any presentation. The proof below also gives a range in every degree without a search.

In particular for the exact selector of [BS106](LINEAR-LAYERS.md#5-a-support-bound-equivalent-to-the-full-target) one may take
$$
 b(4,2,m)\le16\cdot23m\quad(m\le5),\qquad
 b(n,q,m)\le n^2(n!-1)m\quad(2m\le n).
$$
Indeed apply each composite homomorphism to a filling, normalize and take the same linear combination. There are at most $n$ block counts and $n$ exterior orders. This works over every field without a change of rank beyond that selector. The bounds also add over any sum of cycles in these ranges. For instance one may take components of the incidence graph of words and their nondegenerate boundary rows. No bound on total support is needed if every such component is small.

## 1. Removing repeated vertices

Write a homogeneous word as $(w_0,\ldots,w_n)$ up to simultaneous left translation. The slots of its bar word are $w_{i-1}^{-1}w_i$. Adjacent repetitions are zero by normalization. Let $A$ be the signed average over permutations of all vertices. It is an equivariant chain map by counting insertions of each deleted vertex. Set $H_0=0$ and use the cone prepending $w_0$ to define
$$
                  H_n(w)=w_0*(w-Aw-H_{n-1}\partial w).
$$
The expression in parentheses is a cycle by induction, so $\partial H+H\partial=1-A$. This is well-defined on normalized lists, since an adjacent repetition gives zero on the right, with the two relevant deletions cancelling. It commutes with simultaneous translations before passage to group chains.

Every output starts at $w_0$. Prepending this vertex kills $w$ and all $H\partial$ terms except the first deletion. At most $n\,n!$ terms of $Aw$ survive prepending. The cost through dimension $n-1$ is at most $\sum_{j=1}^{n-1}j\,j!=n!-1$. For a word with any repeated vertex $Aw=0$, so this last bound suffices in dimension $n$ itself. This fills any cycle made entirely of such words.

## 2. A range in all degrees

Suppose a word $w$ in a collected cycle has all vertices distinct. Its $n-1$ internal deletions survive, are pairwise distinct and differ from its own end deletions. For the latter assertion align the common last or first vertex respectively. The translating element has to be identity.

A different normalized word $v$ covers at most two of these internal rows. If none matches an internal deletion of $v$, only its two ends can contribute. Otherwise align the two original lists at the first vertex. They also agree at the last. An end deletion of $v$ now cannot match an internal deletion of $w$, as alignment at the surviving common endpoint would force an adjacent repetition at the other end.

For the remaining internal comparisons let $s$ be the first position of disagreement in the aligned lists. If the positions deleted in $w,v$ are $i,j$, respectively, then $\min(i,j)=s$. Indeed both deletions cannot be later, and an earlier deletion in only one list would force an adjacent repetition there. Equal earlier deletions leave the disagreement in place. Thus either $i=s$ or $j=s$. Each option covers at most one row. Consequently $n-1\le 2(m-1)$, impossible for $2m\le n$. Apply §1.

## 3. Searching without a group presentation

For degree four start with a distinguished word, called the root, whose five vertices are all distinct. We seek a rational five-chain whose boundary has coefficient one on the root and is supported on just the words already present. **Other coefficients are free.** Subtracting a multiple of such a boundary eliminates the root. The remaining cycle has smaller support even when there are accidental coincidences among intermediate products.

Maintain the presently named words, at most five, using labels for each of the 20 ordered differences $x_{ab}=w_a^{-1}w_b$ per word. Label zero means identity. Use equivalence classes of labels, with inverse and the rules
$$
                  x_{ab}x_{bc}=x_{ac},\qquad x_{ab}^{-1}=x_{ba}.
$$
Close under equal inverses, multiplication by identity, inverse products and equality of outputs of identical input pairs. These implications hold in every group. The implementation uses a decreasing union of representatives with a full compression pass. Discard only a forced identity difference in the root, an identity slot in any named word or a forced duplicate word. Store visited closed partitions. Different actual groups may realize a given partition with additional equalities.

Compute the normalized boundary of each word in the current labels. A face omits one vertex, so all its slots are labeled. For each distinct nonzero row keep the word and deletion index of **every** occurrence.

- **One owner.** If a row occurs in just one word, its signed coefficient there is nonzero. Distinct surviving deletions of a normalized word cannot agree except at the ends. For two internal deletions compare the first altered slot. For an end and an internal deletion align the surviving opposite endpoint. The two end signs agree in dimension four. The program also checks the nonzero sum directly. In a realization of a cycle this row must disappear by degeneracy or acquire another owner. Try forcing the merged slot to identity for an internal deletion outside the root. Try equality to every row with an occurrence in any other named word, including rows also hit by this owner. Finally try each of the five deletions of one fresh word if room remains. Its name is arbitrary since unnamed words have no constraints yet.
- **Every row shared.** Solve the present rational kernel problem by exact elimination. If some solution has nonzero root coefficient, use the explicit filling test below. A failed filling stops the proof with an error. If every solution has root coefficient zero, some equation must change. Branch on every possible disappearance of a row, every merger of two rows, and every match of a row with a new word if room remains. Indeed if all current rows stay distinct and survive unchanged without a new contribution, their equations alone rule out a nonzero root coefficient.

Every branch either adds a word or identifies previously distinct labels. An actual counterexample survives at least one branch whenever no filling has been obtained. Keeping only one copy of a closed state preserves all completions. No assumption of existence of a group realizing all remaining inequalities enters the proof.

## 4. Checking the actual boundary

For each named word try inserting any currently used slot anywhere, and splitting any slot $c$ into $a,b$ with known product $ab=c$ and both nonidentity. Take the normalized differential of each candidate. Products not recorded in the table get new symbols indexed injectively by the **ordered pair**. Treat these rows as different from every known row. Require cancellation on all of them. Further evaluations in a group preserve any identity so obtained, including when a symbol evaluates to the identity and the resulting word disappears.

Delete from this linear system only the other named four-words, then solve for the single root vector. Recover the complete boundary with exact rational arithmetic and check its root coefficient and entire support. In full replay RE2 solves the sparse system. The quick mode uses a kernel basis with the target adjoined. The filling need not be unique. For example $[g|g|g|g|g]$ gives a four-term boundary with one slot $g^2$ in each position and alternating signs. For $g$ of infinite order these four-words have **no** repeated vertex. The repetition test alone cannot give the four-word result.

Run from the root with the [pinned RE2 checker](SPLIT-FILLINGS.md#3-exact-exterior-row-test).

~~~sh
python3 -IB roadmap/support_search.py
python3 -IB roadmap/support_search.py --full --engine /path/to/RE2
~~~

| Support limit | Recursive calls | Closed states kept | All rows shared | Explicit eliminations | Largest cost |
|---|---:|---:|---:|---:|---:|
| 4 | 30,813 | 2,343 | 15 | 8 | 16 |
| 5 | 871,679 | 53,004 | 95 | 56 | 17 |

The second command gives the following cost distribution.

| Five-words used | 1 | 4 | 5 | 6 | 7 | 9 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Eliminations | 34 | 7 | 3 | 2 | 4 | 1 | 2 | 1 | 2 |

Both commands check the normalized homotopy on all 52 equality patterns of five vertices. The maximum for a repeated vertex is 23. Eliminate a full root whenever possible. Each elimination reduces support by at least one at cost at most 17. Apply §1 to the remaining repeated words. This proves the claimed $23m$ bound.

**Limit.** The state search is finite at a fixed support, but the filling assertion may fail. For example the alternating shuffle cycle of four independent generators of $\mathbb Z^4$ pairs nontrivially with the determinant cocycle. Its evaluation is $4!$, since each permutation sign is used twice. Thus unprojected elimination cannot work for all supports. The general question concerns the primitive and weight projection in the larger matrix group. That bound remains open.
