"""Chapter 17 lab: discrete and continuous random variables.

Run:  python3 ch17_random_variables.py
Standard library only.
"""
import math
import random


def binom(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def trapezoid(f, a, b, n=20000):
    h = (b - a) / n
    return (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n))) * h


# ---- 1. Binomial PMF: errors in 8 bits, p = 0.1 ------------------------
n, p = 8, 0.1
pmf = [binom(n, p, k) for k in range(n + 1)]
print("k   P(K=k)   F(k)")
cum = 0.0
for k, q in enumerate(pmf):
    cum += q
    print(f"{k}   {q:.4f}   {cum:.4f}")
print(f"sum of the PMF = {sum(pmf):.6f}")

# ---- 2. Errors in a 1000-bit packet, BER 1e-3 --------------------------
n2, p2 = 1000, 1e-3
for k in range(4):
    print(f"P({k} errors) = {binom(n2, p2, k):.4f}   e^-1/k! = {math.exp(-1) / math.factorial(k):.4f}")
print(f"P(at least 3 errors) = {1 - sum(binom(n2, p2, k) for k in range(3)):.4f}")

# ---- 3. Geometric: transmissions until success -------------------------
ps = 0.8
print("P(first success on try k), p = 0.8:",
      [round((1 - ps) ** (k - 1) * ps, 4) for k in range(1, 5)],
      f" P(more than 3 tries) = {(1 - ps) ** 3:.4f}")

# ---- 4. Continuous uniform: random carrier phase -----------------------
print(f"phase uniform on [0, 2 pi): P(0 <= phase <= pi/2) = {(math.pi / 2) / (2 * math.pi):.4f}")

# ---- 5. Exponential density: f(x) = lam e^(-lam x) ---------------------
lam = 2.0


def f(x):
    return lam * math.exp(-lam * x)


print(f"integral of f from 0 to 20 = {trapezoid(f, 0, 20):.6f}")
print(f"P(X <= 1) = {trapezoid(f, 0, 1):.6f}; 1 - e^-lam = {1 - math.exp(-lam):.6f}")
print(f"P(0.5 <= X <= 1.5) = {trapezoid(f, 0.5, 1.5):.6f};"
      f" e^-1 - e^-3 = {math.exp(-1) - math.exp(-3):.6f}")
s, t = 0.5, 1.0
print(f"memoryless: P(X > s+t | X > s) = {math.exp(-lam * (s + t)) / math.exp(-lam * s):.6f};"
      f" P(X > t) = {math.exp(-lam * t):.6f}")

# ---- 6. Simulation against the PMF -------------------------------------
rng = random.Random(7)
N = 100000
counts = [0] * (n + 1)
for _ in range(N):
    counts[sum(rng.random() < p for _ in range(n))] += 1
print("k  simulated  exact")
for k in range(4):
    print(f"{k}  {counts[k] / N:.4f}     {pmf[k]:.4f}")

# ---- 7. Density by differentiating the CDF -----------------------------
x, h = 0.7, 1e-6
F = lambda x: 1 - math.exp(-lam * x)
print(f"(F(0.7 + h) - F(0.7 - h)) / 2h = {(F(x + h) - F(x - h)) / (2 * h):.6f}; f(0.7) = {f(x):.6f}")
