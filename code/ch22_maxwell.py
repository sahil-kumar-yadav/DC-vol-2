"""Chapter 22 lab: Faraday's law, displacement current, and the speed c.

Run:  python3 ch22_maxwell.py
Standard library only.
"""
import math

eps0 = 8.8541878128e-12
mu0 = 4e-7 * math.pi

# ---- 1. The speed from the two constants -------------------------------
c = 1 / math.sqrt(mu0 * eps0)
print(f"1/sqrt(mu0 eps0) = {c:.6e} m/s")

# ---- 2. Faraday: emf = -d(flux)/dt for a loop in a changing B ----------
A = 0.01              # loop area, m^2
B0, f = 1e-3, 1000.0  # B(t) = B0 sin(2 pi f t)
w = 2 * math.pi * f
flux = lambda t: B0 * A * math.sin(w * t)
t, h = 0.0, 1e-9
emf_num = -(flux(t + h) - flux(t - h)) / (2 * h)
print(f"B0 = 1 mT, f = 1 kHz, A = 100 cm^2: emf at t = 0 (numerical) = {emf_num * 1e3:.4f} mV")
print(f"peak emf = w B0 A = {w * B0 * A * 1e3:.4f} mV")
for f2 in (1e3, 1e6):
    print(f"peak emf at {f2:.0e} Hz = {2 * math.pi * f2 * B0 * A:.4f} V")

# ---- 3. Displacement current in a capacitor ----------------------------
C = eps0 * 1e-4 / 1e-3   # 1 cm^2, 1 mm
dvdt = 1e6               # V/s
print(f"capacitor C = {C * 1e12:.4f} pF, dv/dt = 1e6 V/s: conduction current C dv/dt = {C * dvdt * 1e6:.4f} uA")
E_rate = dvdt / 1e-3
print(f"dE/dt = {E_rate:.1e} V/(m s); eps0 A dE/dt = {eps0 * 1e-4 * E_rate * 1e6:.4f} uA")

# ---- 4. Magnetic field made by the displacement current ----------------
Id = eps0 * 1e-4 * E_rate
r = 0.005
print(f"B around the gap at r = 5 mm: mu0 Id r / (2 pi a^2) with a^2 = A/pi")
a2 = 1e-4 / math.pi
print(f"B = {mu0 * Id * r / (2 * math.pi * a2) * 1e12:.4f} pT")

# ---- 5. Maxwell's four equations in a plane wave: E and B in step ------
E0 = 1.0
print(f"plane wave: E = 1 V/m gives B = E/c = {E0 / c * 1e9:.4f} nT")

# ---- 6. Curl and divergence on a small square (numerical) --------------
def vfield(x, y):
    return (-y, x)   # rotating flow

dx = 1e-3
circ = (vfield(0, -dx / 2)[0] * dx + vfield(dx / 2, 0)[1] * dx
        - vfield(0, dx / 2)[0] * dx - vfield(-dx / 2, 0)[1] * dx)
print(f"rotating field (-y, x): circulation per unit area = {circ / dx ** 2:.4f}")


def sfield(x, y):
    return (x, y)    # spreading flow


out = (sfield(dx / 2, 0)[0] - sfield(-dx / 2, 0)[0]) * dx + (sfield(0, dx / 2)[1] - sfield(0, -dx / 2)[1]) * dx
print(f"spreading field (x, y): outflow per unit area = {out / dx ** 2:.4f}")
