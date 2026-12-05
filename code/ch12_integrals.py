"""Chapter 12 lab: integrals, energy, power and RMS value.

Run:  python3 ch12_integrals.py
Standard library only.
"""
import math


def trapezoid(f, a, b, n=20000):
    """Trapezoid-rule estimate of the integral of f from a to b."""
    h = (b - a) / n
    s = 0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n))
    return s * h


# ---- 1. Fundamental theorem: numbers against antiderivatives -------------
rows = [
    ("x^2 on [0,3]", lambda x: x * x, 0, 3, 9.0),
    ("x^3 on [1,2]", lambda x: x ** 3, 1, 2, (16 - 1) / 4),
    ("e^x on [0,1]", math.exp, 0, 1, math.e - 1),
    ("cos x on [0,pi/2]", math.cos, 0, math.pi / 2, 1.0),
    ("1/x on [1,e]", lambda x: 1 / x, 1, math.e, 1.0),
]
for name, f, a, b, exact in rows:
    print(f"{name:18s} trapezoid {trapezoid(f, a, b):.6f}   antiderivative {exact:.6f}")

# ---- 2. Substitution and parts -------------------------------------------
sub = trapezoid(lambda x: 2 * x * math.exp(x * x), 0, 1)
print(f"integral of 2x e^(x^2), 0..1 = {sub:.6f}; e - 1 = {math.e - 1:.6f}")
parts = trapezoid(lambda x: x * math.exp(-x), 0, 50, 200000)
print(f"integral of x e^(-x), 0..50 = {parts:.6f}; antiderivative result 1")

# ---- 3. Decay: integral of e^(-t/tau) ------------------------------------
tau = 0.002
area = trapezoid(lambda t: math.exp(-t / tau), 0, 0.1, 200000)
print(f"integral of e^(-t/tau), tau = 2 ms: {area * 1e3:.4f} ms (tau = {tau * 1e3:.4f} ms)")

# ---- 4. Average, RMS and power of a sinusoid ------------------------------
A, f0 = 3.0, 50.0
T = 1 / f0
mean_val = trapezoid(lambda t: A * math.sin(2 * math.pi * f0 * t), 0, T) / T
mean_sq = trapezoid(lambda t: (A * math.sin(2 * math.pi * f0 * t)) ** 2, 0, T) / T
print(f"A = 3: mean over a period = {round(mean_val, 9) + 0.0:.6f}; mean square = {mean_sq:.4f} "
      f"(A^2/2 = {A * A / 2:.4f}); RMS = {math.sqrt(mean_sq):.4f} (A/sqrt2 = {A / math.sqrt(2):.4f})")
print(f"power of 3 V sinusoid in 50 ohm: {mean_sq / 50 * 1e3:.2f} mW")

# ---- 5. Energy of a pulse and of a decaying signal -----------------------
Ep = trapezoid(lambda t: 4.0, 0, 1e-3)
print(f"rectangular pulse, 2 V for 1 ms: integral of x^2 = {Ep:.2e} V^2 s")
Ed = trapezoid(lambda t: (math.exp(-t / tau)) ** 2, 0, 0.1, 200000)
print(f"x(t) = e^(-t/tau): energy = {Ed * 1e3:.4f} ms; tau/2 = {tau / 2 * 1e3:.4f} ms")

# ---- 6. Orthogonality over a whole number of periods ---------------------
w1, w2 = 2 * math.pi * 1.0, 2 * math.pi * 2.0
print("integral over 0..1:")
print(f"  cos(w1 t) cos(w2 t): {trapezoid(lambda t: math.cos(w1 * t) * math.cos(w2 * t), 0, 1) + 0.0:.6f}")
print(f"  cos(w1 t) cos(w1 t): {trapezoid(lambda t: math.cos(w1 * t) ** 2, 0, 1):.6f}")
print(f"  cos(w1 t) sin(w1 t): {round(trapezoid(lambda t: math.cos(w1 * t) * math.sin(w1 * t), 0, 1), 9) + 0.0:.6f}")

# ---- 7. Average value of a ramp and a link rate ---------------------------
avg = trapezoid(lambda t: 10.0 * t if t < 10 else 100.0, 0, 30, 30000) / 30
print(f"average link rate over 30 s = {avg:.2f} Mbit/s")
