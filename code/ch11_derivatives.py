"""Chapter 11 lab: derivatives, optimisation and Euler's formula.

Run:  python3 ch11_derivatives.py
Standard library only.
"""
import cmath
import math


def slope(f, x, h=1e-6):
    """Central difference quotient, a numerical estimate of f'(x)."""
    return (f(x + h) - f(x - h)) / (2 * h)


# ---- 1. Rules checked against numerical slopes ---------------------------
x0 = 1.3
checks = [
    ("x^3", lambda x: x ** 3, 3 * x0 ** 2),
    ("e^x", math.exp, math.exp(x0)),
    ("sin x", math.sin, math.cos(x0)),
    ("cos x", math.cos, -math.sin(x0)),
    ("ln x", math.log, 1 / x0),
    ("sin(3x)", lambda x: math.sin(3 * x), 3 * math.cos(3 * x0)),
    ("x sin x", lambda x: x * math.sin(x), math.sin(x0) + x0 * math.cos(x0)),
    ("1/x", lambda x: 1 / x, -1 / x0 ** 2),
]
print(f"at x = {x0}: numerical slope vs rule")
for name, f, rule in checks:
    print(f"  {name:8s} {slope(f, x0):10.6f} {rule:10.6f}")

# ---- 2. The two limits behind sin and cos --------------------------------
for h in (0.1, 0.01, 0.001):
    print(f"h = {h:<6g} (cos h - 1)/h = {(math.cos(h) - 1) / h:.6f}"
          f"   (e^h - 1)/h = {(math.exp(h) - 1) / h:.6f}")

# ---- 3. Maximum power transfer -------------------------------------------
V, Rs = 10.0, 50.0


def power(R):
    return V ** 2 * R / (R + Rs) ** 2


best = max((power(r / 10), r / 10) for r in range(1, 5001))
print(f"load power scan: maximum {best[0]:.4f} W at R = {best[1]:.1f} ohm")
print(f"  P(25) = {power(25):.4f} W, P(50) = {power(50):.4f} W,"
      f" P(100) = {power(100):.4f} W, V^2/(4 Rs) = {V ** 2 / (4 * Rs):.4f} W")

# ---- 4. Euler's formula: g(theta) = (cos + j sin) e^(-j theta) is constant
for th in (0.0, 0.5, 1.0, 2.0, 3.0):
    g = complex(math.cos(th), math.sin(th)) * cmath.exp(-1j * th)
    print(f"theta = {th:3.1f}: g = {complex(round(g.real, 12) + 0.0, round(g.imag, 12) + 0.0)}")

# ---- 5. Instantaneous frequency of a chirp -------------------------------
f0, k = 1000.0, 2000.0       # start frequency (Hz) and sweep rate (Hz/s)


def phase(t):
    return 2 * math.pi * (f0 * t + 0.5 * k * t * t)


for t in (0.0, 0.5, 1.0):
    print(f"t = {t:.1f} s: instantaneous frequency"
          f" {slope(phase, t, 1e-5) / (2 * math.pi):.1f} Hz,"
          f" formula {f0 + k * t:.1f} Hz")

# ---- 6. Capacitor current i = C dv/dt ------------------------------------
C = 10e-6
w = 2 * math.pi * 50


def v(t):
    return 5 * math.sin(w * t)


t1 = 0.002
print(f"C = 10 uF, v = 5 sin(wt): i({t1 * 1e3:.0f} ms) = {C * slope(v, t1, 1e-7) * 1e3:.4f} mA,"
      f" formula {C * 5 * w * math.cos(w * t1) * 1e3:.4f} mA")

# ---- 7. Small-change approximation ---------------------------------------
x, dx = 100.0, 1.0
print(f"10 log10(101) - 10 log10(100) = {10 * math.log10(101) - 10 * math.log10(100):.4f} dB;"
      f" linear estimate (10/ln10) dx/x = {10 / math.log(10) * dx / x:.4f} dB")
