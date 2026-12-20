print ("Hello World")

print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = 12
print (b)

c = True
print (c)


print ("\n --- batas --- \n")




# Tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 12
cek = True

tipe = f"""
\n Angka    : {angka}
\n Teks     : {teks}
\n Desimal  : {desimal}
\n Cek      : {cek}
"""

print (tipe)


print ("\n --- batas --- \n")



# Cek Tipe data pemrograman

print ("teks =", type (teks))
print ("angka =", type (angka))
print ("desimal =", type (desimal))
print ("cek =", type (cek))


print ("\n --- batas --- \n")




# percabangan dasar

a = 10

if a >= 5:
    print (f"Angka besar, angka a = {a}")

else:
    print (f"angka kecil, angka a = {a}")

print ("\n --- batas --- \n")



# percabangan lanjutan

f = -1

if f > 0:
    print (f"angka positif, angka f = {f}")

elif f < 0:
    print (f"angka negatif, angka f = {f}")

else:
    print (f"angka nol, angka f = {f}")

print ("\n --- batas --- \n")



# Percabangan Cuaca hari ini di Kota Tegal

cuaca = str (input ("Masukkan cuaca hari (cerah, berawan, hujan) = "))
suhu = int (input ("Masukkan suhu hari ini dalam celcius = "))
cek = True

if cuaca == "cerah":
    if suhu > 30:
        if cek:
            print (f"boleh keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

        else:
            print (f"Jangan keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

elif cuaca == "berawan":
    if suhu < 30:
        print (f"boleh keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

    else:
        print (f"jangan keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

elif cuaca == "hujan":
    if suhu < 30:
        print (f"harus bawa payung keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

    else:
        print (f"jangan keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

else:
    print (f"input tidak valid, suhu = {suhu} dan cuaca = {cuaca}")


print ("\n --- batas --- \n")



# Percabangan usia produktif manusia

usia = int (input ("Masukkan usia kamu = "))
status = str (input ("Masukkan status kamu = "))
cek = True

if status == "dewasa":
    if usia >= 20 and usia <= 45:
        if cek:
            print (f"usia kamu sudah masuk produktif, usia = {usia} dan status = {status}")

        else:
            print (f"bukan usia dewasa dan bukan produktif, usia = {usia} dan status = {status}")

elif status == "tua":
    if usia >= 45 and usia <= 75:
        print (f"sudah tua dan bukan usia produktif lagi, usia = {usia} dan status = {status}")

    else:
        print (f"bukan usia tua dan masih produktif, usia = {usia} dan status = {status}")

elif status == "anak-anak":
    if usia >= 2 and usia <= 12:
        print (f"sudah masuk anak-anak, tapi bukan usia produktif, usia = {usia} dan status = {status}")

    else:
        print (f"bukan usia anak-anak, usia = {usia} dan status = {status}")

else:
    print (f"input tidak valid, usia = {usia} dan status = {status}")


print ("\n --- batas --- \n")



# For dasar

for a in range (1, 10):
    print (f"urutan ke - {a}")


print ("\n --- batas --- \n")



# For dasar 3

b = 1

for b in range (1, 15):
    print (f"urutan ke - {b}")


print ("\n --- batas --- \n")




# For dasar 

for i in range (10):
    print ("Halo dunia kita yang indah")


print ("\n --- batas --- \n")