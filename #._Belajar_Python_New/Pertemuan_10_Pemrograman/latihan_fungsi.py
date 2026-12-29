# Fungsi pertama

def sapa ():
    print ("Halo selamat datang di Python")
    print ("Semoga harimu menyenangkan")

sapa ()


print ("\n --- batas --- \n")



# Fungsi rumus bangun datar

def hitung_luas_persegi ():
    sisi = 5
    luas = sisi * sisi
    print (f"Luas persegi dengan sisi {sisi} adalah {luas}")

hitung_luas_persegi ()


print ("\n --- batas --- \n")



# Fungsi dasar

def dasar ():
    print ("Hello World")

dasar ()


print ("\n --- batas --- \n")



# Fungsi dengan parameter

def nama (halo, asal):
    print (f"Halo nama saya {halo} dan saya berasal dari {asal}")

nama ("Rizki", "Indonesia")
nama ("Hayyan", "Malaysia")
nama ("Rayyan", "Malaysia Timur")

print ("\n --- batas --- \n")



# Fungsi dengan parameter (Oshi JKT48)

def oshi (nama, asal, usia, gen):
    print (f"Halon nama saya {nama} dari daerah {asal} dan berusia {usia} tahun, saya adalah generasi ke - {gen} JKT48")

oshi ("Gracie", "Tangerang", 19, 12)
oshi ("Lily", "Amerika Serikat", 20, 12)
oshi ("Fritzy", "Jakarta", 21, 12)
oshi ("Freya", "Tangerang", 22, 7)
oshi ("Lana", "Bekasi", 19, 12)
oshi ("Erine", "Bekasi", 19, 12)
oshi ("Michie", "Palembang", 17, 12)


print ("\n --- batas --- \n")



# Fungsi dengan parameter dan return

def nama (halo, asal_daerah, usia):
    return f"halo nama saya {halo} dari {asal_daerah} dan {usia}"

print (nama ("Rizky", "Indonesia", 20))
print (nama ("Rayyan", "Malaysia Timur", 44))
print (nama ("Fayyan", "Malaysia", 30))
print (nama ("Royyan", "Malaysia Barat", 25))

print ("\n --- batas --- \n")



# Fungsi return + parameter

def nama1 (kenal, usia, daerah, hobi):
    return f"Halo saya {kenal} berussia {usia} tahun, berasal dari {daerah} dan hobi saya adalah {hobi}"

print (nama1 ("Hayyan", 12, "Tegal", "Bermain Bola"))
print (nama1 ("Rizky", 20, "Indonesia", "Bermain Game"))
print (nama1 ("Fikri", 12, "Brebes", "Bermain Basket"))
print (nama1 ("Fayyan", 40, "Amerika Serikat", "Bermain Catur"))


print ("\n --- batas --- \n")



# fungsi return dengan operasi matematika

x = 10
y = 6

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


print ("\n --- batas --- \n")



# Rumus Bangun datar 

def persegi (s):
    return s * s

def persegi_panjang (p, l):
    return p * l

def lingkaran (phi, r):
    return phi * r * r

def segitiga (a, t):
    return a * t / 2

print ("luas persegi =", persegi (5))
print ("luas persegi panjang =", persegi_panjang (5, 10))
print ("luas lingkaran =", lingkaran (3.14, 7))
print ("luas segitiga =", segitiga (5, 10))


print ("\n --- batas --- \n")