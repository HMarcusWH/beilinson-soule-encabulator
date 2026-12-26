# The unit calculation in arbitrary free rank

Use the notation of [the unit calculation](LOCAL-RANK-TWO.md#3-two-universal-identities-between-adjacent-slices). The following argument uses only (2) and its interchange after the total displacement and the alternating moment have been cleared. It assumes $B$ finitely generated abelian.

**Lemma.** On a single unit interval, the two boundary components, the displacement total $\mu$ and the alternating moment $\Omega$ detect every class modulo (2) and its interchange.

## 1. Put the three marginals in independent coordinates

Let $S=\mathbb Q[B^3]$ have independent monomials $P_h,Q_h,R_h$, and let $M=\mathbb Q[B^2]$ be the subring on $P,Q$. Use
$$
 E_h=P_h-1,\quad F_h=Q_h-1,\quad X_h=R_h-1,\quad
 Y_h=R_h-P_h,\quad Z_h=R_h-Q_h .
$$
Write $I_X,I_Y,I_Z$ for the respective ideals in $S$, $J=(E_h,F_h:h\in B)$ and $\mathfrak m=J+I_X$. The free $M$-module on the nonzero $t_h$ identifies with $I_X$ by $t_h\mapsto X_h$, since the monomials $R_h$ form an $M$-basis of $S$. The two boundary maps are substitutions $R=P$ and $R=Q$, and $\mu$ sets $P=Q=1$.

The simultaneous boundary kernel is
$$
 K=I_X\cap I_Y\cap I_Z=I_X I_Y I_Z.
$$
Indeed $R,R/P,R/Q$ are independent group coordinates by an invertible integral change of basis. In each factor split off the constant basis element from its augmentation ideal. Imposing $\mu=0$ gives the ideal $W=K\cap J$.

Write $D$ for the $M$-span of the following expressions and their interchanges of $P,Q$. They are the left minus right sides of (2) after the substitution,
$$
 \rho(h,k)=Z_k\left(E_kX_h-\frac{P_k}{R_k} E_h X_k\right).
$$
Thus $D\subseteq W$. We do **not** assume $D$ to be an $S$-module. It nevertheless contains the $S$-ideal
$$
 H=\sum_k\left(E_k Z_k I_X I_Y+F_k Y_k I_X I_Z\right),
$$
since
$$
 \rho(h+l,k)-\rho(l,k)-P_l\rho(h,k)=E_k Z_k Y_l X_h.
$$
To multiply this last expression by any $R_a$, replace $X_h$ by $X_{h+a}-X_a$. The other family follows by interchange.

## 2. A finite cutoff

The finitely generated $S$-module $W/H$ is supported only at $\mathfrak m$. Indeed, localize at a prime and suppose $E_b$ is a unit. Then $Z_b I_X I_Y\subset H$ in the localization. For any $k$ at least one of $E_k,E_{k+b}$ is a unit because $E_{k+b}=P_b E_k+E_b$. Since $Z_{k+b}=R_b Z_k+Q_k Z_b$, we obtain $Z_k I_X I_Y\subset H$ for every $k$, and $K=H$. Treat $F_b$ by interchange.

Otherwise $J$ lies in the prime. Away from $\mathfrak m$ there is some $X_b$ outside it, so $X_b,Y_b,Z_b$ are units. Then $K=S$, and for each $k$ one of $Z_k,Z_{k+b}$ is a unit. Thus $H$ contains $E_b$ and at least one of $E_k,E_{k+b}$, hence $E_k$. Interchange gives $F_k\in H$. Therefore $W=J=H$ locally.

As $B$ is finitely generated, $S$ is Noetherian and $\mathfrak m$ is finitely generated. It follows that $\mathfrak m^r W\subseteq H$ for some $r$. We will also use
$$
 W\cap\mathfrak m^d\subseteq H\quad\text{for all sufficiently large }d. \tag{3}
$$
This follows by [Artin–Rees](https://stacks.math.columbia.edu/tag/00IN) for $W\subseteq S$. Alternatively, localize at $\mathfrak m$. The torsion monomials become one since $T^n=1$ implies $(T-1)(1+\cdots+T^{n-1})=0$ with the second factor a unit. A free basis identifies the local ring with a polynomial ring localized at its origin in the variables $X_i,Y_i,Z_i$, since $R_i=1+X_i,P_i=1+X_i-Y_i,Q_i=1+X_i-Z_i$. The ideal $W$ here is homogeneous before localization. If the maximum degree of homogeneous generators is $c$, a cleared polynomial in $W$ of order at least $c+r$ lies in $\mathfrak m^r W$. This proves (3) locally, and hence globally by the support statement.

## 3. The cubic term

We use the $\mathfrak m$-adic filtration of $S$ and write $V=B\otimes_{\mathbb Z}\mathbb Q$. In the associated polynomial ring write $x_h,y_h,z_h$ for the linear terms of $X_h,Y_h,Z_h$. These depend linearly on $h\in V$. Write $e_h=x_h-y_h$ and $f_h=x_h-z_h$. The polynomial description in §2 shows that every leading term of $W$ lies in
$$
 (x)(y)(z)\cap(e,f).
$$
In degree three this means a tensor in $V^{\otimes3}$ with zero total symmetrization, since setting $x=y=z$ is the multiplication map to $\operatorname{Sym}^3V$.

The alternating projection of the cubic term is $-\Omega$. Indeed map a completed edge $(a,b,h)$ to $P_a Q_{-b} R_h$ and sum with its completed coefficient. The group exponents in the independent coordinates $R,R/P,R/Q$ are $(a-b+h,-a,b)$. Its mixed first moments in the three coordinates give the cubic coefficient in $x,y,z$ because the three zero marginals kill all lower terms. More explicitly, on the full array one may replace each of the three monomials by its difference from $1$ without changing the array. Their wedge is $(a-b+h)\wedge(-a)\wedge b=-a\wedge b\wedge h$.

The cubic terms of $\rho$ and its interchange are
$$
 x_k y_h z_k-x_h y_k z_k,\qquad x_k y_k z_h-x_h y_k z_k. \tag{4}
$$
Their span is exactly the kernel of simultaneous symmetrization and alternation. In fact polarizing $k$ shows that in the quotient the two-term sums of permutations fixing a given vector in any one slot are the same in all three slots. Each such pair sum is one third of the six-term total. Subtracting these equations gives equality within each triple of cyclic permutations. Conversely cyclic permutations preserve both projections, and their average is the sum of full symmetrization and signed antisymmetrization. This proves the claim, with permutations counted with multiplicities.

Thus if $\Omega=0$ we can remove degree three by subtracting actual relations in $D$.

## 4. Every higher order

Let $L$ be the graded rational subspace spanned by the polynomial ideal generated by
$$
 e_i z_i x_h y_l,\qquad f_i y_i x_h z_l \tag{5}
$$
and by polynomial multiples of (4) in the variables **$e,f$ only**. All its homogeneous elements lift to that order in $D$, by $H\subseteq D$ and the permitted $M$-action. The space $L$ is stable under multiplication by $e,f$.

First $e_i x_h y_l z_k$ lies in $L$. In the degree-four quotient its class is cyclically invariant in $h,l,k$ by (4). It is antisymmetric in $i,k$ by polarization of (5). Conjugating this transposition by cyclic permutations makes it antisymmetric in $i,h$ and in $i,l$, so it is fully alternating. But $e_i=x_i-y_i$, and its full alternation is zero since each summand repeats either the $x$ or the $y$ slot. This proves the assertion. Interchange gives $f_i x_h y_l z_k\in L$ as well.

The same assertions hold with any additional monomial factors. For the $e_i$ assertion, if an extra factor is $z_j$ then already
$$
 e_i x_h y_l z_k z_j
$$
belongs to the ideal (5). Indeed in its quotient the expression is symmetric in $k,j$ and antisymmetric in $i,k$ by polarization. Conjugation gives antisymmetry in $i,j$ and then in $k,j$, proving zero. For an extra factor $x_j$ or $y_j$ use $x_j=z_j+f_j$ and $y_j=z_j+f_j-e_j$. The remaining terms follow by induction on the number of additional factors and stability under $e,f$. Interchange proves the $f_i$ assertion.

Finally every homogeneous polynomial in $(x)(y)(z)\cap(e,f)$ of degree at least four is a sum of such terms. In a fixed free basis the monomials using all three colours specialize under $x=y=z$ to ordinary monomials. Its kernel is spanned by differences of two colourings of the same list of basis indices, each using every colour. Connect any two such colourings by single recolourings that preserve all three colours. First adjust the colour counts by moving occurrences from surplus to deficit. For fixed counts it suffices to exchange two occurrences of different colours. If one of their colours occurs at least twice, make the exchange in two single changes, starting with that colour. Otherwise borrow an occurrence from the third colour, which occurs at least twice, by changing it to the first colour. Exchange, then return the borrowed occurrence. Each single difference is an $e_i,f_i$ or their difference times a monomial still containing every colour. This proves membership in $L$.

Starting from order four, subtract the lifted homogeneous term at each order. Equation (3) stops the process inside $H\subseteq D$. Every step used a finite sum. Equivalently, one can recover rational coefficients by increasing finite boxes for the original unit relations and solving exactly, retaining all exterior rows. The lemma guarantees termination.
