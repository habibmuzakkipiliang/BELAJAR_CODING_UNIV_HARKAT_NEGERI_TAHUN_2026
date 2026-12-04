print ("Hello World")

print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = "Halo Fun"
print (b)

c = 12
print (c)

d = True
print (d)


print ("\n --- batas --- \n")



# Fungsi dengan operator dasar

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


print ("\n --- batas --- \n")



# Fungsi dengan mencari angka terbesar

a = int (input ("Masukkan angka a nya = "))
b = int (input ("Masukkan angka b nya = "))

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


print ("\n --- batas --- \n")



# Fungsi dengan mencari angka terkecil

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkan angka y nya = "))

def kecil (x, y):

    if x < y:
        return x

    else:
        return y

print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))
print ("Kecil =", kecil (x, y))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus bangun datar

s = int (input ("Masukkan s = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))
print (persegi (s))

print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus persegi panjang'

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
print (persegi_panjang (p, l))


print ("\n --- batas --- \n")



# Fungsi dengan mencari rumus segitiga

a = int (input ("Masukkan alas nya = "))
t = int (input ("Masukkan tinggi nya ="))
b = int (input ("Masukkan sisi nya 2 = "))
c = int (input ("Masukakn sisi nya 3 = "))

def segitiga (a, t, b, c):

    luas = a * t / 2
    keliling =  a + b + c

    return luas, keliling

print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))
print (segitiga (a, t, b, c))


print ("\n --- batas --- \n")