"""Chapter 10 lab: rates of change, limits and accumulation.

Run:  python3 ch10_calculus.py
Standard library only.
"""
import math


def f(x):
    return x * x


# ---- 1. Difference quotients of x^2 at x = 3 ------------------------------
print("h        (f(3+h) - f(3)) / h")
for h in (1, 0.1, 0.01, 0.001, 1e-6):
    print(f"{h:<8g} {(f(3 + h) - f(3)) / h:.6f}")

# ---- 2. sin(x)/x as x -> 0 (radians) and in degrees -----------------------
for x in (1, 0.5, 0.1, 0.01, 0.001):
    print(f"x = {x:<6g} sin(x)/x = {math.sin(x) / x:.8f}")
x = math.radians(0.001)
print(f"if the angle were in degrees: sin(0.001 deg)/0.001 = {math.sin(x) / 0.001:.6f}")

# ---- 3. Sum of squares and the area under x^2 from 0 to 3 -----------------
n = 10
print("sum k^2 =", sum(k * k for k in range(1, n + 1)), " n(n+1)(2n+1)/6 =",
      n * (n + 1) * (2 * n + 1) // 6)
for n in (3, 30, 300, 3000):
    area = sum((3 / n) * (3 * k / n) ** 2 for k in range(1, n + 1))
    exact_form = 9 * (1 + 1 / n) * (1 + 1 / (2 * n))
    print(f"n = {n:5d}  right-hand sum = {area:.6f}  formula = {exact_form:.6f}")

# ---- 4. Accumulation undoes rate: area function A(x) = x^3/3 --------------
def area(x):
    return x ** 3 / 3


for x in (1.0, 2.0, 3.0):
    h = 1e-6
    rate = (area(x + h) - area(x)) / h
    print(f"x = {x}: A(x) = {area(x):.4f}, slope of A = {rate:.4f}, x^2 = {x * x:.4f}")

# ---- 5. Bits delivered by a variable-rate link ----------------------------
def rate_mbps(t):
    return 10.0 * t if t < 10 else 100.0      # ramp to 100 Mbit/s over 10 s, then constant


total_time, steps = 30.0, 30000
dt = total_time / steps
bits = sum(rate_mbps((i + 0.5) * dt) * dt for i in range(steps))
print(f"bits delivered in 30 s = {bits:.2f} Mbit; geometry: {0.5 * 10 * 100 + 20 * 100:.0f} Mbit; "
      f"average rate = {bits / total_time:.2f} Mbit/s")

# ---- 6. Capacitor charge from a current: Q = integral of i dt -------------
i_amp, T = 0.002, 0.5
q = sum(i_amp * (1 if (k * 0.001) < T else 0) * 0.001 for k in range(1000))
print(f"2 mA for 0.5 s delivers {q * 1e3:.3f} mC; Q = I t = {i_amp * T * 1e3:.3f} mC")
