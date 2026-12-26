# A common reflection for sums of three-plus-one cells

26 December 2026 · Research argument for review · [Descent](DESCENT.md) · [Variation](VARIATION.md)

Use the signed rational complex $\mathcal C$ of [TREES §1](TREES.md#1-the-chains-and-signs) and put $D_r=\mathcal C^{\le r}$ as in [DEFECT §1](DEFECT.md#1-defect-and-a-distinguished-orientation). This argument assumes two comparison conclusions.

1. Reflections $j_\lambda(x)=\lambda-x$ act by $-1$ on $H_4(\mathcal C)$ by [the rank-two comparison](TREES.md#4-the-split-calculation) and [the transfer argument](CYCLIC.md).
2. The image of $H_4(D_2)$ in $H_4(\mathcal C)$ vanishes as argued in [VARIATION](VARIATION.md). Thus the map $\iota$ from $H_4(\mathcal C)$ to $H_4(\mathcal C,D_2)$ is injective by the exact sequence.

**Conditional result.** If the relative image of an actual four-cycle is a sum of $3+1$ cells, its class vanishes. The individual cells need not lift. They may involve different pencils and unrelated points. This includes the case of separate cancellation at each pencil in [DESCENT](DESCENT.md). The [cross-pencil reduction](SWITCHES.md) goes further in the odd translation quotient. The four-fibre step is open.

## 1. The connecting homomorphism

Write $S=(x_1,x_2,x_3,x_4)$, with distinct entries and no pair summing to $\lambda$. Set
$$
 \mu=\sum S-\lambda,\qquad v_i=\lambda-x_i,\qquad w_i=\mu-x_i .
$$
No pair sums to $\mu$ either. Use the cell $g_\lambda(S)$ with the other three marks as a fibre and $(x_i,v_i,w_i)$ as the second fibre. Indeed these divisors have equal sum and disjoint support. Repeated entries in the second divisor are harmless. By [the change of singleton](DESCENT.md), one can take **any** $i$ as singleton with the original order of the four marks and positive sign.

Write $D(a,b,c)$ for the oriented triple $T(a,b;a,b,c)$, independent of which two marks are selected as roots by [DEFECT (3)](DEFECT.md#2-defects-one-and-two). Regard it as alternating in all three points. Let $S_i$ omit $i$, and put $r_i=(-1)^{i-1}$. In the chart with singleton $i$, modification at $x_i$ gives the residual pair and deletion leaves the three marks of a fibre. Reorient this latter triple along the lift of any one member by reversing that member alone. The extension functional restricts to the residual pair of the fibre. Hence this deletion is $-D(S_i)$. Using the change of singleton separately for each incidence gives
$$
 d g_\lambda(S)=\sum_i r_i\left(D(S_i)+T(v_i,w_i;S_i)\right)\in D_2.       \tag{1}
$$
In particular each cell is relatively closed. Below through (2) we work in degree three modulo boundaries of degree-four chains of defect at most two and modulo the $F$ terms.

Define the alternating expression
$$
 A_\lambda(a,b,c)= D(a,b,c)+D(a',b',c)+D(a',b,c')+D(a,b',c'),
 \qquad t'=\lambda-t .
$$
Then
$$
 d g_\lambda(S)\equiv\sum_i r_i A_\lambda(S_i).                          \tag{2}
$$

To see this, cone each $T$ in (1) at $v_i$. Modulo the specified terms, the ordinary simplex boundary is zero for this fixed root pair. Thus replace $T(v_i,w_i;S_i)$ by the alternating sum of $T(v_i,w_i;v_i,S_{ij})$ for $j\ne i$, where $S_{ij}$ omits both indices. For $i<j$ let $k,l$ be the other indices in order. The coefficient from deleting $i$ then $j$ is the sign of $(i,j,k,l)$. Deleting $j$ then $i$ gives its negative.

Since $x_k+x_l-w_i=v_j$, change the other root by [DEFECT (3)](DEFECT.md#2-defects-one-and-two) in both terms. Up to their common permutation sign the result is
$$
 T(v_i,v_j;v_i,x_k,x_l)-T(v_i,v_j;v_j,x_k,x_l)
 \equiv D(v_i,v_j,x_l)-D(v_i,v_j,x_k).
$$
This is ordinary deletion on $(v_i,v_j,x_k,x_l)$ at the pair $(v_i,v_j)$. All lists used are distinct within each list by the pair exclusion. The displayed signs give exactly the three choices of two reflected arguments for each remaining triple in (2).

## 2. A five-term relation in the relative group

Take five ordered distinct points $P$ with no pair summing to $\lambda$. Apply (2) to all its four-point deletions. The right sides cancel in the alternating sum by $\partial^2=0$, since $A_\lambda$ depends only on the remaining three points. The resulting boundary in $D_2$ therefore differs from a boundary there by an $F$ three-cycle. This too bounds, by the simplex cone of [DEFECT §2](DEFECT.md#2-defects-one-and-two) in degree three.

The relative sum $\sum_i (-1)^{i-1}[g_\lambda(P_i)]$ thus lifts to $H_4(\mathcal C)$. By [DESCENT](DESCENT.md) each summand is fixed by the same reflection $j_\lambda$. The lift is unique by assumption 2 and is negated by this reflection by assumption 1. Over the rationals it is zero. This proves
$$
 \sum_{i=1}^{5}(-1)^{i-1}[g_\lambda(P_i)]=0
 \quad\text{in }H_4(\mathcal C,D_2).                                   \tag{3}
$$

## 3. Use a single new point

A $3+1$ relative class is fixed by $j_{2x_i}$ at **each** mark. Indeed it is fixed by both $j_\lambda$ and $j_\mu$, interchanging the roles of the two residual points. Replacing $x_i$ by $\lambda-x_i$ preserves the class by the five-mark move in [DESCENT](DESCENT.md). The new parameter complementary to $\lambda$ is $\mu'=\mu+\lambda-2x_i$. Thus the class is fixed by translation by $\mu'-\mu$ and its inverse. Compose the inverse translation with $j_\lambda$ to obtain $j_{2x_i}$. This includes the trivial replacement.

For an arbitrary finite sum in the claim choose one point $p$ outside every mark list and its reflections under the respective $j_\lambda$. Apply (3) to $(p,S)$ in each summand, with that summand's $\lambda$. This replaces every term by terms containing $p$. Their sum is fixed by $j_{2p}$ regardless of their individual parameters. Since the original sum comes from an actual class, the same uniqueness and sign argument proves the claim.

The use of (2) matters. Averaging terms against different reflections without first making a common mark would give no such conclusion.

The [formal check](elliptic_triangle.py) verifies the signed change from (1) to (2) on free labels, the five deletions and examples with repeated residual points.

    .venv/bin/python -B roadmap/elliptic_triangle.py
