import numpy as np

m = 1100 + 2*50              # mobil + 2 penumpang (kg)
v1 = 108/3.6                 # 108 km/jam = 30 m/s
v2 = 0.0                     # berhenti penuh
d = 50.0                     # jarak ke lampu merah (m)

EK_awal = 0.5*m*v1**2
W = 0.5*m*v2**2 - EK_awal    # usaha rem (negatif)
F_rem = W/d                  # gaya rem rata-rata

print(f"Usaha rem = {W/1000:.1f} kJ")
print(f"Gaya rem  = {F_rem/1000:.2f} kN")
