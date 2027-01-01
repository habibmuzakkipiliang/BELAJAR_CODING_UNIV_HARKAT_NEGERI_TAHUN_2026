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


print ("\n --- batas --- \n")




def handphone_oke (hp, jenis, harga):

    if jenis in hp and harga > 10000000:
        print (f"{jenis} lebih dari Rp 10.000.000")

    else:
        print (f"{jenis} bukan masuk harga lebih dari Rp 10.000.000")


hp = {
    "android" : 3000000,
    "iphone" : 12000000,
    "huawei" : 7000000,
}

handphone_oke (hp, "android", 10000000)
handphone_oke (hp, "iphone", 5000000)
handphone_oke (hp, "huawei", 5000000)
handphone_oke (hp, "ms Handphone", 60000000)

print ("\n --- batas --- \n")

for key in hp:
    print (f"{key} : {hp [key]}")

print ("\n --- batas --- \n")



