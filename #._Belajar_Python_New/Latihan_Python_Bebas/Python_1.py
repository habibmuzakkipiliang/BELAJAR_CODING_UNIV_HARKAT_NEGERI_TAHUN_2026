print ("Hello Dunia")

print ("\n --- batas --- \n")



# variabel dasar

a = "Halo Dunia"
print (a)

b = 12
print (b)

c = 12.1
print (c)

d = True
print (d)


print ("\n --- batas --- \n")




# tipe data pemrograman

teks = "Halo Dunia"
angka = 12
desimal = 12.2
cek = True

tipe = f"""
\n Teks     : {teks}
\n Angka    : {angka}
\n Desimal  : {desimal}
\n Cek      : {cek}

"""

print (tipe)

print ("\n --- batas --- \n")



# Cek Tipe data pemrograman

print ("Teks =", type (teks))
print ("Angka =", type (angka))
print ("Desimal =", type(desimal))
print ("Cek =", type (cek))


print ("\n --- batas --- \n")



# Fungsi dengan match case

a = int (input ("Masukkan angka a = "))

def gun (a):

    match (a):

        case 1:
            print (1)

        case 2:
            print (2)

        case 3:
            print (3)

        case 4:
            print (4)

        case 5:
            print (5)

        case _:
            print ("Angka nol")

gun (a)
gun (a)
gun (a)
gun (a)
gun (a)
gun (a)
gun (a)


print ("\n --- batas --- \n")



# Fungsi dengan Match Case lampu merah

f = str (input ("Masukkan lampu nya = "))

def lamp (f):

    match (f):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "Hijau":
            print ("Warna hijau")

        case _:
            print ("Warna lain")

lamp (f)
lamp (f)
lamp (f)
lamp (f)
lamp (f)
lamp (f)
lamp (f)
lamp (f)
lamp (f)


print ("\n --- batas --- \n")



# Fungsi dengan percabangan dasar

df = int (input ("Masukkan angka df = "))

def run (df):

    if df > 0:
        print (f"angka positif, angka df = {df}")

    else:
        print (f"angka negatif, angka df = {df}")

run (df)
run (df)
run (df)
run (df)
run (df)
run (df)
run (df)
run (df)
run (df)


print ("\n --- batas --- \n")





# Fungsi dengan percabangan lanjutan

rt = int (input ("Masukkan angka rt = "))

def fg (rt):

    if rt > 0:
        print (f"angka positif, angka rt = {rt}")

    elif rt < 0:
        print (f"angka negatif, angka rt = {rt}")

    else:
        print (f"angka nol, angka rt = {rt}")

fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)
fg (rt)


print ("\n --- batas --- \n")