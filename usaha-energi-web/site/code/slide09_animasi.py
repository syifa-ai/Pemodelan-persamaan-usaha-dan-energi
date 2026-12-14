import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

m = 1100 + 2*50                  # mobil + 2 penumpang (kg)
v1 = 108/3.6                     # 108 km/jam = 30 m/s
v2 = 0.0                         # berhenti penuh
d = 50.0                         # jarak ke lampu merah (m)

EK_awal = 0.5*m*v1**2
W = 0.5*m*v2**2 - EK_awal        # usaha rem (negatif)
F_rem = W/d                      # gaya rem rata-rata

s = np.linspace(0, d, 100)
EK_s = EK_awal + F_rem*s         # energi kinetik sisa di tiap posisi
W_s = F_rem*s                    # usaha rem yang terkumpul

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6))

# Panel atas: mobil mendekati lampu merah
ax1.set_xlim(-2, d + 3); ax1.set_ylim(-1, 1.5)
ax1.set_yticks([]); ax1.set_xlabel("s (m)")
ax1.axhline(0, color="gray", lw=3)
ax1.axvline(d, color="tab:red", lw=3)
ax1.text(d - 1, 1.1, "lampu merah", color="tab:red", ha="right")
mobil, = ax1.plot([], [], "s", ms=26, color="tab:orange")

# Panel bawah: EK turun, usaha rem makin negatif
ax2.set_xlim(0, d); ax2.set_ylim(-1.1*EK_awal/1000, 1.1*EK_awal/1000)
ax2.set_xlabel("s (m)"); ax2.set_ylabel("Energi (kJ)")
ax2.axhline(0, color="gray", lw=0.8)
g_EK, = ax2.plot([], [], color="tab:orange", label="EK")
g_W, = ax2.plot([], [], color="tab:red", ls="--", label="Usaha rem")
ax2.legend(loc="center right")
fig.tight_layout()

def update(i):
    mobil.set_data([s[i]], [0.3])
    g_EK.set_data(s[:i+1], EK_s[:i+1]/1000)
    g_W.set_data(s[:i+1], W_s[:i+1]/1000)
    return mobil, g_EK, g_W

ani = FuncAnimation(fig, update, frames=len(s), interval=40, blit=True)
ani.save("pengereman.gif", writer="pillow", fps=25)   # simpan sebagai GIF
plt.show()
print(f"Usaha rem = {W/1000:.1f} kJ")
print(f"Gaya rem  = {F_rem/1000:.2f} kN")
