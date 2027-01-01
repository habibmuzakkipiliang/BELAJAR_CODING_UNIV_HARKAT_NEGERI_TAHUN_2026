print ("Hello World")


print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = 12
print (b)

c = 12.2
print (c)

d = True
print (d)


print ("\n --- batas --- \n")



# Fungsi dengan biodata lengkap Habib Muzakki

def biodata_lengkap ():

    data = {
        "nama" : "Habib Muzakki",
        "marga" : "Piliang",
        "kelas" : "1B",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "kampus" : "Universitas Harkat Negeri, Kota Tegal",
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Jurusan Agama (Kelas 10 - 12)",
        "asal sekolah smp" : "SMPIT AL-IZZAH",
        "skill" : "HTML, CSS, JavaScript, Python dan TypeScript",
        "lomba" : "RSCI, IOS, SSO, Finalis OSN Informatika tahun 2025",
        "domisili" : "Kota Serang, Banten",
        "tempat lahir" : "Kota Bukittinggi, Sumatra Barat",
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- batas --- \n")



# Fungsi dengan operasi dasar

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

def modulus (x, y):
    return x % y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Pangkat =", pangkat (x, y))

print ("\n --- batas --- \n")



# Fungsi dengan mencari angka terbesar 

a = int (input ("Masukkan a = "))
b = int (input ("Masukkan b = "))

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


print ("\n --- batas --- \n")


# Fungsi dengan mencari angka terkecil

c = int (input ("Masukkan c = "))
d = int (input ("Masukkan d = "))

def kecil (c, d):

    if c < d:
        return c

    else:
        return d

print ("Kecil =", kecil (c, d))
print ("Kecil =", kecil (c, d))
print ("Kecil =", kecil (c, d))
print ("Kecil =", kecil (c, d))
print ("Kecil =", kecil (c, d))
print ("Kecil =", kecil (c, d))


print ("\n --- batas --- \n")




# Fungsi dengan mencari rumus persegi

s = int (input ("Masukkan sisi nya = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus persegi panjang

p = int (input ("Masukkan panjang nya = "))
l = int (input ("Masukkan lebar nya = "))

def persegi_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (persegi_panjang (p, l))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus segitiga

a = int (input ("Masukkan alas nya = "))
t = int (input ("Masukkan tinggi nya = "))
b = int (input ("Masukkan sisi b nya = "))
c = int (input ("Masukkan sisi c nya = "))

def segitiga (a, t, b, c):

    luas = a * t / 2
    keliling = a + b + c

    return luas, keliling

print (segitiga (a, t, b, c))


print ("\n --- batas --- \n")



# Fungsi dengan rumus lingkaran

phi = 3.14
r = int (input ("Masukkan jari - jari nya = "))

def lingkaran (phi, r):

    luas = phi * r * r
    keliling = 2 * phi * r

    return luas, keliling

print (lingkaran (phi, r))

print ("\n --- batas --- \n")



# Fungsi dengan mencari layang - layang 

d1 = int (input ("Masukkan sisi nya d1 = "))
d2 = int (input ("Masukkan sisi nya d2 = "))
a = int (input ("Masukkan sisi nya a = "))
b = int (input ("Masukkan sisi nya b = "))
c = int (input ("Masukkan sisi nya c = "))
d = int (input ("Masukkan sisi nya d = "))

def layang_layang (d1, d2, a, b, c, d):

    luas = d1 * d2 / 2
    keliling = a + b + c + d

    return luas, keliling

print (layang_layang (d1, d2, a, b, c, d))

print ("\n --- batas --- \n")



# Fungsi dengan jajar genjang 

d1 = int (input ("Masukkan sisi nya d1 = "))
d2 = int (input ("Masukkan sisi nya d2 = "))
a = int (input ("Masukkkan sisi nya a = "))
b = int (input ("Masukkan sisi nya b = "))
c = int (input ("Masukkan sisi nya c = "))
d = int (input ("Masukkan sisi nya d = "))

def jajar_genjang (d1, d2, a, b, c, d):

    luas = d1 * d2 / 2
    keliling = a + b + c + d

    return luas, keliling

print (jajar_genjang (d1, d2, a, b, c, d))

print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus trapesium 

d1 = int (input ("Masukkan d1 = "))
d2 = int (input ("Masukkan d2 = "))
a = int (input ("Masukkan sisi nya a = "))
b = int (input ("Masukkan sisi nya b = "))
c = int (input ("Masukkan sisi nya c = "))
d = int (input ("Masukkan sisi nya d = "))

def trapesium (d1, d2, a, b, c, d):

    luas = d1 * d2 / 2
    keliling = a + b + c + d

    return luas, keliling

print (trapesium (d1, d2, a, b, c, d))

print ("\n --- batas --- \n")