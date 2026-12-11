def biodata_lengkap ():

    data = {
        "nama lengkap" : "Habib Muzakki",
        "nama panggilan" : "Habib",
        "kelas" : "1B",
        "marga" : "Piliang",
        "prodi" : "D4 Teknik Informatika",
        "kampus" : "Universitas Harkat Negeri",
        "fakultas" : "Sekolah Vokasi",
        "asal sekolah sma" : "MAN 2 KOTA SERANG",
        "jurusan sekolah sma" : "Agama",
        "asal daerah saya" : "Kota Serang, Banten",
        "tempat lahir" : "Kota Bukittinggi, Sumatra Barat",
        "skill" : [
            "HTML",
            "CSS", 
            "Bootstrap",
            "JavaScript",
            "Python",
            "TypeScript"
        ],
        "platform" : [
            "Visual Studio Code"
            "Github",
            "Vercel",
            "Netlify",
            "Github Pages",
            "Google Search Console",
        ],
        "lomba" : [
            "Finalis OSN-K Informatika tahun 2025",
            "OSN-S Informatika tahun 2025",
            "Medali Emas RSCI Bidang Informatika tahun 2025",
            "Medali Perak IOS Bidang Informatika tahun 2025",
            "Medali Perunggu SSO MAN Batam Informatika tahun 2025",            
        ],
        "tinggi badan" : "175 cm",
        "berat badan" : "65 kg",
        "hobi" : "Ngidol JKT48 dan Wota JKT48",
        "golongan darah" : "B",
        "walikelas saat sma" : [
            "Bu Yani kelas 10 Agama",
            "Bu Yani kelas 11 Agama",
            "Bu Milla kelas 12 Agama",
        ],
        
    }

    for key in data:
        print (f"{key} : {data [key]}")

    print ("\n --- batas --- \n")

    print (f"Halo nama saya {data ["nama lengkap"]} dan nama panggilan saya adalah {data ["nama panggilan"]} dan saya dari daerah {data ['asal daerah saya']} dan saya asal sekolah sma {data ['asal sekolah sma']} dan jurusan sekolah sma nya {data ['jurusan sekolah sma']} dan saya lagi kuliah di {data ["kampus"]} dan dari jurusan {data ["prodi"]} dan fakultas dari {data ["fakultas"]}")

biodata_lengkap ()



print ("\n --- batas --- \n")



def belajar_list ():

    data = [
        "Buah Naga benter",
        "Buah Random",
        "Buah Api Buas",
        "Buah Hansel",
    ]

    for i in data:
        print (i)

    print ("\n --- \n")


    fun = ["Hanto", "Yanto", "Fanto", "Nikson", "Hunto", "La Junta", "Hun", "Tun", "Gun", "Uh", "Gon", "Kop", "Gun"]

    fun.append ("Gunon")
    fun.insert (2, "GUn")
    fun.insert (3, "Um")
    fun.insert (5, "Fon")
    fun.insert (6, "gon")
    fun.insert (5, "Ghun")
    fun.insert (7, "Hun")
    fun.insert (9, "Fun")

    for j in fun:
        print (j)

    print ("\n --- \n")





belajar_list ()