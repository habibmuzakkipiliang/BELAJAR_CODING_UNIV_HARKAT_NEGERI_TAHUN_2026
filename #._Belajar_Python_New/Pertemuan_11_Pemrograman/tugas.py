def cek_kendaraan (kendaraan, nama, harga):

    if nama in kendaraan:
        kendaraan [nama] > harga
        print (f"{nama} ditemukan dan harga nya lebih dari 10000000")

    else:
        print (f"{nama} Tidak memenuhi kondisi")

kendaraan = {
    "Mobil" : 500000000,
    "Motor" : 4000000,
    "Sepeda" : 5000000,
}

cek_kendaraan (kendaraan, "Mobil", 40000000)
cek_kendaraan (kendaraan, "Motor", 500000000)
cek_kendaraan (kendaraan, "Sepeda", 40000000)
cek_kendaraan (kendaraan, "Angkot", 4000000)

print (kendaraan)

    
