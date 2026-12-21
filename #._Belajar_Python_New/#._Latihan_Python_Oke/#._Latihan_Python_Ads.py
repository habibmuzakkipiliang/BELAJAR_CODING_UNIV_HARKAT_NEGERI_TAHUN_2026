print ("Hello World")

print ("\n --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = "Halo Fans"
print (b)

c = "Eropa Timur"
print (c)

d = "Halo Fans JKT48"
print (d)

print ("\n --- \n")



# Tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 12.1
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



# Fungsi def return dengan operasi dasar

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



# Fungsi def dengan rumus-rumus bangun datar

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



# Rumus persegi panjang 

p = int (input ("Masukkan sisi panjang = "))
l = int (input ("Masukkan sisi lebar = "))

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
b = int (input ("Masukkan sisi b = "))
c = int (input ("Masukkan sisi c = "))

def segitiga (a, t, b, c):

    luas = a * t / 2
    keliling = a + b + c

    return luas, keliling

print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))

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

print ("\n --- \n")



# Fungsi dengan mencari angka terkecil

a = int (input ("Masukkan angka a nya = "))
b = int (input ("Masukkan angka b nya = "))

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

print ("\n --- \n")