# Convex order of random widths of polygons

[简体中文](README.zh-CN.md)

This repository proves the complete side-count classification for common minimizers of every convex loss of the uniformly random directional width at fixed perimeter.

For a convex polygon with $`n\ge 3`$ genuine vertices, a common minimizer exists exactly when $`n`$ has an odd divisor greater than one. In that case the common minimizers are the Reinhardt polygons. For powers of two, a variational argument forces the difference body of any hypothetical common minimizer to be a regular $`2n`$-gon, and the root-of-unity closure condition rules this out.

The main proof is in [English](proofs/polygon-width-powers-of-two.md) and [简体中文](proofs/polygon-width-powers-of-two.zh-CN.md). The earlier convex-order lower bound and equality characterization are included in [English](proofs/polygon-width-convex-order.md) and [简体中文](proofs/polygon-width-convex-order.zh-CN.md). A separate [exact certificate](proofs/hexadecagon-endpoint-certificate.md) separates the two endpoint objectives for hexadecagons, with an integer-arithmetic checker in [code/verify-hexadecagon-endpoints.py](code/verify-hexadecagon-endpoints.py).

## Reproduce

~~~
python -S -B code/verify-hexadecagon-endpoints.py
~~~

The checker prints `smallest rounded squared sign sum = 6854048500` after verifying every rational inequality and all $`2^{15}`$ sign codes.
