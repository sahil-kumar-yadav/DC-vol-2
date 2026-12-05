"""Chapter 3 lab: equations, simultaneous equations, quadratics and geometric series.

Run:  python3 ch03_algebra.py
Standard library only.
"""
import math
from fractions import Fraction

# ---- 1. Solving a linear equation and rearranging a formula ------------
# t = L / R  ->  R = L / t.   File of 1.2e10 bit sent in 40 s.
L, t = 1.2e10, 40.0
print(f"R = L / t = {L / t:.3e} bit/s")
# a x + b = c  ->  x = (c - b) / a
a, b, c = 3, 7, 25
print(f"3x + 7 = 25  ->  x = {(c - b) / a:.0f};  check: {3 * 6 + 7}")

# ---- 2. Two linear equations in two unknowns ---------------------------
# 2x + y = 7 ;  x - y = -1   (solve by elimination, exact fractions)
a1, b1, c1 = Fraction(2), Fraction(1), Fraction(7)
a2, b2, c2 = Fraction(1), Fraction(-1), Fraction(-1)
det = a1 * b2 - a2 * b1
x = (c1 * b2 - c2 * b1) / det
y = (a1 * c2 - a2 * c1) / det
print(f"2x + y = 7, x - y = -1 -> x = {x}, y = {y};  check: "
      f"{a1 * x + b1 * y}, {a2 * x + b2 * y}")
# Two-hop delay: 12 ms total, hop 2 is 3 ms longer than hop 1
print("hop delays (ms):", (12 - 3) / 2, (12 - 3) / 2 + 3)

# Latency and rate from two transfers: t0 + L/R = t for two (L, t) pairs
(l1, tt1), (l2, tt2) = (1e7, 0.15), (5e7, 0.55)
inv_r = (tt2 - tt1) / (l2 - l1)            # 1/R, by subtracting the equations
t0 = tt1 - l1 * inv_r
print(f"R = {1 / inv_r:.3e} bit/s, t0 = {t0:.3f} s;  check: "
      f"{t0 + l2 * inv_r:.3f} s")

# ---- 3. Quadratic equation a x^2 + b x + c = 0 -------------------------


def quad(a, b, c):
    d = b * b - 4 * a * c
    if d < 0:
        return d, None
    s = math.sqrt(d)
    return d, ((-b + s) / (2 * a), (-b - s) / (2 * a))


for a, b, c in [(1, -5, 6), (1, 2, 1), (1, 2, 5), (1, 3, 2)]:
    d, roots = quad(a, b, c)
    print(f"a={a} b={b:2d} c={c}: discriminant = {d:3d}, roots = {roots}")
r1, r2 = quad(1, -5, 6)[1]
print(f"check x^2-5x+6 at the roots: {r1**2 - 5 * r1 + 6:.1f}, "
      f"{r2**2 - 5 * r2 + 6:.1f}; sum = {r1 + r2:.0f}, product = {r1 * r2:.0f}")

# ---- 4. Sums and geometric series ---------------------------------------
n = 8
print("1+2+...+2^(n-1) =", sum(2 ** k for k in range(n)),
      "  2^n - 1 =", 2 ** n - 1)
for r, n in [(0.5, 10), (0.5, 40), (2, 8)]:
    direct = sum(r ** k for k in range(n))
    formula = (1 - r ** n) / (1 - r)
    print(f"r = {r}, n = {n:2d}: sum = {direct:.6f}, formula = {formula:.6f}")
print("infinite sum for r = 0.5 is 1/(1-r) =", 1 / (1 - 0.5))
echo = 0.1                         # each echo is 10 % of the previous
print(f"total gain with echoes: {1 / (1 - echo):.4f} (1.1111 expected)")
print("sum of 1..100 =", sum(range(1, 101)), " n(n+1)/2 =", 100 * 101 // 2)
