print ("Hello World")

print ("\n --- \n")


def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "marga" : "Piliang",
        "kelas" : "1B",
        "semester" : 1,
        "prodi" : "D4 Vokasi Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal daerah" : "Kota Serang, Banten",
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Agama",
        "tinggi badan" : "170 cm",
        "berat badan" : "60 kg",
        "skill" : [
            "HTML", 
            "CSS",
            "JavaScript",
            "Python",
            "TypeScript",
            "C++",
        ],
        "platform" : [
            "Github",
            "Vercel",
            "Netlify",
            "Github Pages",
            "Google Search Console",
        ],
        "fans" : "JKT48",
        "oshi jkt48" : [
            "Gracie JKT48",
            "Aralie JKT48",
            "Lily JKT48",
            "Michie JKT48",
            "Fritzy JKT48",
            "Lana JKT48",
            "Erine JKT48",
            "Delynn JKT48",
            "Oline JKT48",
            "Nayla Suji JKT48",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = 12
print (b)

c = 23.23
print (c)

d = True
print (d)


print ("\n --- \n")



# variabel dasar 2

halo = "Malam hari"
print (halo)

gun = "Sore hari"
print (gun)

gur = "Halo Anak MAN 2 KOTA SERANG"
print (gur)

kampus = "Universitas Harkat Negeri"
print (kampus)

prodi = "D4 Vokasi Teknik Informatika"
print (prodi)

print ("\n --- \n")


# Tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 34.34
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



# fungsi dengan operator dasar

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

def bagi (x, y):
    return x / y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Pangkat =", pangkat (x, y))
print ("Modulus =", modulus (x, y))
print ("Bagi =", bagi (x, y))


print ("\n --- \n")



# Operator perbandingan

banding = f"""
\n Hasil    : {x > y}
\n Hasil    : {x < y}
\n Hasil    : {x >= y}
\n Hasil    : {x <= y}
\n Hasil    : {x == y}
\n Hasil    : {x != y}
"""

print (banding)

print ("\n --- \n")



# Fungsi dengan mencari angka terbesar 

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkan angka y nya = "))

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
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))
print ("Besar =", besar (x, y))


print ("\n --- \n")



# Fungsi dengan mencari angka terkecil 

a = int (input ("Masukkan angka a nya = "))
b = int (input ("Masukkan angak b nya = "))

def kecil (a, b):

    if a < b:
        return a

    else:
        return b

print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))
print ("Kecil =", kecil (a, b))


print ("\n --- \n")



# Fungsi mencari rumus persegi

s = int (input ("Masukkan sisi nya = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))

print ("\n --- \n")



# Fungsi dengan rumus persegi panjang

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

print ("\n --- \n")



# Fungsi dengan mencari rumus segitiga

a = int (input ("Masukkan alas nya = "))
t = int (input ("Masukkan tinggi nya = "))
b = int (input ("Masukkan sisi b nya = "))
c = int (input ("Masukkan sisi c nya = "))
d = int (input ("Masukkan sisi d nya = "))

def segitiga (a, t, b, c, d):

    luas = a * t
    keliling = a + b + c + d

    return luas, keliling

print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))

print ("\n --- \n")



# percabangan dasar

angka = int (input ("Masukkan angka = "))

if angka > 0:
    print (f"angka positif, angka = {angka}")

else:
    print (f"angka negatif, angka = {angka}")

print ("\n --- \n")



# percabangan lanjutan

angka = int (input ("Masukkan angka = "))

if angka > 0:
    print (f"angka positif, angka = {angka}")

elif angka < 0:
    print (f"angka negatif, angka = {angka}")

else:
    print (f"angka nol, angka = {angka}")


print ("\n --- \n")



# percabangan nonton bioskop dan genre film

genre = str (input ("Masukkan nama genre = "))
usia = int (input ("Masukkan usia kamu = "))
cek = True

if genre == "action":
    if usia >= 18 and usia <= 20:
        if cek:
            print (f"usia kamu sudah boleh nonton action, usia = {usia} dan genre = {genre}")

        else:
            print (f"usia kamu bukan masuk, usia = {usia} dan genre = {genre}")

elif genre == "horor":
    if usia >= 20 and usia <= 30:
        print (f"usia kamu boleh nonton horor, usia = {usia} dan genre = {genre}"
        )

    else:
        print (f"usia kamu bukan masuk nonton film horor, usia = {usia} dan genre = {genre}")

elif genre == "romantis":
    if usia >= 30 and usia <= 45:
        print (f"usia kamu boleh nonton film romantis, usia = {usia} dan genre = {genre}")

    else:
        print (f"jangan nonton film horor, usia = {usia} dan genre = {genre}")

elif genre == "komedi":
    if usia >= 30 and usia <= 40:
        print (f"boleh nonton film komedi, usia = {usia} dan genre = {genre}")

    else:
        print (f"usia kamu bukan masuk komedi, usia = {usia} dan genre = {genre}")

elif genre == "kartun":
    if usia >= 4 and usia <= 40:
        print (f"usia boleh nonton kartun, usia = {usia} dan genre = {genre}")

    else:
        print (f"jangan nonton kartun, usia = {usia} dan genre = {genre}")

else:
    print (f"input tidak valid, usia = {usia} dan genre = {genre}")


print ("\n --- \n")



# Percabangan cuaca hari ini

cuaca = str (input ("Masukkan cuaca hari ini (berawan, cerah dan hujan) = "))
suhu = int (input ("Masukkan suhu hari ini dalam celcius = "))
cek = True

if cuaca == "cerah":
    if suhu > 30:
        if cek:
            print (f"artinya boleh keluar rumah, untuk aktivitas sehari-hari, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"berarti bukan cuaca cerah, maka jangan keluar rumah dulu, cuaca = {cuaca} dan suhu = {suhu}")

elif cuaca == "berawan":
    if suhu < 30:
        print (f"boleh keluar rumah sambil jalan-jalan, cuaca = {cuaca} dan suhu = {suhu}")

    else:
        print (f"jangan keluar rumah jika turun hujan, cuaca = {cuaca} dan suhu = {suhu}")

elif cuaca == "hujan":
    if suhu < 30:
        print (f"turun hujan dan udara nya dingin, maka harus bawa payung dan mantel hujan, cuaca = {cuaca} dan suhu = {suhu}")

    else:
        print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

else:
    print (f"input tidak valid, cuaca = {cuaca} dan suhu = {suhu}")

print ("\n --- \n")



# Login untuk masuk website sederhana

username = str (input ("Masukkan username kamu = "))
password = str (input ("Masukkan password kamu = "))
cek = True

if username == "admin@oke123" and password == "12345":
    if cek == True:
        print (f"berarti kamu boleh masuk ke web ini, dengan username = {username} dan password = {password}")

elif username != "admin@oke123" and password != "12345":
    print (f"Username dan password kamu salah, dengan username kamu = {username} dan password = {password}")

elif username == "admin@oke123" or password == "45566":
    print (f"Username kamu sudah benar, tapi password kamu salah, dengan username kamu = {username} dan password = {password}")

elif username == "@admin@nice" and password == "12345":
    print (f"Username kamu salah tapi password kamu benar, dengan username kamu = {username} dan password kamu = {password}")

else:
    print (f"input tidak valid, dengan password kamu = {password} dan username kamu = {username}")

print ("\n --- \n")



# Match Case dengan fungsi mencari lampu lalin

k = str (input ("Masukkan warna lalin sekarang = "))

def lampu_lalin (k):

    match (k):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "hijau":
            print ("Warna hijau")

        case _:
            print ("Warna lain")

lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)
lampu_lalin (k)


print ("\n --- \n")



# Match Case dengan Angka Int

f = int (input ("Masukkan angka int sekarang = "))

def angka_int (f):

    match (f):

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
            print ("Angka nol")

angka_int (f)
angka_int (f)
angka_int (f)
angka_int (f)
angka_int (f)
angka_int (f)
angka_int (f)
angka_int (f)


print ("\n --- \n")


# For dasar

for r in range (1, 10):
    print (f"urutan ke - {r}")

print ("\n --- \n")


for a in range (15, 30):
    print (f"urutan ke - {a}")

print ("\n --- \n")


for g in range (10):
    print ("Liburan terbaik di Desember 2026")

print ("\n --- \n")