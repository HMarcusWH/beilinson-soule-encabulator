# Iterating elliptic descent down to the last order

27 December 2026 · Research proof for review · [One step](STRICT-GRIDS.md) · [Local generation](DETERMINANT-LINKS.md) · [Global projection](DUAL-CONES.md)

Use an elliptic curve over an algebraically closed field $k$ of characteristic zero, origin $O$, and $A=k[E-O]$. Use rational coefficients. Let $n\ge4$ and $m=n+1$. Take the [prescribed two-mark chain](STAR-KERNEL.md#2-a-third-marking-and-two-different-obstructions) $v=dW\in P_{2,n}$ from a group cycle in size $m$.

**Theorem.** For these inputs there is a finite $U\in P_{3,n+2}$ such that
$$
                      \operatorname{ht}(v-dD U)\le n+1 .             \tag{1}
$$
This bounds the maximum pole of the residual **pair minors**. The auxiliary tuples can have higher orders. The procedure can change the initial markings by a mixed boundary. At $n=4$ one can take the two signs to give (1) with $v_-$ in place of $v$, $*U=U$ and $\iota U=-U$. Thus the [global equation](DUAL-CONES.md#1-the-new-test) can be given a target of **height exactly five** after discarding its zero coordinates. Its solution still has to cancel **all** retained exterior coordinates, including those above five. [The signed comparison](FIVE-SIX-GRIDS.md) bounds residual grids by six for a suitable preparation.

The proof works term by term with general representatives, without assuming independent choices on the terms of a cycle. There are two issues with iterating [strict descent](STRICT-GRIDS.md). A face can lose height, so its generality is a separate question. Also the original terms come from projections of a group simplex and cannot be freely specified. Sections 2 and 3 address these issues respectively.

## 1. Measuring generality at infinity

Use an algebraically closed extension with an infinite supply of transcendentals over $k$. We return to $k$ at the end. In this argument generality means attaining the indicated transcendence degree. All data at any one step use a finitely generated field up to algebraic extension. Fix a local parameter at $O$ over $k$.

Temporarily use **actual** columns modulo frame changes, before allowing slot scalings. For a generating list in rank $p$ of length $l=p+q$ with $p,q\ge2$ and height $b$, glue its generated lattice at infinity to its affine frame. This gives
$$
              0\longrightarrow J\longrightarrow\mathcal O^l
                    \longrightarrow F\longrightarrow0
$$
on the elliptic curve. The determinant of $F$ is $\mathcal O(bO)$. The list generates at every affine point by the affine tests. The data are a map to the Grassmannian of rank-$p$ quotients, with value $\Pi$ at $O$. Equivalently use all actual minors as sections up to a common scalar. There is no common zero on the complete curve since the order $b$ is attained. The map recovers the orbit with actual columns by trivializing $F$ on the affine, where it is free by determinant classification. Gale duality corresponds to the dual exact sequence and takes $\Pi$ to its complementary plane.

At **fixed** $\Pi$ choose any nonzero pivot there. Normalize its determinant $f$ by its leading coefficient. The leading matrix $C$ of [the orthogonal description](STRICT-GRIDS.md#1-the-extension-spaces) is precisely the coordinate matrix of $\Pi$ in this chart. For $b\ge l$ the dimension at a fixed plane is
$$
                 d(p,q,b)=lb-pq-1 .                                  \tag{2}
$$
Indeed $f$ ranges over a simple open of dimension $b-1$. Given $f$, the factors of the replacement values consist of two lists of lengths $p,q$ in dimension $b$, orthogonal for the weighted pairing. Independent lists in each family give dimension $lb-pq$. Factorization has the free $b$-dimensional ambiguity of multiplying the first list by a pointwise unit and the second by its inverse. The unique lifts of [strict descent (2)](STRICT-GRIDS.md#1-the-extension-spaces) recover the actual minors. Labelling the roots is only a finite choice. The affine conditions hold generally by [the incidence argument](STRICT-GRIDS.md#2-why-the-affine-tests-are-generically-possible) in the range $b\ge6$ used for extensions.

For an upper bound this count holds even without independence. If the first family has rank $a<p$ its dimension before orthogonality is $a(b+p-a)$ and the second family has dimension at most $q(b-a)$. The loss is $(p-a)(b-a-q)>0$. Interchange the families for the other rank drop. This argument also applies to the faces below six where only an upper bound is needed.

Call a tuple **general at its plane** if the transcendence degree of the map over $k(\Pi)$ is (2). For an orbit allowing slot scalings it suffices to have **one** such representative. This condition for the representative is independent of the chosen top pivot. In every top chart $f$ must be general over $k(\Pi)$ and the orthogonal factors, modulo their common ambiguity, general over $k(\Pi,f)$. This follows from the dimension bounds, without requiring that a change of pivot fix the function $f$. In particular the top labels are distinct. At fixed $C$, the matrix $Y/f$ vanishes to first order with a general leading matrix by [the last calculation of §2](STRICT-GRIDS.md#fixed-leading-coefficients). In a replacement with nonzero constant determinant, its first derivative is the nonzero linear form given by the cofactor matrix on that general leading matrix. Thus the corresponding label cannot be proportional to the pivot. Use the same argument in every top chart.

## 2. A face that loses height

For a general tuple at its plane with $b\ge l$ and $b\ge6$, take one projection or deletion leaving both ranks at least two. The result is general at its own plane and loses **at most one** order. In using this statement twice, a tuple already below the required cutoff need not be restricted further for purposes of generality.

By duality treat projection of a slot $i$. If that slot has nonzero value in $F_O$, choose a top pivot containing it. The marked face just forgets that row of the orthogonal data. This is dominant on factors with the new fixed leading matrix by completion of independent lists. The determinant $f$ stays fixed, so the resulting tuple is general at its plane.

Now suppose the slot vanishes at $O$. All maximal minors containing it vanish there. Its vanishing order as a section is exactly one, by the first coefficient calculation above in a pivot not containing it. It is nowhere zero on the affine curve. The saturated projection therefore quotients $F$ by $\mathcal O(O)$, with the original section coming from the standard inclusion of $\mathcal O$. The new rank is $p-1$ and the new determinant is $\mathcal O((b-1)O)$. The other columns generate the quotient. Write $J'$ for the kernel bundle of the resulting $l-1$ columns.

Here is a fibre bound that also takes care of a constrained plane at infinity. Forgetting the $i$-th coordinate identifies $J$ with a subsheaf $I\subset J'$ having quotient of length one at $O$. Indeed a relation on the remaining columns of the saturated quotient gives a section of $\mathcal O(O)$, and lifting the relation requires this section to be in $\mathcal O$. The index is also immediate from the determinant degrees. On fibres the old kernel plane contains $e_i$. Its image $H$ after forgetting $i$ has dimension $q-1$ and is determined by $\Pi$. Thus
$$
              I=\{s\in J':s(O)\in H\}.
$$
The new kernel plane contains $H$ and has dimension $q$, so for fixed $\Pi$ it varies in a space of dimension at most $p-1$. Indeed the choice is one line in a space of dimension $p$.

Given the child map and $\Pi$, the old kernel is a graph over $I$ in the omitted coordinate. Its only possible freedom is a homomorphism $I\to\mathcal O$. One has $H^0(I)=H^0(J)=0$. A constant relation in the original columns, written in the pivot frame and restricted after multiplying by $f$ to the pivot zeros, gives a dependence of the second factor list. Independence rules this out, including the case supported only on the pivot by generic independence of the pivot itself. Thus by genus one duality and Riemann–Roch $h^0(I^\vee)=b$. Consequently
$$
 \begin{aligned}
   d(p,q,b)&\le (p-1)+d(p-1,q,b-1)+b\\
            &= d(p,q,b).
 \end{aligned}
$$
Every bound is attained. In particular the new map has maximal transcendence degree even over the two plane values together, hence also over its own plane. This proves the assertion. For deletion apply the same proof to the complementary map, which has the same dimension count.

## 3. Generality of the prescribed rows

We may use the [coloured model over the building](DETERMINANT-SYMBOLS.md#4-bounding-the-target-and-both-moves) with a finite chain. No uniform bound on the twist will be needed. On each simplex the allowed bundles before twisting lie between $B(-O)$ and $B$ for a fixed largest bundle $B$. Choose the flag columns independently on the vertex orbits with the common twist $NO$, for $N$ sufficiently large. On an individual simplex the variables are independent by colour, including the different marks at one vertex. Use generic coefficients over $k$. The finitely many ordinary affine incidence conditions hold by the [first-jet argument](DETERMINANT-SYMBOLS.md#1-rows-and-moves).

Every individual term of $*v=D L_2$ projects by **three** of these columns, then keeps $n$ others. Denote the projected columns by $V_1,V_2,V_3$ and the remaining list by $M$. They are sections in a common rank-$m$ bundle $B'=B(NO)$. We show that the induced rank-$(n-2)$ map is general at its plane.

### Lattices for the projected and retained columns

Let $G$ have the affine frame of $B'$ and the lattice at $O$ generated by all $3+n$ columns. On the affine curve the columns generate fibrewise by the tests. Let $S$ be the saturation in $G$ of the three projected columns. On the affine curve these are a basis of $S$. We have
$$
      B'(-O)\subset G\subset B',\qquad
      \mathcal O^3\subset S\subset\mathcal O(O)^3                     \tag{3}
$$
where the second comparison uses the coordinates of the three original columns. To see the first assertion, fix general allowed values at $O$ of all columns in the $B'$ frame. Their first coefficients are arbitrary since the allowed lattices contain $B'(-O)$ and $N$ is large. From the kernel of the values to their cokernel the resulting first-coefficient map is generally surjective since there are at least $m$ columns. This gives the first inclusion by local elimination. For the three projected columns alone the corresponding map is generally injective. Hence in $B'$ their saturation requires at most one inverse power of the uniformizer. This proves the second assertion. The two open conditions hold simultaneously.

Write $V:S\to G$ for the inclusion and form
$$
       F=G/S,\qquad J=\ker(\mathcal O^n\xrightarrow{\ \pi M\ }F),
                 \qquad \pi:G\to F .
$$
The retained columns generate $F$, and this is exactly the lattice at $O$ of the projected configuration. Its determinant is $\mathcal O(bO)$, with $b$ arbitrarily large as $N$ increases by (3). Set $p=n-2,\ q=2$. In particular $b\ge n+2$ can be imposed.

### The infinitesimal calculation

At this general assignment allow the variations
$$
 \mathcal D=\big(\operatorname{Hom}(S,G)\oplus G^n\big)(-O).
$$
Every global section is allowed. Restrict its first component to the three given generators of $S$ and use (3). The changes lie in $B'(-O)$, hence in all the original section spaces. They preserve the quotient plane at $O$. In computing their differential one can keep the abstract bundles $G,S$ fixed and vary the injection and the retained sections. Indeed the variations vanish on the fibre at $O$ in these bundles, so generation of $G$ and the subbundle condition on $V$ persist, and the original three generators give the same saturation in the varied inclusion.

The infinitesimal change of the map to the Grassmannian lies in $\operatorname{Hom}(J,F)(-O)$. Locally this sends a relation $x\in J$ to the class of $\dot M x-\dot V a$ in $F$, where $V a=Mx$, up to overall tangent sign. It is surjective as a sheaf map by local splitting. With kernel $\mathcal K$ there are exact sequences
$$
\begin{aligned}
 0&\to\mathcal K\to\mathcal D\to\operatorname{Hom}(J,F)(-O)\to0,\\
 0&\to\operatorname{Hom}(F,S)(-O)\to
       (\operatorname{End}G\oplus S^n)(-O)\to\mathcal K\to0 .
\end{aligned}                                                       \tag{4}
$$
In the second line send $(P,T)$ to $(PV,PM+VT)$. For a variation in the kernel first extend $\dot V$ locally to $P$. The residual $\pi(\dot M-PM)$ vanishes on $J$, so factors through $F$. Lift this endomorphism to a correction of $P$ killing $S$. The remaining difference lies in $S^n$. The ambiguity is exactly $(V\alpha\pi,-\alpha\pi M)$ for $\alpha:F\to S$, with the common twist as in (4).

By duality on the elliptic curve, $H^1(\mathcal K)^\vee$ consists of
$$
      \Phi\in H^0(\operatorname{End}G(O)),\qquad
      \beta\in H^0(\operatorname{Hom}(S,\mathcal O^n)(O)),
      \qquad \pi(\Phi V-M\beta)=0 .
$$
This follows by pairing against $\alpha$ in (4). In the original column coordinates it implies
$$
      \Phi V_j=\sum_i M_i\beta_{ij}+\sum_{a=1}^3 V_a C_{aj},
      \qquad
      \Phi\in H^0(\operatorname{End}B(2O)),\
      \beta_{ij}\in k,\quad C_{aj}\in L_2 .                          \tag{5}
$$
Here $L_2$ means the functions with poles through order two. Indeed (3) bounds the endomorphism by two in the $B'$ frame. Restricting $\beta$ to $\mathcal O^3$ gives entries in $L_1=k$, and the difference takes values in $S(O)\subset\mathcal O(2O)^3$.

**Only scalars survive.** Work in the larger fixed spaces on the right of (5). They are independent of $N$. The equalities are linear in the unknowns, so it suffices to specialize the columns at finitely many affine points to force only scalar solutions. Choose finitely many points detecting sections of $\operatorname{End}B(2O)$ modulo pointwise scalars. This is possible by successive dimension reduction since a section scalar at every affine point is a scalar function times the identity. More explicitly, on the finite-dimensional quotient by such sections, a nonzero class has a nonscalar value at some unused point. There choose a vector whose image is not in its line, thereby cutting the dimension by at least one. Iterate. At each chosen point set $V_1$ to the chosen vector and all other columns to zero. Equation (5) forces $\Phi$ to be a scalar function times the identity. This function could a priori be in $L_2$, but for the **actual** $\Phi\in H^0(\operatorname{End}G(O))$ a scalar has only a simple pole allowed, hence is constant.

To make the specialization argument precise in the fixed larger spaces, retain all scalar functions $\psi\in L_2$ with $C=\psi I$ and $\beta=0$. After the first specializations subtract such a scalar solution. For each of the $3+n$ columns choose additional distinct affine points detecting $L_2$ and set only that column nonzero there. Then all coefficients in the remaining equations vanish. These prescriptions are possible for all sufficiently large $N$ by section interpolation in the fixed bundles, independently of any incidence conditions. The minimum kernel dimension in the fixed spaces is therefore $\dim L_2$, attained on an open. At the general assignment apply the actual scalar bound just noted. This gives $h^1(\mathcal K)=1$.

Finally $H^1(\operatorname{Hom}(J,F)(-O))=0$. Its dual consists of maps $F\to J(O)$, which compose with $G\to F$ and $J(O)\subset\mathcal O(O)^n$ to give zero because $G^\vee(O)\subset B^\vee((2-N)O)$ has no sections for large $N$. The tangent target therefore has dimension $nb-pq$ by Riemann–Roch. By (4) the image of the allowed variations has dimension at least $nb-pq-1$. These variations keep $\Pi$ fixed. At a general point in characteristic zero the rank of the differential on the kernel of the plane differential is the relative transcendence degree of the map data over the plane data. This follows by subtracting the ranks for the two nested function fields, or by using the coefficients of the normalized minors on an open pivot chart. The tangent calculation uses the same differential, since a variation of the quotient map is determined by its induced homomorphism on the kernel in every fibre. The upper bound (2) forces equality. This proves generality for each of the finitely many prescribed terms. Complementation gives it for $v$.

## 4. Preserving generality throughout a pass

At the largest remaining height $b\ge n+2$ work over the transcendental extension. Use the actual simultaneous cycle before the global projection. The marked construction for a top determinant $f$ uses rectangles of total size at most $n+2$. At an interior rectangle require a representative with $f$ general over the leading data and its factors general over those data and $f$, modulo the common pointwise ambiguity. For rank or corank one use the very same chart (2) of [strict descent](STRICT-GRIDS.md#1-the-extension-spaces). On an axis use the list modulo translation, with general coordinates over $k(f)$ up to that normalization and slot units. The pivot label is always normalized by its leading coefficient. These conditions follow for the starting terms from §§1 and 3.

- **Marked restrictions.** Forgetting a row or column preserves generality by completion in the orthogonal complement. On an axis one can include the common pointwise factor as a general independent variable in a lift of the coordinates, then take the quotient after restriction. Passing to a smaller list of leading coefficients can only increase the relative transcendence degree up to the same chart bound. The condition holds in any new top chart of a tuple with both ranks at least two by §1. The dimension computation uses $b\ge p+q$ throughout.
- **Extensions.** At a fixed pivot the space of candidate columns of strictly lower replacement orders is linear. Choose a general point over the field of all the finitely many old data, including any transport between representatives. In each old rectangle the new factor is now general in the orthogonal complement. Completion is dominant and the enlarged leading matrix only appends zeros, so the resulting rectangle is general at its plane. This works even if the same column is required in several extensions. The change to another top pivot gives a linear isomorphism of extension spaces as in [the tie calculation](STRICT-GRIDS.md#3-compatible-open-conditions-and-ties). The order and affine conditions hold by [strict descent §2](STRICT-GRIDS.md#2-why-the-affine-tests-are-generically-possible). Use transposition for the other direction.
- **The axis turn.** The axis cycle bounds by the [residue equation](DETERMINANT-LINKS.md#2-the-obstruction-and-its-inverse-construction). Use the chain retraction of [strict descent §4](STRICT-GRIDS.md#4-clearing-the-entire-top-order), with good now meaning general over $k(f)$ in the translation quotient. Such lists are hereditary. Relative to a fixed first entry, generality is just generality of the remaining torus coordinates. A new point general over all entries in a finite system gives a common cone. In constructing the retraction one only needs the finite collection of orbits in one bounding chain and their faces. Thus the bounding chain used on return has general lists, with the same boundary. These choices do not require a set of representatives with simultaneous scalings on the group complex.

These operations control all marked steps including the lifts on the return trip. In a full mixed boundary there are also faces not retaining the chosen pivot. Apply §2 to the two operations on each resulting rank-three grid. They are projection and deletion with both ranks still at least two. If the intermediate height has already fallen below $n+2$, its next face is below that cutoff as well. Otherwise §2 applies again. Thus **every** term of height at least $n+2$ carried forward is general at its plane, including those introduced at smaller orders. Each collected orbit needs just one such representative, even if its other occurrences have different slot scalings.

By [strict descent §4](STRICT-GRIDS.md#4-clearing-the-entire-top-order) all top labels clear in finitely many steps. No fresh top labels are needed. The condition on residues is preserved by mixed subtraction, as are both outgoing equations. Induct on the largest height until at most $n+1$ remains. There is no infinite intersection argument over the ground field. Only finitely many choices are needed in each pass and there are finitely many passes.

## 5. Returning to the original input

The resulting identity involves finitely many data over the extension. Include the flag sections, actual representatives of the mixed grids, their projected and deleted faces, all frame and slot identifications needed for cancellation, and the remaining low chain. These data descend to a finitely generated $k$-algebra inside the extension. Indeed all affine functions can be expressed in a fixed affine presentation over $k$, using finitely many coefficients. Include inverses of slot units, inverse frame matrices, and splitting maps for the projections as needed. All identities and the list of matched incidences persist. Impose nonvanishing of the finitely many leading coefficients for fixed pole orders and of the open affine tests. For example, nonvanishing on the affine curve of a list of functions can be witnessed by a unit-ideal combination, and simple zeros by applying that test to the function and its derivative against an invariant differential. Equivalently use the nonempty opens of the fixed linear systems. After localization there is a $k$-point by the Nullstellensatz. Extra coincidences upon specialization preserve identities on orbit chains. No upper pole bound on a retained term increases. This proves (1) with some valid markings on the chosen group representative.

Changing the marked group representative of the same class changes $v$ by a mixed boundary by the [flag comparison](STAR-DUALITY.md#1-stable-maps-on-group-cycles). This also holds if one starts in the coloured model over the building, by forgetting the lattice data into the free model and using the comparison there. Equivalently use the free acyclic coloured model over the whole building for both assignments. Hence (1) holds for the original target. On the elliptic signed part apply $(1-\iota)(1-*)/4$ on output and $(1-\iota)(1+*)/4$ on input. Both involutions preserve height.

For an effective implementation one can enumerate actual mixed columns of increasing complexity over $\overline{\mathbb Q}$ and solve on the full union of rows of height **above** $n+1$ touched so far or in the target. Each finite step includes all new rows there. The existence proof ensures that this search stops. Keep the actual residual from its solution. No claim is made about the length of the search.

**What this leaves.** For the prescribed pure degree-four weight-two class over $\overline{\mathbb Q}$ use the [two-plane and low-order projection](DUAL-CONES.md#1-the-new-test) on the resulting residual and every proposed column. The target now has support only at maximum order five. Its individual labels can be of different orders and can generate the full elliptic field. A certificate must still cancel exterior rows of **every** retained order. [Local generation](DETERMINANT-LINKS.md) alone can move this residual back up in height. It does not show that the descent of those new terms returns zero. This last assertion of simultaneous generation for the prepared targets, and the [all-field conjecture](FIRST-ORBIT.md#4-a-universal-test), remain open.

## 6. Differential checks

Run

~~~sh
python3 -IB roadmap/grid_tangents.py
~~~

The [calculation](grid_tangents.py) uses $y^2=x^3+17$. For the group term take seven independent columns of five entries in $L_4$ and project by the first three. For the grid take eight columns, the first five in $L_4$ and the remaining three in $L_3$, and project by the first two. Thus at infinity the grid has a pivot basis and three vanishing columns. Differentiate all the maximal minors by cofactors. Use all coefficients in the elliptic pole basis for the full differential and the highest one in each minor for the leading differential. Subtracting their ranks accounts for the fixed plane and also removes common scaling. The leading rank is computed over $\mathbb Q$. For the full rank the script uses a lower bound modulo $2^{31}-1$ that attains the stated dimension after subtraction.

| Configuration | Height | Leading rank | Relative rank |
|---|---:|---:|---:|
| Project three of seven | 20 | 5 | 75 |
| Grid | 20 | 1 | 110 |
| Project pivot, delete outside | 20 | 1 | 75 |
| Project outside, delete pivot | 19 | 1 | 71 |
| Project and delete distinct pivot slots | 19 | 3 | 71 |
| Project and delete distinct outside slots | 19 | 3 | 71 |

These examples test the dimension calculation, including both a fixed and a varying plane after a drop. They do not test a conjectural filling at height five.
