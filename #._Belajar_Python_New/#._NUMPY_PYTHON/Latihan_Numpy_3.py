import numpy as np

def jumlah_lulus (data, batas):
    return (data >= batas) .sum(axis = 1)

nilai = np.array([[80, 75, 90], [70, 85, 65], [90, 60, 80]])
hasil = jumlah_lulus (nilai, 75)
for i in range (len (hasil)):
    print (f"Mahasiswa {i + 1} lulus {hasil [i]} mata kuliah")