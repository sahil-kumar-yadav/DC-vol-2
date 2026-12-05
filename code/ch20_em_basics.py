"""Chapter 20 lab: Coulomb's law, fields, capacitors, inductors, magnetic force.

Run:  python3 ch20_em_basics.py
Standard library only.
"""
import math

eps0 = 8.8541878128e-12          # F/m
k = 1 / (4 * math.pi * eps0)     # N m^2 / C^2
q_e = 1.602176634e-19            # C
m_e = 9.1093837015e-31           # kg

# ---- 1. Coulomb's law --------------------------------------------------
print(f"k = 1/(4 pi eps0) = {k:.4e} N m^2/C^2")
q1 = q2 = 1e-6
for r in (1.0, 2.0, 0.5):
    print(f"two 1 uC charges {r:3.1f} m apart: F = {k * q1 * q2 / r ** 2:.4e} N")

# ---- 2. Electric field of a point charge -------------------------------
Q = 1e-9
for r in (0.1, 0.2, 0.4):
    print(f"1 nC: E at {r:.1f} m = {k * Q / r ** 2:.2f} V/m")
print(f"force on an electron in 898.8 V/m: {q_e * 898.8:.3e} N; "
      f"acceleration {q_e * 898.8 / m_e:.3e} m/s^2")

# ---- 3. Spreading over a sphere ----------------------------------------
P = 1.0
for R in (100.0, 1000.0, 2000.0):
    print(f"isotropic 1 W at {R:6.0f} m: power per unit area = {P / (4 * math.pi * R ** 2):.4e} W/m^2")

# ---- 4. Voltage, current, resistor, power ------------------------------
print(f"field between plates: 12 V across 1 mm -> E = {12 / 1e-3:.0f} V/m")
print(f"charge 2 mC in 0.5 s: current = {2e-3 / 0.5 * 1e3:.1f} mA; 5 mA through 2 kohm: V = {5e-3 * 2e3:.1f} V,"
      f" P = {5e-3 ** 2 * 2e3 * 1e3:.1f} mW")

# ---- 5. Parallel-plate capacitor ---------------------------------------
A_, d_ = 1e-4, 1e-3
C = eps0 * A_ / d_
print(f"plates 1 cm^2, 1 mm apart: C = {C * 1e12:.4f} pF; at 12 V: Q = {C * 12 * 1e12:.3f} pC;"
      f" energy 1/2 C V^2 = {0.5 * C * 144 * 1e12:.3f} pJ")
print(f"halving the gap: C = {eps0 * A_ / (d_ / 2) * 1e12:.4f} pF")

# ---- 6. Inductor -------------------------------------------------------
L_, didt = 10e-6, 1.0 / 1e-6
print(f"L = 10 uH, current changing 1 A per microsecond: v = {L_ * didt:.1f} V;"
      f" energy at 2 A = {0.5 * L_ * 4 * 1e6:.1f} uJ")

# ---- 7. Magnetic force on a moving charge ------------------------------
v, B = 1e6, 1.0
print(f"electron at 1e6 m/s across B = 1 T: F = q v B = {q_e * v * B:.3e} N")


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


vel, Bf = (1e6, 0.0, 0.0), (0.0, 0.0, 1.0)
Fv = tuple(-q_e * c for c in cross(vel, Bf))
print(f"electron, v along +x, B along +z: F = ({Fv[0] + 0.0:.1e}, {Fv[1]:.3e}, {Fv[2] + 0.0:.1e}) N (along +y)")
print(f"parallel v and B: F = {cross((1.0, 0, 0), (2.0, 0, 0))}")
print(f"circular path radius m v/(q B) = {m_e * v / (q_e * B) * 1e6:.3f} um")
