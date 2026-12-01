from fractions import Fraction as Q
from math import factorial, isqrt


def sin_poly(x, terms):
    return sum((-1)**k * x**(2*k+1) / factorial(2*k+1)
               for k in range(terms))


def cos_poly(x, terms):
    return sum((-1)**k * x**(2*k) / factorial(2*k)
               for k in range(terms))


def atan_poly(x, terms):
    return sum((-1)**k * x**(2*k+1) / (2*k+1)
               for k in range(terms))


pi_lo = Q("3.1415926")
pi_hi = Q("3.1415927")

# Machin's identity with alternating series enclosures for pi.
pilo = 16 * atan_poly(Q(1, 5), 12) - 4 * atan_poly(Q(1, 239), 11)
pihi = 16 * atan_poly(Q(1, 5), 11) - 4 * atan_poly(Q(1, 239), 12)
assert pi_lo < pilo < pihi < pi_hi

epsilon = Q(1, 4000)
l0 = Q("3.13654")
width_ratio = Q("0.317284")

a_lo, a_hi = pi_lo / 32, pi_hi / 32

# Perimeter above l0 forces 16 pairs of difference-body vertices,
# normal cone half-angles >0.05, and a small radial deficit.
t = Q("0.05")
assert 30 * sin_poly(pi_hi / 30, 3) < l0
assert 2 * sin_poly(t, 3) + 30 * sin_poly((pi_hi / 2 - t) / 15, 3) < l0
assert 32 * sin_poly(a_hi, 3) < l0 + Q("0.000009")
assert 2 * sin_poly(t, 2) * Q("0.0001") > Q("0.000009")

# Least width at least l0*width_ratio would cap all polar angle gaps.
assert cos_poly(a_lo + epsilon / 2, 3) < l0 * width_ratio

# Bounds on the normalized regular edge length.
chord_lower, chord_upper = Q("0.195"), Q("0.2")
assert chord_lower < 2 * sin_poly(a_lo, 2)
assert 2 * sin_poly(a_hi, 3) < chord_upper

# The rounded millionth-scale trigonometric coordinates have error <10^(-6).
scale = 1_000_000
pi_mid = (pi_lo + pi_hi) / 2
assert Q(1, 2 * scale) + (pi_hi - pi_lo) / 2 + (pi_hi**25 / factorial(25)) < Q(1, scale)
angles = [j * pi_mid / 16 for j in range(16)]
X = [round(scale * cos_poly(angle, 13)) for angle in angles]
Y = [round(scale * sin_poly(angle, 12)) for angle in angles]

def rounded_squared_norm(mask):
    signs = [1] + [1 if mask & (1 << j) else -1 for j in range(15)]
    sum_x = sum(sign * x for sign, x in zip(signs, X))
    sum_y = sum(sign * y for sign, y in zip(signs, Y))
    return sum_x * sum_x + sum_y * sum_y


least = min(rounded_squared_norm(mask) for mask in range(1 << 15))
assert least > 82_000**2
assert Q(82_000 - 2 * 16, scale) > Q("0.08")
edge_discrepancy = Q("0.0002") + (30 + 120 * chord_upper) * epsilon
assert edge_discrepancy == Q("0.0137") < chord_lower * Q("0.08")

def squared_distance(p, q):
    return (p[0] - q[0])**2 + (p[1] - q[1])**2


def inward_determinants(vertices, i):
    j = (i + 1) % len(vertices)
    x, y = vertices[i]
    x_next, y_next = vertices[j]
    dx, dy = x_next - x, y_next - y
    return [dy * (u - x) - dx * (v - y)
            for k, (u, v) in enumerate(vertices) if k not in (i, j)]


# Integer competitor A for the diameter objective.
upper = [
    (-17126, 0), (-15163, 6447), (-11991, 12393),
    (-6772, 16685), (0, 17352), (6536, 15366),
    (12557, 12138), (16898, 6837), (17578, 0),
]
vertices_a = upper + [(x, -y) for x, y in upper[-2:0:-1]]
assert len(set(vertices_a)) == 16
assert min(min(inward_determinants(vertices_a, i)) for i in range(16)) == 8777886
diameter_squared = max(squared_distance(p, q) for p in vertices_a for q in vertices_a)
assert diameter_squared == 1204377353
scale_a = 10_000
perimeter_a_lower = sum(
    isqrt(scale_a**2 * squared_distance(vertices_a[i], vertices_a[(i + 1) % 16]))
    for i in range(16)
)
diameter_a_upper = isqrt(scale_a**2 * diameter_squared) + 1
assert (perimeter_a_lower, diameter_a_upper) == (1088509778, 347041403)
assert Q(perimeter_a_lower, diameter_a_upper) > Q("3.136541") > l0

# Integer competitor B for the width objective.
right = [
    (0, 3189329), (584383, 3009091), (1124204, 2722723),
    (1414934, 2173247), (1594171, 1582299), (1532569, 959693),
    (1128727, 465464), (637452, 65605), (0, -569),
]
vertices_b = right + [(-x, y) for x, y in right[-2:0:-1]]
edge_upper = [611547, 611076, 621650, 617532, 625647, 638241,
              633434, 640878]
assert len(set(vertices_b)) == 16
for i, ell in enumerate(edge_upper + edge_upper[::-1]):
    inward = inward_determinants(vertices_b, i)
    assert min(inward) > 0
    assert squared_distance(vertices_b[i], vertices_b[(i + 1) % 16]) < ell**2
    assert max(inward) > 3172844 * ell
assert 2 * sum(edge_upper) == 10000010
assert Q(3172844, 2 * sum(edge_upper)) > width_ratio

print("smallest rounded squared sign sum =", least)
