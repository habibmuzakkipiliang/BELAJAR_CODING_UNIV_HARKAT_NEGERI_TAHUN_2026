def biodata_lengkap ():

    data = {
        "nama" : "Habib Muzakki",
        "kelas" : "1B",
        "prodi" : "D4 Teknik Informatika",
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

biodata_lengkap ()