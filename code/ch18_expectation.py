"""Chapter 18 lab: expectation, variance, covariance and averaging noise.

Run:  python3 ch18_expectation.py
Standard library only.
"""
import math
import random
from itertools import product


def mean(xs):
    return sum(xs) / len(xs)


def var(xs):
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / len(xs)


def cov(xs, ys):
    mx, my = mean(xs), mean(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / len(xs)


def trapezoid(f, a, b, n=40000):
    h = (b - a) / n
    return (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n))) * h


# ---- 1. A fair die -----------------------------------------------------
die = [1, 2, 3, 4, 5, 6]
mu = mean(die)
ex2 = mean([x * x for x in die])
print(f"die: E[X] = {mu}; E[X^2] = {ex2:.4f}; Var = E[X^2] - mu^2 = {ex2 - mu * mu:.4f};"
      f" std = {math.sqrt(ex2 - mu * mu):.4f}; 35/12 = {35 / 12:.4f}")
print(f"Y = 2X + 3: E[Y] = {mean([2 * x + 3 for x in die])}, Var[Y] = {var([2 * x + 3 for x in die]):.4f},"
      f" 4 Var[X] = {4 * var(die):.4f}")

# ---- 2. Sum of two dice: variances add (independence) ------------------
sums = [a + b for a, b in product(die, die)]
print(f"two dice: E = {mean(sums)}; Var = {var(sums):.4f}; 2 x 35/12 = {2 * 35 / 12:.4f}")

# ---- 3. Binomial: mean n p, variance n p (1 - p) -----------------------
n, p = 8, 0.1
pmf = [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
m = sum(k * q for k, q in enumerate(pmf))
v = sum((k - m) ** 2 * q for k, q in enumerate(pmf))
print(f"binomial(8, 0.1): mean = {m:.4f} (n p = {n * p:.4f}); variance = {v:.4f} (n p (1-p) = {n * p * (1 - p):.4f})")

# ---- 4. Exponential: mean 1/lam, variance 1/lam^2 ----------------------
lam = 2.0
f = lambda x: lam * math.exp(-lam * x)
m1 = trapezoid(lambda x: x * f(x), 0, 20)
m2 = trapezoid(lambda x: x * x * f(x), 0, 20)
print(f"exponential(2): mean = {m1:.4f} (1/lam = {1 / lam:.4f}); variance = {m2 - m1 * m1:.4f} (1/lam^2 = {1 / lam ** 2:.4f})")

# ---- 5. Sinusoid with random phase: mean 0, mean square A^2/2 ----------
A, t0 = 3.0, 0.37
vals = [A * math.cos(2 * math.pi * 5 * t0 + 2 * math.pi * (k + 0.5) / 20000) for k in range(20000)]
print(f"A = 3, phase uniform: E[x] = {round(mean(vals), 9) + 0.0:.4f}; E[x^2] = {mean([x * x for x in vals]):.4f}"
      f" (A^2/2 = {A * A / 2:.4f})")

# ---- 6. Covariance and correlation -------------------------------------
xs = [1.0, 2.0, 3.0, 4.0, 5.0]
ys = [2.1, 3.9, 6.2, 7.8, 10.1]
zs = [5.0, 3.0, 4.0, 3.5, 4.5]
for name, w in (("y = about 2x", ys), ("z unrelated", zs)):
    c = cov(xs, w)
    r = c / math.sqrt(var(xs) * var(w))
    print(f"{name:13s}: Cov = {c:.4f}; correlation = {r:+.4f}")
neg = [-y for y in ys]
print(f"y reversed    : correlation = {cov(xs, neg) / math.sqrt(var(xs) * var(neg)):+.4f}")

# ---- 7. Var(X + Y) = Var X + Var Y + 2 Cov -----------------------------
tot = [a + b for a, b in zip(xs, ys)]
print(f"Var(X+Y) = {var(tot):.4f}; Var X + Var Y + 2 Cov = {var(xs) + var(ys) + 2 * cov(xs, ys):.4f}")

# ---- 8. Correlation is a cosine of an angle ----------------------------
cx = [x - mean(xs) for x in xs]
cy = [y - mean(ys) for y in ys]
dot = sum(a * b for a, b in zip(cx, cy))
cosang = dot / math.sqrt(sum(a * a for a in cx) * sum(b * b for b in cy))
print(f"cosine of the angle between centred lists = {cosang:.4f}")

# ---- 9. Averaging reduces noise ----------------------------------------
rng = random.Random(3)
sigma = 1.0
for navg in (1, 10, 100):
    est = [mean([rng.gauss(0, sigma) for _ in range(navg)]) for _ in range(4000)]
    print(f"average of {navg:3d} samples: std = {math.sqrt(var(est)):.4f} (sigma/sqrt(n) = {sigma / math.sqrt(navg):.4f})")
