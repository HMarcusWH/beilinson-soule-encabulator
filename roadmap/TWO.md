# Incoming span two

Continue the reduction on $A=\mathbb Z\oplus B$. The remaining widths are $(0,0),(1,1),(0,2)$. We first identify the quotient of the last block by two explicit families, then give a direct reduction whenever $B$ is finite or $\mathbb Z\oplus T$ with $T$ finite.

## Two zero marginals

Fix an integer centre $i$. Use the notation

$$
e_L(a,b)=\{(i,a),(i,b)\}\ \longrightarrow\
\{(i-1,L),(i+1,a+b-L)\}.
$$

The middle point is unordered. Define a finite matrix $M_i$ in $\mathbb Q[B]\otimes_{\mathbb Q}\mathbb Q[B]$ by sending each $e_L(a,b)$ at $i$ to

$$
\delta_a\otimes\delta_{L-a}+\delta_b\otimes\delta_{L-b}.
$$

Count both copies when $a=b$. For a closed remainder every row and column of $M_i$ sums to zero.

* For the row indexed by $a$, sum the boundary at $((i-1,L),(i,a))$ over all $L$. A span-one edge contributes zero, since both its points have one left endpoint. The remaining contributions are exactly the row sum.
* For the column indexed by $w$, subtract the reverse entry from the forward entry at $((i-1,s+w),(i,s))$ and sum over $s$. All negative terms cancel by symmetry. A span-one edge contributes zero because equality of the group sums makes its transverse left-minus-right difference the same in both orientations. The forward terms of span two give the column sum at $i$. For the reverse terms at centre $i-1$ the left label $b$ and right label $a+b-L$ give the difference $L-a$, and likewise with the two occurrences exchanged. Thus the column sum is constant in $i$, and is zero by finite support.

Write $R=\mathbb Q[B]$ and $I$ for its augmentation ideal, the elements with coefficient sum zero. We have proved $M_i\in I\otimes_{\mathbb Q} I$.

## Moves with one endpoint fixed

The following full columns have no term above span two. In the formulas for their leading parts we suppress the smaller spans. Integer tuples are relative to $i-1$.

For pairwise distinct $g,u,t\in B$, use the integer tuple $(1,1,0,2)$ with transverse labels $(g,u,L,t+g-L)$. The additional integer entries $(t,d',r,z)$ in the notation of the directed expansion are $(1,2,2,2)$, with first transverse entry $t$. Distinctness gives exactly the required admissibility. Rows 5, 7, 8 and 10 give the full span-two part

$$
Q_L(u,g;t)=e_L(u,g)+e_L(t,u)-e_L(u,u)-e_L(t,g).
$$

For $a\ne b$, choose $t$ outside $\{a,b\}$. Adding the negatives of $Q_L(a,b;t)$ and $Q_L(b,a;t)$ gives the move

$$
D_L(a,b)=e_L(a,a)+e_L(b,b)-2e_L(a,b).
$$

If $B=C_2$, use instead the integer tuple $(1,2,2,0)$ and transverse labels $(a,2b-L,a+b-L,L)$. Here $u\ne v$ and the label $t$ differs from $g$ because $a\ne b$. Rows 2, 9, 3 and 10 give $D_L(a,b)$ directly, using $2a=2b$. The trivial group needs no move.

Every $D_L$ maps to zero in $M_i$. Conversely, after replacing each $e_L(a,b)$ by the average of its two squares with the same $L$, the matrix records twice each remaining square coefficient in its own coordinate $(a,L-a)$. Thus the kernel of this matrix map is exactly the span of the $D_L$.

Reflecting the integer coordinate about $i$ gives an admissible move with the right endpoint fixed at $R_0$. Its span-two part is

$$
D^{R_0}(a,b)=e_{2a-R_0}(a,a)+e_{2b-R_0}(b,b)-2e_{a+b-R_0}(a,b).
$$

Its matrix is $2(\delta_a-\delta_b)\otimes(\delta_{a-R_0}-\delta_{b-R_0})$. In particular any tensor

$$
H_{p,q,d}=(\delta_{p+d}-\delta_p)\otimes(\delta_{q+d}-\delta_q)
$$

is realised by half the reflected move with $a=p$, $b=p+d$, $R_0=p-q$. Omit $d=0$.

## What these moves generate

The quotient of $I\otimes_{\mathbb Q} I$ by the span of $H_{p,q,d}$ is canonically

$$
\bigwedge\nolimits_R^2 I \;\cong\;
\bigwedge\nolimits_{\mathbb Q}^2(B\otimes_{\mathbb Z}\mathbb Q).
$$

Indeed the moves are all $u\otimes\delta_s u$ for differences $u=\delta_a-\delta_b$. For each $s$, the differences $\delta_a-\delta_0$ and their pairwise differences polarize these relations to $u\otimes\delta_s v+v\otimes\delta_s u=0$ for arbitrary $u,v\in I$. The case $s=0$ gives skew symmetry, so the relations are precisely skew symmetry and balancing over $R$. Conversely all the moves vanish in the exterior square over $R$.

The trilinear expression $(uv)\wedge w$ in this exterior square is symmetric in $u,v$ and antisymmetric in $v,w$ by balancing. Applying the transposition of the first and third variables as $(12)(23)(12)$ and as $(23)(12)(23)$ gives opposite signs, so the expression vanishes over $\mathbb Q$. Hence either input can be taken modulo $I^2$, where $R$ acts by augmentation. Finally $I/I^2\simeq B\otimes_{\mathbb Z}\mathbb Q$ by $a\mapsto\delta_a-\delta_0$, with inverse sending $\sum c_a\delta_a$ to $\sum c_a(a\otimes1)$. The first map is additive modulo $I^2$, and the second kills every product of two differences.

This computes the quotient by the displayed moves alone. In free rank at most one it vanishes. In higher rank other relations and the lower spans would have to be considered before inferring any obstruction to (L).

## A finite formula in transverse free rank at most one

Let $B=T$ or $B=\mathbb Z\oplus T$ with $T$ finite. For $p$ on slice $j$ write $\mu_j$ for the uniform average of point masses on that slice, and $h_p=\delta_p-\mu_j$. In the finite case there is one slice. Angle brackets below denote uniform averages in $T$, embedded as the torsion subgroup of $B$.

**Both factors centred.** Let $P$ denote the average of simultaneous translations by $x\in T$ in the two factors. Expanding the differences gives

$$
\left\langle H_{p,q,d}\right\rangle_{d\in T}=(1+P)(h_p\otimes h_q).
$$

Indeed the two cross terms are $-\mu_j\otimes\delta_q$ and $-\delta_p\otimes\mu_k$ for the respective slices $j,k$. Since $P^2=P$, the inverse of $1+P$ is $1-P/2$. Apply it to the left by replacing each $H_{p,q,d}$ by $H_{p,q,d}-\frac12\langle H_{p+x,q+x,d}\rangle_x$.

**Vertical differences.** In the rank-one case put $g_j=\mu_{j+1}-\mu_j$. Then

$$
g_j\otimes g_k=\left\langle H_{(j,x),(k,y),(1,0)}\right\rangle_{x,y}.
$$

For the mixed terms, set

$$
U(t)=\left\langle H_{(j-1,0),(k,y),(1,t)}\right\rangle_y
     =(\delta_{(j,t)}-\delta_{(j-1,0)})\otimes g_k .
$$

Thus $h_{(j,t)}\otimes g_k=U(t)-\langle U(x)\rangle_x$. Exchange the two factors for $g_k\otimes h_{(j,t)}$.

**Assembly.** For a nonzero matrix choose the least occupied slice in each factor as its base slice. The two zero marginals allow replacing each $\delta_p$ in that factor by $\delta_p-\mu_{\rm base}$. Expand the difference as $h_p$ plus the finite telescoping sum of $g_j$ from the base to the slice of $p$. The preceding formulas give a finite expression in the tensors $H_{p,q,d}$ using only rational arithmetic. In the finite case the centred formula alone suffices.

Subtract the reflected columns realizing this expression. The new $M_i$ is zero. Then eliminate each mixed middle point by $D_L$ as above. No squares remain. The moves have no other span-two terms outside that centre. Only finitely many centres occur, so this gives a terminating reduction to spans zero and one.

The script [w3_two.py](w3_two.py) checks the tensor formulas on elementary zero-marginal matrices, verifies the two kinds of moves against the repository expansion, and composes this reduction with the upper reduction. Its test groups are $C_2,C_3,C_2^2,\mathbb Z,\mathbb Z\oplus C_2,\mathbb Z\oplus C_3$. Run from the repository root with

    .venv/bin/python -B roadmap/w3_two.py
