def biodata ():

    data_saya = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "kelas" : "1B",
        "semester" : 1,
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal daerah" : "Kota Serang",
        "golongan darah" : "B",
        "skil" : [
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
            "Google Search Console",
        ],
        "lomba" : [
            "Finalis OSN-K Informatika tahun 2025",
            "Lomba OSN-S Informatika tahun 2025",
            "RSCI (Ramadhan Science Competition Indonesia) Bidang Informatika tahun 2025",
            "IOS (Indonesia Olympiad of Science) Bidang Informatika tahun 2025",
            "SSO (Superstar Science Olympiad) MAN BATAM Bidang Informatika tahun 2025",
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
            "Nayla JKT48",
        ],
    }

    for key in data_saya:
        print (f"{key} : {data_saya [key]}")

    print ("\n --- \n")

biodata ()


print ("\n --- \n")



# tipe data pemrograman

teks = "admin@1233"
angka = 12233
desimal = 4.34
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



# Fungsi dengan Match Case dengan Int

i = int (input ("Masukkan angka i = "))

def un (i):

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
            print ("Angka nol")

un (i)
un (i)
un (i)
un (i)
un (i)
un (i)
un (i)


print ("\n --- \n")



# Match Case dengann lampu merah lalu lintas

j = str (input ("Masukkan warna lampu sekarang = "))

def lampu_lalin (j):

    match (j):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "hijau":
            print ("Warna hijau")

        case "warna lain":
            print ("Warna lain")

lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)
lampu_lalin (j)


print ("\n --- \n")



# Percabangan dasar

angka = int (input ("Masukkan angka = "))

if angka > 0:
    print (f"Angka positif, angka = {angka}")

else:
    print (f"Angka negatif, angka = {angka}")

print ("\n --- \n")



# Percabangan Lanjutan

angka = int (input ("Masukkan angka =  "))

if angka > 0:
    print (f"Angka positif, angka = {angka}")

elif angka < 0:
    print (f"Angka negatif, angka = {angka}")

else:
    print (f"Angka nol, angka = {angka}")

print ("\n --- \n")



# Login sekarang

username = "@admin233"
password = "123445"

if username == "@admin233" and password == "123445":
    print ("Sudah benar dan boleh dilanjutkan")

elif username == "@admin233" or password == "455666":
    print ("Password kamu salah tapi username kamu benar")

elif username == "@admin45566" and password == "4556":
    print ("Login dan password nya salah")

else:
    print ("Input tidak valid")


print ("\n --- \n")



# Perkenalan nama kamu 

nama = str (input ("Masukkan nama kamu = "))
usia = int (input ("Masukkan usia kamu = "))

halo = f"Halo nama saya {nama} dan saya berusia {usia} tahun"
print (halo)

print ("\n --- \n")



# For dasar

for u in range (1, 10):
    print (f"urutan ke - {u}")

print ("\n --- \n")


for e in range (15, 30):
    print (f"urutan ke - {e}")

print ("\n --- \n")


# While dasar

a = 1 
while a < 10:
    print (f"urutan ke - {a}")
    a += 1

print ("\n --- \n")


# While dasar 2

e = 10

while e < 0:
    print (f"urutan ke - {e}")
    e -= 1

print ("\n --- \n")



def oshi_jkt48 ():

    oshi = [
        "Gracie JKT48",
        "Aralie JKT48",
        "Lily JKT48",''
        "Michie JKT48",
        "Fritzy JKT48"
    ]

    oshi.insert (6, "Lana JKT48")
    oshi.insert (7, "Erine JKT48")
    oshi.insert (8, "Delynn JKT48")
    oshi.insert (9, "Oline JKT48")
    oshi.insert (10, "Nayla JKT48")

    for i in oshi:
        print (i)

oshi_jkt48 ()

print ("\n --- \n")


def handphone_baru (hp, jenis, harga):

    if jenis in hp and harga > 10000000:
        print (f"{jenis} lebih dari Rp 10.000.000")

    else:
        print (f"{jenis} tidak masuk sama sekali")

hp = {
    "android" : 3000000,
    "iphone" : 14000000,
}

handphone_baru (hp, "Android", 4000000)
handphone_baru (hp, "iphone", 20000000)
handphone_baru (hp, "nokia", 300000)
handphone_baru (hp, "motorola tua", 100000)

print ("\n --- \n")


for key in hp:
    print (f"{key} : {hp [key]}")

print ("\n --- \n")    