# A fixed rank-five input with unbounded rank-six fillings

26 December 2026 · [Orbit argument](ORBIT.md) · [Quantitative bounds](FILLINGS.md) · [Symplectic obstruction](SYMPLECTIC.md)

**Scope.** The bound on **all** stabilized rank-five cycles is false, even on the example elliptic curve over $\overline{\mathbb Q}$. We give a research proof using the cellular diagram of [ORBIT §1](ORBIT.md#1-the-cellular-diagram). The counterexample is a Pontryagin product. It has zero primitive projection and supplies no counterexample to Beilinson–Soulé vanishing.

## 1. Degree two is detected by the orbit space

Use $A=k[E-O], F=k(E), k=\overline{\mathbb Q}$ and rational homology. Write $G_n=\mathrm{GL}_n(A)$, $Y_n$ for the building quotient, and $e_n$ for the natural map from group to orbit homology. Put
$$
 a_n:H_2(G_n)\longrightarrow K_2(F)_{\mathbb Q}
$$
for stabilization, primitive projection and generic restriction. For $n\ge4$ this map factors through $\operatorname{im}e_n$.

Indeed in total degree two the middle spectral sequence in [ORBIT §4](ORBIT.md#4-the-only-possible-contribution-to-weight-two) has zero groups at $(0,2)$ and $(1,1)$ on page two, by $K_2(k)_{\mathbb Q}=0$ and $H_1(D)=0$. Thus the entire lower filtration is killed. The same edge argument as there applies without a weight projection.

Consequently the map
$$
 B_n=(a_n\otimes a_n)\Delta_{2,2}:H_4(G_n)\longrightarrow K_2(F)_{\mathbb Q}^{\otimes2}
 \tag{1}
$$
factors through the orbit image as well. Here $\Delta_{2,2}$ is the degree $(2,2)$ part of the homology diagonal. Extend the two linear maps on the orbit image in degree two to the entire orbit homology in that degree and use naturality of the diagonal. The answer on the image in degree four does not depend on either extension.

## 2. A nonzero unramified symbol on the example curve

Over $L=\mathbb Q(\sqrt[3]{17},\sqrt{17})$, put $X=y/\sqrt[3]{17}$ and $Y=\theta/\sqrt{17}$. Then $Y^2=X^3+1$. Consider
$$
 x=\{1-Y,1+X\}\in K_2(L(E))_{\mathbb Q}.
$$
By [Matsumoto, Weibel III.6.1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=239) we may work with bilinearity and the Steinberg relation. The only possible finite tame symbols are at $(0,1)$ and $(-1,0)$. At each, the other entry equals one. At infinity the ratio $(1-Y)^2/(1+X)^3$ has leading value one and the pole orders have even product. Thus [localization, Weibel III.6.5](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=244) lifts the symbol to the punctured curve. It is odd under $Y\mapsto-Y$, since the sum with its conjugate is $\{-X^3,1+X\}=3\{-X,1+X\}=0$.

**Direct nonvanishing check.** Embed in $\mathbb C$ and use the real differential form
$$
 \eta(f,g)=\log|f|\,d\arg g-\log|g|\,d\arg f
$$
off zeros and poles. It is bilinear in the multiplicative entries. For the Steinberg relation the form $\eta(z,1-z)$ is closed on the twice-punctured plane. Indeed $d\log z\wedge d\log(1-z)=0$ there and its imaginary part is the required derivative. Its periods about zero and one vanish by shrinking the circles, with the integrals $O(r|\log r|+r)$ near either puncture. Hence it is exact, as is every pullback. If $x$ vanished rationally after extending constants, a finite sum of Steinberg relations and bilinear identities would force zero integral on every loop avoiding the divisors of all the finitely many entries in the identity.

Take the loop parametrized by $t\in\mathbb R$ on the compact curve,
$$
 X=-(1+t^2)^{1/3},\qquad Y=it,
$$
closed through the point at infinity. At $t=0$ and infinity use small detours. The limiting integral is
$$
 \int_{-\infty}^{\infty}
 \log\big((1+t^2)^{1/3}-1\big)\frac{dt}{1+t^2}
 \ <\ \frac23\int_{-\infty}^{\infty}\log|t|\frac{dt}{1+t^2}=0.
$$
Indeed $1+X$ is negative along the two arcs and $d\arg(1-it)=-dt/(1+t^2)$. The inequality is strict by $(1+t^2)^{1/3}<1+|t|^{2/3}$ away from zero. The right integral vanishes by inversion. All logarithmic singularities are integrable. In a local parameter $s$ at a detour write $f=s^a u,g=s^b v$ with units $u,v$. The coefficient of $d\arg s$ tends to $\log|u(0)^b/v(0)^a|=0$ by the tame symbols. The rest integrates to $O(r|\log r|+r)$ on arcs of radius $r$. Extra finitely many points can also be avoided with vanishing change. The nonzero period proves that $x$ remains nonzero over $F$.

## 3. The square survives, although its primitive part vanishes

Let $\xi$ be a lift of $x$ to $K_2(L[E-O])_{\mathbb Q}$, viewed in stable rational homology by Hurewicz. Use its odd projection if necessary. Write $\xi*\xi$ for its degree-four Pontryagin square under **direct sum**. This product is distinct from the $K$-theory multiplication induced by tensor product. By [stability](ORBIT.md#5-the-precise-rank-for-the-elliptic-case) take a rank-five lift $c$, extend constants and stabilize to $c_6$. The Hopf algebra diagonal of the square has $(2,2)$ component $2\xi\otimes\xi$ since $\xi$ is primitive of even degree. Consequently
$$
 B_6(c_6)=2x\otimes x\ne0.
$$
In particular $e_6(c_6)\ne0$. All classes here have representatives of finite support. Choose any one cellular representative of this orbit class. It has finite data over a number field, increasing $L$ if needed. By [good reduction](FINITE-ORBIT.md), its fillings exist at every good place but their minimal support tends to infinity. The [arithmetic estimates](FILLINGS.md#3-arithmetic-lower-bounds-if-the-cycle-does-not-bound) apply.

Thus even a fixed stabilization from rank five on this curve can require unboundedly many chambers. The example is even under the elliptic involution, and (1) vanishes on all stable primitives. In particular neither this example nor its lower bound answers the question for the odd weight-two primitives.
