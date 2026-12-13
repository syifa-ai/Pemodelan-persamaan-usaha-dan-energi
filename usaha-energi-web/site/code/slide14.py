import numpy as np
import matplotlib.pyplot as plt

k, m, A = 200.0, 0.5, 0.30       # N/m, kg, amplitudo (m)
w = np.sqrt(k/m)                 # frekuensi sudut (rad/s)
t = np.linspace(0, 2*np.pi/w, 400)

x = A*np.cos(w*t)                # posisi
v = -A*w*np.sin(w*t)             # kecepatan

Ep = 0.5*k*x**2
Ek = 0.5*m*v**2
EM = Ep + Ek                     # harus konstan

plt.plot(t, Ep, label="Ep")
plt.plot(t, Ek, label="Ek")
plt.plot(t, EM, "--", label="EM")
plt.xlabel("t (s)"); plt.ylabel("Energi (J)")
plt.legend(); plt.show()
print(f"EM = {EM.mean():.2f} J")
