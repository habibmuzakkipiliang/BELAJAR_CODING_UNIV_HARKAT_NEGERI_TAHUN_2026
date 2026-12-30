# Fungsi dengan parameter

def nama (halo = "Habib", asal_daerah = "Kota Serang", usia = "19 tahun", hobi = "ngidol JKT48"):
    print (f"- Halo nama saya {halo}, dan asal daerah saya {asal_daerah} dan saya berusia {usia} tahun dan hobi saya adalah {hobi} \n")

nama ()
nama ("Rayyan", "NTT", 19, "Bermain GTA 6")
nama ("Christ", "Papua", 22, "Bermain FF")
nama ("Irwan", "Jatim", 24, "Main Catur")


print ("\n --- batas --- \n")



# Fungsi dengan parameter default

def oshi (nama = "Freya", grup = "JKT48", team = "Dream", usia = "19 tahun", tinggi_badan = "160 cm"):
    print (f"- Halo nama aku {nama} {grup} dari team {team} dan usia aku {usia} tahun dan tinggi badan aku {tinggi_badan} cm \n")

oshi ()
oshi ("Christy", "JKT48", "Dream", 19, 160)
oshi ("Michie", "JKT48", "Love", 17, 163)
oshi ("Gracie", "JKT48", "Love", 19, 165)
oshi ("Fritzy", "JKT48", "Love", 19, 157)
oshi ("Lana", "JKT48", "Love", 19, 160)
oshi ("Oline", "JKT48", "Dream", 19, 167)
oshi ("Levi", "JKT48", "Passion", 19, 167)
oshi ("Aralie", "JKT48","Passion", 19, 165)


print ("\n --- batas --- \n")



# Fungsi untuk bikin biodata lengkap + Dictionary + Looping

def biodata_lengkap ():

    data = {
        "nama" : "Habib Muzakki",
        "panggilan" : "Habib",
        "kelas" : "1B",
        "asal_daerah" : "Kota Serang",
        "marga" : "Piliang",
        "hobi" : "Ngidol JKT48 dan Wota JKT48",
        "jurusan" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal_sekolah" : "MAN 2 KOTA SERANG",
        "angkatan_sekolah" : "34 ACENDRIA",
        "skill" : "HTML, CSS, JavaScript dan Python",
        "usia" : "19 tahun",
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()


print ("\n --- batas --- \n")



# Bangun datar persegi

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (40))

print ("\n --- batas --- \n")




# Bangun datar Persegi panjang

def panjang_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (panjang_panjang (20, 5))


print ("\n --- batas --- \n")



# Bangun datar lingkaran

def lingkaran (r, phi):
    luas = phi * r * r
    keliling = 2 * phi * r

    return luas, keliling

print (lingkaran (7, 3.14))

print ("\n --- batas --- \n")



# Fungsi dengan percabangan dasar

def hun (a):

    if a >= 5:
        print (f"Angka besar, angka = {a}")

    else:
        print (f"Angka kecil, angka = {a}")

hun (10)
hun (8)
hun (7)
hun (6)
hun (5)
hun (4)
hun (3)
hun (2)
hun (1)


print ("\n --- batas --- \n")



# Fungsi dengan percabangan lanjutan

def huk (b):

    if b > 0:
        print (f"Angka positif, angka = {b}")

    elif b < 0:
        print (f"Angka negatif, angka = {b}")

    else:
        print (f"Angka nol, angka = {b}")

huk (1)
huk (-4)
huk (-4)
huk (-7)
huk (-10)
huk (-23)
huk (-45)
huk (2)
huk (8)


print ("\n --- batas --- \n")



# Fungsi dengan match case

def hun (h):

    match (h):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "hijau":
            print ("Warna hijau")

        case _:
            print ("Warna lain")

hun ("merah")
hun ("kuning")
hun ("hijau")
hun ("warna lan")


print ("\n --- batas --- \n")