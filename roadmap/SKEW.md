# Incoming span two in arbitrary transverse rank

**Proposition.** The incoming span-two reduction on $A=\mathbb Z\oplus B$ works for every nontrivial abelian group $B$. In addition to [the moves with one endpoint fixed](TWO.md#moves-with-one-endpoint-fixed), use a sum of six columns of span at most three. Their span-three terms cancel. This removes the exterior-square remainder of the fixed-endpoint moves.

Write $e_L(a,b)$ for the edge at a given centre $i$ with middle source $a,b$ and target $L,a+b-L$. Keep the notation of [TWO.md](TWO.md). In particular $D_L(a,b)=e_L(a,a)+e_L(b,b)-2e_L(a,b)$ and
$$
M_i(e_L(a,b))=\delta_a\otimes\delta_{L-a}+\delta_b\otimes\delta_{L-b}.
$$
Each matrix has zero row and column sums for a closed remainder of widths $(0,0),(1,1),(0,2)$. Half of the move with right endpoint $p-q$ fixed and source labels $p,p+d$ realizes
$$
H_{p,q,d}=(\delta_{p+d}-\delta_p)\otimes(\delta_{q+d}-\delta_q)
$$
in $M_i$ and contributes zero in all other matrices. Omit a move when $d=0$.

## Six columns

Let $e,f$ be any two nonzero elements of $B$. Put $m=f-e$, $n=e-f$, $s=e+f$. Translate the integer coordinate so the desired centre is $2$. Form the signed sum $U(e,f)$ of the following $\varepsilon(g,u,v,w)$.

| Sign | Integer tuple | Transverse tuple |
|---|---|---|
| $+$ | $(1,1,0,3)$ | $(e,0,e,f)$ |
| $+$ | $(3,1,2,3)$ | $(f,e,e,m)$ |
| $-$ | $(3,1,2,3)$ | $(m,0,m,f)$ |
| $-$ | $(3,1,2,3)$ | $(f,e,s,m)$ |
| $-$ | $(3,2,3,2)$ | $(m,f,f,-e)$ |
| $-$ | $(3,2,3,2)$ | $(f,e,0,f)$ |

In the first row $g\ne u$ by $e\ne0$. In the next three, $w\ne g$ by $e\ne0$. In the last two, $v\ne g$ and $t=v+w-g\ne u$ by $e,f\ne0$. All other admissibility tests follow from the integers. This works even if $e=f$ or the labels are torsion.

Substitution into the [eleven directed rows](L-Z-C2.md#1-conventions-and-a-check-of-the-relation) gives the following **complete** list of contributions of span at least two after adding. At centre $1$ the result is $D_n(0,e)-D_e(0,e)$. At centre $2$ it is

$$
\begin{aligned}
 &e_0(m,0)-e_f(m,f)-e_0(0,f)+e_f(f,f)\\
 &\quad+e_e(0,s)-e_{2e}(e,s)-e_e(0,e)+e_{2e}(e,e).
\end{aligned}
$$

The [checker](w3_skew.py) verifies this equality over the free abelian group on $e,f$, expanding all six valid tuples and keeping all exterior labels. The row identity passes to any $B$ by sending the two generators to the chosen elements. Equal edges add, and a collapsed edge maps to zero. Admissibility after this substitution was checked above.

The matrix at centre $1$ is zero. Abbreviating $\delta_a\otimes\delta_b$ by $(a,b)$, the matrix at centre $2$ is

$$
M=(m,n)-(m,e)-(f,-f)+(f,0)+(s,-f)-(s,n)-(e,0)+(e,e).
$$

Expand the factors in the following identity to check it entry by entry,

$$
\begin{aligned}
 M-2(\delta_e-\delta_0)\otimes(\delta_f-\delta_0)
 ={}&-H_{m,0,n}+H_{m,0,e}-2H_{0,0,f}-H_{0,0,e}\\
 &+H_{0,n,f}-H_{f,-f,e}+2H_{f,f,n}.
\end{aligned}
$$

Subtract the indicated fixed-right moves from $U(e,f)$ and divide the result by two. This realizes $(\delta_e-\delta_0)\otimes(\delta_f-\delta_0)$ at the desired centre, with zero matrices elsewhere. All its terms of span at least two have widths $(0,2)$.

## Finite reduction

For each centre, the two zero marginals imply

$$
 M_i=\sum_{e,f\ne0} M_i(e,f)(\delta_e-\delta_0)\otimes(\delta_f-\delta_0).
$$

Use the preceding realization translated by $i-2$ for every nonzero coefficient in this finite sum. Although it can introduce incoming edges at the neighbouring centre, it has zero matrix there. Once all matrices vanish, remove the mixed middle points using $D_L$. The matrices then detect every remaining square separately. No terms of span two remain. This is a fixed finite sequence of operations on each input, with no restriction on transverse rank.

Run the exact check from the repository root with

    .venv/bin/python -B roadmap/w3_skew.py

Besides the six-column identity on independent generators, the checker verifies the elementary matrix formula and composes the reduction with [the upper step](RANK.md) for $B=C_2,C_3,C_2^2,\mathbb Z,\mathbb Z\oplus C_2,\mathbb Z^2$.
