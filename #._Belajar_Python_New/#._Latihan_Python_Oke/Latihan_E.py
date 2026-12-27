import random

print ("Hello World")

print ("\n --- \n")



# variabel dasar

a = "Halo Dunia ku"
print (a)

b = "Halo Dun"
print (b)

c = "Halo Fun"
print (c)

print ("\n --- \n")


# Fungsi dengan Biodata lengkap

def biodata_lengkap ():

    data = {
        "Nama lengkap" : "Habib Muzakki",
        "Nama panggilan" : "Habib",
        "Kelas" : "1B",
        "Prodi" : "D4 Teknik Informatika",
        "Fakultas" : "Sekolah Vokasi",
        "Asal sekolah" : "MAN 2 KOTA SERANG",
        "Jurusan asal sekolah" : "Kelas agama",
        "Skill" : [
            "HTML",
            "CSS",
            "JavaScript",
            "Bootstrap",
            "TypeScript",
            "C++",
        ],
        "Platform" : [
            "Github",
            "Vercel",
            "Netlify",
            "Github Pages",
            "VS Code",
        ],
        "Semester" : "1",
        "Fans" : "JKT48",
        "Oshi" :  [
            "Gracie JKT48",
            "Aralie JKT48",
            "Lily JKT48",
            "Michie JKT48",
            "Fritzy JKT48",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- \n")



# Tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 1.23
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



# Fungsi dengan operator dasar

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkan angka y nya = "))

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

def pangkat (x, y):
    return x ** y

def modulus (x, y):
    return x % y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Pangkat =", pangkat (x, y))
print ("Bagi =", bagi (x, y))
print ("Modulus =", modulus (x, y))

print ("\n --- \n")



# Fungsi dengan mencari angka terbesar

a = int (input ("Masukkan angka a = "))
b = int (input ("Masukkan angka b = "))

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


print ("\n --- \n")



# Fungsi dengan mencari angka terkecil

x = int (input ("Masukkan angka x = "))
y = int (input ("Masukkan angka y = "))

def kecil (x, y):
    if x < y:
        return x 

    else:
        return y

print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))

print ("\n --- \n")



# Fungsi dengan rumus bangun datar

# rumus bangun datar

s = int (input ("Masukkan sisi nya = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))
print (persegi (s))

print ("\n --- \n")



# Rumus persegi panjang

p = int (input ("Masukkan panjang sisi nya = "))
l = int (input ("Masukkan lebar sisi nya = "))

def persegi_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))


print ("\n --- \n")



# Rumus segitiga

a = int (input ("Masukkan alas segitiga = "))
t = int (input ("Masukkan tinggi segitiga = "))
b = int (input ("Masukkan sisi b segitiga = "))
c = int (input ("Masukkan sisi c segitiga = "))

def segitiga (a, t, b, c):

    luas = a * t / 2
    keliling = a + b + c

    return luas, keliling

print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))


print ("\n --- \n")



# Fungsi def dengan percabangan dasar

a = int (input ("Masukkan angka a = "))

def bn (a):

    if a > 0:
        print (f"angka positif, angka a = {a}")

    else:
        print (f"angka negatif, angka a = {a}")

bn (a)
bn (a)
bn (a)
bn (a)
bn (a)


print ("\n --- \n")



# Fungsi dengan percabangan lanjutan

b = int (input ("Masukkan angka b = "))

def gn (b):

    if b > 0:
        print (f"angka positif, angka b = {b}")

    elif b < 0:
        print (f"angka negatif, angka b = {b}")

    else:
        print (f"angka nol, angka b = {b}")

gn (b)
gn (b)
gn (b)
gn (b)
gn (b)
gn (b)
gn (b)


print ("\n --- \n")



# Fungsi def percabangan lanjutan 1

f = int (input ("Masukkan angka f = "))

def rt (f):

    f = random.randint (1, 20)

    if f >= 30:
        print (f"angka benar, angka f = {f}")

    elif f >= 25:
        print (f"angka betul dong, angka f = {f}")

    elif f >= 20:
        print (f"angka betul 2, angka f = {f}")

    elif f >= 15:
        print (f"angka betul 1, angka f = {f}")

    elif f >= 10:
        print (f"angka betul 2, angka f = {f}")

    else:
        print (f"angka nol, angka f = {f}")

rt (f)
rt (f)
rt (f)
rt (f)
rt (f)
rt (f)
rt (f)

print ("\n --- \n")