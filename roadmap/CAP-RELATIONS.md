# Eight flagged points for a change of cap

26 December 2026 · Research proof for review · [Cap presentation](EXTRA-BOUNDARIES.md#6-an-exact-presentation-before-projection) · [Elliptic bundles](TREES.md#5-a-single-bundle-in-genus-one)

Use the signed rational complex over $\overline{\mathbb Q}$ and the notation $P,\epsilon,J$ of [EXTRA-BOUNDARIES §6](EXTRA-BOUNDARIES.md#6-an-exact-presentation-before-projection). We work already in $(\ker\epsilon)/J$, hence also in $R_{\le4}/R_5$. Keep the translation and inversion conventions of that note.

**Result.** Fix the two opposite-corner choices being compared on a four-cell. In suitable coordinates two marks stay fixed, and the other two can change by three-term relations. For the changes in §2 the generic diagram consists of the edges between four two-element sets. The 24 edge symbols reduce to at most seven generators. Every input admits such an eight-point diagram, allowing zero edges in specializations. In particular any path of zero edges kills the difference at its endpoints. This is a local reduction. The different diagrams can overlap.

## 1. The triangle

Choose the even starting corner representing the first choice and twist its bundle $D$ to degree four. Order the marks $a,b,c,d$ so that reversing $c,d$ represents the second choice. This is possible since different opposite pairs differ in two coordinates. Keep the two flagged points at $c,d$ fixed. A flagged point is a point with a line in the corresponding fibre of $D$. For two further flagged points $A,B$ over $a,b$ write
$$
                        F(A,B)\in(\ker\epsilon)/J
$$
for the first decorated four-cell minus the second. Include the overall orientation sign when transporting an input to this chart. Use zero for coincident base points or an underlying cell of defect below four or nonsimple. Test this on the geometry. A simple four-cell of defect four killed by a sign after forgetting the decoration must still be used with its two decorations. The symbol is alternating in $A,B$.

Assume first the cell has defect four. Choose a maximal line of $D^{abcd}$ and one of $D^{ab}$, where superscripts denote modification at the listed flags. In $D$ these are saturated lines $L,N$ of degrees zero and one. They meet the flags at $a,b,c,d$ and at $a,b$ respectively, by [transversality at even corners](FIFTH-DEFECT.md#1-opposite-even-corners). Write $S,l,n$ for the group sums of $\det D,L,N$. The intersection divisor in $D$ is
$$
             [a]+[b]+[e],\qquad e=S-l-n-a-b .
$$
At $e$ take the common flag $X$. It cannot lie over $c,d$ since $N$ misses those flags. Then
$$
                     F(A,B)=F(A,X)+F(X,B).                         \tag{1}
$$
Indeed append $X$ along $L$ when $e\ne a,b$. The old four flags already force scalar endomorphisms. No line loses defect on appending, and $L,N$ still have defect four. Their aligned charts differ at $c,d$, so the two reversals have positive sign. In the order $A,B,c,d,X$ the difference of the two decorated deletions defining $J$ is
$$
              F(B,X)-F(A,X)+F(A,B).
$$
Moving $X$ past $c,d$ costs two transpositions. The deletions at $c,d$ have lower defect by the other line in each chart. This proves (1), including when a geometric five-cell represents zero by a sign. For $e=a,b$ the common flag equals the existing one, so the identity is tautological.

## 2. A finite group of changes

Work first in general position. Keep $L,N$ as part of the data. Use the four involutions

- $s$ exchanges $A,B$,
- $u$ changes $L$ to the other maximal line from $D^{abcd}$,
- $v$ changes $N$ to the other maximal line from $D^{ab}$,
- $t$ exchanges $A,X$, retaining $L,N$.

Here $s,u,v$ commute. Each of $st,ut,vt$ has cube equal to the identity. For $st$ this just permutes the three points in (1). For $ut$, keep $b,c,d,n$ fixed. The actions on group sums are
$$
             t:\ a\mapsto S-b-n-a-l,\qquad
             u:\ l\mapsto S-b-c-d-a-l ,
$$
each leaving the other variable fixed. Substitution gives $(ut)^3=1$ on $a,l$. The line $L$ is then recovered uniquely. For given $l$ it maps into $D^{bcd}$, stable of degree one, so the Hom space has dimension one by Riemann–Roch. Stability follows since a maximal line of $D$ loses all three marks and a degree-one subline meeting three would contradict defect four. The flag at $a$ is recovered from $L$. For $vt$ use $a,n$ with $l$ fixed, replacing the second formula by $n\mapsto S-b-a-n$. Now $N$ is recovered in $D^b$, stable of degree three by the same maximal-line exclusion. Thus the relations hold on the actual flags.

These are the Coxeter relations of $D_4$. In detail take four coordinates with a positive and negative slot in each. Let $s,t,v$ transpose coordinates $12,13,34$ respectively, and $u$ transpose $34$ changing both their signs. They generate the permutations with an even number of sign changes. To see the presentation, $s,t,v$ generate a quotient of the adjacent-transposition presentation of $S_4$ in order $2,1,3,4$. Conjugate $uv$ by this permutation group. Its conjugates $k_{ij}$ are indexed by unordered pairs since $uv$ commutes with $s,v$. From $(tu)^3=1$ and $u=v k_{34}$ we get a product of the three $k$'s on the triangle $134$ equal to one. The factors are involutions, so commute. Permuting indices gives this on every triangle. Thus all $k$'s are products of the three commuting $k_{1j}$. The resulting order bound $24\cdot8$ is attained by the signed permutations just given.

The stabilizer of slot $+1$ is generated by $u,v,sts$. All three preserve the actual flagged point $A$ since $sts$ replaces $B$ alone. The simultaneous stabilizer of $+1,+2$ is generated by $u,v$. These observations define eight actual flagged points $A_{\pm i}$ by transporting $A$, starting with $A_{+1}=A,A_{+2}=B$. Use a right action on configurations, so words differing by a stabilizer on the right give the same flagged point. Every configuration has its two variable points in distinct coordinate positions. Moreover for any three slots in distinct positions we have (1) on those three points. Indeed the starting triple occupies $+1,+2,+3$, and three prescribed signs can always be completed to even parity.

The base points of these slots have particularly simple formulas. We have
$$
   (x_{+1},x_{+2},x_{+3},x_{+4})=(a,b,S-l-n-a-b,n-l),
   \qquad x_{-i}=c+d-x_{+i}.
$$
Indeed changing $N$ interchanges the last two entries. Changing $L$ does the same followed by reflection of both in $c+d$. The first two transpositions are precisely $s,t$ as above. This also verifies the formulas without taking halves in the elliptic group.

## 3. General position and specialization

Here are details justifying the generic operations in §2. For general $D=P_1\oplus P_2$ with distinct degree-two summands, the two selected lines in §1 can be parameterized first. A degree-zero line $L$ mapping to $D$ has one parameter for its class and three for the projective map. A degree-one line $N$ has one for its class and one for the map. Take general saturated inclusions, select two of their three intersections and take independent $c,d$ on $L$. This has dimension eight for fixed $D$. The intersections are simple generically. For fixed general $N$ and fixed $L$ as abstract bundle, the determinant map
$$
                 \operatorname{Hom}(L,D)\longrightarrow
                 \operatorname{Hom}(L,D/N)
$$
is onto since $H^1(NL^{-1})=0$. Thus the intersection divisor varies through the full degree-three system. It can avoid the two points where $N$ meets a summand, and the point $n-l$. The choices of $c,d$ avoid all other hits on the summands. No degree-one subline meets three of the four marks generically. Through the first two there are only two candidates, since $D^{ab}$ is semistable with distinct maximal classes $n,e+l$. Indeed neither summand meets either mark, and the quotient by $N$ in $D^{ab}$ has sum $S-a-b-n=e+l$. Distinct degree-equal line bundles have split extensions on the elliptic curve. For a triple containing just one of $a,b$, first choose $c$ generically. There are finitely many candidates through that mark and $c$ as well. Indeed the remaining two intersections with $L$ for a degree-one line through the fixed flag vary in a one-parameter family, with finite fibres over general $c$ by dimension. The lines through that flag are parameterized by their class by stability of the single modification. Finally choose $d$ away from those intersections. These exclusions give defect four. The two classes at the remaining corner are distinct for general $d$ by their sum.

The map from this open to ordered flagged points has finite fibres. At both relevant even corners there are two maximal lines, because the two degree-equal line bundles in each extension are distinct. Hence its image is dense in the irreducible eight-dimensional space of four flagged points on $D$. Conversely every selection of the two maximal lines over such a configuration gives data of the parameterization, since in $D$ they are saturated and intersect at $a,b$. The exceptional parameter loci have dimension below eight. Indeed the two inclusions and $c,d$ vary in an irreducible space of dimension eight before the finite choice of intersections. For general choices all orders of the three intersections pass the preceding exclusions, by imposing them for each order. Thus over general flags **every** selection is generic. The operation $t$ permutes the intersection points, and $s,u,v$ permute the choices over general flags. These are invertible rational operations on the parameter space with the choices retained. The relations of §2 hold as rational operations. It suffices to impose finitely many open conditions to obtain the whole diagram, using one word per group element and its products by the generators.

To specialize, reverse the first mark of the input. This gives a stable degree-three corner since no maximal line passes through the first flag. Up to twist it is a single bundle by [TREES §5](TREES.md#5-a-single-bundle-in-genus-one). Vary the four flagged points on it in their irreducible parameter space and reverse the first mark back, twisting by $\mathcal O(a)$ to restore degree four. The generic conditions above are invariant under twists and are attained on this space.

They hold on a nonempty open. In detail, for an even corner bundle $H$ of degree $2m$ exclude nonzero maps into $H$ from a line of degree $m+1$, and from a line $R$ with $R^2\simeq\det H$. Both exclusions are open by semicontinuity of Hom and properness of the relevant Picard varieties. The first gives semistability, since a higher-degree line can be twisted down to degree $m+1$. The second then gives two distinct maximal classes by [existence of a maximal line](FIFTH-DEFECT.md#1-opposite-even-corners) and splitting for distinct degree-equal line bundles. The incidence of maximal classes is proper over this open, again by semicontinuity and properness. On its reduced space the dimension of Hom is constantly one, so the inclusion up to scalar varies algebraically by base change. Thus one can impose open tests on every choice of such lines by excluding the proper image of the failing closed locus. Use this for the finitely many stages of the diagram. Distinct intersections, transversality and distinct marks are open tests. The simple defect-four test here amounts to no maximal line through a mark and no degree-one line meeting three, the latter equivalent to stability of the threefold modifications under the first test. Stability in odd degree follows by the same open exclusion of maps from a line just above half the degree.

Take a curve through the given configuration with generic point in this open, normalize and pass to a finite cover for the diagram. Over the resulting discrete valuation ring the eight flagged points specialize in a single projective bundle by properness. All words realizing a given slot give the same geometric flag by §2 and separatedness. Use zero for unusable edges as in §1.

For each triangle, if no edge survives there is nothing to check. Otherwise put a surviving edge first and the third slot next by the transitivity in §2. Use the generic lines for **this order**. The four base points on the edge are distinct on the special fibre, so both modified bundles at the edge extend over the valuation ring. The two chosen generic lines extend projectively as maps into these bundles. Indeed their classes extend by properness of the Picard varieties and one can scale the maps to have nonzero reduction. They remain saturated by semistability at the two even corners, and then saturated in $D$ by transversality. The specialized determinant is nonzero since the saturated lines have different degrees. Its residual point and flag are precisely the specialized third vertex. If this point merges with an endpoint, the flags agree there. It cannot merge with $c,d$ by §1. Thus (1) holds also in this limit. This argument requires a surviving edge only, with no assumption that the other limiting four-cells are simple.

## 4. Reduction on the eight points

For the eight slots join every two from different positions. There are $\binom42\cdot4=24$ edges. Their symbols satisfy
$$
                   F(A_i,A_j)=p_i-p_j
$$
for eight vectors $p_i$, defined up to adding a common vector. Indeed the sum around every triangle vanishes. A cycle with a chord splits into shorter cycles, and a chordless cycle longer than three can only be a square alternating between two positions. Cone it to a slot in a third position. Thus every cycle has sum zero and one obtains the vectors by path sums from a base slot.

Consequently one can keep just seven tree edges. Contract all edges with zero symbol first to reduce this count further. In particular if their graph connects the endpoints of the input then its cap difference gives nothing beyond the five-term quartics. This does not show such connectivity in general, or control the relations from changing which two marks are kept fixed. No conclusion that $K=R$ follows.

## 5. Formal replay

    python3 -IB roadmap/elliptic_caps.py

The [replay](elliptic_caps.py) starts from seven free integral labels $a,b,c,d,S,l,n$, applies the four formulas of §2 and checks the stabilizers of the first slot and of the first two slots. The 192 states give eight slot labels, 24 edges and 32 unoriented triangles. Using the three alternating deletions of §1, the signed triangle rows have rational rank 17. All vanish under the edge incidence map of rank seven, while reversing one term of one triangle fails this check. Thus the abstract triangle quotient has dimension seven. The geometric action on flags and the passage to special fibres use the proofs above.
