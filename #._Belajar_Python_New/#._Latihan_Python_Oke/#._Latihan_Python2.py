print ("Hello World")

print ("\n --- \n")



# variabel dasar

a = "Halo Dunia sayang"
print (a)

f = 12
print (f)

df = 12.1
print (df)

print ("\n --- \n")



# Tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 12.2
cek = True

tipe = f"""
\n - Teks       :   {teks}
\n - Angka      :   {angka}
\n - Desimal    :   {desimal}
\n - Cek        :   {cek}

"""
print (tipe)

print ("\n --- \n")



# Cek tipe data pemrograman

print (f"Teks : {type (teks)}")
print (f"Angka : {type (angka)}")
print (f"Desimal : {type (desimal)}")
print (f"Cek : {type (cek)}")

print ("\n --- \n")



# Fungsi return dengan operator dasar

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
print ("Modulus =", modulus (x, y))


print ("\n --- \n")



# Fungsi return dengan angka terbesar

x = int (input ("Masukkan angka nya x = "))
y = int (input ("Masukkan angka nya y = "))

def besar (x, y):
    if x > y:
        return x

    else:
        return y

print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))


print ("\n --- \n")



# Fungsi return dengan angka terkecil 

a = int (input ("Masukkan angka a nya  = "))
b = int (input ("Masukkan angka b nya = "))

def kecil (a, b):
    if a < b:
        return a 

    else:
        return b

print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))


print ("\n --- \n")


# Rumus persegi 

s = int (input ("Masukkan sisi persegi = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

persegi (s)
persegi (s)
persegi (s)


print ("\n --- \n")



# Match Case

angka = int (input ("Masukkan angka = "))

match (angka):

    case 1:
        print (1)

    case 2:
        print (2)

    case 3:
        print (3)

    case 4:
        print (4)

    case _:
        print ("Nol")

print ("\n ---- \n")



# Match Case 

warna = str (input ("Masukkan warna lampu lalin = "))

match (warna):

    case "merah":
        print ("Warna merah")

    case "kuning":
        print ("Warna kuning")

    case "hijau":
        print ("Warna hijau")

    case _:
        print ("Warna lain")

print ("\n --- \n")



# Percabangan dasar

angka = int (input ("Masukkan angka dasar = "))

if angka > 0:
    print (f"angka positif, angka = {angka}")

else:
    print (f"angka negatif, angka = {angka}")

print ("\n --- \n")



# Percabangan dasar

angka = int (input ("Masukkan angka = "))

if angka > 0:
    print (f"Angka plus, angka = {angka}")

elif angka < 0:
    print (f"Angka min, angka = {angka}")

else:
    print (f"angka nol, angka = {angka}")


print ("\n --- \n")



# Percabangan Nested cuaca hari ini

cuaca = str (input ("Masukkan cuaca hari ini (cerah, berawan, hujan) = "))
suhu = int (input ("Masukkan suhu hari ini dalam celcius = "))
cek = True

if cuaca == "cerah":
    if suhu > 30:
        if cek:
            print (f"suhu yang hangat dan cerah boleh keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"bukan suhu cerah, dan cuaca = {cuaca} dan suhu = {suhu}")

elif cuaca == "berawan":
    if suhu < 30:
        print (f"suhu adem dan boleh keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    else:
        print (f"bukan suhu adem, dan cuaca = {cuaca} dan suhu = {suhu}")

elif cuaca == "hujan":
    if suhu < 30:
        print (f"suhu hujan dan dingan dan harus pakai payung dan mantel hujan, cuaca = {cuaca} dan suhu = {suhu}")

    else:
        print (f"bukan suhu hujan, dan cuaca = {cuaca} dan suhu = {suhu}")

else:
    print (f"input tidak valid, cuaca = {cuaca} dan suhu = {suhu}")

print ("\n --- \n")



# Percabangan Nested dengan jenjang pendidikan hari ini

jenjang = str (input ("Masukkan jenjang pendidikan hari ini = "))
usia = int (input ("Masukkan usia kamu sekarang ini = "))
cek = True

if jenjang == "tk":
    if usia >= 3 and usia <= 5:
        if cek:
            print (f"usia masuk tk, usia = {usia} dan jenjang = {jenjang}")

        else:
            print (f"bukan usia tk, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "sd":
    if usia >= 6 and usia <= 12:
        print (f"usia masuk sd, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"bukan usia sd, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "smp":
    if usia >= 13 and usia <= 16:
        print (f"usia masuk smp, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"bukan usia smp, usia = {usia} dan jenjang = {jenjang}")

elif jenjang == "sma":
    if usia >= 17 and usia <= 19:
        print (f"usia masuk sma, usia = {usia} dan jenjang = {jenjang}")

    else:
        print (f"bukan usia sma, usia = {usia} dan jenjang = {jenjang}")

else:
    print (f"input tidak valid, usia = {usia} dan jenjang = {jenjang}")


print ("\n --- \n")


# For dasar

for i in range (1, 10):
    print (f"urutan ke - {a}")


print ("\n --- \n")


for a in range (15, 30):
    print (f"urutan ke - {a}")

print ("\n --- \n")



# While dasar

a = 0

while a < 10:
    print (f"urutan ke - {a}")
    a += 1

print ("\n --- \n")



# While dasar

f = 10

while f > 0:
    print (f"urutan ke - {f}")
    f -= 1

print ("\n --- \n")



# Dictionary 

data = {
    "nama lengkap" : "Habib Muzakki",
    "nama panggilan" : "Habib",
    "kelas" : "1B",
    "prodi" : "D4 Vokasi Teknik Informatika",
    "fakultas" : "Sekolah Vokasi",
    "platform" : [
        "Github",
        "LinkedIn",
        "Youtube",
        "Instagram"
    ],
    "hosting" : [
        "Github Pages",
        "Vercel",
        "Netlify",
    ],
}

for key in data:
    print (f"{key} : {data [key]}")

print ("\n --- \n")



# List 

buah = [
    "Semangka",
    "Melon",
    "Jeruk",
    "Apel",
    "Nangka",
]

buah.insert(1, "Buah Samakun")
buah.insert(2, "Buah Samaaja")
buah.insert(3, "Buah Hun")
buah.insert(4, "Buah Sun")
buah.append("Buah naga")
buah.append("Buah Sukun")
buah.append("Buah Merah papua")
buah.append("Buah Mangga")

for i in buah:
    print (i)

print ("\n --- \n")



# Set

df = {"Sen", "Ser", "Der", "Df"}

print (df)

print ("\n --- \n")


# Tuple 

rt = ("Tp", "Dun", "Fun", "Fgj", "alamo")

print (rt)


print ("\n --- \n")



# impor stack

stack = ["Halo dun"]
stack.append("Halo Dun")
stack.append("Halo Dun")
stack [-1]
for a in stack:
    print (a)

