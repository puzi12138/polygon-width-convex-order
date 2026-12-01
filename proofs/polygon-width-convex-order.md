# Convex-order bounds for the widths of a polygon

**English** · [简体中文](polygon-width-convex-order.zh-CN.md)

Among convex polygons with the same perimeter, the width seen in a uniformly random direction has the same mean. For a fixed number of sides, its distribution can be compared with that of a regular polygon's support function. When the number of sides has an odd divisor greater than one, the lower bound is attained by the Reinhardt polygons. In particular, the equilateral triangle minimizes the expectation of every convex function of the random width among triangles of given perimeter. For both four and eight sides, no polygon minimizes all these expectations at once.

## The two bounds

Let $K$ be a convex $n$-gon with nonempty interior, where $n\ge3$, of perimeter $P$. Write $u(\theta)=(\cos\theta,\sin\theta)$ and let $W_K=w_K(\Theta)$, where $\Theta$ is uniform on $[0,2\pi)$ and $w_K(\theta)$ is the length of the orthogonal projection of $K$ onto the line spanned by $u(\theta)$. For bounded random variables, write $X\preceq_{\mathrm{cx}}Y$ when $\mathbb E\varphi(X)\le\mathbb E\varphi(Y)$ for every finite convex function $\varphi$.

Set $\mu=P/\pi$ and $s_\star=\pi/(2n)$. Let $R$ be the centered regular $2n$-gon of perimeter $2P$. Its circumradius is $\rho=P/(2n\sin s_\star)=\mu s_\star/\sin s_\star$, since its perimeter is $4n\rho\sin s_\star$. The support function of $R$ in a uniform direction has the law $Z=\rho\cos T$ for $T$ uniform on $[-s_\star,s_\star]$. Let $S=(P/2)|\cos\Theta|$. Then

$$
Z\preceq_{\mathrm{cx}}W_K\preceq_{\mathrm{cx}}S.
$$

The lower bound is attained in distribution exactly when the difference body $`K-K=\{x-y:x,y\in K\}`$ is a regular $2n$-gon. The upper law is attained in the limit by flattening polygons to a segment.

### Mean and upper bound

Let the directed edges have lengths $\ell_j$ and angles $\alpha_j$. Along the boundary, the projection coordinate increases from its minimum to its maximum on one chain and decreases on the other. Its total variation is therefore twice the width, giving

$$
w_K(\theta)=\frac12\sum_{j=1}^{n}\ell_j|\cos(\theta-\alpha_j)|,
\qquad \mathbb E W_K=\frac{P}{\pi}.
$$

The right-hand side of the width formula is a weighted average of $(P/2)|\cos(\theta-\alpha_j)|$ with weights $\ell_j/P$. Apply Jensen's inequality pointwise and average over $\Theta$. Each summand inside the weighted average has law $S$, proving the upper bound. To obtain the limit, compress any fixed $n$-gon vertically by a factor tending to zero and rescale it to perimeter $P$. Before rescaling, the perimeter tends to twice the horizontal span. The rescaled width converges uniformly to that of a segment of length $P/2$. The segment is also the upper equality case for the variance result of Akiyama and Kamae. [Akiyama and Kamae, *Width Deviation of Convex Polygons*, §2](https://arxiv.org/html/2201.06736v1#S2)

### Lower bound from the widest directions

For a random variable $X$ on the circle, let

```math
H_X(p)=\sup_{\mathbb P(A)=p}\mathbb E[X\,\mathbf 1_A],\qquad 0\le p\le1.
```

This is the contribution to the mean from the largest fraction $p$ of the values. In each normal cone of the regular $2n$-gon, the support function is $\rho\cos t$ for $-s_\star\le t\le s_\star$. Its largest fraction $p$ comes from $|t|\le ps_\star$ in each cone. Hence

$$
\mathbb E Z=\rho\frac{\sin s_\star}{s_\star}=\mu,\qquad
H_Z(p)=\mu\frac{\sin(ps_\star)}{\sin s_\star}.
$$

Now put $D=K-K$. For a unit vector $u$, the support function $h_D(u)=\max_{v\in D}\langle v,u\rangle$ is the width of $K$ in that direction. The exposed face of $D$ in direction $u$ is the sum of the exposed faces of $K$ and $-K$. A side normal of $D$ must therefore be a side normal of one of the summands, so $D$ has at most $2n$ sides and at most $2n$ vertices.

The directions for which a vertex of $D$ attains the support value form an arc of length $2s_i$, where $0<s_i<\pi/2$. The arcs partition the circle up to their endpoints, with $\sum_i s_i=\pi$. Measure the angle $t$ from the midpoint of each arc. On that arc the width has the form $a_i\cos t+b_i\sin t$, since it is the inner product of a fixed vertex with a rotating unit vector.

Fix $0<p<1$. Take $\nu=\sin(ps_\star)/\sin s_\star$ and $r(s)=\arcsin(\nu\sin s)$. On arc $i$, select the middle interval $[-r(s_i),r(s_i)]$. The odd sine term integrates to zero on both symmetric intervals. Since $\sin r(s_i)=\nu\sin s_i$, the selected interval contributes exactly $\nu$ times the integral over the whole arc. These intervals together contribute $\nu\mu$ to $\mathbb E W_K$.

For $0<s<\pi/2$,

$$
r''(s)=-\frac{\nu(1-\nu^2)\sin s}{(1-\nu^2\sin^2s)^{3/2}}<0.
$$

Pad the list of $s_i$ with zeros to get $2n$ entries. Since $r(0)=0$ and $r(s_\star)=ps_\star$, Jensen's inequality gives

```math
\sum_i r(s_i)\le 2n\,r\!\left(\frac{\pi}{2n}\right)=\pi p.
```

The selected intervals have total angle at most $2\pi p$. Enlarge the selection to that angle. Width is positive in every direction, so this gives $H_{W_K}(p)\ge\nu\mu=H_Z(p)$, with strict inequality if the selected angle was smaller. The same inequality holds at $p=0,1$ by the common mean.

For any real $z$, write $(x-z)_+=\max(x-z,0)$. Maximizing the integral of $X-z$ over sets of directions gives

$$
\mathbb E[(X-z)_+]=\sup_{0\le p\le1}\bigl(H_X(p)-pz\bigr).
$$

The event $`\{X>z\}`$ attains the unrestricted maximum over sets, which proves the identity. Thus the expected positive part for $W_K$ is at least that for $Z$ at every threshold. A convex piecewise-linear function is a sum of an affine function and nonnegative multiples of these positive-part functions. Convex piecewise-linear interpolants converge uniformly on a compact interval to any finite convex function there. Since the laws here are bounded and have the same mean, this proves $Z\preceq_{\mathrm{cx}}W_K$.

### Equality in the lower bound

If $H_{W_K}(p)=H_Z(p)$ for any $p\in(0,1)$, strict concavity of $r$ forces all $2n$ half-angles to equal $s_\star$. Then the selected intervals all have half-angle $r=ps_\star$ and already have the required total angle. Their union must maximize the width integral at that angle.

All boundary points of this union must have the same width. If two had unequal widths, continuity would allow an exchange of equal small arcs, one from inside near the lower value and one from outside near the higher value. That would increase the integral. In each cone the two boundary values are $a_i\cos r\pm b_i\sin r$, so $b_i=0$. Equality of the boundary values across cones then gives the same $a_i$ for all $i$. Thus the vertices of $D$ lie at the same radius along the equally spaced cone midpoints, making $D$ regular. Conversely, a regular $D$ has support law $Z$ by the common mean.

## Which polygons attain the lower law

Suppose $D$ is regular with $2n$ sides. Its side normals are the disjoint union of the normals from $K$ and $-K$. Each side of $D$ is a translate of a side of just one summand. Up to rotation, the directed edge vectors of $K$ therefore have the form

```math
\frac{P}{n}\epsilon_j\zeta^j,\qquad
\zeta=e^{\mathrm i\pi/n},\quad \epsilon_j\in\{-1,1\},\quad 0\le j\lt n,
```

using complex coordinates. There is one vector in each opposite pair of directions, and closure requires $\sum_j\epsilon_j\zeta^j=0$. Conversely, any closing set of these vectors gives a convex polygon when the vectors are concatenated in angular order. To see convexity, take the signed distance to the line of one directed edge. Along the rest of the boundary it increases as long as the subsequent edges turn by less than $\pi$ from that edge, then decreases back to zero. No other edge is parallel to this edge, so the other vertices stay strictly on its left. Each edge thus supports the polygon. The two summands $K$ and $-K$ supply the $2n$ equally spaced and equally long edges of a regular difference body.

If $n=dm$ with $d>1$ odd, choose $\epsilon_{a+mk}=(-1)^k$ for $0\le a<m$ and $0\le k<d$. Then

$$
\sum_{j=0}^{n-1}\epsilon_j\zeta^j
=\left(\sum_{a=0}^{m-1}\zeta^a\right)
\left(\sum_{k=0}^{d-1}(-\zeta^m)^k\right)=0,
$$

because $-\zeta^m$ is a nontrivial $`d`$th root of unity. If $n$ is a power of two, the minimal polynomial of $\zeta$ is $x^n+1$. Indeed, after translating $x$ by 1, the constant term is 2 and all the intermediate coefficients are even, so Eisenstein's criterion applies. A sum with coefficients $\epsilon_j$ has smaller degree and cannot vanish at $\zeta$. In that case $H_{W_K}(p)>H_Z(p)$ for every $0<p<1$.

Akiyama and Kamae give this edge-vector characterization and identify its realizations as the Reinhardt polygons. For $n=3$ it gives the equilateral triangle, whose difference body is a regular hexagon of radius $P/3$. For all $n$ with an odd divisor greater than one, the known minimum variance follows by choosing $\varphi(x)=x^2$. Integrating $\rho^2\cos^2 t$ gives

```math
\frac{\mathrm{Var}(Z)}{\mu^2}
=\frac{s_\star\cot s_\star}{2}+\frac{s_\star^2}{2\sin^2s_\star}-1.
```

The square root is the minimum relative standard deviation in their result. Their paper poses the sharp variance problem for powers of two. [Akiyama and Kamae, *Discrete & Computational Geometry* 71 (2024), 1403–1428](https://link.springer.com/article/10.1007/s00454-023-00545-6) · [Preprint, §5 and §7](https://arxiv.org/html/2201.06736v1#S5) · [Hare and Mossinghoff, *Sporadic Reinhardt polygons*](https://arxiv.org/abs/1203.4107)

## Necessary conditions for a least width law

Write $d(K)=\max_\theta w_K(\theta)$ and $b(K)=\min_\theta w_K(\theta)$. The maximum width equals the diameter, as the direction of a longest chord attains it. If $W_K\preceq_{\mathrm{cx}}W_Q$, apply this comparison to $`(x-d(Q))_+`$ and $`(b(Q)-x)_+`$. Both expectations are zero for $W_Q$, so $d(K)\le d(Q)$ and $b(K)\ge b(Q)$. Indeed, continuity of $w_K$ would turn a violation in one direction into a violation on a set of positive measure. A least width law at fixed perimeter would therefore have to minimize diameter and maximize minimum width.

### Quadrilaterals

The unique unit-diameter quadrilateral of largest perimeter, up to congruence, is a kite with the three vertices of a unit equilateral triangle and a fourth vertex at unit distance from the top vertex on its axis of symmetry. Normalizing the perimeter gives the unique diameter-minimizing shape. Write the vertices as $(0,\sqrt3/2)$, $(-1/2,0)$, $(1/2,0)$ and $(0,-e_0)$ with $e_0=1-\sqrt3/2$. [Audet, Hansen and Messine, *The small octagon with longest perimeter*, Theorem 1.2](https://doi.org/10.1016/j.jcta.2006.04.002) · [Bingane, Theorem 2 and Fig. 1(b)](https://arxiv.org/html/2106.11831#S2)

For $0<e\le e_0$, replace the fourth vertex by $(0,-e)$. The new kite contains the triangle, so its minimum width is at least the triangle's altitude $\sqrt3/2$. In direction $(\sqrt3/2,-1/2)$, perpendicular to the upper left side, the projections of the three triangle vertices range from $-\sqrt3/4$ to $\sqrt3/4$. The fourth projects to $e/2$ within that interval, giving width exactly $\sqrt3/2$. Thus the minimum width stays constant while the perimeter $2+2\sqrt{1/4+e^2}$ increases strictly with $e$. After rescaling to the same perimeter, any choice $e<e_0$ has strictly greater minimum width than the diameter minimizer. These two necessary conditions for a least law are incompatible.

### Octagons

Audet, Hansen, Messine and Ninin derive geometric restrictions on maximum-width unit-diameter octagons and bound the remaining cases by interval branch-and-bound. The upper endpoint $0.97760980$ in their reported certified interval suffices here. Scaling any convex octagon to unit diameter gives

$$
\frac{b(K)}{d(K)}\le 0.97760980<0.97761.
$$

The journal article reports a further certification to within $10^{-7}$ of its candidate value $\sqrt{10+2\sqrt7}/4$. [*The Small Octagons of Maximal Width*, Discrete & Computational Geometry 49 (2013), 589–600](https://link.springer.com/article/10.1007/s00454-013-9489-x) · [Authors' manuscript, §3.2](https://www.academia.edu/27925774/The_Small_Octagons_of_Maximal_Width)

Use two octagons $A$ and $B$ with the following vertices in counterclockwise order. Write $L(Q)$ for the perimeter of an octagon $Q$.

| Octagon | Vertices $v_0$ through $v_7$ |
| --- | --- |
| $A$ | $(0,-17),(14,-14),(17,0),(14,14),(0,17),(-10,10),(-17,0),(-10,-10)$ |
| $B$ | $(0,-5),(4,-4),(5,0),(4,4),(0,5),(-3,3),(-5,0),(-3,-3)$ |

For each edge put $e_i=v_{i+1}-v_i$ and $\Delta_{ij}=\det(e_i,v_j-v_i)$, with indices taken modulo $8$. The minimum $\min'_j$ excludes the two edge endpoints. Both octagons are symmetric about the horizontal axis, so the four listed edges and their reflections give all eight.

| Quantity | $i=0$ | $i=1$ | $i=4$ | $i=5$ |
| --- | ---: | ---: | ---: | ---: |
| $A:\ \lVert e_i\rVert^2$ | 205 | 205 | 149 | 149 |
| $`A:\ \min'_j\Delta_{ij}`$ | 128 | 84 | 51 | 51 |
| $B:\ \lVert e_i\rVert^2$ | 17 | 17 | 13 | 13 |
| $`B:\ \min'_j\Delta_{ij}`$ | 11 | 8 | 5 | 5 |
| $B:\ \max_j\Delta_{ij}$ | 40 | 40 | 35 | 35 |

The positive minima show that every vertex off an edge lies strictly to its left. Thus each list is the boundary of a convex octagon. The diameter is attained between vertices, since the distance to any fixed point is convex. For $A$, the largest squared distance from each successive vertex to the others is $1157,1157,1156,1157,1157,1152,1157,1152$. It follows that

$$
\frac{L(A)}{d(A)}=\frac{4(\sqrt{205}+\sqrt{149})}{\sqrt{1157}}>3.118.
$$

Squaring shows $\sqrt{205}>14.317$, $\sqrt{149}>12.206$ and $\sqrt{1157}<34.015$. Cross-multiplication gives $4(14.317+12.206)>3.118\cdot34.015$.

The minimum width of a convex polygon is attained in an edge-normal direction. Between consecutive edge normals and their opposites, the supporting vertices stay fixed and the width satisfies $w''=-w<0$, so the minimum on each such interval lies at an endpoint. The width of $B$ normal to edge $i$ is $\max_j\Delta_{ij}/\lVert e_i\rVert$. Hence

$$
\frac{b(B)}{L(B)}
=\frac{\min(40/\sqrt{17},35/\sqrt{13})}{4(\sqrt{17}+\sqrt{13})}
=\frac{10}{17+\sqrt{221}}>0.3136.
$$

The first term in the minimum is smaller because $1600\cdot13<1225\cdot17$. The final inequality is equivalent to $1459>98\sqrt{221}$, and the difference of the squares is $6197$.

If $K$ of perimeter $P$ had the least width law, the endpoint conditions applied to $A$ and $B$ rescaled to perimeter $P$ would imply

$$
\frac{P}{d(K)}\ge\frac{L(A)}{d(A)}>3.118,\qquad
\frac{b(K)}{P}\ge\frac{b(B)}{L(B)}>0.3136.
$$

Multiplication gives $b(K)/d(K)>3.118\cdot0.3136=0.9778048$, contradicting the certified upper bound.
