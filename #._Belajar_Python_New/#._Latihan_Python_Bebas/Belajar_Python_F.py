print ("Hello World")

print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
b = "Halo Fun"
c = "Halo JKT48"
d = "Halo Fans JKT48"


print (a)
print (b)
print (c)
print (d)


print ("\n --- batas --- \n")



# Variabel dasar

f = "Halo Jumatan"
g = "Halo Fun"
h = "Halo Dunia ku"
j = "Halo Fun"

print (f)
print (g)
print (h)
print (j)


print ("\n --- batas --- \n")



# Tipe data pemrograman Py

teks = "Halo Dunia"
angka = 12
desimal = 12.2
cek = True

print ("Teks =", teks)
print ("Angka =", angka)
print ("Desimal =", desimal)
print ("Cek =", cek)


print ("\n --- batas --- \n")


# Cek tipe data pemrograman

print ("Teks =", type (teks))
print ("Angka =", type (angka))
print ("Desimal =", type (desimal))
print ("Cek =", type (cek))


print ("\n --- batas --- \n")



# Fungsi return dengan operasi dasar

x = 10
y = 5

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


print ("\n --- batas --- \n")



# Fungsi dasar

def dasar ():
    print ("Halo Dunia")

dasar ()

print ("\n --- batas --- \n")



# Fungsi dengan parameter

def nama (halo):
    print (f"Halo nama saya {halo} dari Jakarta Pusat")

nama ("Hayyan")
nama ("Rayyan")
nama ("Fayyan")
nama ("Royyan")


print ("\n --- batas --- \n")




# Fungsi return

def nama (ren):
    return f"Halo nama saya {ren} dari Jakarta Timur"

print (nama ("Hayyan"))
print (nama ("Ron"))
print (nama ("Ren"))
print (nama ("Fen"))
print (nama ("Sen"))


print ("\n --- batas --- \n")



# match case dengan string

lampu = "merah"

match (lampu):

    case "merah":
        print ("Warna merah")

    case "kuning":
        print ("Warna kuning")

    case "hijau":
        print ("Warna hijau")

    case _:
        print ("Warna lain")


print ("\n --- batas --- \n")



# Match Case dengan Int Angka

angka = 5

match (angka):

    case 1:
        print (1)

    case 2:
        print (2)

    case 3:
        print (3)

    case 4:
        print (4)

    case 5:
        print (5)

    case 6:
        print (6)

    case _:
        print (6)


print ("\n --- batas --- \n")



# For dasar

for a in range (10):
    print (f"urutan ke - {a}")

print ("\n --- batas --- \n")



# For List

buah = [
    "mangga",
    "apel",
    "pepaya",
    "lengkeng",
    "buah naga",
]

for a in buah:
    if a == "lengkeng":
        continue
    print (a)


print ("\n --- batas --- \n")




# While dasar

a = 1

while a < 10:
    print (f"urutan ke - {a}")
    a += 1

print ("\n --- batas --- \n")



# While dasar 2

b = 10

while b > 0:
    print (f"urutan ke - {b}")
    b -= 1

print ("\n --- batas --- \n")




# Error Handling

try:
    a = 10 / 0

except ZeroDivisionError:
    print ("gagal")

else:
    print ("Oke")

finally:
    print ("Selesai")

print ("\n --- batas --- \n")



# List

myOshi = [
    "Gracie JKT48",
    "Aralie JKT48",
    "Lily JKT48",
    "Michie JKT48",
    "Fritzy JKT48",
    "Lana JKT48",
]

myOshi.append ("Erine JKT48")
myOshi.append ("Oline JKT48")
myOshi.append ("Nayla JKT48")
myOshi.append ("Delynn JKT48")

for a in myOshi:
    print (a)

print ("\n --- batas --- \n")



# Object 

data_s = {
    "nama" : "Habib Muzakki",
    "panggilan" : "Habib",
    "marga" : "Piliang",
    "kelas" : "1B",
    "usia" : 19,
    "tinggi badan" : "170 cm",
    "asal daerah" : "Kota Serang, Banten",
    "asal sekolah" : "MAN 2 KOTA SERANG",
    "jurusan sma" : "Agama (Kelas 10 sampai kelas 12)",
    "coding" : "HTML, CSS, Bootstrap, JS, TS, dan Python",
    "jurusan kuliah" : "D4 Teknik Informatika",
    "fakultas kuliah" : "Sekolah Vokasi",
    "kampus kuliah" : "Universitas Harkat Negeri",
    "oshi" : [
        "\n Gracie JKT48",
        "\n Aralie JKT48",
        "\n Lily JKT48",
        "\n Michie JKT48",
        "\n Fritzy JKT48",
        "\n Lana JKT48 ",
    ]
}

for key in data_s:
    print (f"{key} : {data_s [key]}")

print ("\n --- batas --- \n")