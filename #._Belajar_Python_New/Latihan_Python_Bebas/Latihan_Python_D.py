# Latihan Python

# Array Python

daftar = [
    "Gracie JKT48", 
    "Aralie JKT48",
    "Lily JKT48", 
    "Michie JKT48",
    "Fritzy JKT48",
]

daftar.append ("Lana JKT48")
daftar.append ("Erine JKT48")
daftar.append ("Delynn JKT48")
daftar.append ("Oline JKT48")

for y in daftar:
    print (f"oshi JKT48 saya adalah : {daftar}")

print ("\n --- batas --- \n")



# Daftar negara lain

negara = [
    "Indonesia",
    "Malaysia",
    "Singapura",
    "Thailand",
    "Myanmar",
    "Papua Nugini"
]

negara.append ("Palestina")
negara.append ("Eropa Timur")
negara.append ("Eropa Selatan")
negara.append ("Eropa Barat")
negara.append ("Eropa Utara")

for r in negara:
    print (r)


print ("\n --- batas --- \n")



# Dictionary 

data = {
    "kursi": 4000,
    "meja": 5000,
    "bangku": 9000,
    "ayam": 80000,
    "sayuran": 40000,
    "cabai": 90000,
    "susu": 5000,
    "kopi": 7000,
}

for key in data:
    print (f"{key} : {data [key]}")

print ("\n --- batas --- \n")




# Dictionary Python

data = {
    "nama" : "Habib Muzakki",
    "panggilan" : "Habib",
    "marga" : "Piliang",
    "kelas" : "1B",
    "jurusan" : "D4 Teknik Informatika",
    "fakultas" : "Sekolah Vokasi",
    "usia" : 19,
    "asal_sekolah" : "MAN 2 KOTA SERANG",
    "asal_daerah" : "Kota Serang, Banten",
    "skill" : "HTML, CSS, Bootstrap, JavaScript, TypeScript dan Python",
    "fans" : "JKT48, Ngidol JKT48, dan Wota JKT48",
    "oshi" : "Gracie JKT48, Aralie JKT48, Lily JKT48, Michie JKT48 dan Fritzy JKT48",
}

for key in data:
    print (f"{key} : {data [key]}")

print ("\n --- batas --- \n")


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
        "Nayla JKT48",
    ]

for a in oshi:
    print (f"Oshi JKT4 saya : {oshi}")

print ("\n --- batas --- \n")



# Fungsi dasar 

def dasar ():
    print ("hello dasar")

dasar ()


print ("\n --- batas --- \n")



# Fungsi dengan parameter

def halo (nama):
    print (f"Halo nama saya {nama} dari Jakarta Timur")

halo ("Rayyan")
halo ("Rubber")
halo ("Fun")
halo ("Ol")
halo ("Run")
halo ("Rub")


print ("\n --- batas --- \n")



# Fungsi return dengan dasar

def nama (hai):
    return f"Halo nama saya {hai} dari Jepang"

print (nama ("Rayyan"))
print (nama ("Ron"))
print (nama ("Run"))
print (nama ("Gun"))

print ("\n --- batas ---- \n")



# Fungsi return dengan mencari rumus luas bangun datar

def persegi (s):
    return s * s

def persegi_panjang (p, l):
    return p * l

def segitiga (a, t):
    return a * t / 2

def lingkaran (phi, r):
    return phi * r * r

def layang_layang (d1, d2):
    return d1 * d2 / 2

print ("Luas persegi =", persegi (10, 4))
print ("Luas persegi panjang =", persegi_panjang (10, 5))
print ("Luas segitiga =", segitiga (4, 5))
print ("Luas layang - layang =", layang_layang (40, 10))

print ("\n --- batas --- \n")



def daftarKeranjang (daftar):
    for item in daftar:
        print (item)

daftarKeranjang (["Baju", "Celana", "Sabuk"])