import random

print ("Hello World")

print ("\n --- \n")



# Biodata lengkap

def biodata_lengkap ():

    data = {
        "Nama lengkap" : "Habib Muzakki",
        "Nama panggilan" : "Habib",
        "Kelas" : "1B",
        "Prodi" : "D4 Teknik Informatika",
        "Fakultas" : "Sekolah Vokasi",
        "Asal sekolah" : "MAN 2 KOTA SERANG",
        "Jurusan asal sekolah" : "Kelas Agama",
        "Skill" : [
            "HTML",
            "CSS",
            "Bootstrap",
            "JavaScript",
            "Python",
            "TypeScript",
            "C++",
        ],
        "Platform" : [
            "Github",
            "Github Pages",
            "Vercel",
            "Netlify",
            "VS Code",
            "Google Search Console",
        ],
        "Media Sosial" : [
            "Github",
            "Instagram",
            "LinkedIn",
            "Tiktok",
            "Wattpad",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- \n")



# Tipe data pemrograman

teks = "Halo Janto"
angka = 12
desimal = 12.2
cek = True

tipe = f"""
\n Teks     : {teks}
\n Angka    : {angka}
\n Desimal  : {desimal}
\n Cek      : {cek}
"""

print (tipe)

print ("\n --- \n")



# Cek tipe data pemrograman

print ("Teks =", type (teks))
print ("Angka =", type (angka))
print ("Desimal =", type (desimal))
print ("Cek =", type (cek))

print ("\n --- \n")



# Fungsi dengan parameter default

def sapa (nama = "Habib Muzakki", asal_daerah = "Kota Serang", usia = 19, prodi = "D4 TI"):
    print (f"\n - Nama saya {nama} dan asal daerah {asal_daerah} dan saya berusia {usia} tahun, dan dari prodi kuliah {prodi}")

sapa ()
sapa ("Hayyan", "Kota Semarang", 19, "S1 TI")
sapa ("Dhana", "Kota Serang", 19, "S1 KPI")
sapa ("Fitri", "Kota Serang", 19, "S1 PAI")
sapa ("Fikri", "Kota Serang", 19, "D3 Akutansi")
sapa ("Azzam", "Kota Serang", 19, "S1 Akutansi")

print ("\n --- \n")



# Fungsi return dengan operator dasar

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkan angka y nya = "))

def tambah (x, y):
    return x + y

def kurang (x, y):
    return x - y

def kali (x, y):
    return x * y

def bagi (x, y):
    return x / y

def pangkat (x, y):
    return x ** y

def modulus (x, y):
    return x % y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Bagi =", bagi (x, y))
print ("Pangkat =", pangkat (x, y))
print ("Modulus", modulus (x, y))

print ("\n --- \n")



# Fungsi return dengan mencari angka terbesar

a = int (input ("Masukkan angka a = "))
b = int (input ("Masukkkan angka b = "))

def besar (a, b):
    if a > b:
        return a

    else:
        return b

print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))
print ("Besar =", besar (a, b))

print ("\n --- \n")



# Fungsi return dengan mencari Angka terkecil

x = int (input ("Masukkan angka x = "))
y = int (input ("Masukkkan angka y = "))

def kecil (x, y):
    if x < y:
        return x 

    else:
        return y

print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))

print ("\n --- \n")



# Percabangan dasar

angka = int (input ("Masukkan angka sekarang = "))

angka = random.randint (-20, 20)

if angka > 0:
    print (f"Angka positif, angka a = {angka}")

else:
    print (f"angka negatif, angka = {angka}")

print ("\n --- \n")



# Percabangan lanjutan

angka = int (input ("Masukkan angka = "))

angka = random.randint (-30, 30)

if angka > 0:
    print (f"Angka positif, angka = {angka}")

elif angka < 0:
    print (f"angka negatif, angka = {angka}")

else:
    print (f"angka nol, angka = {angka}")

print ("\n --- \n")




# Percabangan angka tebakan 

an = int (input ("Masukkan an = "))

an = random.randint (1, 50)

if an >= 1 and 10 <= 20:
    print (f"tebakan benar, angka an = {an}")

elif an >= 21 and an <= 30:
    print (f"tebakan salah, angka an = {an}")

else:
    print (f"input tidak valid, angka an = {an}")

print ("\n --- \n")




# percabangan jenjang pendidikan dan usia kamu 

usia = int (input ("Masukkan usia kamu = "))
jenjang = str (input ("Masukkan jenjang kamu = "))
cek = True

if jenjang == "TK":
    if usia >= 3 and usia <= 5:
        if cek == True:
            print (f"itu usia TK, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

        else:
            print (f"bukan usia TK lagi, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "SD":
    if usia >= 6 and usia <= 12:
        print (f"itu usia SD, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"bukan usia SD, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "SMP":
    if usia >= 13 and usia <= 16:
        print (f"itu usia SMP, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"bukan usia SMP, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "SMA":
    if usia >= 17 and usia <= 19:
        print (f"itu usia SMA, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"bukan usia SMA, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "KULIAH S1":
    if usia >= 20 and usia <= 24:
        print (f"itu usia Kuliah S1, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"bukan usia Kuliah S1, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "KULIAH S2":
    if usia >= 25 and usia <= 35:
        print (f"itu usia kuliah S2, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"bukan usia Kuliah S2, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

elif jenjang == "KULIAH S3":
    if usia >= 36 and usia <= 55:
        print (f"itu usia kuliah S3, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

    else:
        print (f"Bukan usia Kuliah S3, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

else:
    print (f"input tidak valid, usia kamu = {usia} dan jenjang pendidikan kamu = {jenjang}")

print ("\n --- \n")



# Percabangan suhu udara saat ini

cuaca = str (input ("Masukkan cuaca hari ini (hujan, cerah, berawan) :  "))
suhu = int (input ("Masukkan suhu dalam celcius = "))
cek = True

if cuaca == "cerah":
    if suhu > 30:
        if cek == True:
            print (f"suhu yang sangat cerah dan panas, suhu = {suhu} dan cuaca = {cuaca}")

        else:
            print (f"bukan cuaca cerah, suhu = {suhu} dan cuaca = {cuaca}")

elif cuaca == "hujan":
    if suhu < 30:
        print (f"suhu yang hujan jadi harus pake Mantel Hujan dan Payung, suhu = {suhu} dan cuaca = {cuaca}")

    else:
        print (f"bukan cuaca hujan, suhu = {suhu} dan cuaca = {cuaca}")

elif cuaca == "berawan":
    if suhu < 30:
        print (f"suhu yang adem dan bisa jalan-jalan santai, suhu = {suhu} dan cuaca = {cuaca}")

    else:
        print (f"bukan cuaca berawan, suhu = {suhu} dan cuaca = {cuaca}")

else:
    print (f"input tidak valid, suhu = {suhu} dan cuaca = {cuaca}")

print ("\n --- \n")



# For dasar 

for a in range (10):
    print ("Halo Dunia")

print ("\n --- \n")


for b in range (20):
    print ("Halo Fans")

print ("\n --- \n")


for c in range (30):
    print ("Halo Dun")

print ("\n --- \n")



# While dasar

a = 1

while a < 20:
    print (f"urutan ke - {a}")
    a += 1

print ("\n ---- \n")



# While dasar

b = 10

while b > 0:
    print (f"urutan ke - {b}")
    b -= 1

print ("\n --- \n")