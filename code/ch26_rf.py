"""Chapter 26 lab: noise figure, cascade, sensitivity, mismatch.

Run:  python3 ch26_rf.py
Standard library only.
"""
import math

kB = 1.380649e-23


def db(x):
    return 10 * math.log10(x)


def undb(x):
    return 10 ** (x / 10)


# ---- 1. Noise figure and noise temperature -----------------------------
for nf in (1.0, 3.0, 6.0):
    F = undb(nf)
    te = 290 * (F - 1)
    print(f"NF = {nf:.1f} dB: F = {F:.4f}; Te = 290 (F - 1) = {te:.2f} K")

# ---- 2. Cascade (Friis formula for noise) ------------------------------
stages = (("LNA", 1.5, 20.0), ("mixer", 8.0, -7.0), ("IF amp", 4.0, 30.0))
Ftot, Gprod = 1.0, 1.0
for i, (name, nf, g) in enumerate(stages):
    F, G = undb(nf), undb(g)
    Ftot += (F - 1) / Gprod if i else (F - 1)
    Gprod *= G
print(f"LNA 1.5 dB/20 dB, mixer 8 dB/-7 dB, IF amp 4 dB/30 dB: total F = {Ftot:.4f}, NF = {db(Ftot):.3f} dB, gain = {db(Gprod):.1f} dB")
F1, G1 = undb(8.0), undb(-7.0)
F2 = undb(1.5)
print(f"mixer first, then LNA: NF = {db(F1 + (F2 - 1) / G1):.3f} dB")
F1, G1 = undb(1.5), undb(20.0)
F2 = undb(8.0)
print(f"LNA first, then mixer: NF = {db(F1 + (F2 - 1) / G1):.3f} dB")

# ---- 3. Passive attenuator: NF equals loss -----------------------------
for loss in (1.0, 3.0):
    print(f"cable loss {loss:.0f} dB at 290 K: NF = {loss:.1f} dB (F = {undb(loss):.4f})")
F_cable, G_cable = undb(2.0), undb(-2.0)
F_lna = undb(2.0)
print(f"2 dB cable then 2 dB LNA (gain 20 dB): total NF = {db(F_cable + (F_lna - 1) / G_cable):.2f} dB")

# ---- 4. Receiver sensitivity -------------------------------------------
for bw, nf, snr in ((1e6, 6.0, 10.0), (20e6, 8.0, 10.0), (100e6, 7.0, 15.0)):
    floor = -174 + db(bw) + nf
    print(f"B = {bw:.0e} Hz, NF = {nf:.0f} dB, SNR_min = {snr:.0f} dB: noise floor {floor:.2f} dBm, sensitivity {floor + snr:.2f} dBm")

# ---- 5. Reflection at a mismatch ---------------------------------------
Z0 = 50.0
for zl in (50.0, 75.0, 100.0, 25.0, 10.0):
    g = (zl - Z0) / (zl + Z0)
    vswr = (1 + abs(g)) / (1 - abs(g))
    rl = -db(g ** 2) if g != 0 else float("inf")
    ml = -db(1 - g ** 2) + 0.0
    rls = f"{rl:.2f}" if rl != float("inf") else "inf"
    print(f"ZL = {zl:5.1f} ohm: Gamma = {g:+.4f}; VSWR = {vswr:.3f}; return loss = {rls} dB; mismatch loss = {ml:.4f} dB")

# ---- 6. Gain compression and dBm arithmetic ----------------------------
print(f"1 mW = {db(1.0):.1f} dBm; 1 W = {db(1000.0):.1f} dBm; 20 dBm = {undb(20.0) / 1000:.3f} W")
print(f"two 0 dBm signals add (in power) to {db(2.0):.2f} dBm")
p1db = 10.0
print(f"amp gain 20 dB, P1dB(out) = 10 dBm: input for 1 dB compression = {p1db + 1 - 20:.1f} dBm")

# ---- 7. Image-reject and a simple mixer product ------------------------
flo, frf = 900e6, 910e6
print(f"mixer: RF {frf / 1e6:.0f} MHz, LO {flo / 1e6:.0f} MHz -> IF {abs(frf - flo) / 1e6:.0f} MHz and {(frf + flo) / 1e6:.0f} MHz; image at {(flo - (frf - flo)) / 1e6:.0f} MHz")
