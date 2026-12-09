# Fungsi dengan parameter

def sapa (nama = "habib", asal = "Indonesia", usia = 19, hobi = "Ngidol JKT48"):
    print (f"- Halo nama saya {nama} berasal dari daerah {asal} dan berusia {usia} tahun dan hobi saya {hobi} \n")

sapa ()
sapa ("Ron", "Amerika Serikat", 19, "Mancing Ikan")
sapa ("Ren", "Inggris", 19, "Mancing Ikan")
sapa ("Fon", "Swiss", 19, "Main Game")
sapa ("Heinrich", "Jerman", 19, "Main GTA 6")
sapa ("Jensen Han", "China", 19, "Ngoding")


print ("\n --- batas --- \n")




# Fungsi dengan parameter

def oshi (nama = "Freya JKT48", usia = 19, team = "Dream"):
    print (f"- Halo nama aku {nama}, saya berusia {usia} tahun, dan di team {team} \n")

oshi ()
oshi ("Christy JKT48", 25, "Dream")
oshi ("Gracie JKT48", 19, "Love")
oshi ("Michie JKT48", 17, "Love")
oshi ("Lana JKT48", 22, "Love")
oshi ("Erine JKT48", 19, "Passion")
oshi ("Oline JKT48", 22, "Dream")
oshi ("Olla JKT48", 23, "Dream")
oshi ("Jessi JKT48", 25, "Passion")


print ("\n --- batas --- \n")



# Fungsi dengan parameter

def nama (sapa):
    print (f"Halo nama saya {sapa} dari Kota Tegal")

nama ("Yan")
nama ("Fun")
nama ("Ron")
nama ("Fer")
nama ("Onty")
nama ("Yanto")
nama ("Feun")
nama ("Yanto Kape")
nama ("Yanto Kape Petinju")


print ("\n --- batas --- \n")



# Fungsi dengan return

def nama (sapa):
    return f"Halo nama saya {sapa} dari Jakarta Timur"

print (nama ("Rayyan"))
print (nama ("Fayyan"))
print (nama ("Fer"))
print (nama ("Fen"))
print (nama ("Fun"))
print (nama ("Fern"))
print (nama ("Yanto Kape"))
print (nama ("Yanto Kape Petinju"))


print ("\n --- batas --- \n")




# Fungsi dengan biodata lengkap saya

def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "marga" : "Piliang",
        "skill" : "HTML, CSS, JavaScript, Python dan TypeScript",
        "kelas" : "1B",
        "semester" : 1,
        "jurusan" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal sekolah" : "MAN 2 KOTA SERANG",
        "jurusan sekolah" : "Agama",
        "platform" : "Github, Vercel, Netlify, VS Code, dan Google Search Console",
        "hobi" : "Musikan, Ngidol JKT48, denger musik Phonk",
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()


print ("\n --- batas --- \n")




# Fungsi dengan List Method

def daftar_oshi ():

    oshi = [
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
    ]

    for a in oshi:
        print (a)

daftar_oshi ()


print ("\n --- batas --- \n")



# Fungsi dengan rumus persegi

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (10))

print ("\n --- batas --- \n")



# Fungsi dengan rumus persegi panjang 

def persegi_panjang (p, l):

    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling

print (persegi_panjang (10, 5))

print ("\n --- batas --- \n")



# Fungsi dengan rumus segitiga

def segitiga (a, b, c, t):

    luas = a * t / 2
    keliling = a + b + c

    return luas, keliling

print (segitiga (10, 10, 10, 15))

print ("\n --- batas --- \n")





# Fungsi dengan rumus layang-layang 

def layang_layang (d1, d2, a, b, c, d):

    luas = d1 * d2 / 2
    keliling = a + b + c + d

    return luas, keliling

print (layang_layang (20, 20, 10, 10, 10, 10))

print ("\n --- batas --- \n")



# Fungsi dengan percabangan dasar

def tes (a):

    if a >= 5:
        print (f"Angka besar, angka = {a}")

    else:
        print (f"Angka kecil, angka = {a}")

tes (1)
tes (2)
tes (3)
tes (4)
tes (5)
tes (6)
tes (7)
tes (8)

print ("\n --- batas --- \n")



# Fungsi dengan percabangan lanjutan

def ran (b):

    if b > 0:
        print (f"Angka positif, angka = {b}")

    elif b < 0:
        print (f"Angka negatif, angka = {b}")

    else:
        print (f"Angka nol, angka = {b}")

ran (-1)
ran (40)
ran (-4)
ran (-3)
ran (-2)
ran (10)
ran (34)
ran (45)
ran (-45)
ran (2)

print ("\n --- batas --- \n")