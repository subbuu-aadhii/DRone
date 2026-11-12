"""Combine HFSS far-field (MaxU per 1 W incident) with DShot600 spectrum -> E at 3 m vs CISPR 32 B."""
import math, sys, csv
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = sys.argv[1]
def rd(p):
    r = list(csv.reader(open(p)))[1:]
    return np.array([float(a[0]) for a in r])*1e9, np.array([float(a[1]) for a in r])
f, U = rd(out + "/HFSS_ESC_AP_MaxU.csv")
_, Pacc = rd(out + "/HFSS_ESC_AP_AcceptedPower.csv")
_, Prad = rd(out + "/HFSS_ESC_AP_RadiatedPower.csv")
eta, r = 376.73, 3.0
def env(V, f0, D, tr, fq):
    n = fq/f0
    return 2*V*D*np.minimum(1, 1/(math.pi*n*D))*np.minimum(1, 1/(math.pi*n*tr*f0))
L = np.where(f < 230e6, 40.0, 47.0)
res = {}
for tr, lab in [(3e-9, "As built (3 ns GPIO edges)"), (50e-9, "With 330 Ω + 68 pF at J6 (~50 ns edges)")]:
    Vh = env(3.3, 600e3, 0.5, tr, f)            # harmonic amplitude (V peak), 600 kHz DShot600 bit rate
    Pav = Vh**2/(8*50)                           # available power from a 50 Ω source
    E1 = np.sqrt(2*eta*U*Pav)/r                  # one channel, free space
    E = 4*E1*2                                   # 4 ESC channels coherent, +6 dB ground reflection (OATS)
    res[lab] = 20*np.log10(E/1e-6)
# analytic CM estimate for comparison
Ve = env(3.3, 600e3, 0.5, 3e-9, f)
Ean = 20*np.log10(4*2*12.6e-7*f*0.15*(2*math.pi*f*3e-12*Ve)/r/1e-6)
rows = []
for k, v in res.items():
    m = v - L; i = int(np.argmax(m)); rows.append((k, f[i]/1e6, v[i], L[i], -m[i]))
    print(f"{k}: worst {f[i]/1e6:.0f} MHz  E={v[i]:.1f} dBuV/m  limit {L[i]:.0f}  margin {-m[i]:+.1f} dB")
i = int(np.argmax(Prad)); print(f"Peak radiation efficiency Prad/Pacc = {Prad[i]/Pacc[i]:.2f} at {f[i]/1e6:.0f} MHz")
with open(out + "/HFSS_ESC_cable_emission_vs_limit.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["Freq MHz", "HFSS as built dBuV/m", "HFSS with RC filter dBuV/m", "Analytic CM estimate dBuV/m", "CISPR32 B limit dBuV/m"])
    keys = list(res)
    for j in range(len(f)): w.writerow([f"{f[j]/1e6:.0f}", f"{res[keys[0]][j]:.1f}", f"{res[keys[1]][j]:.1f}", f"{Ean[j]:.1f}", f"{L[j]:.0f}"])
fig, ax = plt.subplots(figsize=(11, 6), dpi=130)
for k, v in res.items(): ax.plot(f/1e6, v, lw=2, label="HFSS: " + k)
ax.plot(f/1e6, Ean, "--", color="gray", label="Analytic CM estimate (as built)")
ax.plot(f/1e6, L, "k", lw=2.5, label="CISPR 32 Class B (3 m, QP)")
ax.set_xscale("log"); ax.set_xlabel("Frequency (MHz)"); ax.set_ylabel("E-field at 3 m (dBµV/m, peak)")
ax.set_title("ESC signal trace + 150 mm cable (×4 channels) – HFSS radiated emission")
ax.grid(True, which="both", alpha=.3); ax.legend(fontsize=8); fig.tight_layout()
fig.savefig(out + "/HFSS_ESC_cable_emission_vs_limit.png")
