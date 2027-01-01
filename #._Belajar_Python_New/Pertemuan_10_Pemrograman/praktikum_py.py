def biodata ():
    nama = "Habib Muzakki"
    kelas = "1B"
    coding = "HTML, CSS, JavaScript dan Python"
    hobi = "Ngidol JKT48 dan Wota JKT48"
    marga = "piliang"
    jurusan = "D4 Teknik Informatika"
    fakultas = "Sekolah Vokasi"

    return nama, kelas, coding, hobi, marga, jurusan, fakultas




def persegi (p, l):
    luas = p * l
    keliling = 2 * (p + l)

    return luas, keliling


def ganjil_genap (angka):
    if angka % 2 == 0:
        return "Genap"

    else:
        return "Ganjil"


print (biodata ())

l, k = persegi (7, 8)
print (f"Luas : {l}, keliling : {k}" )

print (ganjil_genap (5))