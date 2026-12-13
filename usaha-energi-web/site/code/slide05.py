import numpy as np
from scipy.integrate import quad

m = 2.0                          # massa kotak (kg)

def F(x):
    return 5*x**3 + 2*x          # gaya non-linear (N)

W, _ = quad(F, 0, 4)             # usaha = integral F(x) dx
v_akhir = np.sqrt(2*W/m)         # dari W = ½mv²

print(f"Usaha W = {W:.2f} J")
print(f"Kecepatan akhir = {v_akhir:.2f} m/s")
