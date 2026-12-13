import numpy as np
import matplotlib.pyplot as plt

m, g, mu_k = 2.0, 9.8, 0.15      # massa, gravitasi, koef. gesek kinetik
h, v0, d = 5.0, 10.0, 12.0       # tinggi (m), kecepatan awal (m/s), panjang (m)

EM_awal = m*g*h + 0.5*m*v0**2    # energi mekanik awal
f_k = mu_k*m*g                   # gaya gesek kinetik
Q = f_k*d                        # kalor = usaha gesek
EM_akhir = EM_awal - Q

s = np.linspace(0, d, 100)
EM_s = EM_awal - f_k*s           # energi sisa di tiap posisi
plt.plot(s, EM_s); plt.xlabel("s (m)"); plt.ylabel("EM (J)")
print(f"EM akhir = {EM_akhir:.2f} J")
