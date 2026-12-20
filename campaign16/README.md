# Campaign 16 · Remove words with an algebraic face

[The reduction](Reduction.md) identifies the quotient to compute and gives a closed lift. [Campaign 17](../campaign17/FiveExceptions.md) applies it. [Campaign 18](../campaign18/Gluing.md) treats the arbitrary-support question. [Campaign 19](../campaign19/README.md) contains the validation instructions.

## Input audit

The baseline is [Campaign 15](https://github.com/HMarcusWH/beilinson-soule-encabulator/tree/1178553475924b438cdd2ba4ebd4a63c26163fc0). A clean-archive replay included both incidence enumerators, the five-word classification and stabilizers, the cut and deformation checks, and Lean. [unfiltered.py](unfiltered.py) additionally reproduced the 18,372 and 38,880 candidate tests with the modular point disabled. Reversing search and lattice row order in a separate replay left the four integral families unchanged. These are reproducibility checks. They do not establish completeness of a geometric case split by themselves.

The comparison used for arbitrary fields is still a mathematical input. The [rank comparison and rational field consequence](../campaign13/Endpoints.md#4-field-input-and-audit-boundary) distinguish the printed isomorphism of Proposition 10.5(v) and Example 10.8 from the needed compatibility with field embeddings. The latter is needed to deduce finite-extension injectivity for this complex from transfer. No formal certification of that compatibility is claimed. [Cuts](../campaign15/Cuts.md) also uses the arbitrary-degree monodromy argument and [Grids](../campaign15/Grids.md) uses specialization and varying elliptic curves. Keep these dependencies when quoting the result.

## Chart recognition

[edges.py](edges.py) treats $\mathbb Q(x,y)$ and curves supplied with a geometrically integral defining polynomial over $\mathbb Q$. Such curves have no extra algebraic constants in their function fields. The code assumes this geometric condition. Do not feed it unresolved components or unknown constant fields.

For a proposed chart $t=a/b$ and a moving row $r=c/d$, expand $ad,bd,-ac,-bc$ in the polynomial basis after reduction. Rank four excludes a projectivity, including after extending constants, since rank over a field does not change under extension. Rank three gives a unique change up to scale. The verifier checks the determinant, all original equations, and the recovered signed cross-ratio from the three preimages. It keeps both positive and negative decisions. The backend receives independent coefficient rows, row-reduced first for large entries to fit its exact arithmetic. Closure of the augmented chain uses all signed four-rows, including the algebraic ones.

On all four elliptic examples the reduced matrices have size $30\times4$ and rank three. [pilot.py](pilot.py) obtains the same dependencies independently using the prescribed pencils. A rational two-variable example gives a fifth test. The cone produces 5, 5, 4, 5 and 2 auxiliary terms respectively. Three of the elliptic controls still need the constant adjustment. The program finds good rational points for those tests and independently recomputes the signed boundary after adding the constant chains. It rejects a sign flip, reversal, field relabelling or removal of a necessary term. Reaching a closed lift verifies the reduction. It does not construct an elliptic six-chain filling.

The pilot also exhausts the small triangle support shapes through seven faces and checks the conditional arithmetic budget from planning. The proof in Campaign 17 bypasses the proposed seven-auxiliary-word bound, so no geometric inference depends on that integer optimization.
