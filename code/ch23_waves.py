"""Chapter 23 lab: a travelling wave solves the wave equation; E, B, S.

Run:  python3 ch23_waves.py
Standard library only.
"""
import math

eps0 = 8.8541878128e-12
mu0 = 4e-7 * math.pi
c = 1 / math.sqrt(mu0 * eps0)
eta0 = math.sqrt(mu0 / eps0)
print(f"c = {c:.6e} m/s; eta0 = sqrt(mu0/eps0) = {eta0:.3f} ohm")

# ---- 1. A travelling pulse f(z - c t) satisfies the wave equation ------
f = 1e6
w = 2 * math.pi * f
kk = w / c


def E(z, t):
    return math.cos(w * t - kk * z)


z0, t0 = 100.0, 3e-7
hz, ht = 1e-2, 1e-11
d2z = (E(z0 + hz, t0) - 2 * E(z0, t0) + E(z0 - hz, t0)) / hz ** 2
d2t = (E(z0, t0 + ht) - 2 * E(z0, t0) + E(z0, t0 - ht)) / ht ** 2
print(f"d2E/dz^2 = {d2z:.6f}; (1/c^2) d2E/dt^2 = {d2t / c ** 2:.6f}")
print(f"k = w/c = {kk:.6f} rad/m; wavelength = {2 * math.pi / kk:.3f} m")

# ---- 2. The pattern moves at c -----------------------------------------
t1 = 0.0
zpk0 = 0.0                     # crest of cos(w t - k z) at z = 0
t2 = 1e-6
zpk1 = c * t2                  # crest moved
print(f"crest at t = 0: z = 0; at t = 1 us: z = {zpk1:.3f} m; cos(w t - k z) there = {E(zpk1, t2):.6f}")

# ---- 3. Plane-wave energy: S = E^2 / eta0 ------------------------------
for E0 in (1.0, 10.0):
    print(f"E peak {E0:.0f} V/m: S = E0^2/(2 eta0) = {E0 ** 2 / (2 * eta0):.4e} W/m^2; B0 = {E0 / c * 1e9:.4f} nT")

# ---- 4. Field strength from power density ------------------------------
S = 1.0 / (4 * math.pi * 1000.0 ** 2)
Erms = math.sqrt(S * eta0)
print(f"isotropic 1 W at 1000 m: S = {S:.4e} W/m^2; E rms = sqrt(S eta0) = {Erms * 1e3:.3f} mV/m")
print(f"E rms from the 1/r law: sqrt(30 P)/r = {math.sqrt(30 * 1.0) / 1000.0 * 1e3:.3f} mV/m")

# ---- 5. Dipole radiation field falls as 1/r ----------------------------
for r in (1000.0, 2000.0):
    print(f"E rms at {r:.0f} m = {math.sqrt(30.0) / r * 1e3:.3f} mV/m")

# ---- 6. Energy split: electric = magnetic ------------------------------
E0 = 1.0
ue = 0.5 * eps0 * E0 ** 2
ub = 0.5 * (E0 / c) ** 2 / mu0
print(f"energy densities: electric {ue:.4e}, magnetic {ub:.4e} J/m^3")

# ---- 7. Reflection of a wave at a boundary (normal incidence) ----------
for er in (1.0, 4.0, 9.0):
    eta = eta0 / math.sqrt(er)
    gam = (eta - eta0) / (eta + eta0)
    print(f"air to eps_r = {er:.0f}: eta = {eta:.2f} ohm; reflection coefficient = {gam:+.4f}; reflected power = {gam ** 2:.4f}")
