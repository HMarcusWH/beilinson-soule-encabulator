# An additive flag test in two consecutive ranks

26 December 2026 · Research proof for review · [First failure](FIRST-ORBIT.md) · [Applying the test to trees](ACTIVE-CUBES.md) · [Plan](EXECUTION.md)

Let $k$ be algebraically closed, $C/k$ a smooth connected projective curve with point $O$, $F=k(C)$ and $A=k[C-O]$. Use rational coefficients. Fix $n\ge 2q\ge4$.

**Result.** In the [one-place test](FIRST-ORBIT.md#4-a-universal-test) one may discard **every decomposable chamber column**. Keep just two kinds of row. They are the indecomposable panels of rank $n+2$ and the indecomposable chambers of rank $n+1$, the latter with their affine projective module recorded. A column has at most $n+2$ nonzero entries. Section 4 specifies exactly when a face contributes to the second set of rows. This tests the primitive on the original input. We do not assert that a solution gives an ordinary filling of comparable size.

## 1. Adding actual lattice diagrams

In degree $p$ take diagrams of bundles
$$
            B_0\supseteq B_1\supseteq\cdots\supseteq B_p
                             \supseteq B_0(-O).                       \tag{1}
$$
Include arbitrary determinant and rank, and use the inclusions inside the common generic fibre. Maps preserve every lattice. Faces delete a position, degeneracies repeat a position. Direct sum makes this a simplicial additive category $\mathcal E_\bullet$ with the split exact structures. Morphisms have finite dimension over $k$, being contained in the morphisms of the first bundle. Idempotents split by taking their images and complements at each step. Thus Krull–Schmidt applies.

Take the normalized rational chains $\mathcal D$ of its levelwise split Grothendieck group. In concrete terms take **one generator per indecomposable strict diagram**, where strict means that each change from $B_{i-1}$ to $B_i$ is nonzero. The last inclusion of (1) can be equality. Use deletion with sign $(-1)^i$ starting at zero, splitting the resulting diagram into indecomposables, counting multiplicities and dropping any summand with a repeated consecutive bundle. The differential squares to zero by simplicial identities. In particular a direct sum of diagrams gives their sum. Tensoring by a line is not imposed as an identification in this complex. [The twist quotient](PICARD-FLAGS.md) gives a separate test allowing degree-zero identifications.

Write $\mathcal D_{\le r}$ for the subcomplex through rank $r$. A diagram of degree $p$ can contribute only in ranks at least $p$ since the total length at $O$ is at most the rank. Every ordinary orbit simplex in size $r$ gives a chain in $\mathcal D_{\le r}$. Normalize the actual lattices by determinant valuation in $[0,r-1]$, order by increasing valuation and glue to the standard module off $O$. Then (1) holds. This commutes with faces by the same normalization on each vertex. Write $a_r$ for the chain map. Stabilizing by constant lines does not affect its positive-degree values with this normalization.

## 2. Why a boundary still detects the primitive

Assume [the lower-weight hypothesis](FIRST-ORBIT.md#1-removing-constants-at-the-spectrum-level) over $k,F$. For $q=2$ this holds unconditionally. For any group input $x\in H_n(\mathrm{GL}_r(A))$ let $e_r(x)$ denote its ordinary building orbit class. Then
$$
       [a_r e_r(x)]=0\text{ in } H_n(\mathcal D)
           \ \Longrightarrow\
       p(x)_F^{(q)}\in\operatorname{im}K_n^{(q)}(k),                \tag{2}
$$
where $p(x)$ means stable primitive projection.

Here is the comparison. Rationalize all spectra. Use the same scalar extension as in [FIRST-ORBIT §§1–2](FIRST-ORBIT.md#2-a-detection-lemma-for-actions),
$$
 R=K(k),\qquad \overline M=M\otimes_R^{\mathbf L}H\mathbb Q .
$$
There is a simplicial map
$$
                \overline{KH(\mathcal E_\bullet)}
                                    \longrightarrow \overline{K(F)}
$$
induced by the generic fibre and forgetting the lattices. On the right the diagram is constant. On the left each level is naturally concentrated in homotopy degree zero, with group the rational split Grothendieck group used in §1. Indeed filter the additive category by the full subcategories of summands of finite sums of a fixed finite list. Each is the category of projectives over the finite-dimensional endomorphism algebra of the sum of the list. Use [the nil-invariance and Morita calculation](ORBIT.md#1-the-cellular-diagram). Before scalar extension these give one copy of $R$ per indecomposable type in the list and its summands, with basis in degree zero given by the indecomposable projectives. More explicitly use the types occurring in the decomposition of the sum. Passage to the semisimple quotient preserves these projective generators. Filtered union gives the assertion because the finite diagrams in the split $K$ construction, also after adjoining polynomial simplex variables and splitting idempotents, occur at finite stages. Extension of scalars commutes with those colimits. There is no need to identify the semisimple factors compatibly with the faces. Functorial degree-zero truncation identifies the whole diagram after scalar extension, so its realization has homotopy groups $H_*(\mathcal D)$.

Map the groupoid of simplices in the action building into the isomorphisms of (1) by the normalized lattices. On arrows use the given matrices. The generic composite on its rational suspension spectrum, through group completion, homotopy $K$-theory and scalar extension, is the stable representation map followed by $K(F)\to\overline{K(F)}$, as in [ORBIT §1](ORBIT.md#1-the-cellular-diagram). The realization of the source computes group homology by contractibility. On the middle degree-zero groups the map takes an orbit simplex to its class in the split Grothendieck group, precisely $a_r$. Thus a boundary kills the primitive image after scalar extension. The [kernel calculation](FIRST-ORBIT.md#1-removing-constants-at-the-spectrum-level), with Adams projection by interpolation on $K_n(F)$, proves (2). The projection to weight $q$ is performed on the generic class. No Adams operation on individual indecomposable flags is assumed.

## 3. The last two ranks

We use two elementary facts about $\mathcal D$.

**Low ranks.** $H_n(\mathcal D_{\le n})=0$. In degree $n$ only rank $n$ occurs. Every step has length one and $B_n=B_0(-O)$. Suppose a nonzero cycle exists and choose an initial degree $\deg B_0$ maximal on its finite support. Dropping the last position leaves an indecomposable diagram because the omitted endpoint is forced by the first lattice. It is recovered uniquely and has total change $n-1$. An interior deletion has total change $n$ if its rank-$n$ term survives. A first deletion giving the chosen face would start at a larger degree. No other last deletion can cancel it. This proves the assertion.

**One rank at a time.** Put $\mathcal G_r=\mathcal D_{\le r}/\mathcal D_{\le r-1}$. It is the relative complex of actual lattice flags modulo split flags, summed over affine module types, and its homology agrees with that for reduced buildings:
$$
 H_j(\mathcal G_r)=
 \bigoplus_{[P]} H_j(Y(P),Z(P)),                                \tag{3}
$$
where $P$ ranges over rank-$r$ projective $A$-modules, $Y(P)$ is the reduced building modulo $\operatorname{Aut}_A(P)$, and $Z(P)$ its subcomplex of flags decomposing into at least two summands. In particular $\mathcal G_r$ has no homology above $r-1$.

Indeed fix $P$ and its generic frame. Before imposing direct sums, actual diagrams with that affine module are tuples of lattices between a lattice and its uniformizer multiple, modulo $\operatorname{Aut}_A(P)$. Every splitting gives splittings at all faces. Modulo lower ranks precisely the decomposable flags are killed. This proves the description by relative actual chains. Project actual to reduced vertices with the indicated orientation, dropping degenerate simplices, and use the normalization of §1 as a section. Automorphisms have constant determinant. Both operations preserve the split loci since multiplying any lattice by a uniformizer power preserves a simultaneous splitting.

For detail on the homotopy, on each actual simplex take the interval from the intersection to the sum of all its lattices **and** their normalized representatives. These intervals are nested under faces. The [interval prism](LATTICE-INTERVALS.md#1-lattice-intervals) contracts each to its upper endpoint. Recursively fill the difference of the two chain maps minus the homotopy already taken on the boundary, starting in degree zero. Use the prism with the least nonnegative length bound for that interval. This is equivariant. On a split tuple the prism and all face homotopies preserve its specific splitting, since sums, intersections and uniformizer powers do, and a face retains that same splitting. This proves (3) on the quotient pairs.

By the two facts, projection gives an injection
$$
 H_n(\mathcal D_{\le n+1})\hookrightarrow H_n(\mathcal G_{n+1})
            \hookrightarrow \bigoplus_{[P]} C_n(Y(P),Z(P)).       \tag{4}
$$
The second injection uses the top dimension $n$ in (3). Thus cycles through rank $n+1$ can be compared on the literal indecomposable reduced chambers of that rank, with all affine types retained.

## 4. The matrix

Let $r=n+2$. Use only the following columns and rows.

- **Columns.** The indecomposable chambers in $Y_r$ for the free affine module.
- **First rows.** The indecomposable panels in the same $Y_r$.
- **Second rows.** The indecomposable chambers of rank $r-1$ on all the modules in (4).

Take the signed faces of the chamber. If the panel remains indecomposable, give it with that sign to the first rows. Otherwise split it. Keep only a summand of rank $r-1$ if present. Project its tuple to a reduced simplex, dropping repetitions and accounting for the orientation of the resulting simplex in its module. Give it to the second rows.

Equivalently the panel has one double step in the cyclic list of step dimensions. A split panel contributes exactly when it has an indecomposable rank-$(r-1)$ block and a line, and the change of that line occurs at the **double step**. Indeed subtracting the one line change must leave every cyclic step of size one. This includes the gap across the start of the period. If the line takes an ordinary single step, the other block has repeated reduced vertices. Each deletion contributes at most one row. At positive genus [the two evaluations](FLAG-INCIDENCE.md) give the entire finite list of marked incidences at each lower row.

For $x\in H_n(\mathrm{GL}_{n+1}(A))$ stabilizing to a pure weight-$q$ primitive $u$, let $z=e_{n+1}(x)$ with its actual top coefficients. Set the first target to zero, and the second to the indecomposable part of $z$ in the free-module component, zero elsewhere. The test asks for a **finite rational combination** of the columns equal to this target. It also applies on the elliptic two-sign inputs by [the replacement with the same orbit](EXTERIOR-MAPS.md#3-elliptic-curves-and-double-covers).

**Proof.** If the stabilized cycle bounds in $Y_r$, apply $a_r$ to a chamber filling. Its boundary is $a_{r-1}z$. Its decomposable chamber terms land in $\mathcal D_{\le r-1}$. Their boundary projects to zero on the rows in (4), since it comes from a boundary in top reduced dimension. Removing those terms therefore gives a solution, with the first rows still zero.

Conversely apply $a_r$ to a proposed solution $M$. The first rows say that $\partial a_r M$ lies in $\mathcal D_{\le r-1}$, since every rank-$r$ face here uses the same normalization. The second rows are exactly equality in (4) with $a_{r-1}z$. Thus $\partial a_r M-a_{r-1}z$ bounds through rank $r-1$, giving $[a_{r-1}z]=0$ in $\mathcal D$. Under the hypothesis of §2 the generic primitive is constant. It then lifts from the constants over $A$ by [weight localization](FIRST-ORBIT.md#3-sharp-size-and-stabilization). Such a primitive has zero stable orbit image, proving the converse under that hypothesis.

In particular the test for the elliptic primitive is equivalent to its vanishing. These implications do not express a cost bound for the lower-rank correction.

## 5. All weights and the dilation equation

**Universal test.** Quantify §4 over exactly the pointed curves, positive weights, degrees $n\ge2q\ge4$ and pure lifts in [FIRST-ORBIT §4](FIRST-ORBIT.md#4-a-universal-test). Then solvability of the two sets of rows is equivalent to full rational Beilinson–Soulé vanishing over fields. No lower-weight hypothesis enters the list of tests.

Full vanishing makes the stabilized orbit bound, so §4 gives solutions. For a failure choose a characteristic, the least failing weight in it, a failing $n$, then the least transcendence degree for that pair. The [first-failure argument](FIRST-ORBIT.md#4-a-universal-test) gives an input with the lower weights vanishing, zero constants in this degree and nonzero generic primitive. Equation (2) forbids a solution. This includes negative motivic degrees, since the argument takes every $n\ge2q$, and weight one is already known.

Here is also the precise link to [the law on a single curve](PRIMITIVE-LAWS.md#5-one-curve-and-one-equation-per-class). Assume lower-weight vanishing in this characteristic. Take the generic value $x$ on the normalization $C$ in that test, **before** extension to the universal field, and $n=2q$. It lifts uniquely in weight $q$ to the punctured curve by localization, and hence admits a pure group lift by stability. The individual arguments in §§1–4 work over this larger algebraically closed constant field as well. If the two row equations admit a finite solution then $x$ is constant by (2). Hence $y=-x$ solves $(\sigma-2)y=x$ because $\sigma$ fixes constants. Conversely solvability of the dilation equation forces the law to vanish by [PRIMITIVE-LAWS §5](PRIMITIVE-LAWS.md#5-one-curve-and-one-equation-per-class), giving the zero stable primitive and thus a solution of the two rows.

This identifies a finite witness to seek. It does not construct such a witness for an arbitrary curve. In particular the first-failure argument must still include negative degrees if using the lower-weight hypothesis here.
