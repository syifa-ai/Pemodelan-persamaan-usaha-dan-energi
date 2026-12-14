import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

m, g, mu_k = 2.0, 9.8, 0.15     # massa, gravitasi, koef. gesek kinetik
h, v0, d = 5.0, 10.0, 12.0      # tinggi (m), kecepatan awal (m/s), panjang (m)

EM_awal = m*g*h + 0.5*m*v0**2   # energi mekanik awal
f_k = mu_k*m*g                  # gaya gesek kinetik
Q = f_k*d                       # kalor = usaha gesek
EM_akhir = EM_awal - Q

s = np.linspace(0, d, 100)
EM_s = EM_awal - f_k*s          # energi sisa di tiap posisi
Q_s = f_k*s                     # kalor yang terkumpul

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6))

# Panel atas: balok meluncur di lintasan kasar
ax1.set_xlim(-0.5, d + 0.5); ax1.set_ylim(-1, 1.5)
ax1.set_yticks([]); ax1.set_xlabel("s (m)")
ax1.axhline(0, color="saddlebrown", lw=3)
balok, = ax1.plot([], [], "s", ms=26, color="tab:orange")

# Panel bawah: EM turun, kalor bertambah
ax2.set_xlim(0, d); ax2.set_ylim(0, 1.1*EM_awal)
ax2.set_xlabel("s (m)"); ax2.set_ylabel("Energi (J)")
g_EM, = ax2.plot([], [], color="tab:orange", label="EM")
g_Q, = ax2.plot([], [], color="tab:red", ls="--", label="Kalor Q")
ax2.legend(loc="center right")
fig.tight_layout()

def update(i):
    balok.set_data([s[i]], [0.3])
    g_EM.set_data(s[:i+1], EM_s[:i+1])
    g_Q.set_data(s[:i+1], Q_s[:i+1])
    return balok, g_EM, g_Q

ani = FuncAnimation(fig, update, frames=len(s), interval=40, blit=True)
ani.save("gesekan.gif", writer="pillow", fps=25)   # simpan sebagai GIF
plt.show()
print(f"EM akhir = {EM_akhir:.2f} J")
