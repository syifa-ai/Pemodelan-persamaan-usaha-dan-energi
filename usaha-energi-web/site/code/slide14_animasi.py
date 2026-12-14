import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

k, m, A = 200.0, 0.5, 0.30      # N/m, kg, amplitudo (m)
w = np.sqrt(k/m)                # frekuensi sudut (rad/s)
t = np.linspace(0, 2*np.pi/w, 400)

x = A*np.cos(w*t)               # posisi
v = -A*w*np.sin(w*t)            # kecepatan

Ep = 0.5*k*x**2
Ek = 0.5*m*v**2
EM = Ep + Ek                    # harus konstan

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6))

# Panel atas: balok bergerak pada pegas
ax1.set_xlim(-0.4, 0.4); ax1.set_ylim(-0.1, 0.1)
ax1.set_yticks([]); ax1.set_xlabel("x (m)")
ax1.axvline(0, color="gray", ls=":")
balok, = ax1.plot([], [], "s", ms=28, color="tab:orange")
pegas, = ax1.plot([], [], "k-", lw=1.5)

# Panel bawah: Ep, Ek, EM terhadap waktu
ax2.set_xlim(0, t[-1]); ax2.set_ylim(0, 1.15*EM.max())
ax2.set_xlabel("t (s)"); ax2.set_ylabel("Energi (J)")
g_Ep, = ax2.plot([], [], label="Ep")
g_Ek, = ax2.plot([], [], label="Ek")
g_EM, = ax2.plot([], [], "--", label="EM")
ax2.legend(loc="upper right")
fig.tight_layout()

def update(i):
    balok.set_data([x[i]], [0])
    xs = np.linspace(-0.4, x[i] - 0.03, 40)      # dinding sampai balok
    pegas.set_data(xs, 0.02*np.sin(np.linspace(0, 14*np.pi, 40)))
    g_Ep.set_data(t[:i+1], Ep[:i+1])
    g_Ek.set_data(t[:i+1], Ek[:i+1])
    g_EM.set_data(t[:i+1], EM[:i+1])
    return balok, pegas, g_Ep, g_Ek, g_EM

ani = FuncAnimation(fig, update, frames=range(0, len(t), 4), interval=40, blit=True)
ani.save("pegas.gif", writer="pillow", fps=25)   # simpan sebagai GIF
plt.show()
print(f"EM = {EM.mean():.2f} J")
