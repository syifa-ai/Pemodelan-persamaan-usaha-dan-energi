import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import quad

m = 2.0                          # massa kotak (kg)

def F(x):
    return 5*x**3 + 2*x          # gaya non-linear (N)

W, _ = quad(F, 0, 4)             # usaha = integral F(x) dx
v_akhir = np.sqrt(2*W/m)         # dari W = ½mv²

x = np.linspace(0, 4, 100)
W_x = np.array([quad(F, 0, xi)[0] for xi in x])   # usaha sampai posisi x

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6))

# Panel atas: kurva F(x), luas di bawahnya = usaha
ax1.plot(x, F(x), color="tab:orange")
ax1.set_xlim(0, 4); ax1.set_ylim(0, 1.15*F(4))
ax1.set_xlabel("x (m)"); ax1.set_ylabel("F (N)")
teks = ax1.text(0.05, 0.85, "", transform=ax1.transAxes, fontsize=11)

# Panel bawah: usaha terkumpul terhadap posisi
ax2.set_xlim(0, 4); ax2.set_ylim(0, 1.15*W)
ax2.set_xlabel("x (m)"); ax2.set_ylabel("W (J)")
g_W, = ax2.plot([], [], color="tab:red")
fig.tight_layout()

luas = [None]
def update(i):
    if luas[0] is not None:
        luas[0].remove()
    luas[0] = ax1.fill_between(x[:i+1], F(x[:i+1]), color="tab:orange", alpha=0.35)
    g_W.set_data(x[:i+1], W_x[:i+1])
    v_i = np.sqrt(2*W_x[i]/m)
    teks.set_text(f"W = {W_x[i]:.2f} J    v = {v_i:.2f} m/s")
    return luas[0], g_W, teks

ani = FuncAnimation(fig, update, frames=len(x), interval=40, blit=False)
ani.save("usaha_integral.gif", writer="pillow", fps=25)   # simpan sebagai GIF
plt.show()
print(f"Usaha W = {W:.2f} J")
print(f"Kecepatan akhir = {v_akhir:.2f} m/s")
