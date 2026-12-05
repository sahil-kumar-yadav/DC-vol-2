"""Chapter 6 lab: angles, sine and cosine, identities, sinusoids and phase.

Run:  python3 ch06_trig.py
Standard library only.
"""
import math

# ---- 1. Degrees and radians ----------------------------------------------
for deg in (30, 45, 60, 90, 180, 360):
    print(f"{deg:4d} deg = {math.radians(deg):.4f} rad = {deg / 180:.4f} pi")

# ---- 2. Special angles ----------------------------------------------------
print(" deg    sin     cos     tan")
for deg in (0, 30, 45, 60, 90):
    r = math.radians(deg)
    t = math.tan(r) if deg != 90 else float("inf")
    print(f"{deg:4d} {math.sin(r):7.4f} {math.cos(r):7.4f} {t:7.4f}")
print(f"1/2 = 0.5, sqrt(2)/2 = {math.sqrt(2) / 2:.4f}, sqrt(3)/2 = {math.sqrt(3) / 2:.4f}")

# ---- 3. Identities, checked at several angles -------------------------------
worst = 0.0
for deg in range(-360, 361, 15):
    a = math.radians(deg)
    b = math.radians(37)
    e1 = abs(math.sin(a) ** 2 + math.cos(a) ** 2 - 1)
    e2 = abs(math.cos(a + b) - (math.cos(a) * math.cos(b) - math.sin(a) * math.sin(b)))
    e3 = abs(math.sin(a + b) - (math.sin(a) * math.cos(b) + math.cos(a) * math.sin(b)))
    worst = max(worst, e1, e2, e3)
print(f"largest identity error over 49 angles: {worst:.1e}")
a, b = math.radians(50), math.radians(20)
print(f"cos a cos b = {math.cos(a) * math.cos(b):.6f}, "
      f"[cos(a-b) + cos(a+b)]/2 = {(math.cos(a - b) + math.cos(a + b)) / 2:.6f}")

# ---- 4. Sinusoid, period and phase ----------------------------------------
A, f, phi = 2.0, 1000.0, math.pi / 3
T = 1 / f
w = 2 * math.pi * f
print(f"f = {f:.0f} Hz, T = {T * 1e3:.3f} ms, omega = {w:.2f} rad/s")
for k in range(5):
    t = k * T / 4
    print(f"  t = {t * 1e3:.3f} ms  x = {A * math.cos(w * t + phi):7.4f}")
print(f"x(0) = {A * math.cos(phi):.4f}, x(T) = {A * math.cos(w * T + phi):.4f}")
tau = 0.25e-6
print(f"delay {tau * 1e6:.2f} us at 1 MHz -> phase {-360 * 1e6 * tau:.1f} deg")
d, f_hz, c = 0.01, 2.4e9, 299792458.0
tau = d / c
print(f"1 cm extra path at 2.4 GHz: delay {tau * 1e12:.3f} ps, "
      f"phase {360 * f_hz * tau:.2f} deg")

# ---- 5. I/Q form ----------------------------------------------------------
A, phi = 5.0, math.radians(53.13)
I, Q = A * math.cos(phi), A * math.sin(phi)
t = 0.123e-3
lhs = A * math.cos(w * t + phi)
rhs = I * math.cos(w * t) - Q * math.sin(w * t)
print(f"I = {I:.3f}, Q = {Q:.3f}; A cos(wt+phi) = {lhs:.6f}, I cos - Q sin = {rhs:.6f}")

# ---- 6. Inverse functions -------------------------------------------------
print(f"angle of (3, 4) = {math.degrees(math.atan2(4, 3)):.2f} deg; "
      f"of (-3, 4) = {math.degrees(math.atan2(4, -3)):.2f} deg; "
      f"atan(4/-3) alone = {math.degrees(math.atan(4 / -3)):.2f} deg")
print(f"sin(x)/x for small x: {[round(math.sin(x) / x, 6) for x in (1, 0.1, 0.01)]}")
