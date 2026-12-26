# Unit intervals away from simultaneous augmentation

Use (1) and (2) of [the unit calculation](LOCAL-RANK-TWO.md#3-two-universal-identities-between-adjacent-slices). Let $B$ be an abelian group, $M=\mathbb Q[B\oplus B]$ and $E_h=P_h-1$, $F_h=Q_h-1$. Write $D$ for the $M$-module on generators $t_h$, with $t_0=0$, subject to
$$
 E_k(t_{h+k}-Q_k t_h)= E_{h+k}t_k+P_kQ_k E_h t_{-k}
 \tag{2}
$$
and its interchange of $P,Q$. Let $\partial:D\to M^2$ send $t_h$ to $(E_h,F_h)$. Both scalar families satisfy both relations by substitution.

**Lemma.** The map $\partial$ is injective after localization at any prime $\mathfrak p$ not containing the simultaneous augmentation ideal $\mathfrak a=(E_h,F_h:h\in B)$. In particular no restriction on the free rank or finite character pair is needed.

## 1. Change generators using one unit

Work over $S=M_{\mathfrak p}$. Interchange $P,Q$ if necessary and choose $b$ with $P_b-1$ a unit. Set $p=P_b$, $q=Q_b$ and
$$
 s_h=t_h-\frac{E_h}{p-1}t_b,\quad z=s_{-b},\qquad
 v_h=F_h-\frac{q-1}{p-1}E_h.
$$
Then $s_b=0$, $\partial s_h=(0,v_h)$ and $\partial z=(0,(q-1)(q-p)/(pq))$. The $s_h$ satisfy the same relations. Taking $k=b$ gives
$$
 s_{h+b}=q s_h+\frac{pq}{p-1}E_h z,\qquad
 (q-1)(s_{h+b}-p s_h)=pq F_h z.
$$
Elimination gives
$$
 (q-1)(q-p)s_h=pq v_h z. \tag{3}
$$

The difference $(q-1)-(q-p)=p-1$ is a unit. At least one of the two factors on the left of (3) is therefore a unit in the local ring. Make the following choice.

| Case | $\lambda_h$ | $Z$ |
|---|---|---|
| $q-p$ a unit | $1$ | $pq z/(q-p)$ |
| otherwise, $q-1$ a unit | $P_h$ | $pq z/(q-1)$ |

Put $T_h=s_h+E_hZ/(p-1)$. Again these satisfy both relations. We have
$$
 T_b=Z,\qquad \partial T_h=(0,Q_h-\lambda_h),\qquad
 (q-\lambda_b)T_h=(Q_h-\lambda_h)Z.
$$
Indeed $\partial Z=(0,q-\lambda_b)$ and dividing (3) by the chosen unit gives $(q-\lambda_b)s_h=v_h Z$. The recurrence for $s_{h+b}$ and $E_{h+b}=pE_h+p-1$ now give
$$
 T_{h+b}=q T_h+\lambda_h Z=\lambda_b T_h+Q_h Z. \tag{4}
$$
For the first equality the extra coefficient of $E_h Z/(p-1)$ beyond $qT_h+Z$ is $(q-p)+(p-q)=0$ in the first case and $(q-1)+(p-q)=p-1$ in the second.

## 2. Obtain the exact additive relation

Use $h=b$ in (2) for the $T$'s. By the last expression in (4),
$$
 P_k Q_k(p-1)T_{-k}=(\lambda_b E_k-E_{b+k})T_k.
$$
The coefficient on the right is $-P_k(p-1)$ or $-(p-1)$, respectively. Thus $T_{-k}=-(\lambda_k Q_k)^{-1}T_k$. Substitution back in (2) gives
$$
 E_k\, W(h,k)=0,\qquad W(h,k)=T_{h+k}-Q_k T_h-\lambda_h T_k.
$$
Here $E_{h+k}-P_k E_h/\lambda_k=\lambda_h E_k$ in both cases. By (4), $W(h,k+b)=q W(h,k)$. Since $q$ is a unit and $E_{k+b}-pE_k=p-1$, the two equations force $W(h,k)=0$. This cancellation does not divide by $E_k$.

Set $R_h=Q_h/\lambda_h$ and $U_h=T_h/\lambda_h$. We have shown
$$
 U_{h+k}=R_k U_h+U_k,\qquad \partial U_h=(0,R_h-1). \tag{5}
$$

## 3. Identify the augmentation ideal

Write $A=\mathbb Q[B]$ with basis $[h]$ and augmentation ideal $I$. Make $S$ an $A$-algebra by $[h]\mapsto R_h$. The pair of coordinates $(P,R)$ is obtained from $(P,Q)$ by the identity or by the group automorphism $(a,b)\mapsto(a-b,b)$. Hence $M$ is free over $A$ with basis the $P_a$. Consequently $S$ is flat over $A$ and multiplication
$$
 S\otimes_A I\longrightarrow S,\qquad 1\otimes([h]-1)\longmapsto R_h-1
$$
is injective.

There is an $S$-linear map $S\otimes_A I\to D_{\mathfrak p}$ sending $1\otimes([h]-1)$ to $U_h$. Indeed the $[h]-1$ for $h\ne0$ form a rational basis of $I$, and $[k] \cdot ([h]-1)=([h+k]-1)-([k]-1)$ gives precisely (5) for $A$-linearity. Its composite with the second coordinate of $\partial$ is the injective multiplication above. Thus $\partial$ is injective on the span of the $U_h$. Together with $t_b$ these span $D_{\mathfrak p}$, since $T_b=Z$. The first boundary coordinate vanishes on the $U_h$ and sends $t_b$ to the unit $p-1$. This proves the lemma.

The proof also works on the two open sets obtained by inverting $p-1$ together with either $q-p$ or $q-1$. It requires no element on which $P_b,Q_b,1$ are all distinct modulo $\mathfrak p$. This includes pairs of characters with image a Klein four group.

**Consequence.** If $B$ is finitely generated, each element of $\ker\partial$ is annihilated by some power of $\mathfrak a$. Indeed all primes containing its annihilator must contain $\mathfrak a$ by the lemma. The ideal $\mathfrak a$ is finitely generated, so the claimed power follows. The exponent can depend on the element. The argument does not assert a uniform exponent for the whole kernel.
