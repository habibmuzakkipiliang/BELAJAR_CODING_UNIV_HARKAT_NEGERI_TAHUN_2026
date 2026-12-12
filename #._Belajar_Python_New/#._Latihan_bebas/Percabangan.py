# Latihan def fungsi 

# Match Case dengan lalin

g = str (input ("Masukkan warna lalin sekarang = "))

def lalin (g):

    match (g):

        case "merah":
            print ("Warna merah")

        case "kuning":
            print ("Warna kuning")

        case "hijau":
            print ("Warna hijau")

        case _:
            print ("Warna lain")

lalin (g)
lalin (g)
lalin (g)
lalin (g)
lalin (g)

print ("\n --- \n")


# Match Case dengan Angka Int

h = int (input ("Masukkan angka h = "))

def angkaOke (h):

    match (h):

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

angkaOke (h)
angkaOke (h)
angkaOke (h)
angkaOke (h)
angkaOke (h)
angkaOke (h) 

print ("\n --- \n")



# percabangan dasar

l = int (input ("Masukkan angka l = "))

def percabangan_dasar (l):

    if l > 0:
        print (f"angka positif, angka l = {l}")

    else:
        print (f"angka negatif, angka l = {l}")

percabangan_dasar (l)
percabangan_dasar (l)
percabangan_dasar (l)
percabangan_dasar (l)
percabangan_dasar (l)
percabangan_dasar (l)


print ("\n --- \n")



# Percabangan Lanjutan

f = int (input ("Masukkan angka random = "))

def fun (f):

    if f > 0:
        print (f"angka positif, angka f = {f}")

    elif f < 0:
        print (f"angka negatif, angka f = {f}")

    else:
        print (f"angka nol, angka f = {f}")

fun (f)
fun (f)
fun (f)
fun (f)
fun (f)
fun (f)

print ("\n --- \n")



# Fungsi dengan percabangan nested

usia = int (input ("Masukkan usia kamu = "))

def run (usia):

    if usia >= 13 and usia <= 20:
        print (f"Boleh masuk daftar JKT48, usia = {usia}")

    elif usia > 20:
        print (f"boleh masuk JKT48, usia = {usia}")

    else:
        print (f"jangan masuk JKT48 jika masih dibawah umur, usia = {usia}")

run (usia)
run (usia)
run (usia)
run (usia)
run (usia)
run (usia)
run (usia)


print ("\n --- \n")