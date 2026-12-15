data = {
    "nama lengkap" : "Habib Muzakki",
    "nama panggilan" : "Habib",
    "umur" : 19,
    "tinggi badan" : 170,
    "berat badan" : 60,
    "kelas" : "1B",
    "prodi" : "D4 Teknik Informatika",
    "fakultas" : "Sekolah Vokasi"
}

print (data ["umur"], data ["nama lengkap"])


print ("\n -- \n")




mahasiswa = {
    "nama lengkap" : [
        "Alvin",
        "Habibi",
    ],
    "semester" : [
        1,
        1,
    ],
    "jurusan" : [
        "D4 Teknik Informatika",
        "Farmasi"
    ],
    "umur" : [
        "19 tahun",
        "20 tahun",
    ],
}

kalimat = f"Mahasiswa {mahasiswa ["nama lengkap"]} dari jurusan {mahasiswa ["jurusan"]}"
print (kalimat)

print ("\n --- \n")


for key in mahasiswa:
    print (f"{key} : {mahasiswa [key]}")



print ("\n --- \n")



menteri = {
    "nama" : "Siska",
    "umur" : 48,
}

menteri ["nama"] = "Habib Muzakki"
menteri ["bidang"] = "Ekonomi"
print (menteri)


print ("\n --- \n")


hewan = {
    "nama" : ["Kucing"],
    "warna" : "Coklat",
}

hewan ["nama"].append ("Anjing")
print (hewan)

