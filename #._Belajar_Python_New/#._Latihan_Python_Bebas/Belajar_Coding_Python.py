angka = int (input ("Masukkan angka = "))

if angka > 0:
    print (f"Angka positif, angka = {angka}")

elif angka < 0:
    print (f"Angka negatif, angka = {angka}")

else:
    print (f"Angka nol, angka = {angka}")


print ("\n --- batas --- \n")




an = int (input ("Masukkan angka apa aja = "))

if an > 5:
    print (f"Angka lebih dari 5, angka = {an}")

else:
    print (f"Angka kecil, angka = {an}")


print ("\n ---- batas --- \n")



# Percabangan nonton film bioskop

usia = int (input ("Masukkan usia kamu sekarang = "))
genre = str (input ("Masukkan genre film apa = "))
cek = True

if genre == "horor":
    if usia >= 19 and usia <= 25:
        if cek:
            print (f"boleh kamu nonton film horor, usia = {usia} dan genre = {genre}")

        else:
            print (f"belum boleh nonton film horor, usia = {usia} dan genre = {genre}")

elif genre == "action":
    if usia >= 19 and usia <= 25:
        print (f"boleh nonton film, usia = {usia} dan genre = {genre}")

    else:
        print (f"jangan nonton film, usia = {usia} dan genre = {genre}")


elif genre == "kartun":
    if usia >= 2 and usia <= 10:
        print (f"boleh nonton film kartun, usia = {usia} dan genre = {genre}")

    else:
        print (f"jangan nonton kartun, usia = {usia} dan genre = {genre}")

else:
    print (f"input tidak valid, usia = {usia} dan genre = {genre}")


print ("\n --- batas --- \n")



# Percabangan pendidikan manusia

usia = int (input ("Masukkan usia kamu = "))
pendidikan = str (input ("Masukkan pendidikan kamu = "))
cek = True

if pendidikan == "kuliah":
    if usia >= 19 and usia <= 24:
        if cek:
            print (f"berarti kamu anak kuliahan, usia = {usia} dan pendidikan = {pendidikan}")

        else:
            print (f"bukan anak kuliahan, usia = {usia} dan pendidikan = {pendidikan}")

elif pendidikan == "sma":
    if usia >= 16 and usia <= 18:
        print (f"berarti kamu anak sma, usia = {usia} dan pendidikan = {pendidikan}")

    else:
        print (f"bukan anak sma, usia = {usia} dan pendidikan = {pendidikan}")

elif pendidikan == "smp":
    if usia >= 13 and usia <= 15:
        print (f"berarti kamu masuk anak smp, usia = {usia} dan pendidikan = {pendidikan}")

    else:
        print (f"berarti kamu bukan anak smp, usia = {usia} dan pendidikan = {pendidikan}")

elif pendidikan == "sd":
    if usia >= 6 and usia <= 12:
        print (f"berarti kamu anak sd, usia = {usia} dan pendidikan = {pendidikan}")

    else:
        print (f"bukan anak sd, usia = {usia} dan pendidikan = {pendidikan}")

else:
    print (f"input tidak valid, usia = {usia} dan pendidikan = {pendidikan}")


print ("\n ---- batas --- \n")