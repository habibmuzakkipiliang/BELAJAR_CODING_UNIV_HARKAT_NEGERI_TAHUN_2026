import numpy as np

def hitung_rata (data):
    if data.size == 0:
        return 0
    return data.mean()

nilai = np.array([80, 75, 90, 65, 85])
print (f"Rata - rata    : {hitung_rata (nilai)}")
print (f"Rata - rata    : {hitung_rata (np.array ([]))}")