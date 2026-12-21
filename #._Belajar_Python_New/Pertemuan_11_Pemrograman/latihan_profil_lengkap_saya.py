def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "marga" : "Piliang",
        "kelas" : "1B",
        "gen" : "Z",
        "suku" : "Minangkabau",
        "prodi" : "D4 Teknik Informatika",
        "fakultas" : "Sekolah Vokasi",
        "kampus" : "Universitas Harkat Negeri",
        "tempat tinggal" : "Kota Serang, Banten",
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Jurusan Agama",
        "lomba" : "Finalis OSN-K Informatika tahun 2025",
        "skill" : [
            "HTML",
            "CSS",
            "Bootstrap",
            "JavaScript",
            "Python",
            "TypeScript",
        ],
        "platform coding" : [
            "VS Code",
            "Github",
            "Github Pages",
            "Vercel",
            "Netlify",
            "Google Search Console",
        ],
        "hobi" : "wota jkt48 dan ngidol jkt48",
        "oshi" : [
            "Gracie JKT48",
            "Aralie JKT48",
            "Lily JKT48",
            "Michie JKT48",
            "Fritzy JKT48",
            "Lana JKT48",
            "Erine JKT48",
            "Oline JKT48",
            "Nayla JKT48",
        ],
    }

    for key in data:
        print (f"{key} : {data [key]}")

    print ("\n --- \n")

    kalimat = f"""
    Halo saya {data ["nama lengkap"]} dan nama panggilan saya {data ["nama panggilan"]} dan saya berasal dari Daerah {data ["tempat tinggal"]} dan skill saya {data ['skill']} dan saya prodi {data ["prodi"]} dan dari fakultas {data ["fakultas"]} """

    print (kalimat)



def oshi_jkt48 ():

    oshi = [
        "Gracie JKT48",
        "Aralie JKT48",
        "Lily JKT48",
        "Michie JKT48",
        "Fritzy JKT48",
    ]

    oshi.append ("Lana JKT48")
    oshi.append ("Erine JKT48")
    oshi.append ("Delynn JKT48")
    oshi.append ("Oline JKT48")
    oshi.append ("Olla JKT48")
    oshi.append ("Trisha JKT48")

    for r in oshi:
        print (r)



# Panggil Fungsi supaya bisa ditampilkan di Codingan nya

biodata_lengkap ()

print ("\n --- batas --- \n")

oshi_jkt48 ()