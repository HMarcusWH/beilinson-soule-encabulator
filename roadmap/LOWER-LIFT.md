# Every odd relative class lifts modulo translations

26 December 2026 · Research proof for review · [Fibre reduction](SWITCHES.md#4-the-remaining-group) · [Quadruples](DEFECT.md#3-quadruple-normal-form)

Work over $\overline{\mathbb Q}$ in the odd part of the ordinary translation quotient. Put $R=\mathbb Q[T]$ with $T=E(\overline{\mathbb Q})$, and $I=\ker(R\to\mathbb Q)$ the augmentation ideal. Let $\partial$ denote ordinary alternating deletion. All inputs have finite support.

**Result.** $H_3((D_2)_T)^-=0$. Every relative cycle of [SWITCHES (5)](SWITCHES.md#4-the-remaining-group) lifts to a cycle in $((D_3)_T)^-$. We give a terminating construction. First reduce to two tests, then show in §3 that both pass automatically on cycles. This leaves open which lifts come from absolute classes or bound in $\mathcal C_T$.

## 1. Reduce to the two kinds of marked rows

Lift the relative cycle as a four-chain as in [SWITCHES §4](SWITCHES.md#4-the-remaining-group). Compute its boundary $z$ with **all** lower faces. It is a three-cycle of defect at most two. We must decide whether $z$ bounds there. Use [DEFECT §§2–4](DEFECT.md#2-defects-one-and-two) with the following steps.

1. For a triple $T(a,b;S)$ containing neither root, cone the marks at a root and subtract the appropriate signed four-boundary to remove it. Only triples containing a root and terms of type $F$ are introduced. A double root causes no difficulty. Project all changes back to the odd quotient.
2. On the remaining triples with exactly one distinct marked root, solve the one-root part of $Bc$ from [DEFECT (4)](DEFECT.md#3-quadruple-normal-form) for this boundary. Use only quadruples $C(a,b;x,y)$. In each row with marked root $a$ and other marks $x,y$ the partner $b$ is identified with $x+y-b$. A column joins this row to the analogous row with marked root $b$. Thus the sum $s=x+y$ is preserved and the only changes to the first pair are interchange and reflection of each member in $s$. Also allow interchange of $x,y$. Only finitely many columns are reached from any row. Normalize to $s=0$ and impose the remaining finite translations $T[2]$ and odd inversion, with the permutation signs. Solve on the union of these finite sets. Section 3.1 proves consistency.
3. Subtract the full boundary of any solution. The remaining top terms have two distinct marked roots. By the triple identifications each is $D(a,b,x)=T(a,b;a,b,x)$ for any choice of two roots among those marks, with the sign of the displayed order. This space is $(\bigwedge^3 R)_T^-$, by sending $D$ to $[a]\wedge[b]\wedge[x]$. Denote the remaining vector by $w$.

To check necessity of using just the indicated columns in step 2, take a putative filling after step 1. Separate its leading part by root pair up to translation and average over each finite stabilizer. The deletion rows away from both roots are zero since they have no changes of root pair. The cone argument of [DEFECT §3](DEFECT.md#3-quadruple-normal-form) now reduces the leading chain to quadruples containing both roots by five-boundaries. Disjoint blocks with no prescribed one-root output can be omitted for step 2. They may contribute in step 3.

**Final test.** Check
$$
                   \partial w=0\quad\text{in }(\bigwedge^2R)_T^- .               \tag{1}
$$
This takes just a signed sum of differences, since $[a]\wedge[b]$ translates to $[0]\wedge[b-a]$. In particular nonzero two-torsion differences give zero. This condition is necessary and sufficient.

Indeed the freedom after step 2 is the image on two-root rows of quadruples satisfying the homogeneous one-root equations. By [VOLUME §2](VOLUME.md#2-quadruples-in-the-quotient) and expansion of the four signed choices, this image is precisely the span of
$$
     ([a]-[-a])\wedge([b]-[-b])\wedge([x]-[-x]).                         \tag{2}
$$
Any coincident or singleton orbit already gives zero. Section 2 identifies this span with the kernel in (1). Thus (1) is independent of every step 2 choice. Subtracting the full boundaries for (2) leaves an $F$ three-cycle. It contracts by the equivariant cone at its own label, since the $F$ differential in degrees three and four is $-\partial$ and the label is unique at two marks. This gives the desired correction.

## 2. Centered wedges exhaust the odd kernel

The following argument works for any abelian group $T$ divisible by two. First, the odd kernel in (1) is the image of $(\bigwedge^3 I)_T^-$. To see this use the two exact sequences
$$
 0\longrightarrow\bigwedge^j I\longrightarrow\bigwedge^j R
   \xrightarrow{\partial}\bigwedge^{j-1}I\longrightarrow0,\qquad j=2,3 ,
$$
which follow by splitting the augmentation as vector spaces. After coinvariants the possible kernel of $(\bigwedge^2 I)_T\to(\bigwedge^2 R)_T$ is supplied by $H_1(T,I)$. This group equals $H_2(T,\mathbb Q)=\bigwedge^2(T\otimes\mathbb Q)$ by the augmentation sequence and freeness of $R$. Inversion acts evenly there. This proves the assertion by right exactness and odd projection.

Use tensor coordinates in $\mathbb Q[T^3]_T$, the group algebra of the quotient by diagonal translation. Denote the three coordinate units by $X^a,Y^a,Z^a$, with $X^aY^aZ^a=1$. Put
$$
 s_X(a)=X^a-X^{-a},\qquad c_X(a)=X^a+X^{-a}
$$
and similarly in the other positions. Let $W$ be the **linear span** of $s_X(a)s_Y(b)s_Z(x)$. The image of $I^{\otimes3}$ is the ideal generated by $W$, since $X^{2a}-1=X^a s_X(a)$ and likewise in the other positions. We show that its entire odd part equals $W$.

Multiplication by any $c_X(u)$ preserves $W$ by the addition formula, and likewise in $Y,Z$. The even algebra is spanned by products of three $c$ factors or of two $s$ factors and one $c$ factor in different coordinates, by expanding the units and averaging inversion. It remains to show stability under $s_X(u)s_Y(v)$ and its permutations.

Let $C(u,v)=X^uY^v+X^{-u}Y^{-v}$. Choose $d$ with $2d=u-v$ and put $p=v+d$. Then
$$
 C(u,v)+C(v,u)=c_Z(p)\big(c_X(d)c_Y(d)-c_Z(d)\big).
$$
Expansion proves the identity even in the presence of torsion. Since $s_X(u)s_Y(v)=2C(u,v)-c_X(u)c_Y(v)$, the sum of this multiplier and the one with $u,v$ exchanged preserves $W$. Therefore, modulo $W$, the expression
$$
        s_X(a)s_Y(b)s_Z(x)s_X(u)s_Y(v)
$$
is antisymmetric in $u,v$ and symmetric in $a,u$. These two transpositions satisfy the braid relation. The two words of length three in that relation give opposite signs, so the expression vanishes over $\mathbb Q$. This proves stability. Odd projection of an ideal generated by odd vectors uses only even multipliers, proving the claim. Passing to the alternating quotient gives exactly (2).

**Construction.** After the finite tests pass one may enumerate finite lists of regular triples and solve for (2) over the rationals, retaining all outside rows. A countable enumeration of the algebraic points and exact group operations suffice. Alternatively use only the subgroup generated by the current labels and their iterated halves, choosing one half for every group element as it is encountered. This gives a countable two-divisible subgroup after closure under the group operations. The signed pair check (1) is unchanged since differences that agree in $T$ agree in the subgroup. The proof guarantees a finite solution, so this search terminates on every passing input. No size bound is claimed.

## 3. Both tests always pass for cycles

We now prove that $H_3((D_2)_T)^-=0$. This proof uses only the signed cubical complex. It does not use any of the comparisons with field $K$-theory.

### 3.1. One marked root

Fix distinct marks $x,y$ of sum $s$ and roots $a,b$ outside the marks. First classify the two-cell $T(a,b;x,y)$. In the degree-two aligned extension $0\to\mathcal O\to D\to A\to0$, a subline of degree at least two would force splitting. The degree-one lines are the lifts of $A(-r)$ for $r=a,b$ by the kernel-section test. Each lift is unique by positive degree and saturated by nonsplitting. Its meeting divisor with the distinguished line is $[r]$.

If $a\ne b$, the two degree-one lines give an isomorphism $\mathcal O(a)\oplus\mathcal O(b)\to D$ by the nonzero determinant of degree zero. Endomorphisms are diagonal, and the flag at $x$ is mixed. For $a=b$, the bundle is a self-extension of $\mathcal O(a)$, nonsplit by uniqueness of the subline. Every endomorphism preserves this line, with equal diagonal scalars by nonsplitting. After subtracting the scalar, it factors through the quotient to the line by a constant map. A nonzero such map preserves no transverse flag. Thus the two-cell is simple in both cases. Neither mark meets a degree-one lifted line, so the defect is exactly two.

The [two-line inequality](DEFECT.md#1-defect-and-a-distinguished-orientation) now leaves two cases for another minimizing line.

- **One zero and no alignment.** For $A(-b)=\mathcal O(a)$ reverse $x,y$, with positive sign. The quotient sum becomes $b+s-a$ and the old distinguished line still meets this line at $b$, so the roots are $b,s-a$. The other choice gives $a,s-b$. This also works for $a=b$.
- **Two zeros and both aligned.** The line must be $A(-x-y)$ and needs no reversals. Twist by its inverse. The degree-one lines now have sums $s-b,s-a$, hence these are the two new roots including multiplicity.

Therefore the only identifications of these two-cells are exchange of roots, reflection of either in $s$, and the permutation sign on marks.

After step 1, write the one-root rows as $L(a,b)=T(a,b;a,x,y)$, suppressing $x,y$. The triple relation gives $L(a,b)=L(a,s-b)$. Modulo the two-root terms, the boundary of $C(a,b;x,y)$ imposes $L(a,b)=L(b,a)$ when $a\ne b$, tautologically at equality. Thus the quotient of one-root rows by these columns is exactly the signed space of the preceding two-cells, via minus deletion of $a$. Indeed every other face drops defect, and a two-root triple has no two-cell face of defect two. The identifications agree before translation and inversion, hence after taking the indicated quotients. The differential of a three-cycle is zero, so its one-root output belongs to the column span. This proves that step 2 succeeds.

### 3.2. Two marked roots

In the order $D(a,b,c)=T(a,b;a,b,c)$ one has
$$
 dD(a,b,c)=F(b+c-a;b,c)-F(a+c-b;a,c)+F(a+b-c;a,b).
$$
Indeed deleting $a$ leaves a common root $b$. Orient along $\mathcal O(a)$ by reversing $c$, obtaining the negative of the first $F$ before the deletion sign. The second deletion works the same way. Deleting $c$ leaves a split flagged bundle with the two coordinate flags. The only nonsplit modification is at $c$.

On $F(t;x,y)$ use the linear functional with values in the odd part of $R$
$$
                       [y-t]-[x-t]
$$
where brackets on the right are taken modulo $[-u]=-[u]$. This is translation invariant, respects the odd projection and kills $F$ three-boundaries by telescoping. The displayed $dD$ therefore has value
$$
 -2\big([c-b]-[c-a]+[b-a]\big).
$$
The pair map $[u]\wedge[v]\mapsto[v-u]$ is an isomorphism from $(\bigwedge^2R)_T^-$ to this odd space, with inverse $[w]\mapsto[0]\wedge[w]$. As the remaining three-chain $w$ plus its lower terms is closed, (1) follows. This proves the claimed vanishing and the unconditional lower lift in this quotient.

As a sign and rank check, [test_odd_lower_lift](../tests/test_plan.py) compares (2) to the odd kernel in (1) on cyclic groups of orders 7, 9 and 11 and on $(\mathbb Z/3)^2$ by finite averaging. Run the tests with the repository's Python environment.

    .venv/bin/python -B tests/test_plan.py
