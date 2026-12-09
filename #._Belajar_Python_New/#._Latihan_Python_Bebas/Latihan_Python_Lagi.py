print ("Hello World")

print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = "Halo Fun"
print (b)

c = 12
print (c)

d = True
print (d)


print ("\n --- batas --- \n")



# Fungsi dengan Biodata Lengkap Habib Muzakki

def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "domisili" : "Kota Serang, Banten",
        "marga" : "Piliang",
        "kelas" : "1B",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal sma" : "MAN 2 KOTA SERANG",
        "jurusan sma" : "Kelas Agama",
        "coding" : "HTML, CSS, JavaScript, Python dam TypeScript",
        "fans" : "JKT48",
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()


print ("\n --- batas --- \n")



# Fungsi dengan operator dasar

x = int (input ("Masukkan angka x = "))
y = int (input ("Masukkan angka y = "))

def tambah (x, y):
    return x + y

def kurang (x, y):
    return x - y

def kali (x, y):
    return x * y

def pangkat (x, y):
    return x ** y

def bagi (x, y):
    return x / y

def modulus (x, y):
    return x % y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Pangkat =", pangkat (x, y))
print ("Bagi =", bagi (x, y))
print ("Modulus =", modulus (x, y))


print ("\n --- batas --- \n")



# Fungsi dengan mencari angka terbesar

a = int (input ("Masukkan angka a nya = "))
b = int (input ("Masukkan angka b nya = "))

def besar (a, b):
    
    if a > b:
        return a

    else:
        return b

print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))


print ("\n --- batas --- \n")



# Fungsi dengan mencari angka terkecil

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkan angka y nya = "))

def kecil (x, y):

    if x < y:
        return x

    else:
        return y

print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus bangun datar

s = int (input ("Masukkan s = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))

print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus persegi panjang'

p = int (input ("Masukkan panjang nya = "))
l = int (input ("Masukkan lebar nya = "))

def persegi_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus segitiga

a = int (input ("Masukkan alas nya = "))
t = int (input ("Masukkan tinggi nya ="))
b = int (input ("Masukkan sisi nya 2 = "))
c = int (input ("Masukakn sisi nya 3 = "))

def segitiga (a, t, b, c):

    luas = a * t / 2
    keliling =  a + b + c

    return luas, keliling

print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))


print ("\n --- batas --- \n")



# Fungsi dengan untuk mencari rumus lingkaran

phi = 3.14
r = int (input ("Masukkan jari - jari lingkaran = "))

def lingkaran (phi, r):

    luas = phi * r * r
    keliling = 2 * phi * r

    return luas, keliling

print (lingkaran (phi, r))
print (lingkaran (phi, r))
print (lingkaran (phi, r))
print (lingkaran (phi, r))

print ("\n --- batas --- \n")



# Fungsi dengan rumus layang-layang

d1 = int (input ("Masukkan d1 = "))
d2 = int (input ("Masukkan d2 = "))
a = int (input ("Masukkan sisi a = "))
b = int (input ("Masukkan sisi b = "))
c = int (input ("Masukkan sisi c = "))
d = int (input ("Masukkan sisi d = "))

def layang_layang (d1, d2, a, b, c, d):

    luas = d1 * d2 / 2
    keliling = a + b + c + d

    return luas, keliling

print (layang_layang (d1, d2, a, b, c, d))
print (layang_layang (d1, d2, a, b, c, d))
print (layang_layang (d1, d2, a, b, c, d))
print (layang_layang (d1, d2, a, b, c, d))

print ("\n --- batas --- \n")



# Fungsi dengan percabangan dasar

d = int (input ("Masukkan angka d = "))

def dn (d):

    if d > 0:
        print (f"angka positif, angka d = {d}")

    else:
        print (f"angka negatif, angka d = {d}")

dn (d)
dn (d)
dn (d)
dn (d)
dn (d)
dn (d)


print ("\n --- batas --- \n")



# Fungsi dengan percabangan lanjutan

g = int (input ("Masukkan angka g = "))

def df (g):

    if g > 0:
        print (f"Angka positif, angka g = {g}")

    elif g < 0:
        print (f"Angka negatif, angka g = {g}")

    else:
        print (f"Angka nol, angka g = {g}")

df (g)
df (g)
df (g)
df (g)
df (g)
df (g)
df (g)


print ("\n --- batas --- \n")



# Fungsi dengan percabangan nested usia produktif manusia 

usia = int (input ("Masukkan usia kamu = "))
status = str (input ("Masukkan status kamu = "))
cek = True

def manusia (usia, status, cek):

    if status == "dewasa":
        if usia >= 20 and usia <= 45:
            if cek:
                print (f"usia kamu sudah dewasa, usia = {usia} dan status = {status}")

            else:
                print (f"bukan dewasa, usia = {usia} dan status = {status}")

    elif status == "usia tua":
        if usia >= 45 and usia <= 75:
            print (f"usia sudah tua, usia = {usia} dan status = {status}")

        else:
            print (f"bukan usia tua, usia = {usia} dan status = {status}")

    elif status == "remaja":
        if usia >= 12 and usia <= 19:
            print (f"usia kamu sudah masuk remaja, usia = {usia} dan status = {status}")

        else:
            print (f"buka usia remaja, usia = {usia} dan status = {status}")

    elif status == "anak-anak":
        if usia >= 6 and usia <= 12:
            print (f"usia kamu masuk anak-anak, usia = {usia} dan status = {status}")

        else:
            print (f"bukan usia anak-anak, usia = {usia} dan status = {status}")

    elif status == "balita":
        if usia >= 2 and usia <= 5:
            print (f"usia balita, usia = {usia} dan status = {status}")

        else:
            print (f"bukan usia balita, usia = {usia} dan status = {status}")

    else:
        print (f"input tidak valid, usia = {usia} dan status = {status}")


print (manusia (usia, status, cek))
print (manusia (usia, status, cek))
print (manusia (usia, status, cek))
print (manusia (usia, status, cek))
print (manusia (usia, status, cek))


print ("\n --- batas --- \n")




# Fungsi dengan cuaca hari ini 

cuaca = str (input ("Masukkan cuaca hari ini = (hujan, berawan, cerah) = "))
suhu = int (input ("Masukkan suhu hari ini dalam celcius = "))
cek = True

def weather (cuaca, suhu, cek):

    if cuaca == "cerah":
        if suhu > 30:
            if cek:
                print (f"cuaca cerah dan boleh keluar rumah tapi tetap pakai topi, cuaca = {cuaca} dan suhu = {suhu}")

            else:
                print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    elif cuaca == "berawan":
        if suhu < 30:
            print (f"cuaca berawan, boleh keluar rumah, sambil jalan-jalan santai, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    elif cuaca == "hujan":
        if suhu < 30:
            print (f"cuaca hujan, bawa payung dan mantel hujan, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"jangan keluar rumah, suhu = {suhu} dan cuaca = {cuaca}")

    else:
        print (f"input tidak valid, suhu = {suhu} dan cuaca = {cuaca}")


print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))


print ("\n --- batas --- \n")