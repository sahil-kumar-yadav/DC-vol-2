"""Chapter 2 lab: fractions, ratios, percentages and arithmetic modulo 2.

Run:  python3 ch02_arithmetic.py
Standard library only.
"""
from fractions import Fraction
from itertools import combinations, product

# ---- 1. Order of operations and exact fractions ------------------------
print("2 + 3 * 4 =", 2 + 3 * 4, "   (2 + 3) * 4 =", (2 + 3) * 4)
a, b = Fraction(1, 2), Fraction(1, 3)
print("1/2 + 1/3 =", a + b, "   3/4 * 2/5 =", Fraction(3, 4) * Fraction(2, 5),
      "   (3/4) / (2/5) =", Fraction(3, 4) / Fraction(2, 5))
print("18/24 simplifies to", Fraction(18, 24))
print("float 0.1 + 0.2 =", 0.1 + 0.2, "  exact 1/10 + 2/10 =",
      Fraction(1, 10) + Fraction(2, 10))
partial = sum(Fraction(3, 10 ** k) for k in range(1, 8))
print("0.3333333 as a fraction:", partial, " distance from 1/3:",
      float(Fraction(1, 3) - partial))

# ---- 2. Ratios and proportion ------------------------------------------
rate = 100e6 / 8                     # 100 Mbit sent in 8 s -> bit/s
print(f"rate = {rate / 1e6:.4f} Mbit/s, bits in 20 s = {rate * 20 / 1e6:.0f} Mbit")
print("cross multiplication: 3/4 == 6/8 ->", Fraction(3, 4) == Fraction(6, 8))

# ---- 3. Percentages -----------------------------------------------------
up_then_down = (1 + 0.20) * (1 - 0.20)
print(f"+20 % then -20 % gives factor {up_then_down:.2f} "
      f"({(up_then_down - 1) * 100:+.0f} %)")
print(f"undo +20 % needs {(1 / 1.20 - 1) * 100:.2f} %")
y = 0.90 * 0.95 * 0.85
print(f"three-step yield 90 %, 95 %, 85 % -> {y:.5f} = {y * 100:.2f} %")
payload, header = 1460, 40
eff = payload / (payload + header)
print(f"frame efficiency = {eff:.5f}, overhead = {(1 - eff) * 100:.2f} %, "
      f"goodput at 100 Mbit/s = {eff * 100:.2f} Mbit/s")
print(f"1.5 GB at 300 Mbit/s with 5 % overhead: {1.2e10 / (300e6 * 0.95):.3f} s")
print(f"20 ppm of 2.4 GHz = {20e-6 * 2.4e9:,.0f} Hz")

# ---- 4. Remainders and arithmetic modulo 2 -----------------------------
print("17 = 5 * 3 + 2 -> 17 mod 5 =", 17 % 5, "  -3 mod 5 =", (-3) % 5)
print("mod-2 addition table (x XOR y):")
for x, yb in product((0, 1), repeat=2):
    print(f"  {x} + {yb} = {(x + yb) % 2}   {x} * {yb} = {(x * yb) % 2}")
data = [1, 0, 1, 1, 0, 0, 1]
parity = sum(data) % 2
print("data", data, "ones =", sum(data), "-> even-parity bit", parity)
code = data + [parity]
print("codeword has", sum(code), "ones (even)")
message, key = 0b1011001, 0b0110101
print(f"m XOR k XOR k = {message ^ key ^ key:07b}  (m = {message:07b})")

# Exhaustive test over all 7-bit words
single = double = words = 0
for d in product((0, 1), repeat=7):
    words += 1
    cw = list(d) + [sum(d) % 2]
    for i in range(8):
        r = cw[:]
        r[i] ^= 1
        single += (sum(r) % 2 == 1)          # parity check fails = detected
    for i, j in combinations(range(8), 2):
        r = cw[:]
        r[i] ^= 1
        r[j] ^= 1
        double += (sum(r) % 2 == 1)
print(f"{words} words: single flips detected {single} of {words * 8}; "
      f"double flips detected {double} of {words * 28}")
