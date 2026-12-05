"""Chapter 9 lab: Euler's formula, phasors and roots of unity.

Run:  python3 ch09_euler.py
Standard library only.
"""
import cmath
import math

# ---- 1. Euler's formula and its series ------------------------------------
theta = 1.0
lhs = cmath.exp(1j * theta)
rhs = complex(math.cos(theta), math.sin(theta))
print(f"e^(j1) = {lhs:.6f}   cos 1 + j sin 1 = {rhs:.6f}")
for terms in (2, 4, 8, 12):
    s = sum((1j * theta) ** n / math.factorial(n) for n in range(terms))
    print(f"  series with {terms:2d} terms: {s:.6f}  error {abs(s - lhs):.1e}")
for name, th in [("pi", math.pi), ("pi/2", math.pi / 2), ("2 pi", 2 * math.pi)]:
    v = cmath.exp(1j * th)
    print(f"e^(j {name}) = {complex(round(v.real, 12) + 0.0, round(v.imag, 12) + 0.0)}")
print(f"|e^(j theta)| for 5 angles: {[round(abs(cmath.exp(1j * t)), 6) for t in (0, 1, 2, 3, 4)]}")

# ---- 2. cos and sin from exponentials -------------------------------------
t = 0.7
c = (cmath.exp(1j * t) + cmath.exp(-1j * t)) / 2
s = (cmath.exp(1j * t) - cmath.exp(-1j * t)) / 2j
print(f"cos 0.7 = {math.cos(t):.6f} vs {c.real:.6f};  sin 0.7 = {math.sin(t):.6f} vs {s.real:.6f}")
a, b = 0.9, 0.4
print(f"cos(a+b) = {math.cos(a + b):.6f}; Re[e^(ja) e^(jb)] = {(cmath.exp(1j * a) * cmath.exp(1j * b)).real:.6f}")

# ---- 3. Phasors -----------------------------------------------------------
p = 3 + 4j
print(f"3 cos(wt) + 4 cos(wt + 90 deg): phasor sum = {p}, amplitude {abs(p):.3f}, "
      f"phase {math.degrees(cmath.phase(p)):.2f} deg")
w = 2 * math.pi * 50.0
tt = 0.003
direct = 3 * math.cos(w * tt) + 4 * math.cos(w * tt + math.pi / 2)
viaphasor = abs(p) * math.cos(w * tt + cmath.phase(p))
print(f"check at t = 3 ms: direct {direct:.6f}, phasor {viaphasor:.6f}")

# ---- 4. Two paths (multipath) ---------------------------------------------
for deg in (0, 60, 120, 180):
    tot = 1 + 0.5 * cmath.exp(1j * math.radians(deg))
    print(f"direct 1.0 + echo 0.5 at {deg:3d} deg: |sum| = {abs(tot):.4f}")

# ---- 5. Time delay as phase -----------------------------------------------
f, tau = 2.4e9, 1e-11
ph = -2 * math.pi * f * tau
print(f"delay 10 ps at 2.4 GHz: phase factor angle {math.degrees(ph):.2f} deg")
w0 = 2 * math.pi * 1e6
t0 = 0.3e-6
print(f"e^(jw(t-tau)) vs e^(jwt) e^(-jw tau): "
      f"{cmath.exp(1j * w0 * (t0 - 1e-7)):.6f} {cmath.exp(1j * w0 * t0) * cmath.exp(-1j * w0 * 1e-7):.6f}")

# ---- 6. I/Q and complex baseband ------------------------------------------
I, Q = 1.0, -1.0
wc = 2 * math.pi * 10.0
tq = 0.0371
real_form = I * math.cos(wc * tq) - Q * math.sin(wc * tq)
cplx_form = ((I + 1j * Q) * cmath.exp(1j * wc * tq)).real
print(f"x(t) = I cos - Q sin = {real_form:.6f}; Re[(I + jQ) e^(jwt)] = {cplx_form:.6f}")

# ---- 7. Roots of unity sum to zero ----------------------------------------
for n in (4, 8, 16):
    total = sum(cmath.exp(2j * math.pi * k / n) for k in range(n))
    print(f"sum of the {n} roots of unity = {abs(total):.1e}")
r = cmath.exp(2j * math.pi / 8)
print(f"geometric formula (1 - r^8)/(1 - r) = {abs((1 - r ** 8) / (1 - r)):.1e}")
