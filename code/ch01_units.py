"""Chapter 1 lab: units, dimensions, significant figures and error propagation.

Run:  python3 ch01_units.py
Standard library only.
"""
import math

# ---- 1. A tiny quantity class that tracks dimensions -------------------
BASE = ("m", "s", "bit")          # length, time, information


class Qty:
    """A number together with the exponents of the base units m, s and bit."""

    def __init__(self, value, m=0, s=0, bit=0):
        self.value, self.dims = value, (m, s, bit)

    def __mul__(self, other):
        d = [a + b for a, b in zip(self.dims, other.dims)]
        return Qty(self.value * other.value, *d)

    def __truediv__(self, other):
        d = [a - b for a, b in zip(self.dims, other.dims)]
        return Qty(self.value / other.value, *d)

    def unit(self):
        parts = [f"{u}^{e}" for u, e in zip(BASE, self.dims) if e != 0]
        return " ".join(parts) if parts else "(pure number)"


f = Qty(2.4e9, s=-1)              # frequency in Hz = 1/s
c = Qty(299792458.0, m=1, s=-1)   # speed of light in m/s
lam = c / f                       # wavelength = c / f
print(f"wavelength = {lam.value:.5f} [{lam.unit()}]")

L = Qty(1.2e10, bit=1)            # file size in bits
R = Qty(3.0e8, bit=1, s=-1)       # rate in bit/s
t = L / R
print(f"time = L/R = {t.value:.1f} [{t.unit()}]")
bad = L * R                       # a wrong formula: t = L * R
print(f"wrong formula L*R has unit [{bad.unit()}] -> not a time")

# ---- 2. Unit conversion: multiply by 1 ---------------------------------
kmh = 72.0
ms = kmh * 1000.0 / 3600.0
print(f"{kmh:.0f} km/h = {ms:.1f} m/s")
size_bytes = 1.5e9
print(f"1.5 GB = {size_bytes * 8:.3e} bit, at 300 Mbit/s: "
      f"{size_bytes * 8 / 300e6:.1f} s")

# ---- 3. Scientific notation and SI prefixes ----------------------------
PREFIX = [(1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k"), (1.0, ""),
          (1e-3, "m"), (1e-6, "u"), (1e-9, "n"), (1e-12, "p"),
          (1e-15, "f"), (1e-18, "a"), (1e-21, "z")]


def si(x, unit):
    """Write x with the SI prefix that leaves a number between 1 and 1000."""
    for scale, name in PREFIX:
        if abs(x) >= scale:
            return f"{x / scale:.4g} {name}{unit}"
    return f"{x:.4g} {unit}"


for x, u in [(1.2e10, "bit"), (0.12491, "m"), (4.0e-21, "W/Hz"), (2.4e9, "Hz")]:
    print(f"{x:.4e} {u:5s} = {si(x, u)}")
for name, hz in [("AM radio", 1e6), ("FM radio", 1e8),
                 ("Wi-Fi", 2.4e9), ("visible light", 5e14)]:
    print(f"{name:14s} f = {hz:.1e} Hz   log10(f) = {math.log10(hz):.3f}")

# ---- 4. Significant figures and rounding -------------------------------


def round_sig(x, n):
    """Round x to n significant figures."""
    if x == 0:
        return 0.0
    return round(x, n - 1 - int(math.floor(math.log10(abs(x)))))


print("299792458 to 3 s.f. :", f"{round_sig(299792458, 3):.2e}")
print("0.0012491 to 2 s.f. :", round_sig(0.0012491, 2))
print("rounding too early  :", round_sig(1 / 3, 2) * 3, "instead of 1")

# ---- 5. Error propagation for a quotient -------------------------------
Lnom, Rnom = 800e6, 100e6          # bit, bit/s
tnom = Lnom / Rnom
tmax = Lnom * 1.01 / (Rnom * 0.98)
tmin = Lnom * 0.99 / (Rnom * 1.02)
print(f"t nominal = {tnom:.3f} s, max = {tmax:.3f} s, min = {tmin:.3f} s")
print(f"relative spread: +{(tmax / tnom - 1) * 100:.2f} %  "
      f"-{(1 - tmin / tnom) * 100:.2f} %   (rule of thumb: 3 %)")

# ---- 6. Fermi estimate: bits in a four-minute song ----------------------
bits = 4 * 60 * 128e3
print(f"4 min at 128 kbit/s = {bits:.3e} bit = {bits / 8 / 1e6:.2f} MB")
