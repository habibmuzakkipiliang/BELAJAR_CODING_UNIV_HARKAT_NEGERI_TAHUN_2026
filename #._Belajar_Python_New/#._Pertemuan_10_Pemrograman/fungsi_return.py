def tambah (a, b):
    hasil = a + b
    return hasil

total = tambah (10, 5)
print (total)


print ("\n --- batas --- \n")


x = 10
y = 7

def kali (x, y):
    return x * y

def bagi (x, y):
    return x / y

def modulus (x, y):
    return x % y

print ("Hasil kali =", kali (x, y))
print ("Hasil bagi =", bagi (x, y))
print ("Hasil modulus =", modulus (x, y))


print ("\n --- batas --- \n")



def fungsi_print (x):
    print (x * 2)

def fungsi_return (x):
    return (x * 2)

a = fungsi_print (5)
b = fungsi_return (5)

print (a)
print (b)

print ("\n --- batas --- \n")



def hitung_lingkaran (jari_jari):
    phi = 3.14 
    luas = phi * jari_jari * jari_jari
    keliling = 2 * phi * jari_jari

    return luas, keliling

l, k = hitung_lingkaran (7)
print (f"Luas : {l}, keliling : {k}" )


print ("\n --- batas --- \n")