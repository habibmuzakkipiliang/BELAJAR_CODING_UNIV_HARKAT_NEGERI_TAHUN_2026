def kendaraan_oke (kendaraan, nama, harga):

    if nama in kendaraan and harga > 1000000:
        print (f"{nama} dengan harga lebih dari Rp 10.000.000")

    else:
        print (f"{nama} tidak termasuk harga lebih dari Rp 10.000.000")

kendaraan = {
    "mobil" : 300000000,
    "motor" : 5000000,
    "sepeda" : 300000,
}

kendaraan_oke (kendaraan, "Mobil", 4000000)
kendaraan_oke (kendaraan, "Motor", 50000000)
kendaraan_oke (kendaraan, "sepeda", 6000000)
kendaraan_oke (kendaraan, "bus", 800000)
kendaraan_oke (kendaraan, "angkot", 60000)

print ("\n --- batas --- \n")

for key in kendaraan:
    print (f"{key} : {kendaraan [key]}")


