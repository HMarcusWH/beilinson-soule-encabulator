# Local closure for finite abelian groups

[Edge and invariant models](W3.md#71-the-edge-model) · [Free-rank induction](LOCAL.md) · [Exact checks](w3_finite.py)

**Theorem.** For a finite abelian group $A$, the valid columns $\varepsilon(q)$ span the rational edge kernel $K(A)$ unless $A=C_3$. For $C_3$ there are no valid tuples and $\dim K(C_3)=1$.

There are two issues. First we lift cycles from a free abelian group, which gives a spanning family that may contain invalid tuples. Then we show that a functional killing all valid tuples must kill the invalid ones too. The lifting step for a cyclic group uses only [the theorem for $\mathbb Z$](W3.md#73-theorem-l-holds-for-amathbb-z). For a noncyclic group it uses [the free-rank theorem](LOCAL.md) **only with trivial torsion base**, whose initial kernel is zero. This avoids any dependence on the present finite theorem.

## 1. Lifting the kernel

For a label group $D$ write $[a,b,c]$ for the group-ring basis of $\mathbb Q[D^3]$. Use the [invariant description](W3.md#72-the-invariant-form) of $K(D)$. The two involutions
$$
 \sigma(a,b,c)=(c-a,b,c),\qquad \tau(a,b,c)=(a,c-b,c)
$$
generate a group of order at most four. The kernel consists of invariant elements with vanishing marginals along the first and third coordinate subgroups. A marginal along $U$ is the pushforward to $D^3/U$, adding coefficients on each coset. By invariance the same condition can be imposed on all five subgroups
$$
 U=\{(a,0,0)\},\qquad V_{ij}=\{(ib,jb,b)\},\quad i,j\in\{0,1\}.
$$
Indeed $U$ is preserved and the four $V_{ij}$ are permuted. The invariant identification commutes with group homomorphisms. An edge contributes $(v_Y-v_X)\otimes v_X$ on its sum line, and an edge that collapses pushes to zero.

Take a surjection $\pi:L\to A$ from a finitely generated free abelian group. We claim $K(L)\to K(A)$ is surjective. Extend scalars to $\mathbb C$. At a character $\chi=(\alpha,\beta,\gamma)$ of $A^3$, use Fourier evaluation $[x]\mapsto\chi(x)$, writing the character group additively. Vanishing of the marginal along a subgroup says precisely that the Fourier coefficients at characters trivial there are zero. Thus the allowed characters satisfy
$$
 \alpha,\ \gamma,\ \alpha+\gamma,\ \beta+\gamma,\ \alpha+\beta+\gamma\ne0,
$$
where each of the five must be nonzero. The invariant functions on the allowed characters are spanned by orbit averages of point masses.

For each allowed $\chi$, choose one vector in each of the five displayed subgroups of $L^3$ whose image under $\pi^3$ has nontrivial $\chi$-value. The choices can be made independently, since $\pi^3$ maps each subgroup onto its counterpart. Let $F$ be the product of the five factors $[v]-[0]$ so chosen. It has all five zero marginals and its pushforward has nonzero Fourier value at $\chi$. Multiply $F$ by any lift in $\mathbb C[L^3]$ of the element with Fourier transform supported just at $\chi$ and having value $1/\chi(\pi_*F)$ there. Such a lift exists by surjectivity on group-ring bases. Multiplication preserves each zero marginal because the pushforward to a quotient is a ring homomorphism. Average this product over $1,\sigma,\tau,\sigma\tau$. The average belongs to $K(L)_{\mathbb C}$ and maps to the required orbit average. Surjectivity descends to $\mathbb Q$ by linear algebra. Equivalently, on the finite set of coordinates used in each lift the defining system has rational coefficients.

Apply (L) on $L$ and push down the witnesses. The eleven-row formula commutes with $\pi$ if it is evaluated formally at every tuple, always dropping loops. In particular every image column is a formal column. Every formal column is closed by the [row identity](L-Z-C2.md#1-conventions-and-a-check-of-the-relation). This proves
$$
 K(A)=\operatorname{span}_{\mathbb Q}\{\varepsilon(q): q\in A^4\}
$$
before imposing admissibility.

## 2. The exceptional hyperplane

Use the notation $q=(g,u,v,w)$, $t=v+w-g$, $d=u+g-v$, $r=2u-v$, $z=u+w-g$ and the [eleven directed rows](L-Z-C2.md#1-conventions-and-a-check-of-the-relation). In this table each parenthesized pair denotes two equal edges of opposite signs. The table follows by direct substitution and remains valid if extra labels coincide.

| Failed test | Loops | Cancelling row pairs |
|---|---|---|
| $u=g$ | 2, 3, 6 | (1,4a), (9,4b), (5,8), (7,10) |
| $v=g$ | 5, 9, 10 | (1,3), (2,4a), (7,4b), (6,8) |
| $u=v$ | 1, 4a, 4b, 5, 6, 7, 8 | (2,3), (9,10) |
| $w=g$ | 2, 7, 10 | (1,8), (6,3), (5,4a), (9,4b) |
| $t=u$ | 1, 3, 9 | (2,4a), (6,4b), (5,10), (7,8) |

The only remaining failure is $t=g$, or $v+w=2g$. This subgroup of $A^4$ is parametrized bijectively by
$$
 (g,u,v,w)=(x,y,x+y-z,x-y+z),\qquad (x,y,z)=(g,u,g+u-v).
$$
Here $z$ also equals the derived label $u+w-g$. Rows 4a and 4b are loops. Rows 1 and 6 agree, as do 2 and 9, and 5 and 7. Together with rows 3, 8 and 10 this gives the symmetric expression
$$
 \sum_{\mathrm{cyc}(x,y,z)}
 \left(
 2\,(\{x,z\}\to\{y,x+z-y\})
 -(\{y,y\}\to\{y+x-z,y+z-x\})
 \right).
$$
Each summand is invariant under exchanging $x,z$. The expression vanishes whenever any two of $x,y,z$ agree, also by the table.

## 3. Fourier support of a possible obstruction

Assume $|A|\ge5$. Take any scalar linear functional $\lambda$ on the edge space vanishing on all admissible columns. Put $F(g,u,v,w)=\lambda(\varepsilon(q))$ for every formal tuple. Section 2 shows that $F$ is supported on $v+w=2g$. Its restriction $f(x,y,z)$ in the displayed parametrization is symmetric and vanishes on repeated coordinates.

We use the following invariances of the individual rows. Each row is unchanged when its four input labels are shifted by the listed integer direction times any $a\in A$. This follows by checking the four labels in that edge. In the last column $\nu=(-2,0,1,1)$ is the normal to the exceptional subgroup.

| Rows | Direction $d$ in $(g,u,v,w)$ | $\nu\cdot d$ | Induced direction in $(x,y,z)$ if tangent |
|---|---|---:|---|
| 1, 7 | $(1,0,0,1)$ | $-1$ | |
| 2 | $(0,0,1,0)$ | $1$ | |
| 5, 6, 8 | $(0,0,0,1)$ | $1$ | |
| 9 | $(1,0,1,0)$ | $-1$ | |
| 3 | $(1,1,2,0)$ | $0$ | $(1,1,0)$ |
| 4a, 4b | $(0,-1,-1,1)$ | $0$ | $(0,-1,0)$ |
| 10 | $(0,1,0,0)$ | $0$ | $(0,1,1)$ |

Let $(a,b,c)\in\widehat A^3$ be a character with nonzero Fourier coefficient of $f$. An extension to $A^4$ is $\xi=(a+c,b+c,-c,0)$. All $\xi+\nu\eta$ for $\eta\in\widehat A$ have identical restrictions to the exceptional subgroup. The Fourier coefficients of $F$ on these $|A|$ characters are therefore all equal and nonzero, using unnormalized Fourier sums.

Invariance in direction $d$ confines the Fourier support of the corresponding row to frequencies $\zeta$ satisfying $d\cdot\zeta=0$ in $\widehat A$. Each of the first four directions accounts for at most one frequency of the fibre $\xi+\nu\eta$, because its pairing with $\nu$ is $1$ or $-1$. There are at least five frequencies. At least one of the last three directions must therefore annihilate the restriction $(a,b,c)$. We obtain
$$
 a+b=0\quad\text{or}\quad b=0\quad\text{or}\quad b+c=0.
$$
This argument does not divide by $2$ in $A$.

## 4. Symmetry forces vanishing

The restriction is symmetric, so the support condition holds with **each** coordinate in the middle slot. Every nonzero coordinate must have an opposite among the other two. Thus the only possible permutation orbits are
$$
 (0,0,0),\qquad (a,-a,0),\qquad (a,a,-a),\qquad a\ne0.
$$

Now $f(x,x,z)=0$. Restricting the Fourier expansion to this diagonal adds the coefficients having the same pair $(a+b,c)$. The coefficients within one permutation orbit are equal.

* For the orbit of $(a,a,-a)$ the sum of all three coordinates is $a\ne0$. It is the only possible orbit of that total. Hence a coefficient on restriction is a positive integer multiple of its common coefficient, forcing it to vanish. This includes $a=-a$.
* For the orbit of $(a,-a,0)$, use the restricted pair $(-a,a)$, of total zero. Only that orbit can contribute to this pair. Again its common coefficient is zero.
* Only the constant remains, and it too restricts to zero.

Thus $F=0$. Every functional annihilating the valid span annihilates all formal columns. Duality and §1 prove (L) for $|A|\ge5$.

## 5. Small groups and verification

In orders one and two the kernel is zero. For the other small groups the exact integer boundary and valid-column ranks are checked by [w3_finite.py](w3_finite.py). It forms the matrices from the [edge model](w3ring.py), verifies that their product is zero and computes ranks over $\mathbb Q$.

| Group | Edges | Kernel dimension | Valid span |
|---|---:|---:|---:|
| $C_3$ | 6 | 1 | 0 |
| $C_4$ | 16 | 5 | 5 |
| $C_2\oplus C_2$ | 18 | 6 | 6 |

In $C_3$ the three labels $g,u,v$ must exhaust the group. The derived $t$ must then equal $v$ to avoid $g,u$, which forces $w=g$. This accounts for the complete absence of valid tuples.

Run from the repository root with

    .venv/bin/python -B roadmap/w3_finite.py

The checker also verifies the degeneracy pairings and translation directions on independent free labels, the symmetric expression on the exceptional subgroup, and the Fourier orbit argument on several groups. For an explicit witness in any finite group satisfying the theorem, enumerate its finitely many admissible columns and use rational elimination with recorded coefficients.
