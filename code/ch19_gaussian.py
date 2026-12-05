"""Chapter 19 lab: the Gaussian, the Q function, thermal noise and BER.

Run:  python3 ch19_gaussian.py
Standard library only.
"""
import math
import random


def trapezoid(f, a, b, n=200000):
    h = (b - a) / n
    return (0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, n))) * h


def Q(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


# ---- 1. Normalisation of the Gaussian ----------------------------------
print(f"integral of exp(-x^2/2), -10..10 = {trapezoid(lambda x: math.exp(-x * x / 2), -10, 10):.6f};"
      f" sqrt(2 pi) = {math.sqrt(2 * math.pi):.6f}")
print(f"integral of phi = {trapezoid(phi, -10, 10):.6f}; of x^2 phi = {trapezoid(lambda x: x * x * phi(x), -10, 10):.6f}")

# ---- 2. Probability within k standard deviations -----------------------
for k in (1, 2, 3):
    print(f"P(|Z| < {k}) = {1 - 2 * Q(k):.4f}   (numerical: {trapezoid(phi, -k, k):.4f})")

# ---- 3. The Q function -------------------------------------------------
print("x   Q(x)         bound exp(-x^2/2)/(x sqrt(2 pi))")
for x in (0.5, 1, 2, 3, 4, 5, 6):
    b = math.exp(-x * x / 2) / (x * math.sqrt(2 * math.pi))
    print(f"{x:<3g} {Q(x):.4e}   {b:.4e}")
print(f"Q(0) = {Q(0):.4f}; Q(x) + Q(-x) = {Q(1.3) + Q(-1.3):.4f}; Q(1) via integral = {trapezoid(phi, 1, 12):.6f}")

# ---- 4. Bit error rate of +-A signalling, BER = Q(sqrt(SNR)) -----------
print("SNR (dB)  SNR      BER")
for db in (0, 4, 8, 10, 12):
    snr = 10 ** (db / 10)
    print(f"{db:6d}   {snr:7.3f}   {Q(math.sqrt(snr)):.3e}")


def snr_needed(target):
    lo, hi = 0.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if Q(mid) > target:
            lo = mid
        else:
            hi = mid
    return lo


for target in (1e-3, 1e-6):
    x = snr_needed(target)
    print(f"BER {target:.0e}: Q argument = {x:.3f}, SNR = {x * x:.2f} = {10 * math.log10(x * x):.2f} dB")

rng = random.Random(11)
snr_db = 6
sigma = 1 / math.sqrt(10 ** (snr_db / 10))
trials = 400000
errors = sum(1 for _ in range(trials) if 1 + rng.gauss(0, sigma) < 0)
print(f"{snr_db} dB: simulated BER = {errors / trials:.4f} ({trials} bits); Q(sqrt(SNR)) = {Q(math.sqrt(10 ** 0.6)):.4f}")

# ---- 5. Thermal noise --------------------------------------------------
kB, T, Rr, B = 1.380649e-23, 290.0, 50.0, 1e6
vn = math.sqrt(4 * kB * T * Rr * B)
pn = kB * T * B
print(f"R = 50 ohm, B = 1 MHz, T = 290 K: open-circuit rms noise = {vn * 1e6:.3f} uV;"
      f" delivered to a matched load vn^2/(4R) = {vn ** 2 / (4 * Rr):.3e} W = k T B = {pn:.3e} W"
      f" = {10 * math.log10(pn / 1e-3):.2f} dBm")

# ---- 6. Central limit theorem: sum of 12 uniform numbers ---------------
rng = random.Random(5)
zs = [sum(rng.random() for _ in range(12)) - 6 for _ in range(100000)]
m = sum(zs) / len(zs)
sd = math.sqrt(sum((z - m) ** 2 for z in zs) / len(zs))
inside = sum(1 for z in zs if abs(z) < 1) / len(zs)
print(f"sum of 12 uniforms - 6: mean = {m:+.4f}, std = {sd:.4f}; fraction within 1 = {inside:.4f} (Gaussian: 0.6827)")

# ---- 7. Rayleigh envelope and fading -----------------------------------
s = 1.0
for r in (0.5, 1.0, 2.0):
    print(f"Rayleigh: P(R <= {r}) = {1 - math.exp(-r * r / (2 * s * s)):.4f}")
rng = random.Random(9)
N = 400000
pw = [rng.gauss(0, 1) ** 2 + rng.gauss(0, 1) ** 2 for _ in range(N)]
avg = sum(pw) / N
for db in (-10, -20):
    thr = avg * 10 ** (db / 10)
    sim = sum(1 for x in pw if x < thr) / N
    print(f"power {abs(db)} dB below its mean: simulated {sim:.4f}; 1 - e^-{10 ** (db / 10):g} = {1 - math.exp(-10 ** (db / 10)):.4f}")

# ---- 8. Constellation distances (Chapter 8) ----------------------------
ratio = 0.6325 / 1.4142
print(f"16-QAM / QPSK minimum distance at equal energy: {ratio:.4f} = {20 * math.log10(ratio):.2f} dB")
