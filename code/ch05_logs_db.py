"""Chapter 5 lab: exponents, logarithms, bits and decibels.

Run:  python3 ch05_logs_db.py
Standard library only.
"""
import math

# ---- 1. Laws of exponents -----------------------------------------------
print("2^3 * 2^4 =", 2 ** 3 * 2 ** 4, "= 2^7 =", 2 ** 7,
      "|  2^5 / 2^5 =", 2 ** 5 / 2 ** 5, "|  2^-3 =", 2 ** -3)
print("(2^3)^2 =", (2 ** 3) ** 2, "= 2^6 =", 2 ** 6,
      "|  8^(1/3) =", 8 ** (1 / 3), "|  2^10 =", 2 ** 10, "vs 10^3 = 1000")

# ---- 2. Compound growth and the number e ---------------------------------
for n in (1, 10, 100, 1000, 10 ** 6):
    print(f"(1 + 1/{n})^{n} = {(1 + 1 / n) ** n:.6f}")
print(f"e = {math.e:.6f}")

# ---- 3. Laws of logarithms ----------------------------------------------
l2, l3, l6 = math.log10(2), math.log10(3), math.log10(6)
print(f"log10 2 = {l2:.5f}, log10 3 = {l3:.5f}, log10 6 = {l6:.5f}, "
      f"log10 2 + log10 3 = {l2 + l3:.5f}")
print(f"log10 1024 = {math.log10(1024):.5f}, 10*log10 2 = {10 * l2:.5f}")
print(f"log2(1000/8) = {math.log2(1000 / 8):.3f}, "
      f"log2 1000 - log2 8 = {math.log2(1000) - 3:.3f}")
M = 26
print(f"log2 26 = {math.log2(M):.3f}, ln 26 / ln 2 = {math.log(M) / math.log(2):.3f}, "
      f"ln 26 = {math.log(M):.3f}, log10 26 = {math.log10(M):.3f}")
print(f"1 nat = {1 / math.log(2):.4f} bit")

# ---- 4. Bits: logarithms turn products into sums ---------------------------
pa, pb = 1 / 4, 1 / 8
print(f"info(1/4) = {-math.log2(pa):.0f} bit, info(1/8) = {-math.log2(pb):.0f} bit, "
      f"info(1/32) = {-math.log2(pa * pb):.0f} bit")
print("bits for M = 1000, 2000:", f"{math.log2(1000):.3f}", f"{math.log2(2000):.3f}")

# ---- 5. Decibels --------------------------------------------------------


def db(ratio):
    return 10 * math.log10(ratio)


def from_db(x):
    return 10 ** (x / 10)


print("power ratio -> dB:")
for r in (0.1, 0.5, 1, 2, 4, 5, 10, 100, 1000):
    print(f"  {r:7g} -> {db(r):7.2f} dB")
print(f"3 dB -> x{from_db(3):.4f};  6 dB -> x{from_db(6):.4f};  20 dB -> x{from_db(20):.1f}")
print(f"voltage ratio 10 -> {20 * math.log10(10):.0f} dB;  power ratio 10 -> {db(10):.0f} dB")

# ---- 6. dBm ----------------------------------------------------------------


def dbm(p_watt):
    return 10 * math.log10(p_watt / 1e-3)


for p in (1e-3, 0.1, 1.0, 1e-6):
    print(f"{p:8g} W = {dbm(p):6.1f} dBm")
print(f"0.1 W + 0.1 W = 0.2 W = {dbm(0.2):.2f} dBm  (not 40 dBm)")
loss_db = 0.2 * 50
print(f"fibre, 0.2 dB/km over 50 km: {loss_db:.0f} dB -> fraction {from_db(-loss_db):.2f}; "
      f"0 dBm in -> {0 - loss_db:.0f} dBm = {1e-3 * from_db(-loss_db) * 1e3:.2f} mW")

# ---- 7. Thermal noise floor and a link budget -------------------------------
k, T, B = 1.380649e-23, 290.0, 20e6
n0 = k * T
print(f"kT = {n0:.4e} W/Hz = {dbm(n0):.3f} dBm/Hz")
noise_dbm = dbm(n0 * B)
print(f"noise in {B / 1e6:.0f} MHz = {n0 * B:.3e} W = {noise_dbm:.3f} dBm")
f_hz, d_m, c = 2.4e9, 100.0, 299792458.0
fspl = db((4 * math.pi * d_m * f_hz / c) ** 2)
print(f"free-space path loss at 2.4 GHz, 100 m = {fspl:.2f} dB")
ptx_dbm = 20.0
prx_dbm = ptx_dbm - fspl
snr_db = prx_dbm - noise_dbm
print(f"Ptx = {ptx_dbm:.0f} dBm, Prx = {prx_dbm:.2f} dBm, SNR = {snr_db:.2f} dB")
ptx_w = 0.1
prx_w = ptx_w / (4 * math.pi * d_m * f_hz / c) ** 2
print(f"linear check: Prx = {prx_w:.3e} W, SNR = {prx_w / (n0 * B):.0f} "
      f"= {db(prx_w / (n0 * B)):.2f} dB")
