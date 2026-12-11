# Fungsi Def Python

def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "kelas" : "1B ",
        "semester" : 1,
        "usia" : "19 tahun",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "kampus" : "Universitas Harkat Negeri Tegal",
        "lokasi" : "Kampus 1 Mataram Tegal",
        "skill" : [
            "HTML",
            "CSS",
            "Bootstrap",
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
            "VS Code",
            "Google Search Console",
        ],
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Agama",
        "asal daerah" : "Kota Serang, Banten",
        "golongan darah" : "B",
        "lomba" : [
            "OSN-K Informatika tahun 2025",
            "OSN-S Informatika tahun 2025",
            "Medali Emas RSCI Informatika tahun 2025",
            "Medali Perak IOS Informatika tahun 2025",
            "Medali Perunggu SSO MAN BATAM Informatika tahun 2025",
        ],
        "fans" : "JKT48",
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
            "Nayla JKT48"
        ],
        "hobi" : [
            "Musik Timur Indonesia (Sey Su, Bukan Sopi Moke, Not Empty If you wanna go)",
            "Musik Phonk Coding",
            "Musik Intrument",
            "Game era perang WW2 pesawat",
        ],
        "kepanitiaan masa sma" : [
            "Panitia Media and Fashion (Arena Boarding Gembira) tahun 2025",
            "Panitia Kesdok MASTASA tahun 2024 dan 2025",
            "Panitia Logistik (Arena Boarding Gembira) tahun 2024",
            "Peserta Folksong (Arena Boarding Gembira) tahun 2024",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- \n")



# Fungsi dengan paramater default

def halo (nama = "Habib", asal = "Kota Serang", usia = 19, prodi = "D4 Teknik Informatika", fakultas = "Sekolah Vokasi"):
    print (f"\n - Halo nama saya {nama} dan asal daerah saya {asal} dan usia saya saat ini {usia} tahun dan prodi saya {prodi} dan saya dari fakultas {fakultas}")

halo ()
halo ("Hayyan", "Kota Serang", 19, "D4 Sains Data", "Fakultas Komputer")
halo ("Rayyan", "Kota semarang", 20, "D3 Perawatan", "Sekolah Vokasi")
halo ("Sans Serif", "Tegal", 20, "D3 Farmasi", "Sekolah Vokasi")
halo ("Jun", "Tegal", 20, "D3 Teknik Informatika", "Sekolah Vokasi")
halo ("Johan", "Kota Malang", 20, "D3 Teknik Elektro", "Sekolah Vokasi")
halo ("Farm", "Kota Hunter", 30, "D3 Teknik Mesin", "Sekolah Vokasi")
halo ("Fone", "Kota Forg", 30, "D4 Teknik Cyber Security", "Sekolah Vokasi")


print ("\n --- \n")



# Fungsi + Match Case lampu lalin 

e = str (input ("warna lampu lalin = "))

def rt (e):

    match (e):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "hijau":
            print ("Warna hijau")

        case "warna lain":
            print ("Warna lain")

rt (e)
rt (e)
rt (e)
rt (e)
rt (e)
rt (e)
rt (e)

print ("\n --- \n")



# Match Case dengan Angka Int

i = int (input ("Masukkan angka random = "))

def ru (i):

    match (i):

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
            print ("nol")

ru (i)
ru (i)
ru (i)
ru (i)
ru (i)


print ("\n --- \n")



# Fungsi dengan percabangan dasar

f = int (input ("Masukkan angka f = "))

def fun (f):

    if f > 0:
        print (f"Angka positif, angka f = {f}")

    else:
        print (f"angka negatif, angka f = {f}")

fun (f)
fun (f)
fun (f)
fun (f)
fun (f)
fun (f)


print ("\n --- \n")



# Fungsi dengan percabangan lanjutan 3

e = int (input ("Masukkan angka e = "))

def rut (e):

    if e >= 10:
        print (f"Angka lebih baik, angka e = {e}")

    elif e >= 5:
        print (f"Angka pas, angka e = {e}")

    else:
        print (f"angka nol, angka e = {e}")

rut (e)
rut (e)
rut (e)
rut (e)
rut (e)
rut (e)
rut (e)


print ("\n --- \n")



# Fungsi dengan mencari nilai 

nilai = int (input ("Masukkan nilai hari ini = "))

def rapor (nilai):

    if nilai >= 90:
        print (f"A, nilai = {nilai}")

    elif nilai >= 80:
        print (f"B, nilai = {nilai}")

    elif nilai >= 70:
        print (f"C, nilai = {nilai}")

    elif nilai >= 60:
        print (f"D, nilai = {nilai}")

    elif nilai >= 50:
        print (f"E, nilai = {nilai}")

    elif nilai >= 40:
        print (f"F, nilai = {nilai}")

    else:
        print (f"Input tidak valid, nilai = {nilai}")

rapor (nilai)
rapor (nilai)
rapor (nilai)
rapor (nilai)
rapor (nilai)
rapor (nilai)

print ("\n --- \n")



# Fungsi dengan percabangan lanjutan

t = int (input ("Masukkan angka t = "))

def run (t):

    if t > 0:
        print (f"Angka positif, angka t = {t}")

    elif t < 0:
        print (f"Angka negatif, angka t = {t}")

    else:
        print (f"Angka nol, angka t = {t}")

run (t)
run (t)
run (t)
run (t)
run (t)
run (t)
run (t)


print ("\n --- \n")



# Fungsi dengan prakiraan cuaca hari ini

cuaca = str (input ("Masukkan cuaca hari ini  (hujan, berawan, cerah) = "))
suhu = int (input ("Masukkan suhu hari ini dalam celcius = "))
cek = True

def weather (cuaca, suhu, cek):

    if cuaca == "cerah":
        if suhu > 30:
            if cek == True:
                print (f"boleh keluar rumah sekarang, cuaca = {cuaca} dan suhu = {suhu}")

            else:
                print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    elif cuaca == "berawan":
        if suhu < 30:
            print (f"boleh jalan-jalan karena adem, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    elif cuaca == "hujan":
        if suhu < 30:
            print (f"bawa payung dan mantel hujan karena udara dingin, cuaca = {cuaca} dan suhu = {suhu}")

        else:
            print (f"jangan keluar rumah, cuaca = {cuaca} dan suhu = {suhu}")

    else:
        print (f"input tidak valid, cuaca = {cuaca} dan suhu = {suhu}")

print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))
print (weather (cuaca, suhu, cek))


print ("\n --- \n")



# Fungsi dengan operator dasar mtk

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


print ("\n --- \n")



# Fungsi mencari angka terbesar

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


print ("\n --- \n")



# Fungsi dengan mencari angka terkecil

x = int (input ("Masukkan x angka = "))
y = int (input ("Masukkan y angka = "))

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
print ("Kecil =", kecil (x, y))


print ("\n --- \n")



# rumus rumus lengkap bangun datar

# Rumus persegi panjang

p = int (input ("Masukkan panjang persegi panjang = "))
l = int (input ("Masukkan lebar persegi panjang = "))

def persegi_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))
print (persegi_panjang (p, l))

print ("\n --- \n")



# rumus persegi 

s = int (input ("Masukkan sisi persegi = "))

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



# rumus segitiga

a = int (input ("Masukkan alas segitiga = "))
t = int (input ("Masukkan tinggi segitiga = "))
b = int (input ("Masukkan sisi b nya = "))
c = int (input ("Masukkan sisi b nya = "))
d = int (input ("Masukkan sisi d nya = "))

def segitiga (a, t, b, c, d):

    luas = a * t / 2
    keliling = a + b + c + d

    return luas, keliling

print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))
print (segitiga (a, t, b, c, d))

print ("\n --- \n")



# rumus lingkaran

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
print (lingkaran (phi, r))
print (lingkaran (phi, r))


print ("\n --- \n")



# rumus layang-layang 

d1 = int (input ("Masukkan d1 layang - layang = "))
d2 = int (input ("Masukkan d2 layang - layang = "))
s_panjang = int (input ("Masukkan sisi panjang = "))
s_pendek = int (input ("Masukkan sisi pendek = "))

def layang_layang (d2, d1, s_pendek, s_panjang):

    luas = d1 * d2 / 2
    keliling = 2 * (s_panjang + s_pendek)

    return luas, keliling

print (layang_layang (d2, d1, s_pendek, s_panjang))
print (layang_layang (d2, d1, s_pendek, s_panjang))
print (layang_layang (d2, d1, s_pendek, s_panjang))
print (layang_layang (d2, d1, s_pendek, s_panjang))
print (layang_layang (d2, d1, s_pendek, s_panjang))
print (layang_layang (d2, d1, s_pendek, s_panjang))


print ("\n --- \n")


# rumus jajar genjang 

a = int (input ("Masukkan alas jajar genjang = "))
t = int (input ("Masukkan tinggi jajar genjang = "))
b = int (input ("Masukkan sisi b jajar genjang = "))

def jajar_genjang (a, b, t):

    luas = a * t
    keliling = 2 * (a + b)

    return luas, keliling

print (jajar_genjang (a, b, t))
print (jajar_genjang (a, b, t))
print (jajar_genjang (a, b, t))
print (jajar_genjang (a, b, t))
print (jajar_genjang (a, b, t))

print ("\n --- \n")



# Rumus belah ketupat

d1 = int (input ("Masukkan d1 belah ketupat = "))
d2 = int (input ("Masukkan d2 belah ketupat = "))
s = int (input ("Masukkan sisi belah ketupat = "))

def belah_ketupat (s, d1, d2):

    luas = d1 * d2 / 2
    keliling = 4 * s

    return luas, keliling

print (belah_ketupat (s, d1, d2))
print (belah_ketupat (s, d1, d2))
print (belah_ketupat (s, d1, d2))
print (belah_ketupat (s, d1, d2))


print ("\n --- \n")



# Rumus Trapesium 

a = int (input ("Masukkan sisi a trapesium = "))
b = int (input ("Masukkan sisi b trapesium = "))
c = int (input ("Masukkan sisi c trapesium = "))
d = int (input ("Masukkan sisi d trapesium = "))
t = int (input ("Masukkan tinggi trapesium = "))

def trapesium (a, b, c, d, t):

    luas = (a + b) * t / 2
    keliling = a + b + c + d

    return luas, keliling

print (trapesium (a, b, c, d, t))
print (trapesium (a, b, c, d, t))