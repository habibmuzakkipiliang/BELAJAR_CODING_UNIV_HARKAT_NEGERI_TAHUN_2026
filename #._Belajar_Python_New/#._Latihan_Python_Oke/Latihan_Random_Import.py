import random

# Fungsi dengan biodata lengkap

def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "marga" : "Piliang",
        "tempat tinggal" : "Kota Serang, Banten",
        "tempat lahir" : "Kota Bukittinggi, Sumatra Barat",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal sekolah" : "MAN 2 KOTA SERANG",
        "jurusan sekolah" : "Kelas Agama",
        "skill" : [
            "HTML", 
            "CSS",
            "Bootstrap",
            "JavaScript",
            "Python",
            "TypeScript",
        ],
        "platform" : [
            "Github",
            "Github Pages",
            "Vercel",
            "Netlify",
            "VS Code",
            "Google Search Console",
        ],
        "AI Agentic" : [
            "Trae AI",
            "Antigravity AI",
            "Qoder AI",
            "Cursor AI",
            "Github Copilot AI",
            "Kilo Code AI",
        ],
        "Fans" : "JKT48",
        "oshi" : [
            "Gracie JKT48",
            "Aralie JKT48",
            "Lily JKT48",
            "Michie JKT48",
            "Fritzy JKT48",
            "Lana JKT48",
            "Erine JKT48",
            "Delynn JKT48",
            "Oline JKT48",
            "Nayla JKT48",
        ],

    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- \n")



# List Python

fon = [
    "Jakarta",
    "Pati",
    "Bekasi",
    "Bandung",
    "Semarang",
    "Tangerang",
    "Surabaya",
    "Solo",
    "Surakarta"
]

fon.insert(1, "Sorong")
fon.insert(2, "Makassar")
fon.insert(3, "Rote")
fon.insert(4, "Tasikmalaya") 
fon.insert(5, "Bandung Barat")
fon.insert(6, "Bandung Timur")

for u in fon:
    print (u)

print ("\n --- \n")




print ("Hello World")

print ("\n --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = "Halo Fun"
print (b)

c = "Halo Fans JKT48"
print (c)

d = "Halo Fun"
print (d)

print ("\n --- \n")



# Tipe data pemrograman

teks = "Halo Fans"
angka = 12
desimal = 3.14
cek = True

tipe = f"""
\n Teks     :   {teks}
\n Angka    :   {angka}
\n Desimal  :   {desimal}
\n Cek      :   {cek}
"""

print (tipe)

print ("\n --- \n")



# Cek tipe data pemrograman

print ("Teks =", type (teks))
print ("Angka =", type (angka))
print ("Desimal =", type (desimal))
print ("Cek =", type (cek))

print ("\n --- \n")



# Fungsi return dengan mencari angka terbesar

x = int (input ("Masukkan angka h = "))
y = int (input ("Masukkan angka g = "))

def besar (x, y):

    if x > y:
        return x

    else:
        return y

print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))


print ("\n --- \n")



# Fungsi return dengan mencari angka terkecil

a = int (input ("Masukkan angka a = "))
b = int (input ("Masukkan angka b = "))

def kecil (a, b):

    if a > b:
        return a

    else:
        return b

print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))

print ("\n --- \n")



# Fungsi return dengan mencari operator dasar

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
print ("Pangkat =", pangkat (x, y))
print ("Kali =", kali (x, y))
print ("Bagi =", bagi (x, y))
print ("Modulus =", modulus (x, y))


print ("\n --- \n")



a = int (input ("Masukkan angka a = "))

if a >= 5:
    print (f"Angka oke, angka a = {a}")

else:
    print (f"angka tidak oke, angka a = {a}")

print ("\n --- \n")



b = int (input ("Masukkan angka sekarang = "))

b = random.randint (1, 30)

if b >= 1 and b <= 10:
    print (f"Tebakan benar, angka b = {b}")

elif b >= 11 and b <= 20:
    print (f"Tebakan setengah benar, angka b = {b}")

elif b >= 21 and b <= 30:
    print (f"Tebakan salah, angka b = {b}")

else:
    print (f"Angka tidak valid, angka b = {b}")


print ("\n --- \n")



# Percabangan Lanjutan dengan angka positif dan negatif

f = int (input ("Masukkan angka sekarang = "))

if f > 0:
    print (f"Angka positif, angka f = {f}")

elif f < 0:
    print (f"Angka negatif, angka f = {f}")

else:
    print (f"Angka nol, angka f = {f}")

print ("\n --- \n")



# Percabangan nilai rapor kamu 

nama = str (input ("Masukkan nama kamu = "))
kelas = str (input ("Masukkan kelas kamu = "))
prodi = str (input ("Masukkan prodi kamu = "))
nilai = int (input ("Masukkan nilai kamu sekarang = "))

if nilai >= 95:
    print (f"A, nilai kamu = {nilai}")

elif nilai >= 90:
    print (f"B, nilai kamu = {nilai}")

elif nilai >= 80:
    print (f"C, nilai kamu = {nilai}")

elif nilai >= 75:
    print (f"D, nilai kamu = {nilai}")

elif nilai >= 70:
    print (f"E, nilai kamu = {nilai}")

elif nilai >= 60:
    print (f"F, nilai kamu = {nilai}")

else:
    print (f"Input tidak valid, nilai kamu = {nilai}")

print ("\n --- \n")



# Percabangan usia dan jenjang pendidikan

jenjang = str (input ("Masukkan jenjang pendidikan sekarang = "))
usia = int (input ("Masukkan usia kamu sekarang ini = "))
cek = True

if jenjang == "SD":
    if usia >= 6 and usia <= 12:
        if cek:
            print (f"usia SD, usia = {usia} dan jenjang pendidikan = {jenjang}")

        else:
            print (f"bukan usia SD, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "SMP":
    if usia >= 13 and usia <= 16:
        print (f"usia SMP, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"bukan usia SMP, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "SMA":
    if usia >= 17 and usia <= 19:
        print (f"Usia SMA, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"bukan usia SMA, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "Kuliah":
    if usia >= 20 and usia <= 24:
        print (f"Usia kamu masuk Kuliah, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"Bukan usia kuliah, usia = {usia} dan jenjang = {jenjang}")

else:
    print (f"Input tidak valid, usia = {usia} dan jenjang = {jenjang}")


print ("\n -- \n")



# Percabangan nonton film bioskop 

genre = str (input ("Masukkan genre film = "))
usia = int (input ("Masukkan usia film = "))
cek = True

if genre == "action":
    if usia >= 18 and usia <= 25:
        if cek:
            print (f"usia kamu sudah boleh nonton film action, usia kamu = {usia} dan genre film = {genre}")

        else:
            print (f"jangan nonton film action, usia = {usia} dan genre film = {genre}")

elif genre == "komedi":
    if usia >= 15 and usia <= 20:
        print (f"boleh nonton film komedi, usia = {usia} dan genre film = {genre}")

    else:
        print (f"jangan nonton film komedi jika belum cukup, usia = {usia} dan genre film = {genre}")

elif genre == "kartun":
    if usia >= 1 and usia <= 15:
        print (f"boleh nonton kartun, usia = {usia} dan genre film = {genre}")

    else:
        print (f"jangan nonton film kartun, jika sudah tua, usia = {usia} dan genre film = {genre}")

else:
    print (f"input tidak valid, usia = {usia} dan genre film = {genre}")


print ("\n --- \n")


# For dasar

for a in range (10):
    print ("Halo Dunia yang sangat baik")

print ("\n --- \n")


for b in range (5):
    print ("Halo Dunia Fans JKT48")

print ("\n --- \n")


for c in range (10, 30):
    print (f"urutan ke - {c}")

print ("\n --- \n")


# While dasar

a = 1

while a < 10:
    print (f"urutan ke - {a}")
    a += 1

print ("\n --- \n")



b = 10

while b < 30:
    print (f"urutan ke - {b}")
    b += 1

print ("\n --- \n")


c = 35 

while c < 50:
    print (f"urutan ke - {c}")
    c += 1

print ("\n --- \n")



d = 15

while d > 0:
    print (f"urutan ke - {d}")
    d -= 1

print ("\n --- \n")