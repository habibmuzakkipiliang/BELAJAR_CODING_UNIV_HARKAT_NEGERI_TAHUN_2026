import numpy as np

nilai = np.array([
    [80, 75, 90], 
    [70, 85, 65], 
])
print (nilai.shape)

for i in range (nilai.shape[0]):
    for j in range (nilai.shape[1]):
        print (f"Nilai [{i}, {j}] = {nilai [i, j]}")

