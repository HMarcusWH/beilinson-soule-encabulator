# Bounded chain maps and slope reduction below top dimension

26 December 2026 · Research proof for review · [Slope argument for chambers](HN.md) · [Cofinal tests](COFINAL-FILLINGS.md) · [Exterior maps](EXTERIOR-MAPS.md)

Let $(C,O)$ be a smooth connected projective pointed curve of genus $g$ over an algebraically closed field $k$. Use the ordinary type-preserving building quotient $Y_r$ of [FIRST-ORBIT](FIRST-ORBIT.md). A lattice at $O$ is glued to the standard module off $O$. Multiplying by the uniformizer $\pi$ twists the bundle by $-O$. A reduced vertex is a homothety class. Normalize its degree into $[0,r-1]$. On each simplex the normalized lattices form a decreasing chain in order of decreasing degree, with last lattice containing $\pi$ times the first. Indeed any two adjacent lattices have comparable representatives between a lattice and its $\pi$-multiple and their degree residues determine the order. The group $G_r=\mathrm{GL}_r(k[C-O])$ preserves actual degrees.

**Result.** In any chain dimension one can replace a filling of a fixed boundary by one in a fixed slope range, with support increasing by at most a constant factor. In particular the cofinal threshold survives at the larger target ranks of the exterior maps. The replacement does not bound the original minimum independently of the field.

## 1. Lattice intervals

Work first with actual lattices. Use decreasing chains $D_0\supset\cdots\supset D_p\supseteq\pi D_0$, dropping degenerate simplices. Given finitely many lattices $L_i$, use the interval
$$
 I=\bigcap_i L_i\ \subseteq D\subseteq\ B=\sum_i L_i,\qquad
                  \pi^h B\subseteq I .
$$
For $0\le j\le h$ set $r_j(D)=D+\pi^jB$. These are simplicial maps from the interval to itself. For any simplex and $0\le a\le p$ the tuple
$$
  (r_j D_0,\ldots,r_j D_a,r_{j+1}D_a,\ldots,r_{j+1}D_p)
$$
is a simplex up to repetitions. It is nested and its last lattice contains $\pi r_j D_0$. With sign $(-1)^a$, summing over $a$ and $0\le j<h$ gives a prism $K$ with $\partial K+K\partial=1-r_0$ where $r_0$ is constant at $B$. Each $p$-simplex costs at most $h(p+1)$ terms. The construction commutes with simultaneous linear isomorphisms of the lattices.

Consequently any assignment of actual vertex lattices extends on a simplex to a chain map carried by its interval, provided the same vertex data restrict to faces. Use the given vertex images. In dimension $j>0$, apply the prism to the images of the signed boundary, a cycle with zero augmentation in degree zero. The face intervals are contained in this interval. If the vertex images already give an ordered simplex one can use it directly whenever its faces have been assigned the corresponding simplices. For a common $h\ge1$ throughout, the support per $j$-simplex is at most
$$
                   h^j j!(j+1)! .                                \tag{1}
$$
This follows by multiplying by $hj(j+1)$ at step $j$. For data defined up to simultaneous isomorphism on each simplex, perform the recursion using its actual tuple, including the subtuples on its faces, before taking orbits.

Finally pass to reduced lattices. A chain with homothetic endpoints projects to a degenerate simplex. Otherwise carry the sign of the permutation into the target type order. This is the ordinary oriented simplicial chain map, including when nonadjacent endpoints coincide after projection. Merely deleting tuples with a repeated class without handling orientations need not commute with the boundary.

## 2. The representation maps

At a normalized source lattice $D$ take $l$ direct copies and pad with a fixed standard lattice to the chosen rank. Take its $m$th exterior power as an actual lattice and pad to the target size. In a source simplex the resulting lattices are nested and the smallest contains $\pi^m$ times the largest. Thus §1 with $h=m$ gives an equivariant chain map on the buildings, equivariant for the prescribed group homomorphism. The use of normalized representatives is valid since the source determinants have zero valuation. This construction needs neither a common basis chosen over many simplices nor an ordering on the exterior sums in adjacent apartments.

It induces the representation map on ordinary orbit images from group homology. Indeed compose it with an augmentation-preserving chain map from a free resolution of the source into the source building chains. The composite into the target building chains is unique up to equivariant homotopy by freeness and contractibility, with the target action restricted through the homomorphism. Compare it to the composition through the target group resolution, then take coinvariants. One can uniformly choose the recursion by the prism. For ordinary stabilization alone one can also use direct inclusion of the normalized tuple with one fixed lattice appended.

The [replay](exterior_maps.py) runs on the coordinate chamber of source lattices with $j$ initial exponents $-1$ and the remaining exponents zero, $j=s-1,\ldots,0$. It checks the augmented boundary on every face, the interval condition on the prism simplices and the oriented reduction. The counts concern one apartment before arithmetic identifications.

    .venv/bin/python -B roadmap/exterior_maps.py --engine

| Source | Padded before exterior power | Copies | Exterior power | Target | Reduced terms |
|---:|---:|---:|---:|---:|---:|
| 5 | 5 | 1 | 1 | 10 | 1 |
| 5 | 5 | 1 | 2 | 10 | 11 |
| 4 | 8 | 2 | 2 | 30 | 8 |
| 4 | 8 | 1 | 3 | 56 | 6 |

## 3. A replacement in bounded width

Fix $B_0\ge0$. For every $j$ there is a chain map on $Y_r$ fixing the subcomplex of simplices with every vertex of width at most $B_0$, sending each $j$-simplex to at most $r^j j!(j+1)!$ simplices of uniformly bounded vertex widths. Width is the largest Harder–Narasimhan slope minus the smallest. We give one map in all dimensions.

**Cuts.** Repeat the slopes of each bundle $D$ by rank and write them in descending order as $\mu_i(D)$. Set
$$
 a=\max(1,2g-1),\qquad c=\max(B_0,a+2),\qquad
 d_i(D)=\max\{0,\lfloor\mu_i(D)-\mu_{i+1}(D)-c\rfloor\}
 \quad(1\le i<r).
$$
If $D(-O)\subset D'\subset D$ then $\mu_i(D)-1\le\mu_i(D')\le\mu_i(D)$ for every $i$. Indeed any injection sends the subbundle of slopes strictly above a threshold into the corresponding subbundle of the target, by vanishing of maps to the complementary quotient. Compare ranks for all thresholds. Thus corresponding gaps differ by at most one, as do the $d_i$.

On a simplex use every cut $i$ where some $d_i$ is positive. Each such gap at **every** vertex is at least $c$, hence greater than $a$. The chain admits a simultaneous direct sum splitting along all these cuts. Here are details. At its largest bundle the successive groups of slopes split by Serre duality, since for a higher piece $U$ and lower piece $V$
$$
 \operatorname{Ext}^1(V,U(-O))^\vee
   =\operatorname{Hom}(U,V\otimes\omega_C(O))=0
$$
and likewise without the twist. This also allows any fibre shear from a lower piece to a higher one to lift. Using bases of the graded pieces adapted to the flag of the chain, lift triangular changes of basis with identity on the graded pieces. The flag is then split, as in [HN §1](HN.md#1-separated-bundles-and-flags). All intermediate bundles inherit the splitting. Each block at an intermediate vertex lies between its original block and the twist by $-O$. Across the cuts the slopes therefore remain strictly separated and the prefix subbundles are exactly the canonical Harder–Narasimhan cuts there. The same argument applies to partial flags.

**Change of degrees.** At each vertex $D$, twist the blocks above cut $i$ by $-d_i(D)O$ for every chosen cut. Concretely a block containing index $u$ is multiplied by $\pi^{\sum_{i\ge u}d_i(D)}$. Denote the resulting actual lattice by $L(D)$. Its determinant away from $O$ is unchanged. The slopes within a block translate together, and each cut gap decreases by exactly $d_i(D)$, remaining positive. All resulting gaps are at most $c+1$, so
$$
                 w(L(D))\le (r-1)(c+1).
$$

**Compatibility.** The simultaneous splitting gives an identification of the original filtered chain with the direct sum of its canonical graded chains. Two such identifications differ by a simultaneous bundle isomorphism preserving the original chain and matching the blocks, hence matching all their new twists. On the common affine open this is one element of $G_r$. When passing to a face one may lose cuts. A lost cut has zero $d_i$ at every remaining vertex. The adjacent blocks on the face are twisted by identical amounts, so one may merge at that cut. The coarser splitting agrees up to simultaneous isomorphism with any chosen splitting for the face. This shows that the tuple of actual lattices restricts compatibly up to the **same** group element for the entire face. No equivariant choice of a splitting on the building is assumed.

**Bound and extension.** Between two vertices of the simplex the exponents on each block change by at most $r-1$. The original block lattices are nested within one step. Hence $\pi^r L(D)\subseteq L(D')$ for every ordered pair. For the sum and intersection of the tuple in §1 we can take $h=r$. Any intermediate lattice lies between $\pi^r L(D)$ and $\pi^{-r}L(D)$, so its vertex width is at most
$$
                        (r-1)(c+1)+2r.
$$
This follows by the same slope monotonicity, also after normalizing by a common twist for that vertex. Apply §1, retaining the original simplices wherever all $d_i$ vanish, including all their faces. The compatibility just proved gives a chain map on ordinary orbits. This proves the assertion. In particular a finite filling of a boundary in the fixed subcomplex maps to a filling of that exact boundary.

[Bounded equivariant chains](BOUNDED-BAR.md) extend the cuts to the rows of the stabilizer spectral sequence. This bounds representatives and relative chains in group homology.

## 4. Cofinal estimates in arbitrary stable size

Fix $n\ge4$, $r\ge n+2$ and a finite $n$-cycle $z$ of $Y_r$. Use precisely the parameters, model and lifts of [COFINAL-FILLINGS §§1 and 5](COFINAL-FILLINGS.md#5-selecting-a-single-sequence-without-exceptional-primes), with $b(s)$ now counting $(n+1)$-simplices in $Y_r$. Every finite specialization has a filling by stability in size $r$ and the finite-constant argument there. If the generic cycle bounds, one filling spreads with bounded support. If it does not, then for every lift of every sufficiently late prescribed specialization
$$
                          b(s)\gg_z\log M .
$$
Here $M$ is the arithmetic complexity parameter, unrelated to any target rank.

Indeed choose $B_0$ for the boundary uniformly over the model by global generation after twisting. By §3 a filling of size $m$ gives one of size at most $r^{n+1}(n+1)!(n+2)!\,m$ in fixed width. The bounded atlas of [COFINAL-FILLINGS §2](COFINAL-FILLINGS.md#2-a-fixed-collection-of-charts) works for partial flags, too. Each new simplex still has a fixed number of faces. The same partition into balanced blocks and the same polynomial obstruction per system therefore apply with a changed constant. The exponential bound on the height and degree in the support size, followed by the same parameter choice, proves the displayed lower bound. Thus an $o(\log M)$ subsequence suffices also for the [projected chains](EXTERIOR-MAPS.md#2-a-test-on-all-inputs). This does not give the required upper estimate.
