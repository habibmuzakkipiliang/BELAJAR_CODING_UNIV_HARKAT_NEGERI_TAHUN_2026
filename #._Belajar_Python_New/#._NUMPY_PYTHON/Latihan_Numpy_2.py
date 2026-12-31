import numpy as np

def cari_tertinggi (data):
    posisi = np.argmax(data)
    baris, kolom = np.unravel_index(posisi, data.shape)
    return data  [baris, kolom], baris, kolom

nilai = np.array([[80, 75, 90], [70, 85, 65], [95, 60, 78]])
angka, b, k = cari_tertinggi(nilai)
print (f"Nilai tertinggi {angka} ada di baris {b}, kolom {k}")


