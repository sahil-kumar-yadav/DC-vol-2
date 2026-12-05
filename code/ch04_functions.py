"""Chapter 4 lab: functions, graphs, lines, piecewise functions, shifts and inverses.

Run:  python3 ch04_functions.py
Standard library only.
"""
import math

# ---- 1. A function as a table: n bits -> number of labels --------------
print("n bits -> 2^n labels:", [(n, 2 ** n) for n in range(1, 9)])

# ---- 2. Distance between two points ------------------------------------


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


print("distance (0,0)-(30,40) =", dist((0, 0), (30, 40)), "m;",
      " (1,2)-(4,6) =", dist((1, 2), (4, 6)))

# ---- 3. Straight line through two measured points ----------------------
(p1, p2) = ((10.0, 0.15), (50.0, 0.55))      # (L in Mbit, t in s)
m = (p2[1] - p1[1]) / (p2[0] - p1[0])         # slope, s per Mbit
c = p1[1] - m * p1[0]                         # intercept, s
print(f"slope m = {m:.4f} s/Mbit -> R = {1 / m:.0f} Mbit/s, intercept t0 = {c:.3f} s")
for L in (0, 60, 100):
    print(f"  L = {L:3d} Mbit -> t = {m * L + c:.3f} s")

# ---- 4. Inverse proportion t = L / R -------------------------------------
print("t = 800 Mbit / R:", [(R, 800 / R) for R in (50, 100, 200, 400)])

# ---- 5. Piecewise functions ----------------------------------------------


def limiter(v, gain=10.0, vsat=5.0):
    """Amplifier with gain that saturates at +-vsat."""
    return max(-vsat, min(vsat, gain * v))


def detector(v, vth=2.5):
    return 1 if v > vth else 0


print("limiter outputs:", [limiter(v) for v in (-1, -0.3, 0, 0.2, 0.5, 1)])
print("detector outputs:", [detector(v) for v in (0.4, 2.4, 2.5, 2.6, 4.6)])

# ---- 6. Shifting and scaling a triangular pulse --------------------------


def tri(x):
    return max(0.0, 1.0 - abs(x))


xs = [0.0, 0.25, 0.5, 1.5, 2.0, 2.5]
print("   x   tri(x)  tri(x-2)  0.5*tri(x-2)  tri(2x)")
for x in xs:
    print(f"{x:5.2f} {tri(x):7.2f} {tri(x - 2):9.2f} {0.5 * tri(x - 2):13.2f} "
          f"{tri(2 * x):8.2f}")
print("even/odd at x = 2: x^2 ->", 2 ** 2, (-2) ** 2, "; x^3 ->", 2 ** 3, (-2) ** 3)

# ---- 7. Composition and inverse -------------------------------------------


def f(x):
    return 2 * x + 3


def finv(y):
    return (y - 3) / 2


def g(x):
    return x * x


print("g(f(1)) =", g(f(1)), "  f(g(1)) =", f(g(1)), "  (order matters)")
print("f(finv(7)) =", f(finv(7)), "  finv(f(4)) =", finv(f(4)))
print("100 C ->", 1.8 * 100 + 32, "F;  98.6 F ->", round((98.6 - 32) / 1.8, 1), "C")
print("log2(2^10) =", math.log2(2 ** 10), "  2^log2(26) =",
      round(2 ** math.log2(26), 6))
