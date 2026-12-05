"""Chapter 24 lab: c = f lambda, phase, delay, Doppler, media.

Run:  python3 ch24_frequency_wavelength.py
Standard library only.
"""
import math

c = 299792458.0

# ---- 1. Wavelength of common carriers ----------------------------------
for name, f in (("AM radio 1 MHz", 1e6), ("FM radio 100 MHz", 100e6),
                ("cellular 900 MHz", 900e6), ("Wi-Fi 2.4 GHz", 2.4e9),
                ("5G mid-band 3.5 GHz", 3.5e9), ("5G mmWave 28 GHz", 28e9)):
    print(f"{name:22s} f = {f:9.3e} Hz   wavelength = {c / f:10.4f} m = {c / f * 100:10.2f} cm")

# ---- 2. Wave number and phase over a distance --------------------------
f = 900e6
lam = c / f
kk = 2 * math.pi / lam
print(f"900 MHz: k = 2 pi / lambda = {kk:.4f} rad/m")
for d in (0.1, 0.5, 1.0):
    ph = kk * d
    print(f"distance {d:.1f} m: phase delay k d = {ph:.4f} rad = {math.degrees(ph):.2f} deg = {d / lam:.4f} cycles")

# ---- 3. Time delay and phase: same thing -------------------------------
d = 30.0
tau = d / c
print(f"30 m path: delay = {tau * 1e9:.4f} ns; 2 pi f tau = {2 * math.pi * f * tau:.4f} rad = k d = {kk * d:.4f} rad")
print(f"same delay at 2.4 GHz: {2 * math.pi * 2.4e9 * tau:.4f} rad")

# ---- 4. Two paths: constructive and destructive ------------------------
for dd in (0.0, lam / 2, lam):
    amp = abs(1 + complex(math.cos(-kk * dd), math.sin(-kk * dd)))
    print(f"extra path {dd / lam:.1f} lambda: |1 + e^(-j k d)| = {amp:.4f}")

# ---- 5. Doppler shift ---------------------------------------------------
v = 120 / 3.6
for f in (900e6, 3.5e9, 28e9):
    print(f"v = 120 km/h = {v:.3f} m/s, f = {f:.2e} Hz: Doppler max = v f / c = {v * f / c:.2f} Hz")

# ---- 6. Waves in a medium ----------------------------------------------
for er in (1.0, 2.25, 4.0, 81.0):
    vp = c / math.sqrt(er)
    print(f"eps_r = {er:5.2f}: speed = {vp:.4e} m/s; wavelength at 1 GHz = {vp / 1e9 * 100:.2f} cm")

# ---- 7. Group versus phase: two nearby frequencies ---------------------
f1, f2 = 1000e6, 1001e6
vgroup = (2 * math.pi * (f2 - f1)) / (2 * math.pi * (f2 - f1) / c)
print(f"free space: dw / dk = {vgroup:.6e} m/s (equals c)")

# ---- 8. Round trip: radar-style delay ----------------------------------
print(f"echo from 1500 m: round-trip delay = {2 * 1500 / c * 1e6:.4f} us")
print(f"one symbol of 1 us covers {c * 1e-6:.2f} m of path")
