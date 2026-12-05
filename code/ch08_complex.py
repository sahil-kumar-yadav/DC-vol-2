"""Chapter 8 lab: complex numbers, polar form, roots and constellations.

Run:  python3 ch08_complex.py
Standard library only.  (Python writes j for the imaginary unit.)
"""
import cmath
import math

z1, z2 = 3 + 4j, 1 - 2j
print("z1 + z2 =", z1 + z2, "  z1 - z2 =", z1 - z2)
print("z1 * z2 =", z1 * z2, " by hand: (3*1 - 4*(-2)) + j(3*(-2) + 4*1) =",
      (3 * 1 - 4 * (-2)), (3 * (-2) + 4 * 1))
print("z1 / z2 =", z1 / z2, " check z2 * (z1/z2) =", z2 * (z1 / z2))
print("conjugate of z1:", z1.conjugate(), " z1 * conj = ", z1 * z1.conjugate(),
      " |z1|^2 =", abs(z1) ** 2)

# ---- polar form and multiplication as rotation ----------------------------
r1, t1 = abs(z1), cmath.phase(z1)
r2, t2 = abs(z2), cmath.phase(z2)
print(f"z1: r = {r1:.4f}, theta = {math.degrees(t1):.2f} deg;  "
      f"z2: r = {r2:.4f}, theta = {math.degrees(t2):.2f} deg")
prod = z1 * z2
print(f"product: |z1 z2| = {abs(prod):.4f} = r1 r2 = {r1 * r2:.4f};  angle "
      f"{math.degrees(cmath.phase(prod)):.2f} = {math.degrees(t1 + t2):.2f} deg")
print("j * (1 + 0j) =", 1j * (1 + 0j), "  j * j =", 1j * 1j, "  -1 * z = rotation by 180 deg")
z = 1 + 0j
for n in range(1, 5):
    z *= 1j
    print(f"  j^{n} = {complex(round(z.real) + 0.0, round(z.imag) + 0.0)}")

# ---- de Moivre, roots of unity --------------------------------------------
z = 1 + 1j
print(f"(1+j)^8 = {z ** 8}, via polar: r^8 = {abs(z) ** 8:.1f}, angle 8*45 = 360 deg")
for n in (4, 8):
    roots = [cmath.rect(1, 2 * math.pi * k / n) for k in range(n)]
    print(f"{n}th roots of unity, all satisfy w^{n} = 1:",
          all(abs(w ** n - 1) < 1e-12 for w in roots))
print("4th roots:", [complex(round(w.real, 3) + 0.0, round(w.imag, 3) + 0.0) for w in
                     [cmath.rect(1, 2 * math.pi * k / 4) for k in range(4)]])

# ---- Quadratic with negative discriminant ---------------------------------
a, b, c = 1, 2, 5
d = b * b - 4 * a * c
roots = [(-b + s * cmath.sqrt(d)) / (2 * a) for s in (1, -1)]
print("x^2 + 2x + 5 = 0 ->", roots, " residuals:",
      [abs(a * x * x + b * x + c) for x in roots])

# ---- Constellations -------------------------------------------------------
qpsk = [complex(i, q) / math.sqrt(2) for i in (1, -1) for q in (1, -1)]
dmin = min(abs(p - q) for p in qpsk for q in qpsk if p != q)
print("QPSK points:", [complex(round(p.real, 4) + 0.0, round(p.imag, 4) + 0.0) for p in qpsk])
print(f"QPSK: |z| all = {[round(abs(p), 4) for p in qpsk]}, minimum distance = {dmin:.4f}")
qam = [complex(i, q) for i in (-3, -1, 1, 3) for q in (-3, -1, 1, 3)]
eavg = sum(abs(p) ** 2 for p in qam) / len(qam)
dmin16 = min(abs(p - q) for p in qam for q in qam if p != q)
print(f"16-QAM: {len(qam)} points, average |z|^2 = {eavg}, minimum distance = {dmin16}")
scale = 1 / math.sqrt(eavg)
print(f"scaled to unit average energy: minimum distance = {dmin16 * scale:.4f}")
