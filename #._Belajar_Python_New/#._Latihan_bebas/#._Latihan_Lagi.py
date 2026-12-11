def bio_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "kelas" : "1B ",
        "semester" : 1,
        "usia" : "19 tahun",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "kampus" : "Universitas Harkat Negeri Tegal",
        "lokasi" : "Kampus 1 Mataram Tegal",
        "skill" : [
            "HTML",
            "CSS",
            "Bootstrap",
            "JavaScript",
            "Python",
            "TypeScript",
            "C++",
        ],
        "platform" : [
            "Github",
            "Vercel",
            "Netlify",
            "Github Pages",
            "VS Code",
            "Google Search Console",
        ],
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Agama",
        "asal daerah" : "Kota Serang, Banten",
        "golongan darah" : "B",
        "lomba" : [
            "OSN-K Informatika tahun 2025",
            "OSN-S Informatika tahun 2025",
            "Medali Emas RSCI Informatika tahun 2025",
            "Medali Perak IOS Informatika tahun 2025",
            "Medali Perunggu SSO MAN BATAM Informatika tahun 2025",
        ],
        "fans" : "JKT48",
        "oshi" : [
            "Gracie JKT48",
            "Aralie JKT48",
            "Lily JKT48",
            "Michie JKT48",
            "Fritzy JKT48",
            "Lana JKT48",
            "Erine JKT48",
            "Delynn JKT48",
            "Oline JKT48",
            "Nayla JKT48"
        ],
        "hobi" : [
            "Musik Timur Indonesia (Sey Su, Bukan Sopi Moke, Not Empty If you wanna go)",
            "Musik Phonk Coding",
            "Musik Intrument",
            "Game era perang WW2 pesawat",
        ],
        "kepanitiaan masa sma" : [
            "Panitia Media and Fashion (Arena Boarding Gembira) tahun 2025",
            "Panitia Kesdok MASTASA tahun 2024 dan 2025",
            "Panitia Logistik (Arena Boarding Gembira) tahun 2024",
            "Peserta Folksong (Arena Boarding Gembira) tahun 2024",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

bio_lengkap ()

print ("\n --- batas --- \n")



# List dasar

buah = [
    "Apel",
    "Mangga",
    "Semangka",
    "Pir"
    "Buah Naga",
    "Buah Merah Papua",
]

for i in buah:
    print (i)


print ("\n --- batas --- \n")



# tambahkan value nya (Apppend dan Insert)

oshi = [
    "Gracie JKT48",
    "Aralie JKT48",
    "Lily JKT48",
    "Michie JKT48",
    "Fritzy JKT48",
]

oshi.append ("Lana JKT48")
oshi.append ("Erine JKT48")
oshi.insert (8, "Delynn JKT48")
oshi.insert (9, "Oline JKT48")
oshi.insert (10, "Nayla JKT48")
oshi.insert (11, "Olla JKT48")
oshi.insert (12, "Eli JKT48")
oshi.insert (13, "Fiony JKT48")

for h in oshi:
    print (h)


print ("\n --- batas --- \n")



# List nama-nama orang

nama = [
    "Desta",
    "Alvin",
    "Inung",
    "Habib",
    "Ega",
    "Niko",
    "Haikal",
    "Syafiq"
]

nama.insert (5, "Melissa")
nama.insert (6, "Tika")
nama.insert (7, "Chelsea")
nama.insert (8, "Dimas")
nama.insert (9, "Asep")
nama.insert (10, "Delia")
nama.insert (11, "Citra")

for t in nama:
    print (t)

print ("\n --- \n")
