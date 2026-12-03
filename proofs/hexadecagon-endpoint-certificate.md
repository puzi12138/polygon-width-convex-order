# Diameter and least width at fixed perimeter for hexadecagons

**English** · [简体中文](hexadecagon-endpoint-certificate.zh-CN.md) · [Repository home](../README.md)

No fixed-perimeter convex hexadecagon simultaneously minimizes diameter and maximizes least width. Every convex hexadecagon of unit diameter and perimeter exceeding $3.13654$ has least width divided by perimeter less than $0.317284$. Two integer polygons supply strict comparison values, and a finite check of $2^{15}$ sign sequences certifies the separating bound.

Write $L_0=3.13654$, $B_0=0.317284$, $\theta=\pi/16$, and $\varepsilon=1/4000$. Let $K$ be a convex hexadecagon of unit diameter, perimeter $L=L(K)>L_0$, and least width $b=b(K)$.

## Geometric consequences of both endpoint bounds

Let $D=K-K$. It is centrally symmetric, contained in the unit disk, and has at most 32 vertices. Its support function is the directional width of $K$, and that width integrates to $L$ over a half-circle. For a representative $z_j$ of each antipodal vertex pair, let $r_j=\lVert z_j\rVert$, $\phi_j$ be its polar angle, and let $s_j$ and $\gamma_j$ be the half-angle and center of its normal cone. The cones partition the half-circle modulo $\pi$, so $\sum_j s_j=\pi/2$ and

$$
L=2\sum_j r_j\cos(\phi_j-\gamma_j)\sin s_j \le 2\sum_j\sin s_j.
$$

If there are at most 15 pairs, pad the $s_j$ with zeros and apply Jensen to obtain $L\le30\sin(\pi/30)<L_0$. Thus there are 16 pairs. If some $s_j\le0.05$, Jensen on the other 15 terms gives

```math
L\le 2\sin(0.05)+30\sin\left(\frac{\pi/2-0.05}{15}\right)\lt L_0.
```

Here $t\mapsto2\sin t+30\sin((\pi/2-t)/15)$ increases for $0<t<\pi/32$. Hence $s_j>0.05$ for all $j$. With $U=32\sin(\pi/32)$, another application of Jensen gives the bound

$$
2\sin(0.05)\sum_j(1-r_j)
\le U-L < 0.000009,
\qquad \sum_j(1-r_j)<0.0001 .
$$

All strict rational comparisons appear in the checker.

Suppose $b/L\ge B_0$. Then $b>L_0 B_0>\cos((\theta+\varepsilon)/2)$. For any two consecutive polar directions in $D$, consider the midpoint of their gap of length $\alpha_i$. Every vertex has angular distance at least $\alpha_i/2$ from this midpoint. As its norm is at most 1, its support value in that direction is at most $\cos(\alpha_i/2)$. It follows that all $\alpha_i<\theta+\varepsilon$. Rotate so $\phi_0=0$, and set $\phi_{16}=\pi$, $\delta_i=\alpha_i-\theta$, and $\eta_j=\phi_j-j\theta=\sum_{i<j}\delta_i$. We have $\sum_i\delta_i=0$ and $\delta_i\le\varepsilon$.

These conditions bound the total gap error and the total error in the polar directions:

$$
\sum_{i=0}^{15}|\delta_i|\le30\varepsilon,\qquad
\sum_{i=0}^{15}|\eta_i|\le120\varepsilon.
$$

Every admissible $\delta$ is a convex combination, with weights $(\varepsilon-\delta_h)/(16\varepsilon)$, of the 16 vectors whose $`h`$th entry is $-15\varepsilon$ and whose other entries are $\varepsilon$. At each such vector the first sum equals $30\varepsilon$, and the second equals $\bigl(h(h+1)+(15-h)(16-h)\bigr)\varepsilon/2\le120\varepsilon$. The two sums are convex functions of $\delta$, so the bounds hold throughout the simplex.

## Exact sign-code check

The 32 edges of $D$ come in 16 antipodal pairs. Since they are supplied by the 16 edges of $K$ and the 16 edges of $-K$, each side of $D$ is a translate of one side of a summand, and $K$ uses exactly one from each opposing pair of edge vectors. Its closed edge chain therefore gives a sign sequence $`c\in\{\pm1\}^{16}`$ with $\sum_{i=0}^{15}c_i e_i=0$, where $e_i=z_{i+1}-z_i$ and $z_{16}=-z_0$.

Identify the plane with the complex numbers and write $u(t)=e^{it}$. The matching regular edge is $`e_i^{\ast}=u((i+1)\theta)-u(i\theta)`$, of length $`\ell_{\ast}=2\sin(\pi/32)\in(0.195,0.2)`$. Moving the endpoints of $e_i$ radially to the circle changes it by at most $(1-r_i)+(1-r_{i+1})$, with $r_{16}=r_0$. After that move the edge is $u(\phi_i)(u(\theta+\delta_i)-1)$. The difference from $`e_i^{\ast}=u(i\theta)(u(\theta)-1)`$ has norm at most $`|\delta_i|+\ell_{\ast}|\eta_i|`$, by $|u(s)-u(t)|\le|s-t|$. Summing yields

```math
\sum_{i=0}^{15}|e_i-e_i^{\ast}|
\le 2\sum_{i=0}^{15}(1-r_i)+\sum_{i=0}^{15}|\delta_i|
  +\ell_{\ast}\sum_{i=0}^{15}|\eta_i|
<0.0002+(30+120\cdot0.2)\varepsilon=0.0137.
```

The regular edge sum factors as

```math
\left|\sum_i c_i e_i^{\ast}\right|
=\ell_{\ast}\left|\sum_i c_i u(i\theta)\right|.
```

The checker rounds the coordinates of $u(i\theta)$ to integers $X_i,Y_i$ in units of $10^{-6}$. To bound the error it encloses $\pi$ by Machin's formula, evaluates the sine and cosine Taylor polynomials of degree 24 at $i$ times the midpoint of that interval divided by 16, then rounds. The interval, Taylor remainder and rounding errors sum to less than $10^{-6}$ in each coordinate. Across all $2^{15}$ sequences with $c_0=1$, the minimum of the integer squared norm $(\sum_i c_iX_i)^2+(\sum_i c_iY_i)^2$ is $`6\,854\,048\,500>82\,000^2`$. Reversing all signs preserves the norm, so the same bound applies to every sign sequence. The total vector error is less than $32\cdot10^{-6}$, and hence the exact norm $|\sum_i c_i u(i\theta)|$ exceeds $0.082-0.000032>0.08$.

It follows that the regular edge sum has norm greater than $0.195\cdot0.08=0.0156$. The exact edge chain closes, so this norm must be at most $\sum_i|e_i-e_i^*|<0.0137$, a contradiction. Consequently $L>L_0$ implies $b/L<B_0$ at unit diameter.

## Integer competitors and strict separation

Take the upper chain of $A$ in clockwise order from left to right:

```math
\begin{gathered}
(-17126,0),\ (-15163,6447),\ (-11991,12393),
\ (-6772,16685),\ (0,17352),
\\ (6536,15366),\ (12557,12138),\ (16898,6837),\ (17578,0).
\end{gathered}
```

Reflect the seven non-axis vertices across the horizontal axis and append them in reverse order. The numerical angles in Guo and Luo provided a starting point for these coordinates. The verification uses the displayed integers. [Guo and Luo, arXiv:2608.08001v2, Appendix A.11](https://arxiv.org/html/2608.08001v2)

For every oriented edge of $A$, all other vertices lie strictly in its inward half-plane. The smallest inward determinant is $8777886$. The largest squared vertex distance is $1204377353$, so this is $d(A)^2$. For an edge with squared length $a_i$, use $\lfloor\sqrt{10^8 a_i}\rfloor$ as a lower bound for its length multiplied by $10^4$. Summing gives $1088509778$. Likewise $\lfloor\sqrt{10^8d(A)^2}\rfloor+1=347041403$ is a strict upper bound for $10^4d(A)$. In particular,

$$
\frac{L(A)}{d(A)}>\frac{1088509778}{347041403}>3.136541>L_0.
$$

Take the right chain of $B$ from top to bottom:

$$
\begin{gathered}
(0,3189329),\ (584383,3009091),\ (1124204,2722723),\\
(1414934,2173247),\ (1594171,1582299),\ (1532569,959693),\\
(1128727,465464),\ (637452,65605),\ (0,-569).
\end{gathered}
$$

Reflect the seven non-axis vertices and append them in reverse order. These integer coordinates are based on the published table. For every oriented edge the checker verifies that all other vertices are strictly inside its supporting half-plane. It then verifies an upper bound on each edge length and lower bound on the largest point-to-line distance. The least width is attained in an edge normal, because between consecutive difference-body edge normals the positive width satisfies $w''=-w<0$. The checker gives $L<10000010$ and $b>3172844$ in the integer coordinates. Thus this competitor satisfies $b/L>3172844/10000010>B_0$. [Audet, Hansen and Messine, *Isoperimetric Polygons of Maximum Width*, Table 2](https://doi.org/10.1007/s00454-008-9103-9)

A diameter minimizer has $L/d\ge L(A)/d(A)>L_0$. After scaling it to diameter $1$, the separating bound gives $b/L<B_0$. At the same perimeter, $B$ has a strictly greater least width.

At perimeter $1$, the two explicit convex losses are $`(x-1/3.136541)_+`$ and $`(0.317284-x)_+`$. The first has minimum expectation zero, witnessed by $A$ scaled to perimeter $1$. By continuity of directional width, every minimizer of that loss has $d\le1/3.136541$. It follows that $L/d\ge3.136541>L_0$ and its least width is below $B_0$. The second loss vanishes for $B$ scaled to perimeter $1$ and has positive expectation at every minimizer of the first.

## Reproducing the certificate

Run the [checker](../code/verify-hexadecagon-endpoints.py) with Python 3 as `python verify-hexadecagon-endpoints.py`. It uses only integers and exact fractions. A successful run exits without an assertion failure and prints `smallest rounded squared sign sum = 6854048500`.
