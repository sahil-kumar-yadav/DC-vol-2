"""Chapter 21 lab: superposition, dipole field, flux, potential, wire field.

Run:  python3 ch21_fields.py
Standard library only.
"""
import math

eps0 = 8.8541878128e-12
k = 1 / (4 * math.pi * eps0)
mu0 = 4e-7 * math.pi


def field(q, src, pt):
    """Electric field vector of point charge q at src, evaluated at pt."""
    dx, dy = pt[0] - src[0], pt[1] - src[1]
    r = math.hypot(dx, dy)
    e = k * q / r ** 2
    return (e * dx / r, e * dy / r)


# ---- 1. Superposition: +1 nC at (-0.1,0) and +1 nC at (0.1,0) ----------
a, b = field(1e-9, (-0.1, 0), (0, 0.1)), field(1e-9, (0.1, 0), (0, 0.1))
tot = (a[0] + b[0], a[1] + b[1])
print(f"two equal charges, point (0, 0.1): Ex = {tot[0]:.3e}, Ey = {tot[1]:.2f} V/m")
mid = field(1e-9, (-0.1, 0), (0, 0))
mid2 = field(1e-9, (0.1, 0), (0, 0))
print(f"midpoint between them: E = ({mid[0] + mid2[0]:.1f}, {mid[1] + mid2[1]:.1f}) V/m")

# ---- 2. Dipole: +1 nC and -1 nC, 0.02 m apart --------------------------
d = 0.02
p = 1e-9 * d
print(f"dipole moment p = q d = {p:.2e} C m")
for r in (0.2, 0.4, 0.8):
    ep = field(1e-9, (d / 2, 0), (r, 0))
    em = field(-1e-9, (-d / 2, 0), (r, 0))
    exact = ep[0] + em[0]
    approx = 2 * k * p / r ** 3
    print(f"on axis r = {r:.1f} m: exact {exact:.4e}, 2kp/r^3 = {approx:.4e} V/m")
print("point charge 1 nC at 0.8 m: " f"{k * 1e-9 / 0.8 ** 2:.3f} V/m")

# ---- 3. Flux through a sphere is independent of radius -----------------
Q = 1e-9
for R in (0.1, 0.5, 2.0):
    flux = (k * Q / R ** 2) * 4 * math.pi * R ** 2
    print(f"sphere R = {R:.1f} m: flux = E 4 pi R^2 = {flux:.4f} V m; Q/eps0 = {Q / eps0:.4f}")

# ---- 4. Potential and the field as its slope ---------------------------
V = lambda r: k * Q / r
print(f"V at 0.1, 0.2, 0.4 m: {V(0.1):.2f}, {V(0.2):.2f}, {V(0.4):.2f} V")
h = 1e-6
print(f"-dV/dr at 0.2 m = {-(V(0.2 + h) - V(0.2 - h)) / (2 * h):.2f} V/m; E(0.2) = {k * Q / 0.2 ** 2:.2f}")
print(f"work to bring 1 nC from 0.4 m to 0.1 m: q (V(0.1) - V(0.4)) = {Q * (V(0.1) - V(0.4)):.3e} J")

# ---- 5. Magnetic field of a long straight wire -------------------------
for r in (0.01, 0.02, 0.1):
    print(f"I = 10 A, r = {r:.2f} m: B = mu0 I / (2 pi r) = {mu0 * 10 / (2 * math.pi * r) * 1e6:.1f} uT")

# ---- 6. Force between two parallel wires -------------------------------
print(f"two wires 1 A each, 1 m apart: force per metre = mu0 I1 I2 / (2 pi d) = {mu0 / (2 * math.pi):.3e} N/m")

# ---- 7. Field at the centre of a circular loop -------------------------
print(f"loop radius 5 cm, 2 A: B at centre = mu0 I / (2 R) = {mu0 * 2 / (2 * 0.05) * 1e6:.2f} uT")

# ---- 8. Field of a long solenoid ---------------------------------------
print(f"solenoid 1000 turns/m, 1 A: B = mu0 n I = {mu0 * 1000 * 1 * 1e3:.3f} mT")
