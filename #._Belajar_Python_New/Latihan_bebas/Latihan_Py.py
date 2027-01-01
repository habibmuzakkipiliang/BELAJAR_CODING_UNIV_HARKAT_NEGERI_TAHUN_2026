import random

print ("Hello World")

print ("\n --- \n")



# variabel dasar

das = "Halo Dunia"
print (das)

df = "Halo Fans"
print (df)

fg = "Halo Jun"
print (fg)


print ("\n --- \n")



# fungsi dengan mencari operator dasar

x = int (input ("Masukkan angka x = "))
y = int (input ("Masukkan angka y = "))

def tambah (x, y):
    return x + y

def kurang (x, y):
    return x - y

def kali (x, y):
    return x * y

def modulus (x, y):
    return x % y

def pangkat (x, y):
    return x ** y

def bagi (x, y):
    return x / y

print ("Tambah =", tambah (x, y))
print ("Kurang =", kurang (x, y))
print ("Kali =", kali (x, y))
print ("Modulus =", modulus (x, y))
print ("Bagi =", bagi (x, y))
print ("Pangkat =", pangkat (x, y))

print ("\n --- \n")




# Percabangan latihan

nilai = int (input ("Masukkan nilai kamu sekarang = "))

nilai = random.randint (1, 20)

if nilai >= 1 and nilai <= 10:
    print (f"Angka nilai yang oke, angka nilai = {nilai}")

elif nilai >= 15 and nilai <= 20:
    print (f"Angka nilai sedang, angka nilai = {nilai}")

else:
    print (f"Angka nilai sedang, angka nilai = {nilai}")

print ("\n --- \n")