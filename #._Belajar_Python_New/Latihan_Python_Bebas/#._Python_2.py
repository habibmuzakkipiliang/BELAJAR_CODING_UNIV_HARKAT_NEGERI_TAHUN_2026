# Fungsi dengan Dictionary Data Profil lengkap

def biodata_lengkap ():

    data = {
        "nama" : "Habib Muzakki",
        "panggilan" : "Habib",
        "kelas" : "1B",
        "nomor absen" : 14,
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "asal sekolah" : "MAN 2 KOTA SERANG",
        "jurusan sekolah SMA" : "Agama",
        "skill" : "HTML, CSS, Python, JavaScript, Boostrap dan TypeScript",
        "semester" : 1,
        "tinggi badan" : "170 cm",
        "berat badan" : "60 kg", 
    }

    for key in data:
        print (f"{key} : {data [key]}")

biodata_lengkap ()

print ("\n --- batas --- \n")



# Fungsi def dengan match case 

a = 9

def df (a):

    match (a):

        case 1:
            print (1)

        case 2:
            print (2)

        case 3:
            print (3)

        case _:
            print ("Warna lain")

df (a)
df (a)
df (a)
df (a)
df (a)


print ("\n --- batas --- \n")
