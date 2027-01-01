# Fungsi return dengan operator dasar

x = 10
y = 5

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

print (f"Tambah : {tambah (x, y)}")
print (f"Kurang : {kurang (x, y)}")
print (f"Kali : {kali (x, y)}")
print (f"Pangkat : {pangkat (x, y)}")
print (f"Bagi : {bagi (x, y)}")
print (f"Modulus : {modulus (x, y)}")

print ("\n --- \n")


# Rumus bangun datar

s = 10 

def persegi (s):
    luas = s * s
    keliling = 4 * s

    return luas, keliling

print (persegi (s))
print (persegi (s))


print ("\n --- \n")



# Rumus persegi panjang

p = 10
l = 5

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



# Switch Case Python

lalin = "merah"

match (lalin):

    case "merah":
        print ("berhenti")

    case "kuning":
        print ("hati-hati")

    case "hijau":
        print ("jalan")

    case _:
        print ("rusak")

print ("\n --- \n")


# Percabangan Python

angka = 10

if angka > 0:
    print (f"angka positif, angka = {angka}")

else:
    print (f"angka negatif, angka = {angka}")

print ("\n --- \n")


# Latihan Stack dan List Python

daftar = [
    "Gracie JKT48",
    "Aralie JKT48",
    "Michie JKT48",
    "Lana JKT48",
    "Lily JKT48"
]

for i in daftar:
    print (i)

print ("\n --- \n")


stack = [
    "Gracie JKT48",
    "Aralie JKT48",
    "Michie JKT48",
]


stack.append("Fritzy JKT48")
stack.append("Lana JKT48")
stack.insert(6, "Erine JKT48")
stack.insert(7, "Delynn JKT48")
stack.insert(8, "Shani JKT48")

for i in stack:
    print (i)

print (len (stack))


print ("\n --- \n")




stack = ["A", "B", "C"]

for i in stack:
    print (i)

diambil = stack.pop()
print (f"Diambil    : {diambil}")
print (f"Sisa nya   : {stack}")