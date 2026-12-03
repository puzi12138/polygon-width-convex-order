# Random widths of polygons with power-of-two side counts

[简体中文](polygon-width-powers-of-two.zh-CN.md)

Among convex polygons of fixed perimeter, a shape that minimizes every convex loss of the width in a uniformly random direction exists exactly when the number of sides has an odd divisor greater than one. The main result here is a necessary condition for even side counts. If an $n$-gon is a common minimizer, its difference body must be a regular $2n$-gon. The argument applies in particular to sixteen sides and to every larger power of two.

## Statement and endpoint conditions

Let $n\ge 3$, and let $K$ be a convex $n$-gon with nonempty interior and perimeter $P>0$. Its $n$ vertices are the extreme points of $K$. For $u$ on the unit circle, write $h_K(u)=\max_{x\in K}x\cdot u$. With $u(\theta)=(\cos\theta,\sin\theta)$, define the directional width $w_K(\theta)=h_K(u(\theta))+h_K(-u(\theta))$. Let $\Theta$ be uniform on $[0,2\pi)$ and let $W_K=w_K(\Theta)$.

A **common minimizer** is a polygon $K$ such that $\mathbb E\varphi(W_K)\le \mathbb E\varphi(W_Q)$ for every real-valued convex $\varphi$ and every convex $n$-gon $Q$ of perimeter $P$. Equivalently, $W_K$ is a least feasible law in convex order. Write $`d(K)=\max_\theta w_K(\theta)=\mathrm{diam}(K)`$ and $b(K)=\min_\theta w_K(\theta)$. The equality for $d(K)$ follows by projecting along a longest chord.

Taking the losses $`(x-d(Q))_+`$ and $`(b(Q)-x)_+`$ shows that a common minimizer satisfies $d(K)\le d(Q)$ and $b(K)\ge b(Q)$ for every $Q$. Indeed, an endpoint violation holds on an arc of positive angular measure by continuity. Thus a common minimizer attains both $A_n=\sup L/d$ and $B_n=\sup b/L$, where $L$ denotes perimeter and the suprema are over all convex $n$-gons. If $C_n=\sup b/d$, its existence requires $A_nB_n\le C_n$.

The earlier octagon argument obtained a strict separation of the product from an independently certified upper bound on $C_8$. For sixteen sides, the classical bounds alone leave no such separation. Writing $\alpha=\pi/(2n)$, they give $A_n\le U_n:=2n\sin\alpha$, $B_n\le (\cot\alpha)/(2n)$, and $C_n\le\cos\alpha$. The product of the first two right-hand sides equals $\cos\alpha$, so lower bounds supplied by trial polygons cannot exceed this upper bound on $C_{16}$. [Companion note, endpoint conditions](polygon-width-convex-order.md#necessary-conditions-for-a-least-width-law) · [Audet–Hansen–Messine, isoperimetric width bound](https://doi.org/10.1007/s00454-008-9103-9) · [Bingane, classical diameter and width bounds](https://arxiv.org/html/2010.02490v5)

A separate endpoint certificate for sixteen sides places every diameter minimizer strictly below $b/L=0.317284$ and an explicit integer-coordinate hexadecagon strictly above it. Its finite check examines all $32768$ normalized sign codes using integer and rational arithmetic. [Endpoint certificate for hexadecagons](hexadecagon-endpoint-certificate.md)

## A strict diameter comparison for even side counts

**Lemma.** Let $m$ be the number of distinct unoriented edge directions of $K$. Then $P/d(K)\le U_m$. Equality forces $K-K$ to be a regular $2m$-gon. If $n\ge4$ is even, there exists a convex $n$-gon whose perimeter-to-diameter ratio is strictly greater than $U_{n-1}$.

To prove the first assertion, put $D=K-K$, so $w_K(\theta)=h_D(u(\theta))$. Each exposed face of $D$ is the sum of the two corresponding exposed faces of $K$ and $-K$. Thus the edge normals of $D$ are precisely the union of those of $K$ and $-K$. Its $2m$ vertex normal cones form $m$ opposite pairs. On the circle of directions modulo $\pi$, their half-angles $s_i$ satisfy $0<s_i<\pi/2$ and $\sum_i s_i=\pi/2$. On the $i$-th cone one fixed vertex $z_i$ of $D$ supplies the support value. If $u_i$ denotes the direction at the midpoint of that cone, the integral over the cone is $2(z_i\cdot u_i)\sin s_i$.

The angular mean of $w_K$ equals $P/\pi$. In fact, writing the directed edges as $e_j$, the projection coordinate has total variation $2w_K(\theta)$ around the boundary, so $w_K(\theta)=\frac12\sum_j|e_j\cdot u(\theta)|$. Taking its angular mean gives the stated formula. Each $z_i$ has norm at most $d=d(K)$. Integrating on the circle modulo $\pi$ and using concavity of sine gives

$$
 P=\sum_{i=1}^m2(z_i\cdot u_i)\sin s_i
 \le 2d\sum_{i=1}^m\sin s_i
 \le 2dm\sin\frac{\pi}{2m}.
$$

Equality gives $s_i=\pi/(2m)$ for every $i$ and $`z_i=d\,u_i`$. Including antipodes, the vertices are equally spaced on the circle of radius $d$, as claimed. Also, $U_m$ is strictly increasing in $m$, since $\sin t/t$ decreases for $0<t\le\pi/2$.

For the strict comparison, start from the regular $(n-1)$-gon of diameter $1$. Its perimeter is $U_{n-1}$ because $n-1$ is odd. Let $a,b$ be the endpoints of one side and $m_0=(a+b)/2$. For each old vertex $v$, strict convexity of the squared norm gives $|v-m_0|^2<\bigl(|v-a|^2+|v-b|^2\bigr)/2\le1$. Move $m_0$ a sufficiently small positive distance in the direction of the outward normal to that side. The new point is beyond that side, strictly inside the other supporting half-planes, and at distance less than $1$ from all old vertices. Its convex hull with the old vertices therefore replaces one side by two and keeps all the original vertices. The diameter stays $1$, as a pair of old vertices still realizes it. The two new edges have total length strictly greater than $|a-b|$, proving the comparison.

Now suppose $n$ is even and $K$ is a common minimizer. The diameter condition and the last construction, after scaling to perimeter $P$, imply $P/d(K)> U_{n-1}$. The lemma then gives $m=n$. In particular $K$ has no parallel sides.

## Varying one vertex determines the width law

The $2n$ distinct edge normals of $D$ carry two colors according to whether they come from $K$ or $-K$. A half-turn swaps the colors and shifts the cyclic list by $n$ positions, since the normals occur in antipodal pairs. Alternation of the colors would preserve the color through a shift of $n$ positions when $n$ is even. There must therefore be adjacent normals of the same color. After an antipodal shift if needed, choose two adjacent normals from $K$. The open arc $I$ between them is the full outward normal cone of their common vertex $x$ in $K$, with its boundary omitted. Since no edge normal of $-K$ lies inside $I$, there is one fixed vertex $y$ of $K$ that minimizes $z\cdot u(\theta)$ for $\theta\in I$. Hence

$$
 w_K(\theta)=(x-y)\cdot u(\theta)\qquad(\theta\in I).
$$

Move $x$ to $x+t v$ for an arbitrary vector $v$, keep the other vertices fixed, and denote the unscaled polygon by $K_t$. The strict supporting inequalities at the original edges ensure that for both signs of sufficiently small $t$, the vertices still form a convex $n$-gon in the same cyclic order. Let $P_t$ and $w_t$ be its perimeter and width function. Away from the finitely many original edge normals and their antipodes, the maximizing and minimizing vertices are unique. The derivative $\dot w$ at $t=0$ equals $v\cdot u(\theta)$ on $I$, equals $-v\cdot u(\theta)$ on $I+\pi$, and is zero elsewhere. The support functions are Lipschitz in the vertex displacement, so differentiation under the angular integral is valid by dominated convergence. The mean-width identity gives

```math
 \dot P=v\cdot\int_Iu(\theta)\,d\theta.
```

Write $W=W_K$ and $\mu=P/\pi$. The polygon obtained by scaling $K_t$ by $P/P_t$ has perimeter $P$. For every convex $C^1$ loss $\varphi$, the derivative of $\mathbb E\varphi((P/P_t)w_t(\Theta))$ at $t=0$ vanishes. With $f=\varphi'$, the derivative is

```math
 v\cdot\left(\frac1\pi\int_I f(w_K(\theta))\,u(\theta)\,d\theta
             -\frac{\mathbb E[f(W)W]}{P}\int_Iu(\theta)\,d\theta\right).
```

Since $v$ is arbitrary,

**(1)**

```math
 \int_I f(w_K(\theta))\,u(\theta)\,d\theta
 =\frac{\mathbb E[f(W)W]}{\mu}\int_Iu(\theta)\,d\theta.
```

Measure the angle $r$ from the midpoint of $I$, with $-s<r<s$ and $0<s<\pi/2$. In the midpoint frame $u=(\cos r,\sin r)$ and $w_K=a\cos r+c\sin r$. Take $f(x)=x$ in (1), corresponding to the loss $\varphi(x)=x^2/2$. The transverse component gives $`c\int_{-s}^s\sin^2 r\,dr=0`$, so $c=0$, and positivity of width gives $a>0$.

Let $T$ be uniform on $[-s,s]$ and $Y=a\cos T$. The longitudinal component of (1) becomes

**(2)**

$$
 \frac{\mathbb E[f(W)W]}{\mathbb EW}
 =\frac{\mathbb E[f(Y)Y]}{\mathbb EY}.
$$

For each real $q$, the loss $`\varphi(x)=\frac12(x-q)_+^2`$ is convex and $`C^1`$, with $`f(x)=(x-q)_+`$. Thus (2) equates all the positive-part expectations of the size-biased laws of $W$ and $Y$, which are the laws obtained by weighting observations in proportion to their value. These functions determine the laws because their right derivatives in $q$ are the negatives of the corresponding tail probabilities. Both random variables are bounded away from zero. Weighting their common size-biased law by $1/x$ and normalizing recovers the original law. Consequently $W$ has the same law as $a\cos T$.

## Counting the widest directions

The largest value of $W$ in its support is $d(K)$ by continuity of the width, so $a=d(K)=d$. A direction can give $w_K(\theta)=d$ only when it is the radial direction of a vertex of $D$ of norm $d$. Such a vertex uniquely supplies the support at that direction, since the projection of every other vertex is strictly smaller. Let $k$ be the number of opposite pairs of vertices of $D$ of norm $d$. Then $1\le k\le n$.

On the circle modulo $\pi$, choose disjoint small neighborhoods of these $k$ directions in which their support vertices are fixed. The width is bounded strictly below $d$ on the compact complement. In each neighborhood it equals $d$ times the cosine of the angle from its central direction. Hence for $q<d$ sufficiently close to $d$,

$$
 \mathbb P(W>q)=\frac{2k}{\pi}\arccos(q/d).
$$

The law $d\cos T$ also gives $\mathbb P(W>q)=\arccos(q/d)/s$ for the same $q$ close to $d$, so $s=\pi/(2k)$. Its mean implies

$$
 \frac{P}{d}=\frac{\pi\sin s}{s}
 =2k\sin\frac{\pi}{2k}=U_k.
$$

The strict diameter comparison gives $P/d>U_{n-1}$, and $U_k$ is increasing, so $k=n$. Equality in the lemma now shows that $D$ is a regular $2n$-gon. This proves the necessary condition for every even $n\ge4$.

## The power of two obstruction

If $D$ is a regular $2n$-gon, the cyclic edge lists of $K$ and $-K$ merge to give its edge list. Since the two sets of outward edge normals are disjoint, the $K$ edges select one vector in each opposite pair of edges of $D$. After rotation and division by the common side length, their vectors are $\varepsilon_j\zeta^j$ for $0\le j<n$, where $\zeta=e^{i\pi/n}$ and $`\varepsilon_j\in\{-1,1\}`$. Closure requires

$$
 \sum_{j=0}^{n-1}\varepsilon_j\zeta^j=0.
$$

For $n=2^r$, the minimal polynomial of $\zeta$ is $X^n+1$. Eisenstein's criterion at prime $2$ applies to $(X+1)^n+1$, whose constant term is $2$ and whose intermediate coefficients are even since $(X+1)^n=X^n+1$ over $\mathbb F_2$. A nonzero polynomial of degree $n-1$ cannot vanish at $\zeta$. Thus a common minimizer is impossible for $n=4,8,16,32,\ldots$.

When $n$ has an odd divisor greater than one, the established convex-order lower bound is the directional support law of a centered regular $2n$-gon of perimeter $2P$. It is attained in distribution exactly when $K-K$ is regular, and such $K$ exist in this case. These Reinhardt polygons attain the least law. The lower bound and its equality statement supply the existence and classification for these side counts. [Companion note, convex-order lower bound and equality](polygon-width-convex-order.md#lower-bound-from-the-widest-directions)

## Relation to earlier results

The width distribution of a convex polygon and its relative standard deviation are studied by Akiyama and Kamae. Their preprint gives the segment extremum, the Reinhardt equality cases for the minimum relative standard deviation when an odd divisor is present, and the corresponding signed-edge construction. Section 7 asks for the sharp deviation minimum for powers of two. Finding the optimizer of a specific loss, such as the variance at sixteen sides, remains a separate problem. [Akiyama–Kamae, preprint, Theorems 2, 6, and 7 and §7](https://arxiv.org/html/2201.06736v1) · [Published article](https://doi.org/10.1007/s00454-023-00545-6)

The diameter condition is equivalent to the maximum-perimeter problem under unit diameter. Guo and Luo give computer-assisted results on that single extremal problem for $n=16,32,64$. The diameter comparison in this proof uses the explicit one-vertex enlargement of the regular $(n-1)$-gon. [Guo–Luo, arXiv:2608.08001v2, §2](https://arxiv.org/html/2608.08001v2#S2)
