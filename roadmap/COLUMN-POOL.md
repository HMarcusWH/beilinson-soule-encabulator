# Arbitrarily many columns at a common elliptic determinant

27 December 2026 · Research proof for review · [Terminal complex](TERMINAL-DIFFERENTIAL.md) · [Exact check](column_pool.py)

Use the elliptic setting, $m\ge5$, signs and good opens of [the three-term complex](TERMINAL-DIFFERENTIAL.md#1-generators-and-signs). Take a general degree-$(m+1)$ function $h$ with simple affine zero set and $N\ge m+1$ ordered columns $M_i$ of units there. We allow all subsets, with the **same values** wherever a column occurs. For each fixed finite $N$ we take the data in a dense open, described below. Write $\lambda$ for the residue coefficients on $D_h$ from that construction.

**Theorem.** Take every degree-$m$ term obtained by applying $D_{m+1}$ to any $m+1$ columns. In the free coefficient space of these distinct terms, the kernel of $D_m$ modulo lower deletions is exactly the span of the incoming vectors. It has dimension $\binom{N-1}{m}$. There is an explicit filling using at most that many incoming vectors, all containing any one prescribed column.

This includes overlaps where every middle term lies in several incoming supports. When $N\ge m+2$ there are no private terms at the start of [the earlier removal test](TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support) on the full family. The construction below does not need a private term. It requires a common determinant, simultaneous representatives for the columns, and separation of the indicated lower determinants.

## 1. Signs and repeated terms

For each $m$-element subset $T$ in increasing order take a nonzero row $u_T$ perpendicular to its columns under the pairing
$$
                         (u,v)\mapsto \sum_{P\in D_h}\lambda_P u(P)v(P).
$$
It is unique up to scalar and generally has full support. The products $u_T M_i$ for $i\in T$ lift uniquely to $t_{T,i}\in L(mO)$. These form a basis. For each $i\in T$ write $e_{T,i}$ for the array at this determinant with columns $h$ first and then the $t_{T,j}$ in increasing order for $j\in T-\{i\}$. Include in $e_{T,i}$ the sign $(-1)^{\operatorname{pos}_T(i)}$ with positions starting at zero. Put
$$
                         P_T=\sum_{i\in T}e_{T,i}.
$$
The choice of scalar for $u_T$ has no effect, by independent column scalings. For each $(m+1)$-set $U$, the signed incoming vector is exactly
$$
              \sum_{j\in U}(-1)^{\operatorname{pos}_U(j)}P_{U-\{j\}}. \tag{1}
$$
This follows by taking the missing dual row of the square matrix on $U$ divided by $\lambda$. In particular the entire $P_T$ is independent of the completion of $T$.

## 2. Which determinants coincide

Use [the three kinds of outgoing determinants](TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support). Write $c$ for the leading coefficient of order $m$ and $[v,w]_0=c(v)w-c(w)v$. Here are their labels without referring to a completion.

- **A.** An $m$-set $T$ and a pair $i,l\in T$. The function is $[t_{T,i},t_{T,l}]_0$.
- **B.** An $(m-1)$-set $S$ and $i\in S$. In the two-dimensional perpendicular space to the columns of $S$, take a basis $u,v$. Write $u_i,v_i$ for the lifts of $u M_i,v M_i$. The function is $[u_i,v_i]_0$.
- **C.** The same $S$ and a pair $i,l\in S$. The function is $(u_l v_i-u_i v_l)/h$.

B and C are independent of the basis up to scalar by the two by two determinant rule. In a completion, take for $u,v$ the two missing dual rows divided by $\lambda$. This recovers exactly the table in the terminal complex. In particular every completion of $S$ gives the same B determinant for $i$.

**Separation claim.** Generally all middle determinants are distinct across the labels $(T,i)$. Every A and B label gives a determinant distinct from every other label including C. No separation between two C labels is needed.

Within any one square completion this is the [separation proof](TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support). For comparisons across completions we verify that each middle, A or B determinant varies projectively with **each** column of its indexing set while the others are fixed. In the following changes complete the indicated set to a square basis. The auxiliary columns in the completion are only a way of specifying a direction for the change. The inverse rows in the calculation are divided by $\lambda$.

1. For a middle determinant or A label let $j$ be the missing index. To vary a distinguished column $i$, add to it a multiple of another column of $T$ outside the distinguished indices. The dual row $j$ stays fixed. The variation is nonproportional by the fixed-row basis and, for A, the nonzero leading coefficient of the other distinguished function. For a nondistinguished column $x\in T$, add a multiple of column $j$ to it. Dual row $j$ changes by the opposite multiple of row $x$. The middle function varies by the fixed-column basis. For A the quadratic coefficient is the A bracket with dual row $x$ instead. This bracket is independent of the original by [independence of the four products](TERMINAL-DIFFERENTIAL.md#6-exactness-on-every-general-incoming-support).
2. For B let $j,k$ be the two missing indices. To change column $i$ add a multiple of another column of $S$. The quadratic coefficient comes from that other column and is independent by the same four-product calculation. To change a different $x\in S$ add a multiple of column $j$ to it. Dual row $j$ varies by the opposite multiple of row $x$, and row $k$ stays fixed. The two brackets are independent by the fixed-column basis and the nonzero leading coefficient on row $k$.

For different indexing sets of equal size, vary a column belonging only to the label under test. For a comparison of A with B or C, vary a column belonging only to the larger A set. If sets are equal one square completion suffices. Distinctness holds on the intersection of finitely many dense opens. The same applies to the partial arrays and all the flag tests, since each specified square submatrix varies dominantly. This establishes the claim over an algebraically closed field of either characteristic.

## 3. From outgoing equations to a simplex boundary

Start with $x=\sum x_{T,i}e_{T,i}$ satisfying $D_m x=0$. At an A label only the terms $(T,i),(T,l)$ contribute. Their coefficients in any incoming vector containing $T$ agree in our orientations. Since that incoming vector is a cycle and a flag at the A determinant detects the first contribution, the flag gives opposite values on these two terms. Thus $x_{T,i}=x_{T,l}$. We have reduced to $x=\sum b_T P_T$.

Fix an $(m-1)$-set $S$ and one distinguished $i\in S$. At its B determinant the only contributions are one per $T=S\cup\{j\}$, from $e_{T,i}$. Each is nonzero modulo lower deletions by its flag test. Choose one such contribution and a flag detecting it. For any two different completions $j,k$ consider the incoming vector on $S\cup\{j,k\}$. At this B label exactly those two contributions occur. Applying the same flag to their sum with the signs of (1) shows that the two flag values have opposite ratio to the incidence signs in (1). Equivalently, writing $F_j$ for the flag value of the contribution with added index $j$,
$$
            F_j/(-1)^{\operatorname{pos}_{S\cup\{j\}}(j)}
$$
is independent of $j$. This is precisely cancellation of the two orders of omission of $j,k$. The common value is nonzero. Therefore
$$
       \sum_{j\notin S} (-1)^{\operatorname{pos}_{S\cup\{j\}}(j)}
                         b_{S\cup\{j\}}=0                         \tag{2}
$$
for every $S$. Pairwise cancellation inside a square completion has forced **one equation on the whole collection** at each face.

The coefficients $b_T$ now form an ordinary $(m-1)$-cycle in the simplex on $N$ vertices. Fix vertex $p$. For every $T$ missing $p$ insert $p$ at the front with coefficient $b_T$ and reorder with sign. The alternating boundary equals the given cycle by (2). Apply (1) to obtain the desired filling. Each selected incoming vector has a unique opposite $m$-set missing $p$, proving independence and the dimension formula. All outgoing C terms cancel as well, because the constructed chain is a sum of genuine incoming vectors with $D_m D_{m+1}=0$. This last argument is essential. The A and B tests alone were used for necessity.

The construction also works for a cycle supported on only some of these terms, by extension by zero. It can introduce new middle terms, but their final coefficients vanish. Independent families can be treated separately if their relevant outgoing determinants do not interact. **Open.** We have not shown that arbitrary prepared primitive cycles admit such a presentation. In particular independently rescaling columns at different occurrences need not furnish a single consistent choice over a common $h$.

The [shared-face argument](SHARED-FACES.md) works at several determinants on the collected deletion. [Diagonal actions](TORUS-CYCLES.md) handle the residual deletion cycles without choosing consistent representatives.

## 4. A fully overlapping example

Run

~~~sh
python3 -IB roadmap/column_pool.py --engine ../Riemann-Encabulator-2
~~~

Take $m=5$ on $y^2=x^3+17$. Use the [same degree-six function and first six columns](pole_descent.py) and append $(590,409,902,668,600,326)^t$. The script checks the seven choices of six columns by [the exact two-step calculation](TERMINAL-DIFFERENTIAL.md#7-exact-replay-on-thirty-terms), with all 4,200 outgoing occurrences. It identifies determinants as integer functions up to a common scalar and verifies consistency on every repetition.

| Quantity | Value |
|---|---:|
| Five-element sets | 21 |
| Distinct middle coordinates | 105 |
| A, B and C determinant counts | 210, 140, 210 |
| Independent differences within five-element sets | 84 |
| Additional independent equations on the set coefficients | 15 |
| Full test rank | 99 |
| Kernel and incoming dimension | 6 |

Every middle coordinate belongs to two of the seven incoming supports. The replay fills the vector opposite the chosen apex using all six other incoming vectors. Each of the six is necessary in that list. The RE2 relative image calculation checks the ranks with seven, six and five available vectors. The [updated linear checker](https://github.com/HMarcusWH/Riemann-Encabulator-2/blob/b4e60896ac063cd25b1fb6cc3028c845956969f4/verification/check_linear.py) verifies the unit minor on 84 differences and a rank-99 certificate including the six rational kernel generators. Reversing one kernel sign is rejected. This is a finite check of the coefficient argument and incidence hypotheses on this example.
