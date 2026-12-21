print ("Hello World")

print ("\n --- \n")




# variabel dasar

a = "Halo Dn"
b = "Halo Der"
c = "Halo Fest"
d = "Halo Fun"

print (a)
print (b)
print (c)
print (d)

print ("\n --- \n")



# fungsi return dengan operator dasar

x = int (input ("Masukkan angka x nya = "))
y = int (input ("Masukkkan angka y nya = "))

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


# Rumus bangun datar

# rumus persegi

s = int (input ("Masukkan sisi persegi = "))

def persegi (s):

    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))
print (persegi (s))


print ("\n --- \n")