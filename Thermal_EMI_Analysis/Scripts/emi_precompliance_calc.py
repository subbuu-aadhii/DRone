"""EMI pre-compliance estimate for the UAV flight controller (radiated, 3 m, 30 MHz-1 GHz)."""
import math, sys, csv
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]
r = 3.0; RBW = 120e3; Bimp = 1.5 * RBW
f = np.logspace(np.log10(30e6), np.log10(1e9), 600)

def envelope(Ipk, f0, D, tr, fq):
    """Upper-bound envelope of trapezoid harmonic amplitude at frequency fq."""
    n = fq / f0
    return 2*Ipk*D * np.minimum(1, 1/(math.pi*n*D)) * np.minimum(1, 1/(math.pi*n*tr*f0))

def detect(amp_harm, f0):
    """Peak-detector reading in 120 kHz RBW: harmonics merge when f0 < RBW."""
    return amp_harm * (Bimp/f0 if f0 < RBW else 1.0)

def dm(I, A):   # Ott: differential-mode loop over ground plane (OATS, incl. reflection)
    return 263e-16 * f**2 * A * I / r
def cm(I, L):   # Ott: common-mode monopole cable, +6 dB ground reflection
    return 2 * 12.6e-7 * f * L * I / r
dB = lambda E: 20*np.log10(np.maximum(E, 1e-30)/1e-6)

def limit(fq):
    return np.where(fq < 230e6, 40.0, 47.0)   # CISPR 32 Class B, 3 m, QP

S = {}
# 1 Buck hot loop (C2 -> U6 VIN -> GND -> C2), area from layout
S["Buck AP63203 hot loop (DM)"] = dB(dm(detect(envelope(0.30, 1.1e6, 0.45, 5e-9, f), 1.1e6), 10e-6))
# 2 Motor driver supply loop (C15/U2 etc.), 4 drivers, same PWM timer -> coherent x4
S["4x DRV8212P supply loops (DM)"] = dB(4*dm(detect(envelope(1.0, 20e3, 0.5, 100e-9, f), 20e3), 5e-6))
# 3 Motor leads common mode: V edges couple through ~5 pF stray to frame; 80 mm lead+motor, x4 coherent
Vh = detect(envelope(7.4, 20e3, 0.5, 100e-9, f), 20e3)
S["4x motor leads (CM, PWM edges)"] = dB(4*cm(2*math.pi*f*5e-12*Vh, 0.08))
# 4 ESC signal cables (only if ESC headers used): DShot600, 3.3 V, 3 ns GPIO edge, 3 pF, 150 mm, x4
Ve = detect(envelope(3.3, 600e3, 0.5, 3e-9, f), 600e3)
S["4x ESC signal cables (CM, DShot600)"] = dB(4*cm(2*math.pi*f*3e-12*Ve, 0.15))
# 5 USB full-speed (bench only): single line over plane, 25 mm, 37 mA swing, 4 ns edges
S["USB FS D+/D- traces (DM, bench)"] = dB(dm(detect(envelope(0.037, 6e6, 0.5, 4e-9, f), 6e6), 25e-3*0.135e-3))
S["USB cable 1 m (CM 1% imbalance, bench)"] = dB(cm(0.01*detect(envelope(0.037, 6e6, 0.5, 4e-9, f), 6e6), 1.0))

L = limit(f)
rows = []
for k, v in S.items():
    m = v - L; i = int(np.argmax(m))
    rows.append((k, f[i]/1e6, v[i], L[i], -m[i]))
rows.sort(key=lambda x: x[4])
with open(out + "/EMI_precompliance_summary.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["Source", "Worst freq MHz", "Estimated E dBuV/m @3m (peak)", "CISPR32 B limit dBuV/m", "Margin dB (+ = pass)"])
    for row in rows: w.writerow([row[0], f"{row[1]:.0f}", f"{row[2]:.1f}", f"{row[3]:.0f}", f"{row[4]:.1f}"])
for row in rows: print(f"{row[0]:42s} worst {row[1]:7.0f} MHz  E={row[2]:6.1f}  limit {row[3]:.0f}  margin {row[4]:+6.1f} dB")

fig, ax = plt.subplots(figsize=(11, 6), dpi=130)
for k, v in S.items(): ax.semilogx(f/1e6, v, label=k, lw=1.6)
ax.semilogx(f/1e6, L, "k", lw=2.5, label="CISPR 32 Class B limit (3 m, QP)")
ax.set_xlabel("Frequency (MHz)"); ax.set_ylabel("E-field at 3 m (dBµV/m, peak est.)")
ax.set_title("UAV flight controller – radiated emission pre-compliance estimate"); ax.grid(True, which="both", alpha=.3)
ax.set_ylim(-20, 80); ax.legend(fontsize=8, loc="lower left"); fig.tight_layout()
fig.savefig(out + "/EMI_radiated_estimate.png")

# Plane-pair cavity resonances
c0 = 3e8; er = 4.5; a = b = 0.100
res = sorted({(c0/(2*math.sqrt(er))*math.sqrt((m/a)**2+(n/b)**2)/1e6, m, n) for m in range(0, 4) for n in range(0, 4) if m+n > 0})[:6]
print("In1-In2 cavity modes (MHz):", [f"{x[0]:.0f} ({x[1]},{x[2]})" for x in res])
Cp = 8.854e-12*er*0.0095/1.24e-3; print(f"In1-In2 interplane C = {Cp*1e12:.0f} pF")
d = 0.034*2; print(f"F.Cu-pour/In1 patch resonance with 34 mm tie gap ~ {c0/(2*d*math.sqrt(er))/1e6:.0f} MHz")
