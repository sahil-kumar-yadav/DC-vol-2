"""Chapter 7 lab: vectors, dot and cross products, and coordinate systems.

Run:  python3 ch07_vectors.py
Standard library only.
"""
import math
from itertools import product


def norm(v):
    return math.sqrt(sum(x * x for x in v))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


# ---- 1. Components, magnitude, direction, sum -------------------------------
a, b = (3.0, 4.0), (1.0, -2.0)
print("|a| =", norm(a), " angle =", round(math.degrees(math.atan2(a[1], a[0])), 2), "deg")
print("a + b =", tuple(x + y for x, y in zip(a, b)), " a - b =",
      tuple(x - y for x, y in zip(a, b)), " 2a =", tuple(2 * x for x in a))
s = tuple(x + y for x, y in zip(a, b))
print(f"|a+b| = {norm(s):.4f} <= |a| + |b| = {norm(a) + norm(b):.4f}")
u = tuple(x / norm(a) for x in a)
print("unit vector of a:", u, " |u| =", norm(u))

# ---- 2. Dot product and the angle between vectors -------------------------
p, q = (2.0, 1.0), (1.0, 3.0)
cos_t = dot(p, q) / (norm(p) * norm(q))
print(f"p.q = {dot(p, q)}, cos(theta) = {cos_t:.4f}, theta = "
      f"{math.degrees(math.acos(cos_t)):.2f} deg")
al, be = math.radians(70), math.radians(25)
pa = (2 * math.cos(al), 2 * math.sin(al))
pb = (3 * math.cos(be), 3 * math.sin(be))
print(f"components: {dot(pa, pb):.6f}; |a||b|cos(70-25) = "
      f"{2 * 3 * math.cos(al - be):.6f}")
print("perpendicular: (3,4).(-4,3) =", dot((3, 4), (-4, 3)))

# ---- 3. Correlation of bit patterns (+1/-1 vectors) -----------------------
x = [1, -1, 1, 1, -1, -1, 1, -1]
y = [1, 1, 1, -1, -1, -1, -1, -1]
hd = sum(1 for s, t in zip(x, y) if s != t)
print(f"x.y = {dot(x, y)}, N - 2*Hamming distance = {len(x) - 2 * hd} (distance {hd})")
ok = all(dot(s, t) == 8 - 2 * sum(1 for m, n in zip(s, t) if m != n)
         for s in product((1, -1), repeat=8) for t in [y])
print("identity holds for all 256 patterns versus y:", ok)

# ---- 4. Cross product -----------------------------------------------------
i, j, k = (1, 0, 0), (0, 1, 0), (0, 0, 1)
print("i x j =", cross(i, j), " j x k =", cross(j, k), " k x i =", cross(k, i),
      " j x i =", cross(j, i))
v, w = (1, 2, 3), (4, 5, 6)
c = cross(v, w)
print("v x w =", c, " v.c =", dot(v, c), " w.c =", dot(w, c))
lhs = norm(c) ** 2
rhs = norm(v) ** 2 * norm(w) ** 2 - dot(v, w) ** 2
print(f"|v x w|^2 = {lhs:.1f}, |v|^2 |w|^2 - (v.w)^2 = {rhs:.1f}")
print("E = (1,0,0), H = (0,2,0): E x H =", cross((1, 0, 0), (0, 2, 0)))

# ---- 5. Polar, cylindrical and spherical coordinates ----------------------
r, th = 5.0, math.radians(53.13)
x1, y1 = r * math.cos(th), r * math.sin(th)
print(f"polar (5, 53.13 deg) -> ({x1:.3f}, {y1:.3f}) -> r = {math.hypot(x1, y1):.3f}, "
      f"theta = {math.degrees(math.atan2(y1, x1)):.2f} deg")
R, theta, phi = 10.0, math.radians(60), math.radians(30)
X = R * math.sin(theta) * math.cos(phi)
Y = R * math.sin(theta) * math.sin(phi)
Z = R * math.cos(theta)
print(f"spherical (10, 60, 30 deg) -> ({X:.4f}, {Y:.4f}, {Z:.4f})")
Rb = math.sqrt(X * X + Y * Y + Z * Z)
print(f"back: R = {Rb:.4f}, theta = {math.degrees(math.acos(Z / Rb)):.2f}, "
      f"phi = {math.degrees(math.atan2(Y, X)):.2f}")

# ---- 6. 3-D distance between two stations ---------------------------------
tx, rx = (0.0, 0.0, 30.0), (400.0, 300.0, 1.5)
print(f"tx-rx distance = {norm(tuple(m - n for m, n in zip(rx, tx))):.2f} m "
      f"(ground distance {math.hypot(400, 300):.1f} m)")

# ---- 7. Patterns close to x (exercise helper) -----------------------------
near = sum(1 for yy in product((1, -1), repeat=8) if dot(x, yy) >= 4)
print("patterns y with x.y >= 4:", near, " (1 + 8 + 28 = 37)")
