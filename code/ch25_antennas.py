"""Chapter 25 lab: directivity, effective area, Friis, free-space path loss.

Run:  python3 ch25_antennas.py
Standard library only.
"""
import math

c = 299792458.0


def db(x):
    return 10 * math.log10(x)


# ---- 1. Directivity of a short and a half-wave dipole ------------------
def integrate(g, a, b, n=20000):
    h = (b - a) / n
    return (0.5 * (g(a) + g(b)) + sum(g(a + i * h) for i in range(1, n))) * h


# short dipole: U ~ sin^2(theta); half-wave: U ~ (cos(pi/2 cos th)/sin th)^2
def u_short(th):
    return math.sin(th) ** 2


def u_half(th):
    s = math.sin(th)
    return 0.0 if s < 1e-12 else (math.cos(math.pi / 2 * math.cos(th)) / s) ** 2


for name, u in (("isotropic", lambda th: 1.0), ("short dipole", u_short), ("half-wave dipole", u_half)):
    total = 2 * math.pi * integrate(lambda th: u(th) * math.sin(th), 0, math.pi)
    d = 4 * math.pi * u(math.pi / 2) / total
    print(f"{name:17s}: D = {d:.4f} = {db(d):.2f} dBi")

# ---- 2. Beam width and directivity of an ideal pencil beam -------------
for width in (60, 30, 10):
    omega = 2 * math.pi * (1 - math.cos(math.radians(width / 2)))
    print(f"cone of full width {width:2d} deg: solid angle {omega:.4f} sr, D = 4 pi / omega = {4 * math.pi / omega:.1f} = {db(4 * math.pi / omega):.2f} dBi")

# ---- 3. Effective area -------------------------------------------------
for f, g in ((900e6, 1.64), (2.4e9, 1.64), (28e9, 100.0)):
    lam = c / f
    print(f"f = {f:.2e} Hz, G = {g}: Ae = G lambda^2 / (4 pi) = {g * lam ** 2 / (4 * math.pi) * 1e4:.4f} cm^2")

# ---- 4. Friis and free-space path loss ---------------------------------
def fspl(d, f):
    return (4 * math.pi * d * f / c) ** 2


for d, f in ((1000.0, 900e6), (1000.0, 2.4e9), (100.0, 28e9)):
    L = fspl(d, f)
    print(f"d = {d:6.0f} m, f = {f:.2e} Hz: FSPL = {L:.4e} = {db(L):.2f} dB")
d, f = 1000.0, 900e6
const = 20 * math.log10(4 * math.pi * 1e3 * 1e6 / c)
print(f"constant 20 log10(4 pi 1e3 1e6 / c) = {const:.3f}")
print(f"check: {const:.3f} + 20 log10(d_km) + 20 log10(f_MHz) = {const + 20 * math.log10(d / 1000) + 20 * math.log10(f / 1e6):.2f} dB")
print(f"doubling the distance adds {db(fspl(2000.0, f) / fspl(1000.0, f)):.2f} dB; doubling the frequency adds {db(fspl(1000.0, 2 * f) / fspl(1000.0, f)):.2f} dB")

# ---- 5. A link budget --------------------------------------------------
pt_dbm, gt, gr = 30.0, 10.0, 3.0
d, f = 5000.0, 900e6
l_db = db(fspl(d, f))
pr = pt_dbm + gt + gr - l_db
print(f"Pt = 30 dBm, Gt = 10 dBi, Gr = 3 dBi, d = 5 km, 900 MHz: FSPL = {l_db:.2f} dB, Pr = {pr:.2f} dBm")

# ---- 6. Friis versus the spreading-sphere argument ---------------------
pt, d = 1.0, 1000.0
lam = c / 900e6
s_density = pt / (4 * math.pi * d ** 2)
ae = lam ** 2 / (4 * math.pi)
print(f"isotropic 1 W, 1 km, 900 MHz: S = {s_density:.4e} W/m^2; Ae = {ae * 1e4:.2f} cm^2; Pr = S Ae = {s_density * ae:.4e} W")
print(f"Friis: Pt (lambda / (4 pi d))^2 = {pt * (lam / (4 * math.pi * d)) ** 2:.4e} W")

# ---- 7. Half-power beam width of the dipole pattern --------------------
target = 0.5 * u_half(math.pi / 2)
th = math.pi / 2
while u_half(th) > target:
    th -= 1e-5
print(f"half-wave dipole half-power beam width = {2 * math.degrees(math.pi / 2 - th):.2f} deg")
