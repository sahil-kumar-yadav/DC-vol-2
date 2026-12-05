"""Chapter 13 lab: first- and second-order systems.

Run:  python3 ch13_diffeq.py
Standard library only.
"""
import cmath
import math

# ---- 1. RC step response: exact and by small steps -----------------------
R, C, V = 1000.0, 1e-6, 5.0
tau = R * C
print(f"R = 1 kohm, C = 1 uF: tau = {tau * 1e3:.3f} ms")
for k in (1, 2, 3, 5):
    frac = 1 - math.exp(-k)
    print(f"  t = {k} tau: v = {V * frac:.4f} V = {100 * frac:.1f} % of final value")
print(f"10-90 % rise time = tau ln 9 = {math.log(9):.4f} tau")

for steps_per_tau in (10, 100, 1000):
    h = tau / steps_per_tau
    v = 0.0
    for _ in range(3 * steps_per_tau):
        v += h * (V - v) / tau          # one small step of  tau dv/dt = V - v
    exact = V * (1 - math.exp(-3))
    print(f"  step h = tau/{steps_per_tau:<4d} v(3 tau) = {v:.5f} V, exact {exact:.5f} V,"
          f" error {abs(v - exact):.1e}")

# ---- 2. Mixing tank (same equation) --------------------------------------
Vt, F = 100.0, 5.0
tt = Vt / F
c60 = 1 - math.exp(-60 / tt)
print(f"tank 100 L, flow 5 L/s: tau = {tt:.0f} s; after 60 s the outlet is {100 * c60:.2f} % of the inlet concentration")

# ---- 3. RC low-pass filter, sinusoidal steady state ----------------------
fc = 1 / (2 * math.pi * R * C)
print(f"cut-off frequency 1/(2 pi RC) = {fc:.2f} Hz")
for ratio in (0.1, 1.0, 10.0, 100.0):
    w = ratio * 2 * math.pi * fc
    H = 1 / (1 + 1j * w * R * C)
    print(f"  f = {ratio:5.1f} fc: |H| = {abs(H):.4f} = {20 * math.log10(abs(H)):7.2f} dB,"
          f" phase = {math.degrees(cmath.phase(H)):7.2f} deg")

# ---- 4. Second-order roots ------------------------------------------------
w0 = 1000.0
print("s^2 + 2 zeta w0 s + w0^2 = 0, w0 = 1000 rad/s")
for zeta in (2.0, 1.0, 0.2):
    d = (2 * zeta * w0) ** 2 - 4 * w0 ** 2
    r1 = (-2 * zeta * w0 + cmath.sqrt(d)) / 2
    r2 = (-2 * zeta * w0 - cmath.sqrt(d)) / 2
    fmt = lambda z: f"{z.real + 0.0:.2f}{z.imag:+.2f}j"
    print(f"  zeta = {zeta}: roots {fmt(r1)}, {fmt(r2)}")

# ---- 5. Underdamped free response vs small-step simulation ---------------
zeta = 0.2
sig = zeta * w0
wd = w0 * math.sqrt(1 - zeta ** 2)
print(f"underdamped: sigma = {sig:.1f} 1/s, wd = {wd:.2f} rad/s")


def exact(t):
    return math.exp(-sig * t) * (math.cos(wd * t) + sig / wd * math.sin(wd * t))


y, ydot, h = 1.0, 0.0, 1e-6
t = 0.0
marks = [0.002, 0.004, 0.008]
out = []
for _ in range(int(0.008 / h)):
    ydot += h * (-2 * zeta * w0 * ydot - w0 ** 2 * y)
    y += h * ydot
    t += h
    if marks and abs(t - marks[0]) < h / 2:
        out.append((marks.pop(0), y))
for tm, ys in out:
    print(f"  t = {tm * 1e3:.0f} ms: simulated {ys:+.4f}, formula {exact(tm):+.4f}")
print(f"  envelope e^(-sigma t) at 8 ms = {math.exp(-sig * 0.008):.4f}")

# ---- 6. Series RLC resonance ----------------------------------------------
L, Cc, Rr = 1e-6, 10e-12, 5.0
f0 = 1 / (2 * math.pi * math.sqrt(L * Cc))
Q = 2 * math.pi * f0 * L / Rr
z = Rr / 2 * math.sqrt(Cc / L)
print(f"L = 1 uH, C = 10 pF, R = 5 ohm: f0 = {f0 / 1e6:.2f} MHz, Q = {Q:.2f},"
      f" zeta = {z:.4f} (1/(2Q) = {1 / (2 * Q):.4f}), bandwidth f0/Q = {f0 / Q / 1e6:.3f} MHz")
